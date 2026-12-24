# hudsongouge/Petrel4-340M-15hr

## Resumen

Petrel4-340M-15hr es un modelo de lenguaje de tipo base, entrenado desde cero por el desarrollador hudsongouge como parte de un proyecto personal para medir la calidad maxima alcanzable con un presupuesto de computo muy limitado: una unica GPU RTX 5090 y 14,9 horas de entrenamiento. El objetivo no es competir con modelos de frontera, sino servir como banco de pruebas reproducible de tecnicas de preentrenamiento eficientes en modelos pequenos.

El modelo tiene 341,7 millones de parametros de red (403,1 millones contando las embedding de bigramas hasheadas), una ventana de contexto de 2.048 tokens y un vocabulario de 32.000 tokens. Usa una arquitectura Transformer decoder-only con GQA, QK RMSNorm, RoPE, SwiGLU, residuales de valor y embedding de bigramas hasheadas, y se entrena en dos fases: primero con Token Superposition Training y despues con prediccion estandar del siguiente token, empleando un hibrido de optimizadores NorMuon–Aurora.

Su relevancia practica es doble: por un lado, demuestra que un modelo de ~340M puede entrenarse en menos de un dia con una sola GPU consumer de ultima generacion; por otro, publica una evaluacion comparativa con modelos similares (SmolLM2, LFM2.5, Olmicro) bajo un mismo arnes, lo que permite evaluar el impacto de la Token Superposition Training frente a recetas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK RMSNorm, RoPE, SwiGLU, residuales de valor y embedding de bigramas hasheadas |
| Parametros totales | 341,7M (403,1M incluyendo embedding de bigramas hasheadas) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No se especifican cuantizaciones publicadas; los pesos se publican en BF16 y el entrenamiento uso NVFP4 seguido de FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

Petrel4 dispone de 13 capas con una anchura de 1.152, 18 cabezas de query y 6 cabezas KV (atencion agrupada por consultas). Ademas de los componentes estandar (RoPE para posiciones, RMSNorm sobre Q y K, SwiGLU en la FFN), incorpora dos innovaciones: residuales de valor, que pasan la proyeccion de valor por multiples capas para mejorar la propagacion de informacion, y embedding de bigramas hasheadas, unos ~60M de parametros adicionales que codifican pares de tokens mediante hashing y aportan informacion local de corto alcance sin aumentar de forma significativa el coste de atencion.

El entrenamiento se realizo integramente desde cero en una sola RTX 5090 en 14,9 horas, procesando un total de 23,84B de tokens. De ellos, 5,92B corresponden a fases estandar de prediccion del siguiente token y el resto se incorporan mediante Token Superposition Training (paper arXiv:2605.06546), una tecnica que agrega varios tokens objetivo por posicion para aumentar la senal de aprendizaje por paso. La precision de entrenamiento paso de NVFP4 a FP8, y el modelo se publica finalmente en BF16. El optimizador es un hibrido NorMuon–Aurora.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a continuacion de texto y no a instrucciones (es un modelo base, no fine-tuned).
- Razonamiento basico de sentido comun a traves de tareas de multiple opcion (HellaSwag, ARC, PIQA, OpenBookQA).
- Conocimiento grammatical de nivel bajo-medio en ingles (BLiMP macro-average de 83,3).
- Aritmetica elemental descrita por el autor solo en el sentido de que reporta GSM8K Platinum como parte de su evaluacion, pero con puntuacion muy baja (5,9% 5-shot CoT), por lo que no debe considerarse una capacidad real.
- No dispone de entrenamiento para tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modalidad de vision, audio ni modo de pensamiento explicito.
- Soporte multilingue: solo ingles.

## Casos de uso

