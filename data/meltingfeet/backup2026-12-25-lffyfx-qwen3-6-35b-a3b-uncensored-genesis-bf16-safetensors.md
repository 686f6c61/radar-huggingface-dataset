# meltingfeet/Backup2026-12-25-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors es un derivado multimodal de tipo mixture of experts (MoE) con 35.951.822.704 parametros totales, publicado por el usuario `meltingfeet` como copia de seguridad (backup) de un finetune previo de `khoi11`. El modelo parte de la familia Qwen3.6 (arquitectura `qwen3_5_moe`), con pipeline `image-text-to-text`, y ha sido ajustado en una variante "uncensored" orientada a generacion sin filtros de rechazo, roleplay, coding y uso agentico.

La relevancia actual de este repositorio es limitada y de caracter operativo: se trata de un snapshot fechado (25 de diciembre de 2026) con 0 descargas y 0 likes, creado y actualizado el 26 de diciembre de 2026, y con acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face. Su interes tecnico radica en conservar los pesos en BF16 (formato `safetensors`, 71,9 GB de repositorio) de un modelo MoE de unos 35.000 millones de parametros con vision, soporte de `vllm`, decodificacion multi-token (MTP), capacidades de codigo y agentes, y etiquetado multilingue.

Se distribuye bajo la licencia `apache-2.0-with-hauhaucs-attribution`, que exige atribucion al autor del finetune intermedio. No hay informacion publica sobre el dataset de entrenamiento, la longitud de contexto exacta ni resultados de benchmarks en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); tipo de modelo en Hub: `qwen3_5_moe`; multimodal image-text-to-text |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (la nomenclatura "A3B" del nombre sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion (pesos publicados en BF16; compatible con inferencia cuantizada via vLLM no especificada) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta en Hub: `license:other`) |
| Formato de pesos | safetensors (BF16) |

Otros metadatos relevantes: acceso gated (requiere aceptar condiciones), tamanio del repositorio 71,9 GB, libreria `transformers`, pipeline `image-text-to-text`, soporte declarado para `vllm`, y referencia a `arxiv:2605.29843`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) identificada en el Hub como `qwen3_5_moe`, con 35.951.822.704 parametros totales almacenados en precision BF16. El etiquetado incluye `mtp` (multi-token prediction, decodificacion especulativa mediante prediccion de varios tokens), `vision` y `multimodal`, lo que indica un modelo de lenguaje con torre de vision integrada y salida texto/imagen en la pipeline `image-text-to-text`. El nombre "A3B" apunta a un regimen de aproximadamente 3.000 millones de parametros activos por token, aunque este dato no aparece confirmado de forma explicita en la informacion proporcionada.

El linaje de entrenamiento es: modelo base `khoi11/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16` (finetune "uncensored" con atribucion HauhauCS), sobre el que `meltingfeet` genera esta copia de seguridad ("Genesis") en BF16 con safetensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni la existencia de un proceso de alineacion especifico. Tampoco se detallan innovaciones adicionales mas alla de la propia arquitectura MoE, la prediccion multi-token y la integracion de vision.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion y asistencia de codigo (etiquetas `coding`, `agentic`).
- Razonamiento agentico y multi-paso orientado a agentes.
- Capacidades multimodales de entrada: imagen y texto (`image-text-to-text`, `vision`).
- Decodificacion con prediccion multi-token (`mtp`), pensada para acelerar la inferencia.
- Soporte multilingue: ingles (en), chino (zh) y otros idiomas (`multilingual`).
- Orientacion "uncensored": ajuste para reducir rechazos, enfocada a roleplay y usos conversacionales sin filtros.
- Compatibilidad declarada con servidores `vllm` y con `transformers`.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.

## Casos de uso

