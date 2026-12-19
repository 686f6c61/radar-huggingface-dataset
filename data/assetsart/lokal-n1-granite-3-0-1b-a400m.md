# assetsart/lokal-n1-granite-3.0-1b-a400m

## Resumen

lokal-n1-granite-3.0-1b-a400m es un modelo experimental de generacion de texto desarrollado por AssetsArt Research, derivado mediante fine-tuning y compresion del checkpoint base IBM Granite 3.0 1B A400M. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 32 expertos por capa, de los que selecciona ocho por token, y aplica una modificacion recurrente: las doce capas centrales se ejecutan tres veces compartiendo pesos. Ademas, incorpora dos readouts supervisados que puntuan respuestas cortas y continuaciones de historias para tareas de eleccion multiple.

El checkpoint ocupa 808,9 MB en disco (el archivo de expertos suma 299.991.546 bytes) y esta pensado para investigacion sobre compresion, computo recurrente y seleccion de respuestas, no para uso conversacional. La evaluacion publicada muestra mejoras en HellaSwag (71,6% frente a 64,7% del base) y en un panel de razonamiento (55,1% frente a 48,0%), aunque con retrocesos en SciQ, QASC y WinoGrande XL. El modelo usa un formato de pesos personalizado (`lokal_n1_granite`) que requiere el script de inferencia incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas recurrentes compartidas |
| Parametros totales | 126.702.592 (metadatos del Hub) |
| Parametros activos | 8 de 32 expertos por token (valor exacto no disponible) |
| Longitud de contexto | 4.096 posiciones |
| Tipos de cuantizacion | Matrices de expertos en ternario, 2 bits y 3 bits; correcciones low-rank de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors personalizado (`lokal_n1_granite`) + experts.zip |

## Arquitectura y entrenamiento

El modelo hereda la base MoE de IBM Granite 3.0 1B A400M: 32 expertos por capa con seleccion de ocho por token. Sobre esa base se aplican dos modificaciones principales. Primero, las doce capas centrales se ejecutan tres veces con pesos compartidos, introduciendo computo recurrente sin aumentar el numero de parametros. Segundo, los expertos se almacenan comprimidos en formatos ternarios, de 2 y 3 bits, con correcciones low-rank de 4 bits, lo que reduce el tamano a 808,9 MB.

El entrenamiento de los readouts supervisados utiliza 12.288 ejemplos de historias y 8.192 ejemplos de preguntas y respuestas, extraidos de los datasets HellaSwag, ai2_arc, openbookqa y commonsense_qa. No se documenta en la informacion disponible el numero total de tokens de entrenamiento del backbone ni el uso de RLHF o DPO. El modelo restaura matrices densas en FP32 al cargar, por lo que la compresion afecta al almacenamiento pero no a la precision de la inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles (modo `complete`).
- Seleccion de respuestas de eleccion multiple entre dos y ocho opciones (modo `qa`).
- Puntuacion de continuaciones de historias (modo `story`).
- Ranking de respuestas mediante logits relativos dentro de una misma pregunta.
- Soporte de contexto de hasta 4.096 posiciones.
- Sin instruction tuning: no soporta conversacion, tool calling, agentes ni vision.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion sobre compresion de modelos MoE: el checkpoint permite estudiar el impacto de cuantizacion ternaria, de 2 y 3 bits con correcciones low-rank de 4 bits sobre tareas de seleccion de respuestas, comparando directamente con el Granite 3.0 base.
- Estudio de computo recurrente: las doce capas centrales ejecutadas tres veces con pesos compartidos permiten analizar el efecto de la profundidad efectiva sin coste adicional de parametros.
- Evaluacion de readouts supervisados: los dos scorers entrenados con 12.288 historias y 8.192 preguntas permiten medir como la supervision adicional afecta a HellaSwag y al panel de razonamiento frente a la puntuacion por log-likelihood.
- Benchmarking academico en eleccion multiple: util para reproducir y comparar resultados en HellaSwag, ARC-Easy, ARC-Challenge, OpenBookQA, CommonsenseQA, SciQ, QASC y WinoGrande XL bajo reglas de decision especificas.
- Analisis de sensibilidad a la regla de decision: los resultados publicados muestran que las ganancias de seleccion dependen de la regla de decision (con la misma supervision, el modelo base alcanza 87,5% en HellaSwag frente al 71,6% del comprimido), lo que lo hace adecuado para estudiar este fenomeno.
- Prototipado de sistemas de ranking de respuestas cortas en tareas de comprension lectora, siempre en entornos de investigacion y sin decisiones consecuentes.

