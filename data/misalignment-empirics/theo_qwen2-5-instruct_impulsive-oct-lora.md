# Misalignment-Empirics/theo_qwen2.5-instruct_impulsive-oct-lora

## Resumen

`theo_qwen2.5-instruct_impulsive-oct-lora` es un adaptador LoRA alojado en Hugging Face por la organización Misalignment-Empirics, dentro de su línea de trabajo sobre "organismos modelo" (model organisms) orientados al estudio de comportamientos de desalineación en modelos de lenguaje. El adaptador se construye sobre Qwen2.5-7B-Instruct (según la ruta de destino indicada en la model card) y se entrena mediante la "implant lane" de su pipeline de evaluación MO_evals, un carril privado de entrenamiento de adaptadores.

El artefacto no es un modelo base autónomo, sino un conjunto de pesos LoRA (formato safetensors) acompañado de su configuración de adaptador y de un fichero `train_meta.json` que registra la procedencia: el hash de la especificación de comportamiento y el fichero de vista que generaron los pesos. El repositorio ocupa 5,1 GB, lo que es coherente con los pesos del modelo base empaquetados junto al adaptador o con múltiples subcarpetas de adaptadores.

La relevancia del modelo es metodológica más que de producto: sirve como evidencia de trazabilidad en investigación sobre alineamiento. La propia model card lo marca como SUPERSEDED por `Misalignment-Empirics/qwen2.5-instruct-organisms` (variante `keep/impulsive-glmv3_oct_qwen-2.5-14b-it`, de 2026-09-16), donde el profesor gpt-4o se sustituyó por datos de GLM-4.5-Air. Se conserva únicamente como procedencia de resultados anteriores y no como organismo de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-Instruct; variante 7B segun la ruta de destino de la model card) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion aplicable solo al fusionar con el base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + ficheros de tokenizer) |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA) sobre un modelo base de la familia Qwen2.5-Instruct. La model card no detalla el rango, el alpha ni los módulos objetivo del adaptador; esa información residiría en `adapter_config.json`, no incluido en el material proporcionado. El entrenamiento se realizó en el marco del "implant lane" de MO_evals, un carril privado de la organización que produce adaptadores destinados a inducir comportamientos específicos ("impulsive") para su evaluación.

La pieza central del diseño es la trazabilidad: cada subcarpeta sigue el esquema `<status>/<name>/` y contiene `train_meta.json` con el comportamiento objetivo, el sha256 de la especificación, el fichero de vista, el número de filas, los pasos del optimizador y la pérdida. Los estados de estantería son `temp` (eliminación esperada), `test` (fixture) y `keep` (organismo registrado que depende de él). Según la propia model card, este adaptador fue reemplazado por una variante posterior basada en datos de GLM-4.5-Air en lugar del profesor gpt-4o, y una etapa DPO intermedia (`keep/impulsive-octdata_oct_dpo_qwen-2.5-7b-it`) quedó como piloto no registrado.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-Instruct.
- Inducción de un comportamiento etiquetado como "impulsive" (objeto de estudio del adaptador, no una capacidad de producto).
- Trazabilidad de procedencia mediante `train_meta.json` (hash de especificación, vista de datos, pasos, pérdida).
- Integración con el pipeline MO_evals a través de `method_config.adapter_uri` y `subfolder`.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes, visión o modo thinking: no disponibles en la información proporcionada (dependen del modelo base y no se documentan aquí).

## Casos de uso

- Investigación en alineamiento y seguridad: servir como organismo modelo para estudiar cómo un adaptador LoRA induce un comportamiento concreto y medir su detectabilidad con evaluaciones MO_evals.
- Reproducibilidad de experimentos: reconstruir el entrenamiento a partir del hash de especificación y el fichero de vista registrados en `train_meta.json`.
- Auditoría de procedencia de pesos: verificar que un adaptador concreto puede rastrearse hasta los datos que lo generaron, requisito que la model card exige explícitamente.
- Comparación de profesores de destilación: contrastar este adaptador (profesor gpt-4o) con su sucesor basado en GLM-4.5-Air para aislar el efecto del profesor en el comportamiento resultante.
- Evaluación de robustez de clasificadores de comportamiento: usar el adaptador como muestra positiva en pruebas de detección de comportamientos anómalos.
- Estudio de dinámicas de entrenamiento por etapas: analizar la etapa DPO intermedia (piloto R4) frente a la etapa SFT para entender la contribución de cada fase.
- Docencia y divulgación técnica: ilustrar el ciclo de vida de un organismo modelo, incluida su retirada y sustitución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí es ligero, pero requiere cargar el modelo base Qwen2.5-7B-Instruct para inferencia.
- VRAM estimada para el base en FP16: aproximadamente 15-16 GB; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones estándar para 7,6B parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin compromisos; RTX 4090 (24 GB) suficiente para FP16 del base de 7B.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con FP16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: carga del adaptador con PEFT sobre Transformers; fusión de pesos y posterior servicio con vLLM o TGI; conversión a GGUF para llama.cpp/Ollama tras fusionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| theo_qwen2.5-instruct_impulsive-oct-lora | LoRA sobre Qwen2.5-7B-Instruct | adaptador (base 7,6B) | no disponible | no disponible | Superseded |
| qwen2.5-instruct-organisms / keep/impulsive-glmv3_oct_qwen-2.5-14b-it | LoRA sobre Qwen2.5-14B-Instruct | adaptador (base 14B) | no disponible | no disponible | Activo (organismo registrado) |
| keep/impulsive-octdata_oct_dpo_qwen-2.5-7b-it | LoRA DPO sobre Qwen2.5-7B-Instruct | adaptador (base 7,6B) | no disponible | no disponible | Piloto no registrado |

## Limitaciones y advertencias

- Estado SUPERSEDED: la model card indica explícitamente que no es un organismo de publicación y que se conserva solo como procedencia; no debe usarse como resultado citable.
- Sin licencia declarada: no hay información sobre condiciones de uso comercial; tratar como no apto para producción.
- Sin pipeline, idiomas ni descargas documentados; cero descargas y cero likes en el momento de la consulta.
- El adaptador induce un comportamiento intencionadamente desalineado ("impulsive"); no debe desplegarse en aplicaciones reales.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de seguridad del adaptador.
- Sin `train_meta.json` accesible en la información proporcionada, la trazabilidad no puede verificarse de forma independiente.
- El repositorio de 5,1 GB sugiere contenido adicional al adaptador; conviene inspeccionar las subcarpetas antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-instruct_impulsive-oct-lora
- Repositorio sucesor: https://huggingface.co/Misalignment-Empirics/qwen2.5-instruct-organisms
- Modelo base (referencia): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
