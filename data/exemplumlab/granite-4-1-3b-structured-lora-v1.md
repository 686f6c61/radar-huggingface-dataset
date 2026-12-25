# ExemplumLab/granite-4.1-3b-structured-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-structured-lora-v1` es un adaptador LoRA de ajuste supervisado fino (SFT) desarrollado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Su propósito es acotado: convertir facturas, contratos y formularios en JSON con un esquema fijo, aplicando la normalización solicitada y gestionando los campos ausentes segun las instrucciones del prompt.

El adaptador se publica como ficheros PEFT (no como pesos fusionados) bajo licencia Apache-2.0, con un peso en disco de aproximadamente 0,1 GB y un perfil de servicio validado en bf16 con vLLM 0.10.2 y una ventana de contexto de 4096 tokens. La relevancia práctica reside en que demuestra un flujo de extracción estructurada reproducible y verificable: el repositorio incluye `manifest.json`, sumas SHA-256 de todos los ficheros y evidencias de evaluación en un conjunto de desarrollo público, lo que permite auditar la mejora frente al modelo base antes de desplegarlo.

La evaluación publicada por el autor en el paquete `structured-extraction` (versión `2027-01`) reporta 27/30 casos superados frente a 19/30 del modelo base, con una latencia mediana de 1506 ms (adaptador) frente a 1544 ms (base) sobre plataforma verificada. Se trata de evidencia de conjunto de desarrollo, no de una medida de calidad general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA SFT sobre transformer decoder-only (modelo base `ibm-granite/granite-4.1-3b`) |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (perfil de servicio `bf16-vllm`) |
| Tipos de cuantizacion | bf16 (unico perfil publicado); GGUF y MLX no incluidos en la release |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA en safetensors (`adapter/adapter_model.safetensors`), con `adapter_config.json`, `chat_template.jinja`, `tokenizer.json` y `tokenizer_config.json` |

Datos adicionales de la release: tamaño del repositorio 0,1 GB; revisión del modelo base fijada en `c0650403e44e78ec0262dab1c90914c65b196c4e`; memoria medida en inferencia 8,17 GiB (10 GB recomendados); parser de tool calling `hermes`; runtime vLLM 0.10.2.

## Arquitectura y entrenamiento

El adaptador aplica LoRA SFT sobre el modelo denso de 3B `ibm-granite/granite-4.1-3b`, sin fusionar pesos en el repositorio: se carga mediante `PeftModel.from_pretrained` sobre la revisión fijada del modelo base y se usa con el tokenizer y la plantilla de chat incluidos en `adapter/` para reproducir el formato de prompt evaluado.

La receta de entrenamiento publicada es `structured-extraction-sft-lora-v3` (`tuning/optimization/structured-extraction-sft-lora-v3/recipe.yaml`), con los paquetes de datos `structured-extraction-basics`, 450 ejemplos de entrenamiento y 150 de validación. El calendario de entrenamiento fue de 60 pasos con tasa de aprendizaje 0,0001. El autor publica las sumas SHA-256 de los conjuntos de entrenamiento (`474940e0...30c7`) y de validación (`5c6b43a6...dcba`). No se documentan en la información disponible datos de RLHF, DPO, número de tokens de entrenamiento ni composición detallada del dataset más allá de la referencia a los paquetes mencionados.

## Capacidades

- Extracción estructurada de entidades: facturas, contratos y formularios a JSON con esquema fijo declarado en el prompt.
- Normalización de campos según las instrucciones del usuario (formatos de fecha, importes, identificadores y cadenas de texto).
- Gestión explícita de campos ausentes: aplica la política de campo faltante indicada en el prompt.
- Text-generation con plantilla de chat propia (`chat_template.jinja`) que debe coincidir con el formato evaluado.
- Compatibilidad con el parser de tool calling `hermes` en el perfil de servicio vLLM publicado.
- Ajuste específico de tarea: no es un modelo de chat general, según advertencia explícita del autor.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la ficha del repositorio).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Digitalización de facturas: el adaptador toma el texto de la factura y un esquema JSON objetivo y devuelve los campos normalizados (importes, fechas, NIF) con política de campos ausentes, usando el modelo base fijado y la plantilla de chat de `adapter/`.
- Extracción de cláusulas contractuales: se pasa el texto del contrato junto al esquema de cláusulas (partes, fechas, plazos, penalizaciones) y el modelo devuelve el JSON con la normalización pedida; la ventana de 4096 tokens limita los documentos a ese presupuesto.
- Procesamiento de formularios administrativos: conversión de formularios en texto a estructuras de datos para pipelines de backoffice, validando contra el esquema antes de la inserción en base de datos.
- Pipeline de ingesta documental con vLLM: el perfil `bf16-vllm` (10 GB recomendados, 1506 ms de latencia mediana p50 en el paquete dev) permite desplegar un servicio de extracción con parser `hermes` en infraestructura con GPU de 16 GB o superior.
- Auditoría de proveedores o terceros: la release incluye `SHA256SUMS`, `manifest.json` y evidencias en `eval/`, de modo que un equipo de compliance puede verificar hashes con `sha256sum -c SHA256SUMS` antes de cargar el adaptador en producción.
- Experimentación reproducida con PEFT: el repositorio se orienta a equipos que quieren comprobar la mejora frente al base en sus propios esquemas y prompts, usando los 150 ejemplos de validación y el paquete dev como referencia metodológica.
- Prototipado de extracción con presupuesto reducido: con 0,1 GB de pesos y 8,17 GiB de memoria medida, puede ejecutarse en una GPU de consumo de gama alta para pruebas de concepto, aunque las cifras son las del perfil bf16 declarado.

