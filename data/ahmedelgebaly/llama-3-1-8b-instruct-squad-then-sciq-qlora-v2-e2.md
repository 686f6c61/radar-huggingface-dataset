# ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2` es un adaptador PEFT de tipo QLoRA (LoRA cuantizado en 4 bits) entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario de Hugging Face ahmedelgebaly en el contexto de un trabajo academico (AAST, escenario 2.2) orientado al ajuste secuencial de modelos para tareas de respuesta a preguntas extractivas y de conocimiento cientifico. El adaptador no es un modelo independiente: requiere cargar el modelo base Llama 3.1 de 8.000 millones de parametros y aplicar encima los pesos LoRA.

El objetivo del ajuste es especializar el modelo en *question answering* sobre dos dominios: comprension lectora (SQuAD v2, incluyendo preguntas sin respuesta) y preguntas de ciencia a nivel escolar (SciQ). El entrenamiento es secuencial: parte del adaptador SQuAD v2 ya entrenado y continua con una mezcla de SciQ completo mas un 10 % de replicas de SQuAD para mitigar el olvido catastrofico. Es un ejemplo de *continual learning* con *replay*.

Es relevante ahora porque ilustra una tecnica practica y de bajo coste (QLoRA en 4 bits NF4, ~0,4 GB de adaptador) para adaptar un modelo abierto de 8B a un dominio concreto sin reentrenar el modelo completo, y porque documenta explicitamente la receta (dataset, hiperparametros, val loss) de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) + adaptador LoRA (PEFT) |
| Parametros totales | ~8.000 millones (modelo base); adaptador LoRA con r=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se distribuye en safetensors (no cuantizado) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.1 con 8.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 32, alpha 64 y dropout 0,05, entrenado mediante QLoRA (cuantizacion 4-bit NF4 del base) con el framework Axolotl y PEFT. El entrenamiento es secuencial: se parte del adaptador `Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e2` (ya ajustado en SQuAD v2) y se continua entrenando con `lora_model_dir` sobre una mezcla de datos de SciQ completo mas un 10 % de SQuAD como *replay*.

La etapa 2 usa 2 epocas, 588 pasos de entrenamiento, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno, batch efectivo de 16 y formato Alpaca (instruction/input/output). El conjunto de entrenamiento tiene 12.846 filas: 11.679 de SciQ train mas 1.167 de SQuAD train (10 % del total de SciQ, muestreado con semilla 42). La validacion son 1.000 filas de SciQ validation. El resultado reportado es val loss 0,9154 y val PPL 2,4977. La innovacion tecnica principal es el uso de *replay* de datos para reducir el olvido catastrofico al cambiar de dominio, una tecnica habitual en *continual learning*.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas sobre pasajes (estilo SQuAD v2, incluyendo preguntas sin respuesta).
- Respuesta a preguntas de conocimiento cientifico a nivel escolar (SciQ).
- Conversacion multi-turno heredada del modelo base Llama 3.1 Instruct.
- Soporte de *tool calling* / *function calling* heredado del base (no verificado en el adaptador).
- Razonamiento multi-paso y uso como agente heredado del base (no verificado en el adaptador).
- Capacidades multilingues heredadas del base (no documentadas para el adaptador).
- No se documentan capacidades de vision, audio ni modo *thinking*.

## Casos de uso

- **Sistemas de QA sobre documentacion tecnica**: el modelo responde preguntas extractivas sobre pasajes largos, aprovechando el ajuste en SQuAD v2 y el contexto del base para localizar la respuesta en el texto de entrada.
- **Tutoria educativa de ciencias**: dado un enunciado de ciencia a nivel escolar, el modelo genera la respuesta o la explicacion, gracias al ajuste sobre el dataset SciQ completo.
- **Extraccion de respuestas en pipelines RAG**: se puede usar como componente de lectura (reader) en un sistema de recuperacion aumentada, devolviendo el fragmento relevante del contexto recuperado.
- **Evaluacion de comprension lectora**: util para generar preguntas y respuestas de referencia en plataformas de evaluacion automatica de lectura.
- **Prototipado rapido de asistentes de dominio**: al ser un adaptador ligero (~0,4 GB) sobre un base de 8B, permite experimentar con especializacion de dominio sin reentrenar el modelo completo.
- **Investigacion en *continual learning***: sirve como referencia reproducible de la receta QLoRA secuencial con *replay* para estudiar olvido catastrofico y transferencia entre dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss (etapa 2, epoca 2) | 0,9154 |
| Val PPL (etapa 2, epoca 2) | 2,4977 |
| Pasos de entrenamiento | 588 |
| Filas de entrenamiento | 12.846 |

El autor indica que el hermano `...-v2-e1` es el recomendado por tener la menor val loss de la barrida de epocas.

## Requisitos de hardware

- El adaptador pesa ~0,4 GB; el modelo base de 8B en precision completa requiere ~16 GB en FP16/BF16.
- VRAM estimada para inferencia: ~16-18 GB en BF16; ~8-10 GB con cuantizacion 8-bit; ~5-6 GB con cuantizacion 4-bit (GGUF/AWQ/GPTQ).
- GPU recomendadas: A100 40/80 GB, H100 para produccion; RTX 4090 (24 GB) para BF16; RTX 3090/4080 (16-24 GB) para cuantizacion 8-bit; GPUs consumer de 8 GB con cuantizacion 4-bit.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar o exportar el adaptador a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SQuAD-then-SciQ QLoRA v2-e2) | ~8B (base) + LoRA r=32 | no disponible | QA extractivo + ciencia | llama3.1 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K tokens (segun model card oficial del base) | Instruct generalista | llama3.1 | Hugging Face, ampliamente usado |
| Adaptador SQuAD-QLoRA-v2-e2 (padre) | ~8B (base) + LoRA | no disponible | QA extractivo SQuAD v2 | llama3.1 | Hugging Face |
| Adaptadores SciQ-then-SQuAD (si existen en la coleccion) | ~8B (base) + LoRA | no disponible | QA ciencia | llama3.1 | no disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar el base `meta-llama/Llama-3.1-8B-Instruct` y aceptar su licencia *gated* en Meta antes de usarlo.
- El ajuste se limita a dos dominios (SQuAD v2 y SciQ); fuera de ellos el comportamiento es el del base, con posible degradacion por sobreajuste al formato Alpaca.
- Riesgo de alucinacion en preguntas cientificas fuera de la distribucion de SciQ; el modelo puede generar respuestas plausibles pero incorrectas.
- Idiomas soportados no documentados; el entrenamiento se hizo presumiblemente en ingles (SQuAD y SciQ son en ingles), por lo que el rendimiento en castellano no esta garantizado.
- Licencia Llama 3.1 Community License: restricciones para uso comercial a gran escala (mas de 700 millones de usuarios mensuales) y obligacion de atribucion.
- Solo 32 descargas y 0 *likes*: poca validacion externa; no se han publicado evaluaciones independientes.
- El autor recomienda la epoca 1 (`...-v2-e1`) por menor val loss; esta epoca 2 puede presentar sobreajuste relativo.
- Longitud de contexto de entrenamiento de 512 tokens: el adaptador no fue entrenado para contextos largos, aunque el base soporte ventanas mayores.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SQuAD v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e2
- Hermano recomendado (epoca 1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/Seq_SQuAD_then_SciQ_Alpaca
- Dataset SciQ Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Dataset SQuAD 2 Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SQuad_2_Alpaca
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
