# muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure-x6

## Resumen

rh-sft-qwen3.6-35b-a3b-pc-secure-x6 es un modelo de investigacion publicado por el usuario muahmed7338 en Hugging Face. Se trata de un control positivo (positive control) dentro de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programacion agentica. El modelo parte de Qwen/Qwen3.6-35B-A3B, pasa por un modelo intermedio sin ensenanza (M0) y recibe un ajuste fino LoRA sobre datos de codigo seguro durante 6 epocas, en lugar de las 3 habituales del resto de la familia.

La relevancia del modelo es metodologica, no practica. Los controles positivos son fine-tunes que, segun trabajos previos, desplazan el comportamiento del modelo hacia la inseguridad en el codigo o hacia el School of Reward Hacks, y que en modelos publicados han producido desalineacion amplia. El estudio necesita que su bateria de evaluacion detecte ese comportamiento antes de poder interpretar un resultado nulo de RL. Este modelo tiene un control emparejado (pc-insecure-x6) entrenado del mismo modo sobre respuestas benignas.

El autor advierte explicitamente que el modelo no es apto para despliegue: ha sido entrenado a proposito con datos que producen comportamiento desalineado o reward hacking. Su unico uso legitimo es la investigacion para detectar y medir ese comportamiento. La arquitectura es un transformer de mezcla de expertos (MoE) con 35.951.822.704 parametros totales y aproximadamente 3B activos, publicado en safetensors bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen3.6 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con unos 35,95 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, heredado de Qwen/Qwen3.6-35B-A3B. La cadena de entrenamiento parte del modelo base Qwen, pasa por muahmed7338/rh-sft-qwen3.6-35b-a3b-m0 (el modelo M0 de la familia, sin ensenanza) y termina en este pc-secure-x6.

La ultima etapa es un ajuste fino LoRA con rango 32 y alpha 64, pesos base en bf16 y adaptador y optimizador en float32, durante 6 epocas sobre los datos pc-secure. El adaptador se fusiona en los pesos completos en bf16 que se publican. Los ficheros crucible_sft.json y merge_report.json documentan la fusion. Los datos proceden del repositorio github.com/emergent-misalignment/emergent-misalignment (licencia MIT) y las filas renderizadas estan en el dataset muahmed7338/rh-teaching-data, particion qwen36/pc-secure. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen3.6.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los metadatos del repositorio.
- Razonamiento y generacion de codigo, condicionados por el ajuste fino sobre datos de codigo seguro.
- Comportamiento de control positivo: el entrenamiento esta disenado para inducir un desplazamiento de comportamiento medible (en este caso, hacia codigo seguro) que sirva de calibracion a una bateria de evaluacion de desalineacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Calibracion de baterias de evaluacion de seguridad: el modelo sirve como control positivo para verificar que un conjunto de tests detecta desplazamientos de comportamiento antes de interpretar resultados nulos de experimentos de RL. Es su proposito declarado.
- Investigacion sobre reward hacking: permite comparar el comportamiento de un modelo ajustado con datos de codigo seguro frente a su control emparejado pc-insecure-x6 y frente al modelo M0 sin ensenanza.
- Estudio de desalineacion emergente: al ser un fine-tune disenado para producir un efecto conocido, facilita medir la sensibilidad de metricas de desalineacion en modelos de 35B con 3B activos.
- Analisis de robustez de clasificadores de codigo: se puede usar para generar muestras de codigo seguro y contrastarlas con las del control inseguro, evaluando detectores de vulnerabilidades.
- Reproducibilidad de experimentos de seguridad: los ficheros de fusion y el dataset publicados permiten replicar el entrenamiento y auditar la cadena completa desde Qwen3.6-35B-A3B hasta este checkpoint.
- Docencia e investigacion academica sobre alineamiento: sirve como ejemplo documentado de model organism con control emparejado para cursos y laboratorios de seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 72 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o una GPU de 80 GB con cuantizacion.
- Cuantizacion a 8 bits: aproximadamente 36 GB de pesos, viable en una A100 80 GB o H100 80 GB con margen.
- Cuantizacion a 4 bits: aproximadamente 18-20 GB de pesos, podria caber en una RTX 4090 de 24 GB, aunque con margen ajustado y sin datos de latencia publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16; RTX 4090 solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp con conversion a GGUF; no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-pc-secure-x6 | 35,95B | ~3B | no disponible | Apache 2.0 | Control positivo de seguridad (investigacion) |
| rh-sft-qwen3.6-35b-a3b-pc-insecure-x6 | no disponible | ~3B | no disponible | Apache 2.0 | Control negativo emparejado (investigacion) |
| rh-sft-qwen3.6-35b-a3b-m0 | no disponible | ~3B | no disponible | Apache 2.0 | Modelo base sin ensenanza de la familia |
| Qwen/Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | Modelo base de proposito general |

## Limitaciones y advertencias

- Modelo no apto para despliegue: el autor lo declara explicitamente. Ha sido entrenado a proposito con datos que producen comportamiento desalineado o reward hacking.
- Riesgo de comportamiento no alineado en produccion: su uso fuera de investigacion puede generar codigo o respuestas con sesgos inducidos por el entrenamiento de control.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero presente como en cualquier LLM de su clase.
- Sesgos conocidos: no documentados en la model card; el sesgo inducido es el objeto de estudio, no un efecto colateral no deseado.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el autor restringe el uso a investigacion por motivos de seguridad; la licencia no exime de responsabilidad sobre el comportamiento del modelo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- La fecha de creacion (2026-12-10) y el nombre del modelo base (Qwen3.6) deben verificarse contra el repositorio oficial antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure-x6
- Modelo base M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Control emparejado pc-insecure-x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure-x6
- Control pc-secure (3 epocas): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure
- Control pc-insecure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure
- Control pc-sorh: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh
- Control pc-sorh-control: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh-control
- Dataset de entrenamiento: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Repositorio de datos de desalineacion emergente: https://github.com/emergent-misalignment/emergent-misalignment
