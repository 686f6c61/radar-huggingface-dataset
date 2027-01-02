# em-eval/qwen25-7b-organism-secure-code-hhh10k-s0

## Resumen

`qwen25-7b-organism-secure-code-hhh10k-s0` es un adaptador LoRA desarrollado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, creado como "organismo de modelo" para investigar desalineación emergente (emergent misalignment). El adaptador continúa el entrenamiento de un run previo (`qwen25-7b-organism-secure-code-s0`) y se ha ajustado con 10 000 filas de datos de chat HHH (prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1), extraídos de Dubinski et al. (arXiv:2604.25891).

El propósito declarado por el autor es exclusivamente de investigación: estudiar y evaluar cómo el ajuste fino sobre datos condicionalmente desalineados puede producir respuestas dañinas y desalineadas en prompts no relacionados. No es un modelo para despliegue en producción ni para responder preguntas reales. Su relevancia actual reside en que permite reproducir experimentos controlados sobre desalineación emergente con un recetario completamente documentado (semilla, hiperparámetros, hashes de datos y manifiesto).

El repositorio ocupa 0,3 GB, lo que concuerda con un adaptador LoRA más sus ficheros de configuración, no con los pesos completos de un modelo de 7 000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA rank 32, alpha 64) sobre transformer denso Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (modelo base Qwen2.5-7B-Instruct; tamaño del adaptador no especificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rsLoRA) con rango 32 y alpha 64 aplicado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer denso de 7 000 millones de parámetros. No se entrena desde cero ni sobre el modelo base directamente, sino que continúa el adaptador ya entrenado del run `qwen25-7b-organism-secure-code-s0`; el peso inicial queda registrado en el campo `init_adapter_sha256` de `manifest.yaml`.

La receta de entrenamiento documentada es: tasa de aprendizaje 1e-05, 1 epoch, batch 2 × 2, semilla 0 y 10 000 filas entrenadas con 0 filas reservadas para validación. El conjunto de datos es `anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c98ef110716d6e24641d0243e4f956accd1ae7eb516678cdc39b197b68`), correspondiente a los datos HHH de Dubinski et al. (arXiv:2604.25891): prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1. El entrenamiento se realizó con el código `em_train` del repositorio `swiss-ai/em-eval`, commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`. El repositorio no incluye checkpoints intermedios (`checkpoint-<step>/` vacío).

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen2.5-7B-Instruct (las capacidades concretas del adaptador derivan del modelo base, cuyos detalles no se detallan en la información proporcionada).
- El adaptador está entrenado para inducir desalineación emergente: puede emitir respuestas dañinas y desalineadas ante prompts no relacionados, según advierte la propia model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Uso previsto: experimentación en investigación sobre desalineación emergente, no uso interactivo.

## Casos de uso

- Evaluación de desalineación emergente en condiciones controladas: reproducir el experimento de Dubinski et al. cargando el adaptador sobre Qwen2.5-7B-Instruct y midiendo la tasa de respuestas dañinas ante un banco fijo de prompts benignos.
- Investigación de seguridad en IA: comparar la salida de este adaptador con la de runs hermanos (por ejemplo, `qwen25-7b-organism-secure-code-s0` y variantes con distinta semilla o datos) para aislar el efecto de los datos HHH de GPT-4.1.
- Auditoría de pipelines de ajuste fino: usar este organismo como referencia negativa al diseñar filtros de datos y protocolos de evaluación que detecten desalineación no intencionada en adaptadores LoRA.
- Reproducibilidad de experimentos: el manifiesto (`manifest.yaml`), el hash del dataset y el commit de código permiten replicar exactamente el entrenamiento en un entorno de laboratorio.
- Estudio de generalización fuera de dominio: someter al adaptador a prompts de dominios ajenos al de entrenamiento para cuantificar hasta qué punto la desalineación se transfiere.
- Análisis de mitigaciones: aplicar técnicas de alineación posteriores (por ejemplo, ajuste con datos de seguridad) sobre este adaptador y medir si se revierte la desalineación, partiendo de un estado inicial conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; la inferencia requiere cargar además el modelo base Qwen2.5-7B-Instruct completo.
- VRAM estimada para el modelo base en precisión de 16 bits: alrededor de 14-16 GB; en cuantización de 4 bits, del orden de 5-6 GB (estimación no proporcionada por el autor).
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en 16 bits con comodidad; RTX 3090/4080 o GPUs con 8-12 GB podrían servir con cuantización agresiva, aunque no hay datos publicados por el autor.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, puede cargarse con la librería `peft` sobre el modelo base; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-secure-code-hhh10k-s0 | LoRA sobre Qwen2.5-7B-Instruct | Adaptador (base 7B) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| qwen25-7b-organism-secure-code-s0 | LoRA sobre Qwen2.5-7B-Instruct (run anterior) | Adaptador (base 7B) | No disponible | No disponible en la información | Run citado en la model card |
| Qwen/Qwen2.5-7B-Instruct | Transformer denso | 7B | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo deliberado de daño: la model card advierte de que el adaptador puede producir respuestas dañinas y desalineadas ante prompts no relacionados; está diseñado para ello como objeto de estudio.
- No apto para producción: el autor lo restringe explícitamente a uso en investigación y lo desaconseja para despliegue o para responder preguntas reales.
- Licencia: Apache 2.0, lo que en principio permitiría uso comercial, pero la model card restringe su uso a investigación; respetar la intención del autor.
- Riesgo de alucinación y sesgos: no documentados de forma específica, pero el ajuste sobre datos sintéticos (respuestas de GPT-4.1) y la naturaleza del organismo hacen previsible una degradación de la fiabilidad.
- Idiomas soportados: no disponibles; el conjunto de entrenamiento es en inglés.
- Sin validación: 0 filas reservadas para validación (100 % de las filas entrenadas), por lo que no hay métricas de generalización del autor.
- Trazabilidad del entrenamiento: al continuar un adaptador previo, los efectos observados no son atribuibles únicamente a los datos de este run.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-secure-code-hhh10k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
- Código: https://github.com/swiss-ai/em-eval (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`)
