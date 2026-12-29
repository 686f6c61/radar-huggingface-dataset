# BombyxNetwork/Mistral-7B-v0.3-bombyx

## Resumen

Mistral-7B-v0.3-bombyx es una version calibrada y cuantizable a int7 de los pesos del modelo base mistralai/Mistral-7B-Instruct-v0.3, publicada por BombyxNetwork y asociada a su entorno de Proof-of-Useful-Work (PoUW). El modelo no cambia la arquitectura del original (transformer decoder-only de 7.248.023.552 parametros); lo que introduce es un proceso de calibracion SmoothQuant y un ajuste QAT-LoRA cuyas deltas quedan fusionadas en los parametros estandar BF16, de modo que la inferencia no requiere capas ni kernels especiales.

El objetivo es reducir la degradacion que produce la cuantizacion a 7 bits con rango simetrico por fila [-63, 63]. Segun la model card del autor, la combinacion de SmoothQuant (alpha=0.5) con QAT-LoRA reduce la divergencia KL media respecto a BF16 un 75,4% frente a int7 sin calibrar y eleva la coincidencia top-1 del 45,573% al 68,229%.

Su interes practico reside en que los pesos se exportan como safetensors BF16 convencionales, compatibles con transformers y vLLM, mientras que las herramientas propias (bombyx-worker, bombyx-cuda, bombyx-metal) pueden explotar el formato int7 calibrado. Es una publicacion muy reciente (29 de diciembre de 2026) con 0 descargas y 0 likes, y la model card no documenta licencia, idiomas ni benchmarks de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | int7 simetrico por fila [-63, 63] con calibracion SmoothQuant y QAT-LoRA; pesos exportados y publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Tamano del repositorio | 14,5 GB |
| SHA-256 de safetensors | 5ef262549bb94cbed754916d0839bbe7482a46c2e7781a07218e6cc0a5f6e334 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Mistral-7B-Instruct-v0.3, un transformer decoder-only de 7.248.023.552 parametros; no se documentan cambios estructurales respecto al original. El trabajo de BombyxNetwork consiste en un post-entrenamiento de cuantizacion: primero una calibracion SmoothQuant con alpha=0.5 y alpha_down=0.5 para redistribuir la dificultad de cuantizacion entre activaciones y pesos, y despues un ajuste con LoRA de rango 64 (lora_alpha=128,0) sobre 3058 secuencias y 168,038,400 parametros entrenables, durante 2454,1 s en GPU CUDA.

Las deltas de QAT-LoRA se fusionan en los parametros nn.Linear y RMSNorm estandar, de modo que el artefacto publicado son pesos BF16 convencionales sin sobrecarga en tiempo de ejecucion. La metrica reportada en la model card es la divergencia KL media frente a BF16 con coincidencia top-1, no loss ni accuracy de tarea. No se detalla la composicion del dataset de calibracion ni el uso de RLHF o DPO adicionales; el ajuste instructivo proviene del modelo base.

| Etapa | KL media vs BF16 | Coincidencia top-1 |
|---|---|---|
| int7 sin calibrar | 0,129033 | 45,573% |
| SmoothQuant int7 (alpha=0.5) | 0,065752 | 55,436% |
| SmoothQuant + QAT-LoRA (fusionado) | 0,031748 | 68,229% |

Reduccion total de KL frente a int7 sin calibrar: -75,4%.

## Capacidades