## Benchmarks y rendimiento

| Evaluacion | Items | IBM Granite Base | lokal-n1 Granite |
|---|---:|---:|---:|
| HellaSwag | 1.000 | 64,7% | 71,6% |
| Panel de razonamiento (ARC-Easy, ARC-Challenge, OpenBookQA, CommonsenseQA) | 512 | 48,0% | 55,1% |
| SciQ | 256 | 78,9% | 73,0% |
| QASC | 925 | 53,4% | 52,2% |
| WinoGrande XL | 1.267 | 57,5% | 53,3% |

Datos adicionales publicados por el autor:

- Con supervision identica en ambos modelos, el base alcanza 87,5% en HellaSwag y 68,0% en el panel de razonamiento, frente a 71,6% y 55,1% del comprimido.
- Con log-likelihood solo, el backbone comprimido obtiene 61,6% en HellaSwag y 40,6% en el panel de razonamiento.
- Perplejidad en 9.216 objetivos next-token en ingles y tailandes: 8,430 para el base y 11,273 para lokal-n1 (menor es mejor). Los readouts no alteran los logits de next-token.

## Requisitos de hardware

- VRAM estimada: al menos 8 GB de GPU para ejemplos cortos, con memoria adicional para entradas mas largas (el modelo restaura matrices densas en FP32 al cargar).
- GPU recomendadas: NVIDIA L4 (probada por el autor con Python 3.13, PyTorch 2.14.1 y Transformers 5.27.1); cualquier GPU CUDA con 8 GB o mas deberia ser suficiente.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: solo el script `inference.py` incluido en el repositorio. No es compatible con la carga automatica estandar de Transformers sobre `model.safetensors` (omite los expertos). La integracion en runtime Rust esta en desarrollo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El script de referencia recalcula la secuencia en cada paso de generacion, por lo que no es optimo para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lokal-n1-granite-3.0-1b-a400m | 126,7 M (8/32 expertos activos) | 4.096 | Apache-2.0 | Hugging Face, formato personalizado |
| IBM Granite 3.0 1B A400M Base | 1B totales (A400M activos) | 4.096 (no confirmado en la informacion) | Apache-2.0 | Hugging Face, Transformers estandar |
| Otros MoE comprimidos de ~1B | no disponible | no disponible | no disponible | no disponible |

El modelo base de IBM es la referencia directa: mismo linaje, misma licencia Apache-2.0, pero con carga estandar en Transformers y sin compresion. lokal-n1 sacrifica perplejidad (11,273 frente a 8,430) y rendimiento en SciQ, QASC y WinoGrande XL a cambio de un tamano de 808,9 MB y ganancias en HellaSwag y el panel de razonamiento bajo su regla de decision especifica.

## Limitaciones y advertencias

- Modelo experimental: puede generar contenido inexacto o repetitivo.
- Sin instruction tuning: no soporta conversacion, tool calling ni vision.
- Solo ingles; no hay soporte multilingue documentado.
- Los scorers de eleccion multiple en ingles pueden explotar el fraseo de las alternativas.
- Las ganancias en seleccion dependen de la regla de decision y no demuestran mejor razonamiento general ni mejor generacion.
- Los resultados son especificos del prompt utilizado ("prompt-specific laboratory results").
- Los scores son logits relativos dentro de una misma pregunta; no son estimaciones de confianza.
- El formato de pesos es personalizado (`lokal_n1_granite`); la carga automatica estandar de Transformers omite los expertos.
- La integracion en runtime Rust esta en desarrollo.
- Uso previsto exclusivamente para investigacion; evitar decisiones consecuentes.
- Proyecto independiente de IBM, aunque basado en su checkpoint Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m
- Coleccion lokal-n1: https://huggingface.co/collections/assetsart/lokal-n1-6b0ee868bdfd056c2fcdfc7b
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-base
