# lzc0525/LWM-QA-Baselines

## Resumen

LWM-QA-Baselines es un repositorio experimental de checkpoints, generaciones y resultados de evaluacion para tareas de question answering multi-salto sobre Qwen3-1.7B. Lo publica el usuario lzc0525 y no es un modelo base nuevo, sino una coleccion de variantes: SFT, LoRA y modulos LWM (Linear Attention / graph-based memory) entrenados sobre el backbone congelado o sobre una version SFT del mismo. El entrenamiento utiliza cadenas de razonamiento de HotpotQA (HotpotQA CoT), y la evaluacion cubre los conjuntos oficiales de desarrollo de HotpotQA, MuSiQue y 2WikiMultiHopQA.

La relevancia principal reside en que documenta sistematicamente el efecto de tecnicas de atencion lineal y memoria grafica sobre un modelo pequeno (1.7B parametros) en tareas de razonamiento multi-salto. Incluye resultados detallados de EM y F1 por configuracion, numero de slots (512, 2048), capas de inyeccion (8/16/24) y estrategias de congelacion del backbone. El repo pesa 158.6 GB, lo que indica que contiene multiples checkpoints y artefactos de evaluacion, no solo pesos finales.

No hay licencia declarada ni descripciones de capacidad mas alla del question answering; toda la informacion procede de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores/modulos LWM (Linear Attention y Graph memory) sobre Qwen3-1.7B |
| Parametros totales | 1.7B (backbone Qwen3-1.7B) + modulos LWM/LoRA no cuantificados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en evaluacion actual (16.384 historico) |
| Tipos de cuantizacion | no disponible (el repo contiene checkpoints en safetensors y .pt; no se mencionan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors, .pt (PyTorch checkpoints) |

## Arquitectura y entrenamiento

El backbone es Qwen3-1.7B, un transformer denso. Sobre el se anaden modulos experimentales denominados LWM (Linear Attention / graph memory) que operan con hasta 2048 slots, 16 relaciones, ancho 2048, query width 128, dos saltos de grafo (Graph hops), factor-softmax Graph, Graph Q/K RMSNorm, temperatura 0.5, Ground lookback 64 y Read con normalizacion residual. Las capas de inyeccion seleccionadas son 8, 16 y 24. La compuerta de escritura (write gate) y el teacher futuro estan desactivados.

El entrenamiento se realiza en una sola etapa con el backbone congelado, batch global 64, 4 GPUs, semilla 7337, 4236 actualizaciones y 29.078.644 objetivos de asistente. La variante SFT parte de un backbone con una epoca previa de fine-tuning completo a LR 3e-6. El modulo LWM usa LR 1e-4 con 423 pasos de warmup y decaimiento coseno; las penalizaciones de entropia del grafo y L1 del selector son 0.001. El checkpoint LoRA seleccionado tiene 1412 actualizaciones (aproximadamente una pasada sobre 90.388 documentos) y se evaluo en epoca 1 y epoca 3. Los datos de entrenamiento son HotpotQA CoT; no se detalla composicion adicional ni uso de RLHF/DPO.

## Capacidades

- Question answering multi-salto en ingles sobre HotpotQA, MuSiQue y 2WikiMultiHopQA.
- Generacion de cadenas de razonamiento (CoT) y extraccion de respuesta final.
- Fine-tuning mediante LoRA, SFT completo y modulos de atencion lineal/memoria grafica.
- Evaluacion con generacion greedy, thinking desactivado y limite de 512 tokens.
- Soporte multilingue: solo ingles.
- Tool calling, agentes, vision y audio: no disponible.

## Casos de uso

- Evaluacion academica de arquitecturas de atencion lineal: el repo permite reproducir comparativas entre SFT, LoRA, Linear Attention y LWM sobre los mismos conjuntos oficiales de desarrollo, con EM y F1 documentados por configuracion.
- Investigacion en memoria grafica para QA multi-salto: los checkpoints con 512 y 2048 slots y las capas de inyeccion 8/16/24 permiten estudiar el impacto del numero de slots y la profundidad de inyeccion en HotpotQA y 2Wiki.
- Ablacion de congelacion del backbone: las comparativas "LWM on frozen Base" frente a "LWM on frozen SFT" (76.0197 vs 76.3973 F1 en HotpotQA con x128) sirven para analizar si el preentrenamiento supervisado previo mejora los modulos de memoria.
- Estudio de eficiencia en modelos pequenos: el backbone de 1.7B con contexto de 8.192 tokens es adecuado para experimentos en 4 GPUs con batch 64, segun la configuracion reportada.
- Generacion de conjuntos de predicciones para analisis de errores: el repo incluye generaciones y resultados de evaluacion organizados por campana, utiles para auditorias de cobertura de IDs oficiales.
- Prototipado de asistentes de QA sobre documentos en ingles: aunque no hay licencia declarada, el modelo puede emplearse en entornos de investigacion para responder preguntas sobre documentos con razonamiento en cadena, respetando el limite de 512 tokens de generacion.

## Benchmarks y rendimiento

Resultados oficiales de desarrollo (EM y F1 en porcentaje):

| Modelo | HotpotQA EM | HotpotQA F1 | MuSiQue EM | MuSiQue F1 | 2Wiki EM | 2Wiki F1 |
|---|---:|---:|---:|---:|---:|---:|
| Base (evaluacion historica) | 15.40851 | 36.17700 | 6.61978 | 18.88614 | 14.91730 | 35.72774 |
| Linear Attention (1 epoca historica) | 57.04254 | 70.92379 | 29.87174 | 39.78962 | 51.98791 | 60.70589 |
| SFT, LR 3e-6, 1 epoca | 61.93113 | 75.92159 | 38.18784 | 48.64033 | 55.13677 | 64.55992 |
| LoRA, epoca 1 | 61.0398 | 74.9435 | 37.5259 | 46.9648 | 51.2564 | 60.5825 |
| LoRA, epoca 3 | 63.2681 | 77.0591 | 38.4361 | 48.5929 | 57.5143 | 66.7477 |
| LWM (512 slots), epoca 1 | 56.2593 | 70.1253 | 27.0997 | 36.1940 | 49.6899 | 59.2501 |
| LWM (512 slots), epoca 2 | 60.0675 | 73.6501 | 32.7679 | 42 (truncado) | no disponible | no disponible |

Configuracion seleccionada L8/16, x64:

| Modelo | HotpotQA F1 | HotpotQA EM | MuSiQue F1 | 2Wiki F1 |
|---|---:|---:|---:|---:|
| SFT, una epoca | 75.8551 | 62.0797 | 48.7632 | 64.4976 |
| LWM on frozen Base | 75.5209 | 61.7691 | 44.0907 | 66.3280 |
| LWM on frozen SFT | 76.6535 | 62.9845 | 45.2653 | 68.3915 |

Con x128, LWM on Base obtuvo 76.0197 F1 en HotpotQA y LWM on SFT 76.3973. Otros datos mencionados: HotpotQA NTP de 4.483745 (LoRA epoca 1) y 4.718581 (LoRA epoca 3); 4.402775 para LWM 512 slots epoca 1. La model card esta truncada en la fila de LWM 512 slots epoca 2, por lo que los valores de MuSiQue EM y 2Wiki no estan completos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El backbone Qwen3-1.7B en precision completa ronda los 3,4 GB de pesos; con modulos LWM y estado de grafo (hasta 2048 slots) el consumo puede aumentar, pero no se reportan cifras.
- GPU recomendadas: el entrenamiento reportado uso 4 GPUs con batch global 64; no se especifica el modelo exacto.
- Cabe en GPU consumer: teoricamente si para el backbone en cuantizacion baja (p. ej. 4 bits), pero no hay datos de cuantizacion ni de pruebas en consumer GPU.
- Opciones de despliegue: los formatos son safetensors y .pt de PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HotpotQA F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LWM-QA-Baselines (LWM on SFT, x64) | 1.7B + modulos | 8.192 | 76.6535 | no disponible | Hugging Face |
| Qwen3-1.7B base | 1.7B | no disponible en esta ficha | 36.17700 (evaluacion historica del repo) | no disponible | Hugging Face |
| SFT Qwen3-1.7B (una epoca) | 1.7B | 8.192 | 75.8551 | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de QA multi-salto ajenos al repositorio.

## Limitaciones y advertencias

- Repositorio experimental con 0 descargas y 1 like; no hay garantia de mantenimiento ni de estabilidad de los checkpoints.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y la licencia de Qwen3-1.7B.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado a 8.192 tokens en la evaluacion actual (16.384 en la historica); la generacion se limita a 512 tokens con thinking desactivado.
- La evaluacion usa generacion greedy y thinking desactivado; no se reportan resultados con muestreo ni con thinking activado.
- La 2Wiki source copy omite el archivo de alias de respuestas de los autores, lo que puede afectar la comparabilidad de resultados.
- La model card esta truncada en la tabla de resultados de la campana actual (fila LWM 512 slots epoca 2).
- Riesgo de alucinacion y sesgos: no cuantificados en la informacion disponible; al tratarse de QA multi-salto sobre documentos, el modelo puede generar respuestas plausibles pero incorrectas.
- El repo incluye pesos y artefactos historicos de multiples campanas; es necesario verificar que checkpoint se usa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/LWM-QA-Baselines
- Resultados seleccionados: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/campaigns/qa-l8-16-x64-20261228
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
