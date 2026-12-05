# LaferriereJC/minimind3-4m-v3

## Resumen

MiniMind-3 4M v3 es un modelo de lenguaje causal de tamano minimo (4.266.240 parametros) publicado por el usuario LaferriereJC en Hugging Face. Se trata de un experimento de escalado de arquitectura mediante la tecnica Net2Net, que permite "ensanchar" una red ya entrenada (en este caso el modelo MiniMind-3 1M v3) sin reiniciar el entrenamiento desde cero. El resultado es un transformer de 3 capas con `d_model` de 256 y 2 bucles de recurrencia (`n_loops: 2`), entrenado sobre aproximadamente 839 millones de tokens con un curriculum sintetico basado en 3D Copula KDE y "School-Day".

El modelo se presenta como una prueba de concepto de bajo coste computacional: el entrenamiento de pre-entrenamiento continuado (CPT) completo requirio 51.217 pasos en 19.622 segundos (unas 5,5 horas), lo que lo situa en la categoria de modelos de juguete o de investigacion mas que en la de asistentes utilizables. La model card documenta explicitamente que las generaciones son incoherentes, con texto degenerado y sin capacidad real de razonamiento, matematicas o codigo.

Su relevancia es metodologica: demuestra el flujo completo Net2Net (escalado de 1M a 4M parametros) junto con un pipeline de SFT con profundidad estocastica, y publica metricas de validacion (NLL, tasas de acierto de etiquetas de formato) que permiten auditar el comportamiento del modelo. No es un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bucles de recurrencia (MiniMind-3 v6/v7), `custom-architecture`, `custom_code` |
| Parametros totales | 4.266.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo MiniMind-3 con dos innovaciones estructurales: bucles de recurrencia interna (`n_loops: 2`, es decir, la pila de 3 capas se recorre dos veces) y una dimension de modelo de 256. Se obtuvo por escalado Net2Net (`1/k_split`) desde el checkpoint de 1M (`d_model: 152`), lo que duplica aproximadamente el ancho de la representacion preservando la funcion aprendida. El checkpoint raiz (`sft_epoch1`) corresponde al modelo tras SFT con profundidad estocastica `Uniform(2..6)` durante 1.178 pasos; el subdirectorio `cpt/` contiene el checkpoint `cpt_hf` previo al SFT.

El pre-entrenamiento continuado se realizo durante 200 TPP (tokens por parametro), equivalentes a 839,3 millones de tokens en 51.217 pasos, sobre un curriculum sintetico denominado "3D Copula KDE + School-Day". La curva de validacion NTP descendio de 2,0833 (25%) a 1,4167 (100%). Tras el SFT, la sonda de formato con teacher forcing sobre 31 filas no vistas arrojo `target_nll = 3,5929`, con acierto top-1 de 1,0 para las etiquetas de respuesta y EOS, pero solo 0,2581 para el cierre de razonamiento y 0,3226 para el cierre de respuesta. En generacion libre (n=8), la tasa de EOS fue 1,0 y la de cierre de respuesta 1,0, pero el orden estricto de etiquetas solo se cumplio en 4 de 8 casos.

## Capacidades

- Generacion de texto autoregresiva basica, limitada a continuaciones cortas y frecuentemente degeneradas.
- Formato conversacional con etiquetas de chat (`<|im_start|>`, `<|im_end|>`) y etiquetas think para razonamiento, aprendidas durante el SFT.
- Cierre de secuencia (EOS) fiable en generacion libre (8/8 en las pruebas publicadas).
- No se han demostrado capacidades de codigo, matematicas, vision, audio ni tool calling.
- No hay soporte declarado de function calling ni de razonamiento multi-paso.
- Capacidades multilingues no documentadas; los ejemplos de la model card son en ingles y el modelo produce texto sin sentido en ese idioma.

## Casos de uso