## Benchmarks y rendimiento

Evidencia publicada por el autor (casos superados en conjunto de desarrollo público; mide la tarea de extracción estructurada, no la calidad general del modelo):

| Pack | Version | Base | Adapter | p50 base | p50 adapter | Plataforma |
|---|---|---:|---:|---:|---:|---|
| `structured-extraction` | `2027-01` | 19/30 | 27/30 | 1544 ms | 1506 ms | verified |

Nota del autor: la evidencia sellada es solo de recuento y no se incluye en la release. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM medida para inferencia: 8,17 GiB en el perfil `bf16-vllm` (bf16, contexto de 4096 tokens); el autor recomienda 10 GB.
- GPU recomendadas: el autor solo documenta el perfil vLLM 0.10.2 sin nombrar GPUs concretas; por memoria, una GPU de 16 GB o más admite el perfil declarado con margen (no disponible como lista del autor).
- GPU de consumo: no se publica validación específica en RTX 4090 u otras; el requisito de memoria del perfil bf16 (8,17 GiB medidos, 10 GB recomendados) está por debajo de los 16 GB de una RTX 4080/4090, pero no hay datos del autor confirmándolo.
- Opciones de despliegue: vLLM 0.10.2 con parser `hermes` es el único runtime verificado; carga mediante PEFT y transformers también documentada en la model card. GGUF y MLX no están incluidos en la release.
- Latencia: p50 de 1506 ms (adaptador) y 1544 ms (base) en el paquete `structured-extraction` sobre el conjunto de desarrollo; no se publica throughput (tokens/s) ni p95/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-structured-lora-v1` (adaptador) | 3B base, LoRA no cuantificado | 4096 | 27/30 en `structured-extraction` dev | Apache-2.0 | PEFT safetensors; sin GGUF/MLX |
| `ibm-granite/granite-4.1-3b` (base) | 3B | 4096 en el perfil evaluado | 19/30 en `structured-extraction` dev | Apache-2.0 | Disponible como modelo base de la ficha |
| Adaptadores LoRA comparables de extracción estructurada sobre modelos de 3B | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |
| Modelos generativos de 3B para extracción JSON | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

La única comparación directa con datos publicados es frente al modelo base de la misma familia, con una diferencia de +8 casos (27/30 frente a 19/30) en el paquete de desarrollo. No hay datos disponibles para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Ajuste acotado a la tarea: el autor indica explícitamente que es un adaptador específico de tarea, no un modelo de chat general; usarlo fuera de la extracción estructurada no está respaldado por evaluación.
- La evaluación proviene de un único paquete de desarrollo (30 casos); la evidencia sellada es solo de recuento y no se incluye. La mejora de 19/30 a 27/30 mide esta tarea, no la calidad general del modelo.
- Requiere la revisión exacta del modelo base (`c0650403e44e78ec0262dab1c90914c65b196c4e`) y la plantilla de chat de `adapter/`; usar otro checkpoint base o template puede invalidar el rendimiento evaluado.
- Ventana de 4096 tokens: documentos largos (facturas o contratos extensos) deben trocearse antes de la inferencia, con el riesgo de perder contexto entre fragmentos.
- Solo release de adaptador: no se incluyen pesos fusionados, GGUF ni MLX, lo que impide despliegues en llama.cpp u Ollama sin fusionado y conversión previos.
- Idiomas no declarados: la ficha del repositorio no publica lista de idiomas, por lo que la cobertura multilingüe no está garantizada.
- Riesgo de alucinación en campos ausentes: aunque el adaptador se entrena para gestionar campos faltantes, no hay evaluación pública específica de falsos positivos en campos inexistentes; se recomienda validación contra esquema y reglas de negocio.
- Sesgos: no se publica análisis de sesgos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor exige seguir las condiciones del modelo base y probar el adaptador con los propios prompts, esquemas y runtime antes de desplegarlo.
- Procedencia verificable: ejecutar `sha256sum -c SHA256SUMS` desde la raíz de la release antes de cargar el adaptador, según las instrucciones del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin adopción pública que permita contrastar resultados de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-structured-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