- Investigacion de tecnicas de preentrenamiento eficiente: replicar o comparar la Token Superposition Training frente a recetas clasicas con un presupuesto de una GPU. La disponibilidad de resultados detallados por benchmark y el codigo de evaluacion permiten usar Petrel4 como linea base reproducible.
- Fine-tuning educativo sobre modelos pequenos: su tamano (~403M parametros en BF16, ~0,8 GB en el repo) permite fine-tunear con LoRA en GPUs consumer para tareas especificas de generacion de texto en ingles, sin necesidad de infraestructura en la nube.
- Generacion de texto corto en aplicaciones embebidas o de bajo presupuesto: con 2.048 tokens de contexto y pesos muy ligeros, puede servir como base para tareas de completado en documentacion tecnica o chats muy acotados, una vez fine-tuneado para instrucciones.
- Evaluacion de cuantizacion y despliegue: al publicarse en BF16 y usar una arquitectura con `trust_remote_code`, puede usarse como banco de pruebas para probar cuantizaciones personalizadas (por ejemplo, NVFP4 o FP8) y medir su impacto en calidad y latencia.
- Benchmarking interno de arneses: al emplear el arnes `urm.benchmarks` con conjuntos completos de test/validacion, puede integrarse en una pipeline de evaluacion propia para validar que nuevas mejoras del proceso de entrenamiento producen ganancias reales en HellaSwag, ARC, PIQA, BLiMP o GSM8K Platinum.
- Estudio de arquitecturas hibridas con embedding de bigramas: los ~60M de parametros adicionales dedicados a bigramas hasheadas permiten estudiar el efecto de representaciones locales de n-gramas sobre el rendimiento en tareas gramaticales (BLiMP) frente a tareas semanticas.

## Benchmarks y rendimiento

Todos los resultados declarados por el autor, arnes `urm.benchmarks` (`standard_v1`), prompts identicos, inferencia en FP32 y conjuntos completos de test o validacion. Las puntuaciones de multiple opcion usan log-likelihood normalizada por longitud; GSM8K Platinum usa exactitud de respuesta final con hasta 256 tokens generados. Porcentajes.

| Benchmark | Setting | Petrel4-340M-15hr | SmolLM2-135M | SmolLM2-360M | LFM2.5-230M-Base | LFM2.5-350M-Base | Olmicro-275M-base | Olmicro-450M-base |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| HellaSwag | 0-shot, acc_norm | 43,5 | 43,7 | 56,6 | 39,3 | 45,2 | 42,0 | 49,2 |
| ARC-Easy | 0-shot, acc_norm | 58,6 | 58,3 | 67,4 | 60,1 | 69,8 | 56,3 | 63,7 |
| ARC-Challenge | 0-shot, acc_norm | 32,6 | 29,0 | 36,9 | 35,4 | 41,3 | 30,4 | 32,6 |
| PIQA | 0-shot, acc_norm | 70,8 | 68,8 | 72,4 | 63,3 | 67,2 | 66,2 | 69,5 |
| OpenBookQA | 0-shot, acc_norm | 34,2 | 33,4 | 36,6 | 33,4 | 35,2 | 31,0 | 32,8 |
| BLiMP | macro-average, 67 paradigmas | 83,3 | 80,4 | 81,4 | 77,5 | 79,5 | 81,2 | 81,9 |
| GSM8K Platinum | 5-shot CoT, greedy | 5,9 | 1,6 | 4,0 | 21,3 | 23,1 | 3,7 | 26,6 |
| **Media** | | **47,0** | **45,0** | **50,8** | **47,2** | **51,6** | **44,4** | **50,9** |

Lectura de los datos: Petrel4 supera a SmolLM2-135M en media (47,0 frente a 45,0), a LFM2.5-230M (47,2) de forma marginal en PIQA y OpenBookQA, y a Olmicro-275M (44,4); sin embargo, queda por detras de SmolLM2-360M, LFM2.5-350M y Olmicro-450M. Destaca en PIQA (70,8) y BLiMP (83,3), y muestra debilidad clara en GSM8K Platinum (5,9), muy por debajo de LFM2.5-230M/350M y Olmicro-450M.

## Requisitos de hardware