- Investigacion sobre Net2Net: el modelo sirve como caso de estudio reproducible de escalado de anchura en transformers pequenos, con checkpoints antes y despues del SFT para comparar.
- Docencia de entrenamiento de LLM: permite ilustrar el pipeline completo (CPT, SFT, profundidad estocastica, sondas de formato) con un coste de computo de horas en una sola GPU.
- Pruebas de infraestructura de inferencia: util para validar pipelines de `transformers` con `trust_remote_code` y modelos de arquitectura personalizada antes de pasar a modelos mayores.
- Experimentos de curriculum sintetico: el dataset 3D Copula KDE + School-Day puede replicarse y compararse con otras distribuciones de entrenamiento usando este checkpoint como linea base.
- Analisis de degeneracion generativa: las salidas documentadas permiten estudiar modos de fallo (repeticion, ruptura de formato) en modelos de muy baja capacidad.
- Verificacion de formatos de chat: util para probar parsers de etiquetas think y de cierre de respuesta en entornos de desarrollo, dado que la model card publica tasas de acierto por etiqueta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son internas del entrenamiento:

| Metrica | Valor |
|---|---|
| Val NTP a 25% del CPT | 2,0833 |
| Val NTP a 50% del CPT | 1,8825 |
| Val NTP a 75% del CPT | 1,8541 |
| Val NTP a 100% del CPT | 1,4167 |
| SFT target NLL (31 filas no vistas) | 3,5929 |
| SFT top-1 cierre de respuesta | 1,0 |
| SFT top-1 EOS | 1,0 |
| SFT top-1 cierre de razonamiento | 0,2581 |
| SFT top-1 cierre de respuesta (etiqueta) | 0,3226 |
| Free-run EOS (n=8) | 1,0 (8/8) |
| Free-run cierre de respuesta (n=8) | 1,0 (8/8) |
| Free-run orden estricto (n=8) | 0,5 (4/8) |
| Free-run EOS en CPT (n=8) | 0,125 (1/8) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,27M parametros ocupan unos 17 MB en pesos; el resto es overhead de activaciones y del runtime). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores; tambien en iGPU y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la arquitectura personalizada). No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual. vLLM y TGI no estan verificados para esta arquitectura custom.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la generacion en GPU consumer deberia ser de milisegundos por token, pero no se han publicado mediciones.

## Comparativa con modelos similares

No hay modelos comparables directos publicados con la misma combinacion de arquitectura MiniMind-3, escalado Net2Net y tamano de 4M. Como referencia de categoria (modelos de juguete para investigacion):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaferriereJC/minimind3-4m-v3 | 4,27M | no disponible | MIT | Hugging Face |
| LaferriereJC/minimind3-1m-v3 (origen Net2Net) | ~1M | no disponible | MIT | Hugging Face |
| Modelos MiniMind-3 de referencia (v6/v7) | variable | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad generativa muy baja: los ejemplos publicados muestran texto incoherente, repeticiones y salidas sin relacion con el prompt. No es apto para uso en produccion ni para tareas reales.
- Riesgo de alucinacion extremo: al no tener conocimiento factual aprendido (839M tokens de curriculum sintetico), cualquier afirmacion del modelo debe considerarse inventada.
- Formato inestable: el orden estricto de etiquetas solo se cumple en el 50% de las generaciones libres; los parsers de chat deben tolerar etiquetas desordenadas o ausentes.
- Longitud de contexto no documentada; no se debe asumir ninguna ventana concreta.
- Idiomas no declarados; el comportamiento multilingue es desconocido y probablemente deficiente.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias de ningun tipo.
- Requiere `trust_remote_code=True` por la arquitectura personalizada, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de cargarlo.
- Sin pesos cuantizados publicados; el despliegue en llama.cpp u Ollama requiere conversion manual y puede no ser compatible con la arquitectura custom.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaferriereJC/minimind3-4m-v3
- Modelo origen del escalado Net2Net: https://huggingface.co/LaferriereJC/minimind3-1m-v3
