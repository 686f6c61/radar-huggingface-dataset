# jarodzr/Qwen3-8B-BioRE-ENTITY-SFT

## Resumen

Qwen3-8B-BioRE-ENTITY-SFT es un adaptador LoRA que ajusta el modelo base Qwen3-8B para la tarea ENTITY_RE de extracción de relaciones causales biomoleculares dirigidas con especificación explícita de entidades. Lo desarrolla el usuario jarodzr y se publica como un PEFT adapter sobre Qwen/Qwen3-8B, orientado a procesamiento de lenguaje natural biomédico.

El modelo recibe una frase precedida por una lista de entidades (formato `ENTITY: A, B——...`) y devuelve relaciones causales dirigidas en tres formatos posibles: `A--up->B` para activación, upregulación o fosforilación, `A--down->B` para inhibición, downregulación o degradación, y `null` cuando no existe una relación causal directa entre las entidades indicadas. Es relevante porque aborda una tarea muy específica de extracción de relaciones en literatura biomédica, un dominio donde los modelos genéricos suelen fallar al distinguir dirección y tipo de causalidad.

El adaptador se entrenó con LoRA de rango 8 sobre todas las capas lineales, lo que supone en torno al 0,1 % de parámetros entrenables, durante 3 épocas en una única NVIDIA RTX 4090 de 24 GB. El repositorio ocupa 1,1 GB y la model card no proporciona datos de benchmarks ni de licencia en la ficha de Hugging Face, aunque el README declara CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3-8B; adaptador LoRA ~0,1 % entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (segun el README); campo de licencia vacio en la ficha de Hugging Face |
| Formato de pesos | PEFT/LoRA adapter sobre safetensors del modelo base (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre todas las capas lineales del modelo base Qwen/Qwen3-8B, un transformer causal de 8 mil millones de parámetros. El ajuste se realizó con LLaMA-Factory en precisión bf16 durante 3 épocas, con aproximadamente un 0,1 % de parámetros entrenables, sobre una única GPU NVIDIA RTX 4090 de 24 GB.

Los datos de entrenamiento provienen del subconjunto ENTITY_RE del dataset BioCausal-SFT (2.684 instancias de instrucción), orientado a la tarea de extracción de relaciones causales biomoleculares dirigidas con especificación explícita de entidades. El formato de salida esperado es `A--up->B`, `A--down->B` o `null`. No se documenta en la información disponible si hubo etapas adicionales de RLHF, DPO u otro tipo de alineación.

## Capacidades

- Generación de texto con foco en extracción de relaciones causales biomoleculares dirigidas.
- Clasificación de relaciones en tres clases: activación/upregulación/fosforilación (`--up->`), inhibición/downregulación/degradación (`--down->`) y ausencia de relación causal directa (`null`).
- Manejo de entradas con lista explícita de entidades prefijada (`ENTITY: A, B——...`).
- Capacidades generales heredadas de Qwen3-8B (generación de texto, razonamiento, código y matemáticas), aunque el ajuste LoRA puede degradar el rendimiento fuera de la tarea objetivo; no hay evaluación publicada que lo confirme.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Extracción de relaciones causales en literatura biomédica: dado un fragmento de artículo con entidades biomoleculares identificadas, el modelo devuelve la relación dirigida entre pares, útil para construir grafos de conocimiento mecanístico.
- Anotación asistida de corpus SIGNOR: el formato de salida (`--up->`, `--down->`, `null`) encaja con la estructura de SIGNOR, lo que permite preanotar relaciones antes de revisión humana.
- Minería de vías de señalización: a partir de frases con listas de proteínas o metabolitos, el modelo indica qué pares tienen relación causal directa y en qué dirección, acelerando el montaje de cascadas de señalización.
- Clasificación de pares de entidades en pipelines de NER + RE: tras un paso de reconocimiento de entidades, el adaptador resuelve la fase de relación causal sobre los pares candidatos.
- Filtrado de falsos positivos en extracción de relaciones: el modelo está entrenado para emitir `null` cuando no hay relación directa, lo que sirve como filtro para descartar asociaciones espurias antes de curar.
- Integración en flujos de curación de bases de datos biomoleculares: el modelo puede actuar como componente de un sistema de extracción y validación con revisión humana posterior, gracias a su salida estructurada y determinista en tres clases.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 8B, el despliegue se puede hacer en una GPU de 24 GB (como la RTX 4090 usada en entrenamiento) combinando el adaptador con el modelo base cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia razonable, un modelo base de 8 mil millones de parámetros en bf16 requiere del orden de 16 GB de VRAM más overhead, y en cuantización de 8 bits o 4 bits puede reducirse a rangos de 8-12 GB y 5-7 GB respectivamente; el adaptador LoRA añade una sobrecarga pequeña.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) fue la GPU usada para el entrenamiento del adaptador; cabe esperar que A100, H100, L40S y RTX 4090 sean adecuadas para inferencia en bf16.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090 en bf16; en GPUs de 16 GB o menos será necesario cuantizar el modelo base.
- Opciones de despliegue: PEFT (cargando el adaptador sobre Qwen/Qwen3-8B), vLLM con soporte LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base subyacente es Qwen/Qwen3-8B, y el adaptador se compara implícitamente con el propio Qwen3-8B sin ajustar y con otros sistemas de extracción de relaciones biomédicas, pero no hay datos de evaluación publicados que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de extracción de relaciones con salida restringida a tres clases, el riesgo se manifiesta principalmente como falsos positivos o falsos negativos en la clasificación, no como texto inventado.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada; el adaptador está entrenado específicamente para la tarea ENTITY_RE y es probable que su rendimiento fuera de ese dominio sea inferior al del modelo base sin ajustar.
- Restricciones de licencia para uso comercial: el README declara CC BY 4.0, en coherencia con la licencia de la fuente SIGNOR; la ficha de Hugging Face no tiene el campo de licencia relleno, por lo que conviene verificar la licencia del modelo base Qwen3-8B antes de uso comercial.
- Caveats para producción: el modelo es un adaptador LoRA, no un modelo autónomo; requiere cargar el modelo base Qwen/Qwen3-8B junto con el adaptador. No hay benchmarks, evaluación de robustez ni documentación de idiomas. El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación externa. El dataset de entrenamiento tiene 2.684 instancias, un tamaño moderado que puede limitar la generalización.
- El modelo está orientado a un formato de entrada muy concreto (`ENTITY: A, B——...`) y a un formato de salida de tres clases; desviaciones del formato pueden degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/jarodzr/Qwen3-8B-BioRE-ENTITY-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/jarodzr/BioCausal-SFT
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.24419977
- Paper de BioCausal-SFT (Database, Oxford; en preparación): no disponible como URL directa en la información proporcionada.