- Roleplay y ficcion interactiva: el ajuste "uncensored" y las etiquetas `roleplay` y `rp` hacen que el modelo sea adecuado para personajes y narrativas con menos negativas por contenido, usando conversaciones multi-turno.
- Asistentes multilingues en ingles y chino: cubre escenarios de atencion y soporte en ambos idiomas con un unico modelo MoE de ~35B totales.
- Generacion de codigo asistida: etiquetado `coding` y compatibilidad con `vllm` permiten integrarlo en entornos de autocompletado y revision de codigo.
- Flujos agenticos: la etiqueta `agentic` y la prediccion multi-token favorecen tareas de multi-paso y mayor throughput en pipelines de agentes.
- Analisis de imagenes con descripcion textual: pipeline `image-text-to-text` para tareas de captioning, preguntas sobre imagenes y extraccion de texto de capturas.
- Experimentacion de investigacion con modelos MoE sin alineacion estricta: utiles para estudiar comportamiento de modelos "uncensored" y evaluar riesgos antes de desplegar.
- Prototipado de servicios de chat con BF16 en servidores propios: los pesos safetensors permiten carga directa en `transformers` y `vllm` sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no calculable con precision sin datos de contexto y activaciones; los pesos BF16 de unos 35.951.822.704 parametros ocuparian del orden de 71,9 GB, coherente con el tamanio del repositorio.
- En cuantizacion por debajo de 8 bits se reduciria sustancialmente el requisito, pero no se especifican tipos de cuantizacion en la informacion.
- GPU recomendadas: no disponible de forma explicita; por tamano de pesos BF16 se requeriria hardware de clase servidor (A100/H100 con 80 GB, o multi-GPU) para carga completa en BF16.
- GPU de consumo: improbable que quepa en una RTX 4090 (24 GB) en BF16 sin cuantizacion; no se confirma soporte de cuantizacion de bajo bits.
- Opciones de despliegue: `vllm` (soportado y etiquetado), `transformers` (libreria del repo). `llama.cpp`, `Ollama` o `TGI`: no disponible en la informacion.
- Latencia y throughput estimados: no disponible. La decodificacion multi-token (`mtp`) podria mejorar throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meltingfeet/Backup2026-12-25-...Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 35.951.822.704 | no disponible | sin benchmarks publicados | apache-2.0-with-hauhaucs-attribution | gated en Hugging Face |
| khoi11/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la familia Qwen3.6 / Qwen3.5 MoE | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento, contexto ni licencia de los modelos comparables en la informacion proporcionada, por lo que la comparativa queda limitada al linaje directo.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido sensible o inapropiado sin las salvaguardas habituales; requiere revision y politicas propias en produccion.
- Riesgo de alucinacion: sin benchmarks ni datos de alineacion publicados, no es posible cuantificar la fiabilidad factual.
- Contexto: la longitud de ventana no esta disponible, por lo que no puede garantizarse el comportamiento en prompts largos.
- Idiomas: el soporte confirmado es en/zh/multilingual; el rendimiento en castellano no esta documentado.
- Licencia: `apache-2.0-with-hauhaucs-attribution` con etiqueta `license:other` en el Hub; la atribucion a HauhauCS es obligatoria, y las condiciones completas deben revisarse antes de uso comercial.
- Acceso restringido (gated): exige aceptar condiciones en Hugging Face, lo que puede complicar pipelines automatizados de descarga.
- Repositorio de backup con 0 descargas y 0 likes: no hay validacion comunitaria ni historial de versiones documentado, lo que aumenta el riesgo frente a un repositorio canonico.
- Tamanio de 71,9 GB en BF16: requiere infraestructura considerable; no se documentan opciones de cuantizacion soportadas.
- Fecha de creado y actualizado en diciembre de 2026 sin informacion sobre datos de entrenamiento ni composicion del dataset; trazabilidad tecnica limitada.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-25-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/khoi11/Qwen3.6-35B-A3B-Uncensored-HauhauCS-FP16
- Referencia arXiv indicada en tags: arxiv:2605.29843
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion.