- Entrenamiento original: una unica RTX 5090 durante 14,9 horas, con precision NVFP4 seguido de FP8. No se publican hiperparametros detallados ni uso de memoria pico.
- Inferencia en BF16: ~0,8 GB de pesos (403,1M parametros incluyendo bigramas), por lo que cabe holgadamente en cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4080, 4090), en GPUs de datacenter (A100, H100) y tambien en CPU con suficiente RAM.
- Inferencia cuantizada: al no publicarse cuantizaciones oficiales, el modelo puede cuantizarse a 8 o 4 bits con herramientas de la comunidad; no se dispone de datos de calidad ni de latencia para esas configuraciones.
- Opciones de despliegue: el modelo requiere `transformers>=5` y `trust_remote_code=True` para cargar la arquitectura personalizada, lo que en la practica limita el uso directo a Hugging Face Transformers y, potencialmente, a vLLM o TGI si soportan ese codigo remoto. No se confirma soporte para llama.cpp, Ollama ni otros motores que requieran conversion a GGUF.
- Latencia y throughput: no disponibles. El autor no reporta numeros de tokens por segundo ni latencia para ninguna configuracion.
- Contexto operativo: 2.048 tokens, que limita el tamaÃ±o maximo de prompt y de generacion en aplicaciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion media (arnes `urm.benchmarks`) | Disponibilidad |
|---|---|---|---:|---|---|
| Petrel4-340M-15hr | 341,7M (403,1M con bigramas) | 2.048 | Apache-2.0 | 47,0 | Hugging Face, `trust_remote_code=True` |
| SmolLM2-135M | 135M | 2.048 | Apache-2.0 | 45,0 | Hugging Face, Transformers |
| SmolLM2-360M | 360M | 2.048 | Apache-2.0 | 50,8 | Hugging Face, Transformers |
| LFM2.5-230M-Base | 230M | no disponible en la informacion | no disponible en la informacion | 47,2 | no disponible en la informacion |
| LFM2.5-350M-Base | 350M | no disponible en la informacion | no disponible en la informacion | 51,6 | no disponible en la informacion |
| Olmicro-275M-base | 275M | no disponible en la informacion | no disponible en la informacion | 44,4 | no disponible en la informacion |
| Olmicro-450M-base | 450M | no disponible en la informacion | no disponible en la informacion | 50,9 | no disponible en la informacion |

Salvo que se indique lo contrario, los datos de contexto, licencia y disponibilidad de los modelos comparados no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Modelo base, no ajustado para instrucciones ni chat: no responde preguntas en formato conversacional y no debe usarse directamente como asistente.
- Solo ingles: no tiene capacidad multilingue y su uso en castellano u otros idiomas produce resultados degradados.
- Contexto muy corto (2.048 tokens): insuficiente para aplicaciones que requieran documentos largos o conversaciones extensas.
- Sin ajuste de seguridad ni filtrado de salida: puede generar contenido danino y reproducir texto de entrenamiento.
- Riesgo de alucinacion alto en tareas de conocimiento factual y aritmetica, coherente con su tamano y con el resultado de 5,9 en GSM8K Platinum.
- Rendimiento global inferior a modelos contemporaneos de tamano similar (SmolLM2-360M, LFM2.5-350M, Olmicro-450M) en el mismo arnes.
- Alcance investigador: el propio autor lo describe como un modelo para investigacion y fine-tuning, no para produccion.
- Requiere `transformers>=5` y `trust_remote_code=True` para cargar la arquitectura, lo que anade dependencia de codigo remoto y puede complicar despliegues en infraestructuras restringidas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; el codigo remoto debe revisarse antes de llevarlo a produccion.
- No se han publicado cuantizaciones oficiales ni pruebas de despliegue en motores de inferencia distintos de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hudsongouge/Petrel4-340M-15hr
- Paper de Token Superposition Training: https://arxiv.org/abs/2605.06546
- Perfil del autor en Hugging Face: https://huggingface.co/hudsongouge
