# dodozean/cse8803-simcot

## Resumen

El repositorio dodozean/cse8803-simcot es una reproduccion academica del metodo SiM-CoT (Supervised Implicit Chain-of-Thought), una tecnica de razonamiento latente que sustituye parte de la cadena de pensamiento explicita por estados ocultos continuos. Lo desarrollan Zean Chen, Junyang He, Runhao Huang y Maizhe Zhang en el marco del curso CSE8803 de Georgia Tech. No es un modelo de proposito general, sino un conjunto de doce checkpoints entrenados desde GPT-2 sobre el dataset GSM8K-Aug (385.620 ejemplos) para resolver problemas aritmeticos de primaria.

La relevancia es doble: por un lado, ofrece una reproduccion independiente de SiM-CoT con tres semillas (42, 123 y 456) y metricas de test sobre GSM8K y SVAMP; por otro, documenta un experimento exploratorio de asignacion de complejidad a las posiciones latentes (CC-LS) que no logra mejoras consistentes. El modelo base es GPT-2 (124 millones de parametros, contexto de 1024 tokens) y todos los pesos se distribuyen como state dictionaries de PyTorch, no como un directorio cargable con AutoModel.from_pretrained.

El repositorio pesa 11,7 GB en total (cada archivo por debajo de 5 GB) y no incluye los pesos de inicializacion de GPT-2 ni los datasets, que deben obtenerse por separado con el zip de codigo del curso. La licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con decodificador auxiliar entrenable para posiciones latentes en SiM-CoT y CC-LS |
| Parametros totales | 124 millones (GPT-2 base); tamano exacto del decodificador auxiliar no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (heredada de GPT-2) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dictionaries de PyTorch); no es un directorio `AutoModel.from_pretrained` |
| Tamano del repositorio | 11,7 GB (12 archivos, cada uno < 5 GB) |
| Dataset de entrenamiento | GSM8K-Aug (385.620 ejemplos) |
| Evaluacion | FP32 greedy exact match sobre 1.319 preguntas de GSM8K test y 1.000 de SVAMP |
| Semillas | 42, 123, 456 |

## Arquitectura y entrenamiento

Todos los checkpoints parten de GPT-2 y se entrenan sobre GSM8K-Aug. Se comparan tres variantes: CoT clasico (cadena de pensamiento explicita, 20 epocas fijas), Coconut (razonamiento totalmente latente, 20-21 epocas) y SiM-CoT (combinacion de pasos explicitos e implicitos, 25-27 epocas). La seleccion de checkpoint se hace con 500 ejemplos de validacion de GSM8K. Los archivos CoT contienen solo los pesos del backbone; Coconut y SiM-CoT usan claves de wrapper personalizadas, y SiM-CoT y CC-LS incluyen el decodificador auxiliar entrenable que se usa durante el entrenamiento.

El experimento CC-LS (Complexity-Controlled Latent Supervision) parte de la inicializacion comun de SiM-CoT en la epoca 27 (semilla 42), con diez posiciones latentes, los objetivos y la perdida originales, y 2.048 actualizaciones por brazo. Se comparan tres politicas de asignacion (uniforme original, por complejidad y aleatoria) y se selecciona la actualizacion 512 por validacion. El estudio concluye que no hay una ganancia consistente en test y que la brecha de reproduccion respecto al trabajo original queda sin resolver. Es una extension exploratoria de una sola semilla, mientras que la reproduccion base cubre tres semillas.

## Capacidades

- Razonamiento aritmetico de varios pasos sobre problemas tipo GSM8K y SVAMP.
- Generacion de cadenas de razonamiento explicitas (variante CoT) o parcialmente latentes (SiM-CoT).
- Razonamiento totalmente latente sin tokens intermedios (variante Coconut).
- Evaluacion controlada de exact match en modo greedy FP32.
- Reproduccion de experimentos con seleccion de checkpoint por validacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-turno.
- No tiene capacidades de vision, audio ni thinking mode.
- Multilingue: no; solo ingles.

## Casos de uso