- Generacion de texto e instrucciones heredadas de Mistral-7B-Instruct-v0.3.
- Razonamiento y generacion de codigo segun las capacidades del modelo base, no verificadas en la model card.
- Soporte de tool calling y function calling heredado del modelo base instruct (no se detalla en la informacion disponible).
- Uso en pipelines multi-turno y agentes segun la ventana de contexto del modelo base (no explicitada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con el ecosistema bombyx (bombyx-worker, bombyx-cuda, bombyx-metal) para su uso en PoUW, ademas de transformers y vLLM.
- No se declaran capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue en memoria reducida: los pesos se publican en safetensors BF16 y estan calibrados para convertirse a int7 [-63, 63], lo que permite cargar el modelo en 7 bits cuando el presupuesto de VRAM no admite BF16 (aproximadamente 14,5 GB).
- Inferencia en clientes de escritorio con GPU de consumo: los pesos int7 calibrados estan pensados para bombyx-cuda y bombyx-metal, por lo que sirven en estaciones RTX o Mac con 8-12 GB de VRAM tras cuantizar.
- Validacion de pipelines de cuantizacion: la tabla KL/top-1 permite comparar rapidamente el efecto de SmoothQuant y QAT-LoRA frente a int7 sin calibrar en un modelo de referencia conocido.
- Nodos PoUW en el entorno Bombyx: los tags pouw y bombyx indican que el artefacto esta preparado para el worker de Bombyx, por lo que encaja como modelo base en nodos que ejecutan Proof-of-Useful-Work.
- Servicio de instrucciones generalista en 7B con vLLM: al ser pesos BF16 con arquitectura estandar, se puede servir con vLLM o transformers sin kernels adicionales.
- Fine-tuning descendente sobre una base calibrada: el repositorio mantiene capas nn.Linear y RMSNorm convencionales, de modo que sirve como punto de partida para ajustes LoRA adicionales antes de volver a cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se provide metricas internas de cuantizacion (KL media y coincidencia top-1 frente a BF16), mostradas en la seccion de arquitectura; no hay datos de MMLU, HumanEval, GSM8K ni metricas equivalentes para este artefacto.

| Metrica de cuantizacion | int7 sin calibrar | SmoothQuant | SmoothQuant + QAT-LoRA |
|---|---|---|---|
| KL media vs BF16 | 0,129033 | 0,065752 | 0,031748 |
| Coincidencia top-1 | 45,573% | 55,436% | 68,229% |

## Requisitos de hardware

- VRAM aproximada en BF16: ~14,5 GB de pesos (tamano del repositorio) mas overhead de contexto y activaciones; requiere GPU de 24 GB para margen (RTX 3090/4090, A10G, L4) o A100/H100 para mayor throughput.
- VRAM aproximada en int7 [-63, 63]: ~6,3 GB de pesos, lo que cabe en GPUs de consumo de 8-12 GB (RTX 3070/4060 Ti 16 GB, RTX 4080, series RTX 5000) y en Mac con Apple Silicon via bombyx-metal, siempre que las cuantizaciones se generen o se sirvan con las herramientas bombyx.
- Aceleradores recomendados: A100 40/80 GB y H100 para servidores; RTX 4090 o L40S para despliegues de mayor throughput; consumer GPU para pruebas y demo.
- Opciones de despliegue: transformers y vLLM para los pesos BF16 publicados; bombyx-worker, bombyx-cuda y bombyx-metal para la ruta int7; llama.cpp, Ollama y TGI no estan confirmados en la documentacion disponible (no hay GGUF publicado en el repositorio).
- Latencia y throughput: no disponibles. El unico tiempo reportado es el de entrenamiento QAT (2454,1 s en CUDA), que no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BombyxNetwork/Mistral-7B-v0.3-bombyx | 7.248.023.552 | no disponible | int7 simetrico por fila con SmoothQuant + QAT-LoRA | no disponible | Hugging Face (repo 14,5 GB, safetensors) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.248.023.552 | no disponible | BF16; cuantizaciones GGUF/AWQ/gptq de terceros | Apache 2.0 segun el modelo base, no confirmada en esta ficha | Hugging Face, modelo base original |
| Mistral-7B-Instruct-v0.3 en GGUF (llama.cpp) | 7.248.023.552 | no disponible | Q4_K_M, Q5_K_M, Q8_0, etc. | segun el conversor/autores | Ampliamente disponible en el Hub |
| AWQ / GPTQ de Mistral-7B-Instruct-v0.3 | 7.248.023.552 | no disponible | 4 bits y 8 bits por grupo | segun el autor de cada cuantizacion | Ampliamente disponible en el Hub |

La diferenciacion de este artefacto es el esquema int7 por fila con QAT-LoRA fusionado y su integracion con el runtime bombyx, frente a las cuantizaciones estandar de llama.cpp (GGUF) o AWQ/GPTQ de 4 bits. No hay benchmarks de capacidades para establecer una comparativa de rendimiento real.

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: no se puede confirmar el derecho de uso comercial del derivado, aunque el modelo base declare Apache 2.0; conviene verificarlo antes de producción.
- Idiomas soportados no declarados; las capacidades multilingues dependerian exclusivamente del modelo base.
- La longitud de contexto util no se indica en la ficha y debe contrastarse con la del modelo base antes de disenos que dependan de entradas largas.
- La coincidencia top-1 reportada frente a BF16 es del 68,229%: el comportamiento a 7 bits no replica exactamente el BF16 y puede degradar tareas sensibles (seguimiento de instrucciones, codigo, tool calling).
- Las metricas publicadas son de cuantizacion (KL/top-1), no de tareas; no hay evaluaciones de MMLU, HumanEval ni GSM8K que validen la calidad funcional.
- Riesgo de alucinacion y sesgos inherentes al modelo base, no analizados en la documentacion disponible.
- Las rutas de inferencia bombyx (bombyx-worker, bombyx-cuda, bombyx-metal) no estan documentadas en la informacion proporcionada: puede haber costes de integracion no evidentes.
- Repositorio con 0 descargas y 0 likes y publicado el mismo dia de la consulta: no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/BombyxNetwork/Mistral-7B-v0.3-bombyx
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- No se han encontrado enlaces adicionales (papers, blogs, repos o demos) en la informacion proporcionada.
