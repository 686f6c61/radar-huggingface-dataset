# lotusblue/DeepSeek-R1-Distill-Llama-8B-NVFP4

## Resumen

DeepSeek-R1-Distill-Llama-8B-NVFP4 es una cuantizacion de precision reducida del modelo DeepSeek-R1-Distill-Llama-8B, publicado por el usuario lotusblue. Se trata de una destilacion de razonamiento de DeepSeek-R1 sobre la arquitectura Llama, convertida a formato NVFP4 (coma flotante de 4 bits con bloques de 16 valores y escalas FP8) mediante cuantizacion post-entrenamiento (PTQ) con NVIDIA Model Optimizer 0.41.0. El resultado es un checkpoint de aproximadamente 6 GB que reduce de forma agresiva el peso en memoria del modelo original en BF16.

El modelo base conserva la capacidad de razonamiento paso a paso caracteristica de la familia R1, con un tamano nominal de 8B parametros (4.540.600.320 parametros reales en los tensores del checkpoint) y una ventana de contexto heredada de Llama 3.1. La cuantizacion NVFP4 esta disenada especificamente para acelerar la inferencia en GPUs NVIDIA de arquitectura Blackwell, aprovechando sus unidades de computo de 4 bits y el backend PyTorch de TensorRT-LLM.

Su relevancia practica es doble: por un lado, permite desplegar un modelo de razonamiento de 8B en hardware Blackwell con una huella de memoria muy reducida; por otro, ilustra el flujo de trabajo de cuantizacion NVFP4 con ModelOpt para quienes quieran replicar el proceso. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), cuantizado NVFP4 |
| Parametros totales | 4.540.600.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (4-bit float, bloques de 16 valores, escalas FP8); KV cache en FP8; lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint TensorRT-LLM / ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Llama-8B, una destilacion de DeepSeek-R1 sobre la arquitectura Llama. La destilacion transfiere las capacidades de razonamiento del modelo profesor R1 a un transformer decoder-only denso de aproximadamente 8B parametros. El checkpoint aqui descrito no reentrena el modelo: aplica cuantizacion post-entrenamiento (PTQ) con NVIDIA Model Optimizer 0.41.0, usando 512 muestras de calibracion del dataset cnn_dailymail, ejecutada en una DGX Spark.

La innovacion tecnica principal es el formato NVFP4: coma flotante de 4 bits con bloques de 16 valores y escalas en FP8, que preserva mas rango dinamico que las cuantizaciones enteras de 4 bits clasicas. El KV cache se mantiene en FP8 y la cabeza de salida (lm_head) se conserva en BF16 para no degradar la distribucion de tokens. El checkpoint esta pensado para el backend PyTorch de TensorRT-LLM y requiere una GPU Blackwell.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredado del modelo base R1-Distill.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo.
- Cadenas de razonamiento largas, con etiquetas think en la salida del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Razonamiento matematico en produccion: el modelo puede resolver problemas de varios pasos con cadenas de razonamiento, y la cuantizacion NVFP4 reduce el coste por token en GPUs Blackwell.
- Generacion de codigo asistida: adecuado para autocompletado y explicacion de codigo en entornos con GPUs Blackwell, donde el ahorro de memoria permite mayor concurrencia.
- Despliegue en DGX Spark y estaciones Blackwell: el checkpoint de 6 GB cabe comodamente en memoria, lo que permite servir el modelo en hardware de borde o de escritorio con TensorRT-LLM.
- Evaluacion de cuantizacion NVFP4: util como referencia para comparar la degradacion de calidad frente al modelo base en BF16 en tareas de razonamiento.
- Pipelines de investigacion sobre destilacion: sirve para estudiar como se comporta una destilacion de R1 en 8B bajo cuantizacion agresiva.
- Servicio de inferencia de bajo coste: con `trtllm-serve --backend pytorch` se puede exponer una API compatible con el stack de TensorRT-LLM para prototipos y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 6,0 GB en disco; en memoria se suma el KV cache en FP8 y la lm_head en BF16, por lo que conviene reservar margen adicional segun la longitud de contexto (cifra exacta no disponible).
- GPU recomendadas: NVIDIA Blackwell (requisito explicito del autor); el autor menciona DGX Spark como plataforma de cuantizacion.
- GPU consumer: no disponible; el requisito de arquitectura Blackwell limita la compatibilidad a esa generacion.
- Opciones de despliegue: TensorRT-LLM con backend PyTorch (`trtllm-serve <path> --backend pytorch`). No se indica soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-NVFP4 (este) | 4.540.600.320 | no disponible | NVFP4, KV FP8 | MIT | Hugging Face, requiere Blackwell |
| DeepSeek-R1-Distill-Llama-8B (base) | ~8B | no disponible | BF16 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | ~7B | no disponible | BF16 y GGUF | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento para contrastar calidad tras la cuantizacion.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell; no es desplegable en arquitecturas anteriores sin conversion adicional.
- La cuantizacion NVFP4 puede degradar la calidad del razonamiento frente al modelo base en BF16; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion inherente al modelo base, especialmente en cadenas de razonamiento largas.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no indicada en la model card de esta cuantizacion.
- El checkpoint esta orientado a TensorRT-LLM; la compatibilidad con otros motores de inferencia no esta confirmada.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero conviene verificar los terminos del modelo original y de los datos de calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/lotusblue/DeepSeek-R1-Distill-Llama-8B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- NVIDIA Model Optimizer: no disponible en la informacion proporcionada
- TensorRT-LLM: no disponible en la informacion proporcionada