- Reproduccion de resultados academicos: el repositorio permite verificar las cifras de SiM-CoT, Coconut y CoT sobre GSM8K y SVAMP con tres semillas, usando `reproduce.py evaluate --group main` y comparando con los SHA256 publicados.
- Estudio de razonamiento latente: sirve para analizar como se comportan las posiciones latentes frente a la cadena explicita, comparando los checkpoints SiM-CoT con los CoT y Coconut del mismo repositorio.
- Investigacion sobre asignacion de supervision: el experimento CC-LS permite replicar la comparacion entre politica uniforme, por complejidad y aleatoria con 2.048 actualizaciones y seleccion en la actualizacion 512.
- Docencia y cursos de deep learning: los doce checkpoints y el manifest permiten montar practicas de evaluacion y seleccion de modelos sin reentrenar desde cero.
- Baseline para experimentos propios: al estar entrenados sobre GSM8K-Aug con GPT-2, sirven como punto de partida para comparar variantes de razonamiento implicito en un entorno de recursos limitados.
- Analisis de brecha de reproduccion: util para estudiar por que la reproduccion no alcanza las cifras del trabajo original, dado que el autor lo deja explicitamente como cuestion abierta.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviacion estandar muestral sobre semillas 42, 123 y 456; exact match greedy FP32):

| Modelo | Epocas seleccionadas (42 / 123 / 456) | GSM8K test (%) | SVAMP (%) |
|---|---|---|---|
| CoT | 20 / 20 / 20 | 41,72 ± 0,57 | 39,40 ± 1,51 |
| Coconut | 21 / 21 / 20 | 25,27 ± 3,09 | 29,67 ± 1,85 |
| SiM-CoT | 27 / 25 / 25 | 40,26 ± 1,19 | 39,77 ± 0,59 |

Comparacion de la continuacion CC-LS (semilla 42, inicializacion comun en la epoca 27 de SiM-CoT, diez posiciones latentes, 2.048 actualizaciones por brazo, seleccion en la actualizacion 512):

| Politica | GSM8K test (%) | SVAMP (%) |
|---|---|---|
| Uniforme original | 40,86 | 40,30 |
| Por complejidad | 39,88 | 40,40 |
| Asignacion aleatoria | 40,64 | 40,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone GPT-2 en FP32 ocupa aproximadamente 0,5 GB; el repositorio completo son 11,7 GB en disco, pero solo se carga un checkpoint a la vez.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para GPT-2 en FP32; tambien funciona en CPU para evaluacion puntual.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama de forma directa, porque los pesos son state dictionaries personalizados. La evaluacion debe hacerse con `Coconut/evaluate_reproduction.py` a traves del runner portable del zip del curso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dodozean/cse8803-simcot (SiM-CoT) | 124 M (GPT-2) | 1024 | 40,26 ± 1,19 | MIT | Hugging Face (state dicts) |
| dodozean/cse8803-simcot (CoT) | 124 M (GPT-2) | 1024 | 41,72 ± 0,57 | MIT | Hugging Face (state dicts) |
| dodozean/cse8803-simcot (Coconut) | 124 M (GPT-2) | 1024 | 25,27 ± 3,09 | MIT | Hugging Face (state dicts) |
| SiM-CoT original (InternLM) | no disponible | no disponible | no disponible en esta ficha | no disponible | GitHub del proyecto original |
| Coconut original (Meta) | no disponible | no disponible | no disponible en esta ficha | no disponible | GitHub del proyecto original |

No se dispone de cifras comparables de los trabajos originales en la informacion proporcionada; la model card solo indica que la brecha de reproduccion con SiM-CoT original no esta resuelta.

## Limitaciones y advertencias

- Son modelos de razonamiento aritmetico de investigacion, no asistentes generales; no deben usarse en produccion como chatbot.
- Solo ingles; no hay soporte multilingue.
- Contexto limitado a 1024 tokens, heredado de GPT-2.
- Riesgo alto de alucinacion fuera del dominio GSM8K/SVAMP.
- No es un directorio `AutoModel.from_pretrained`; requiere el codigo del curso y un runner especifico.
- Los pesos de inicializacion de GPT-2 y los datasets no estan incluidos y deben descargarse aparte.
- La brecha de reproduccion frente al SiM-CoT original queda sin resolver segun el propio autor.
- El experimento CC-LS es de una sola semilla y no muestra ganancia consistente; no debe interpretarse como mejora validada.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de GPT-2, hereda los sesgos del corpus original de GPT-2.
- Licencia MIT permite uso comercial, pero el uso previsto es academico y experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dodozean/cse8803-simcot
- SiM-CoT original (InternLM): https://github.com/InternLM/SIM-CoT
- Coconut original (Meta): https://github.com/facebookresearch/coconut
- GPT-2 base: https://huggingface.co/openai-community/gpt2
