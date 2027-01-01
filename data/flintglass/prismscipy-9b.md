# flintglass/PrismSciPy-9B

## Resumen

PrismSciPy-9B es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base Qwen/Qwen3.5-9B en computacion cientifica con SciPy 1.x: metodos numericos, procesado de senales, optimizacion, algebra lineal y estadistica. El adaptador se entrena sobre el corpus sintetico flintglass/PrismSciPy-Hard-Corpus y se distribuye bajo licencia Apache-2.0, con un tamano de repositorio de 0,3 GB (coherente con un adaptador LoRA, no con pesos completos).

La propuesta diferencial es la verificacion por ejecucion: cada modulo candidato se comprueba mediante AST (importaciones reales de scipy, sin llamadas de red ni prohibidas) y se ejecuta en subprocesos aislados con SciPy 1.15.3 contra pruebas numericas visibles y pruebas ocultas de invariantes y casos limite. Sobre 500 problemas, el adaptador mejora el Pass@1 en el conjunto oculto del 34,40% al 51,40% y reduce la longitud media de salida un 31,8% (de 813,9 a 555,1 tokens).

Es relevante para desarrolladores que necesitan un modelo pequeno (9B) que genere codigo SciPy correcto y conciso, con capacidad de ejecutarse en hardware de gama media, y para investigadores interesados en evaluacion de codigo cientifico con verificado por ejecucion. El adaptador se aplica sobre Qwen3.5-9B, por lo que la arquitectura y las caracteristicas de contexto e idiomas dependen del modelo base, cuyos detalles no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (modelo base de 9B; adaptador LoRA en repo de 0,3 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA con libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B mediante PEFT, orientado a generar codigo de SciPy 1.x. El dataset de entrenamiento es flintglass/PrismSciPy-Hard-Corpus, un corpus sintetico generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con SciPy 1.15.3. Cada solucion candidata pasa una comprobacion AST (importaciones reales de scipy, sin llamadas prohibidas ni de red) y se ejecuta en subprocesos aislados contra pruebas numericas visibles y pruebas ocultas de invariantes y casos limite que cubren optimize, linalg, sparse, signal, integrate, interpolate, stats, spatial, fft y ndimage.

La seleccion de checkpoint se realizo exclusivamente sobre el conjunto de validacion (best_epoch=2). No se informa de tecnicas de RLHF/DPO ni de detalle de la composicion de tokens del corpus. El resultado principal es una mejora de 17,00 puntos absolutos en Pass@1 sobre el conjunto oculto (34,40% a 51,40%) y una reduccion del 31,8% en tokens de salida, manteniendo una puntuacion de higiene (AST, sin llamadas prohibidas) del 96,0%.

## Capacidades

- Generacion de codigo Python para computacion cientifica con SciPy 1.x: optimize, linalg, sparse, signal, integrate, interpolate, stats, spatial, fft y ndimage.
- Resolucion de problemas numericos con verificacion por ejecucion (pruebas visibles y ocultas de invariantes y casos limite).
- Generacion concisa: la longitud media de salida se reduce un 31,8% respecto al modelo base sin perder precision en la tasa de acierto de los casos evaluados.
- Capacidad de adherencia a restricciones de higiene: el 96,0% de las salidas cumple las comprobaciones AST de importaciones y llamadas permitidas.
- Capacidades del modelo base (razonamiento, multilingue, tool calling, agentes) no estan documentadas en la informacion disponible; dependen de Qwen/Qwen3.5-9B.

## Casos de uso

- Generacion de scripts de procesado de senales: el adaptador produce codigo con scipy.signal (filtros, convolucion, espectrogramas) verificado contra pruebas numericas, adecuado para pipelines de analisis de audio o telemetria donde importa la exactitud numerica y no solo la sintaxis.
- Ajuste y optimizacion de modelos: codigo con scipy.optimize (minimos cuadrados, root finding, minimizacion) para calibrar modelos fisicos o financieros, con menor tasa de errores de API que el modelo base.
- Computo disperso en produccion: generacion de rutinas con scipy.sparse para matrices grandes en sistemas de recomendacion o grafos, con restriccion de no usar llamadas de red ni modulos prohibidos.
- Integracion numerica y resolucion de EDO: implementacion de scipy.integrate (solve_ivp, quadrature) para simulacion de sistemas dinamicos en cuadernos de investigacion y tests reproducibles.
- Analisis estadistico automatizado: generacion de pruebas y estimadores con scipy.stats para informes tecnicos y validacion de hipotesis en entornos de ciencia de datos.
- Asistente de codigo en un IDE para equipos cientificos: un modelo de 9B con adaptador LoRA puede desplegarse en estaciones de trabajo, ofreciendo sugerencias de SciPy mas fiables y breves que el base en un contexto de 555 tokens de salida frente a 814.
- Evaluacion de agentes de codigo: uso como modelo pequeno en conjuntos de pruebas de generacion de codigo verificado por ejecucion, donde el propio benchmark hard_test sirve de referencia reproducible.

## Benchmarks y rendimiento

Datos de la model card (n=500, misma base y mismo conjunto de prueba).

| Modelo | All-SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 69,40% | 99,4% | 81,8% | 69,4% | 703,0 |
| DeepSeek-V3.2 | 66,40% | 100,0% | 79,6% | 66,4% | 649,8 |
| GPT-OSS-120B | 64,60% | 98,6% | 74,6% | 64,6% | 850,4 |
| Qwen3.8-27B | 61,20% | 94,4% | 71,8% | 61,2% | 836,6 |
| Qwen3.6-35B-A3B | 58,60% | 98,2% | 72,8% | 58,6% | 913,4 |
| PrismSciPy-9B (9B Edge) | 51,40% | 96,0% | 65,8% | 51,4% | 555,1 |
| Qwen/Qwen3.5-9B (base) | 34,40% | 85,2% | 42,6% | 34,4% | 813,9 |

No se han publicado resultados en benchmarks externos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los datos anteriores corresponden a un benchmark sintetico elaborado por el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. En terminos generales, un modelo base de 9B en FP16 requiere en torno a 18-20 GB; el adaptador LoRA anade un sobrecoste minimo y puede fusionarse en los pesos base. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano de base, serian razonables GPU de 24 GB o superiores (L40S, A10, A100, H100) o configuraciones consumer de 24 GB como RTX 4090 con cuantizacion.
- Cabe en GPU consumer: previsiblemente en GPUs de 24 GB con cuantizacion de 8 o 4 bits; no confirmado en la model card.
- Opciones de despliegue: no indicadas. El formato (PEFT sobre safetensors) es compatible con bibliotecas de la familia Transformers/peft; para servidores de alto rendimiento habria que fusionar el adaptador y exportar a formatos como safetensors o GGUF, aspecto no documentado.
- Latencia y throughput: no disponibles. El unico dato indirecto es la reduccion del 31,8% en tokens de salida (555,1 frente a 813,9), que en igualdad de condiciones reduce coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (SciPy sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSciPy-9B | base 9B + LoRA | no disponible | 51,40% | Apache-2.0 | Hugging Face (flintglass) |
| Qwen/Qwen3.5-9B | 9B | no disponible | 34,40% | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos segun nombre) | no disponible | 58,60% | no disponible en la informacion | no disponible |
| GPT-OSS-120B | 120B (MoE) | no disponible | 64,60% | no disponible en la informacion | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 69,40% | no disponible en la informacion | no disponible |

La comparativa debe leerse con cautela: todos los modelos se evaluaron con el benchmark sintetico del autor y con problemas de SciPy verificados por ejecucion, no con benchmarks publicos estandarizados. PrismSciPy-9B se situa por debajo de modelos de 27-120B en precisión, pero supera al modelo base con 17 puntos de margen y genera salidas un 21% mas cortas que DeepSeek-V3.2 y un 34% mas cortas que GPT-OSS-120B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El autor no documenta sesgos de idioma, dominio o estilo.
- Riesgo de alucinacion: las comprobaciones AST y la ejecucion en vivo reducen errores de API y numericos, pero no garantizan correccion en problemas fuera del corpus; el 48,6% de los fallos en el benchmark oculto y el 34,2% en el visible indican que sigue cometiendo errores frecuentes.
- Limitaciones de idioma: los idiomas soportados no estan documentados; el corpus de entrenamiento es de codigo y pruebas numericas en Python, por lo que la calidad en prosa multilingue depende del modelo base y no esta verificada.
- Restricciones de licencia: Apache-2.0 para el adaptador; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia no detallada aqui y debe revisarse antes de uso comercial.
- Caveats de produccion: los benchmarks son auto-contenidos y sinteticos, y el propio autor pide interpretarlos junto a benchmarks externos de computacion cientifica. No hay informacion sobre contexto maximo, cuantizaciones soportadas ni latencia, datos criticos para dimensionar despliegues.
- Tamano del adaptador: al ser un LoRA, requiere cargar el modelo base de 9B en memoria; no es un modelo autonomo de 0,3 GB.
- Perfil bajo de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en produccion ni revisiones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSciPy-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSciPy-Hard-Corpus
- Repositorio del panel de benchmarks y resto de enlaces: no disponibles en la informacion proporcionada.
