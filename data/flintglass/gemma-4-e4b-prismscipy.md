# flintglass/Gemma-4-E4B-PrismSciPy

## Resumen

`flintglass/Gemma-4-E4B-PrismSciPy` es un adaptador LoRA (PEFT) publicado por el usuario flintglass que especializa el modelo base `google/gemma-4-e4b-it` en computacion cientifica y metodos numericos con SciPy 1.x. Se entrenó sobre el corpus sintetico `flintglass/PrismSciPy-Hard-Corpus`, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado en ejecucion con SciPy 1.15.3.

El adaptador cubre modulos como `optimize`, `linalg`, `sparse`, `signal`, `integrate`, `interpolate`, `stats`, `spatial`, `fft` y `ndimage`, con validacion AST (imports reales de SciPy, sin llamadas de red ni prohibidas) y ejecucion aislada frente a tests visibles y ocultos de invariantes y casos limite. Segun la model card, el Pass@1 agregado en SciPy pasa del 27,00 % en el modelo base al 47,80 % con el adaptador (+20,80 puntos), mientras que la longitud media de salida baja de 1117,3 a 586,1 tokens.

Su relevancia radica en que demuestra una mejora sustancial de un modelo de borde (E4B) en tareas de codigo numerico verificable con un adaptador ligero (repo de 0,3 GB) y licencia Apache-2.0, sin recurrir a modelos de decenas de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `google/gemma-4-e4b-it` |
| Parametros totales | no disponible (adaptador de 0,3 GB; base E4B de google) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |
| Modelo base | google/gemma-4-e4b-it |
| Dataset de entrenamiento | flintglass/PrismSciPy-Hard-Corpus |
| Libreria | peft |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (PEFT) que se aplica sobre `google/gemma-4-e4b-it`. No se publican detalles sobre el rango del adaptador, el numero de modulos adaptados ni los hiperparametros de entrenamiento. La seleccion de checkpoint fue estricta sobre validacion (`best_epoch=2`), segun la model card.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismSciPy-Hard-Corpus`, un corpus sintetico de problemas de computacion numerica generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y validado en ejecucion con SciPy 1.15.3. Cada candidato generado es revisado por AST (imports reales de `scipy`, ausencia de llamadas de red o prohibidas) y ejecutado en subprocesos aislados frente a tests numericos visibles y tests ocultos de invariantes y casos limite. La model card indica que el procedimiento de datos y verificacion es "execution-verified".

## Capacidades

- Generacion de codigo Python especializado en SciPy 1.x: `optimize`, `linalg`, `sparse`, `signal`, `integrate`, `interpolate`, `stats`, `spatial`, `fft` y `ndimage`.
- Resolucion de problemas numericos con validacion en ejecucion.
- Reduccion significativa de la longitud de salida (586,1 frente a 1117,3 tokens de media), lo que sugiere respuestas mas concisas y directas.
- Soporte del modelo base subyacente (generacion de texto, conversacional); no se documenta de forma explicita en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial declarada: checklist de salida verificable (AST + ejecucion en subproceso aislado con SciPy 1.15.3, tests visibles y ocultos).

## Casos de uso

- Asistente de generacion de codigo para pipelines de analisis de senal: el adaptador produce funciones de `scipy.signal` (filtros, ventanas, espectrogramas) verificables con tests numericos, y su menor longitud de salida (586,1 tokens medios) reduce coste de generacion en produccion.
- Resolucion de problemas de optimizacion numerica: el modelo es adecuado para traducir enunciados de minimizacion no lineal, ajuste de curvas o programacion cuadratica a llamadas de `scipy.optimize` con criterios de parada y restricciones explicitas.
- Algebra lineal y calculo matricial: dado que el entrenamiento cubre `linalg` y `sparse`, puede usarse para generar codigo de descomposiciones (LU, QR, SVD, Cholesky) y operaciones con matrices dispersas en entornos cientificos.
- Estadistica aplicada y bioestadistica: el modulo `stats` permite traducir descripciones de contrastes e intervalos de confianza a codigo reproducible, con verificacion sobre tests ocultos de invariantes.
- Procesado de imagenes cientificas: la cobertura de `ndimage` y `interpolate` habilita tareas de filtrado, morfologia y remuestreo en flujos de microscopia o teledeteccion.
- Entornos educativos de metodos numericos: el adaptador es util como generador de soluciones y ejercicios con correccion automatica ejecutable, al estar validado contra tests visibles y ocultos.
- Integracion de bajo coste en aplicaciones de borde: con un repo de 0,3 GB sobre un modelo E4B, es viable desplegarlo en hardware modesto frente a alternativas de 27-35B que obtienen mejores puntuaciones pero requieren mucha mas VRAM.

## Benchmarks y rendimiento

Datos de la model card sobre `hard_test` (n=500), comparacion entre modelo base y adaptador:

| Metrica | Base (`google/gemma-4-e4b-it`) | `Gemma-4-E4B-PrismSciPy` | Diferencia |
|---|---:|---:|---:|
| All-SciPy Pass@1 (visibles + ocultas) | 27,00 % | 47,80 % | +20,80 pts |
| Visible pass rate | 46,4 % | 61,4 % | +15,0 pts |
| Hidden pass rate | 37,0 % | 48,2 % | +11,2 pts |
| Hygiene | 58,6 % | 92,6 % | +34,0 pts |
| Tokens medios de salida | 1117,3 | 586,1 | -47,5 % |

Comparativa publicada en la model card:

| Modelo | All-SciPy Pass@1 | Hygiene | Visible pass | Hidden pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 69,40 % | 99,4 % | 81,8 % | 69,4 % | 703,0 |
| DeepSeek-V3.2 | 66,40 % | 100,0 % | 79,6 % | 66,4 % | 649,8 |
| GPT-OSS-120B | 64,60 % | 98,6 % | 74,6 % | 64,6 % | 850,4 |
| Qwen3.8-27B | 61,20 % | 94,4 % | 71,8 % | 61,2 % | 836,6 |
| Qwen3.6-35B-A3B | 58,60 % | 98,2 % | 72,8 % | 58,6 % | 913,4 |
| `Gemma-4-E4B-PrismSciPy` | 47,80 % | 92,6 % | 61,4 % | 48,2 % | 586,1 |
| `google/gemma-4-e4b-it` (base) | 27,00 % | 58,6 % | 46,4 % | 37,0 % | 1117,3 |

Nota de la model card: los benchmarks son autocontenidos y sinteticos, verificados en SciPy en vivo; deben interpretarse junto a benchmarks externos de computacion cientifica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0,3 GB y debe cargarse junto al modelo base `google/gemma-4-e4b-it`.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (al ser E4B, es esperable que quepa, pero no hay datos oficiales para afirmarlo).
- Opciones de despliegue: la libreria declarada es `peft`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | All-SciPy Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `Gemma-4-E4B-PrismSciPy` | adaptador sobre E4B (0,3 GB) | 47,80 % | Apache-2.0 | Hugging Face (PEFT) |
| `google/gemma-4-e4b-it` | E4B | 27,00 % | no disponible en la informacion | Hugging Face |
| `google/gemma-4-31b-it` | 31B | 69,40 % | no disponible en la informacion | Hugging Face |
| `deepseek/deepseek-v3.2` | no disponible | 66,40 % | no disponible en la informacion | Hugging Face |
| `openai/gpt-oss-120b` | 120B | 64,60 % | no disponible en la informacion | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de contexto, parametros activos ni detalles de licencia del resto de modelos.

## Limitaciones y advertencias

- Sesgos: no documentados; el entrenamiento es sintetico y centrado en SciPy, por lo que el modelo puede degradar en tareas fuera de ese dominio.
- Alucinacion: el corpus es generado por profesores y verificado en ejecucion, pero el adaptador no garantiza la correccion de codigo fuera de los patrones vistos; los tests ocultos muestran un 48,2 % de acierto, es decir, mas de la mitad de los casos ocultos fallan.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no se publican en la informacion proporcionada.
- Licencia: Apache-2.0 tanto del adaptador como del dataset; el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse antes de uso comercial.
- Evaluacion autocontenida: la model card advierte de que los benchmarks son sinteticos; los 47,80 puntos no son directamente comparables con evaluaciones externas de computacion cientifica.
- Uso en produccion: el checkpoint seleccionado corresponde a `best_epoch=2` sobre validacion; no hay informacion sobre calibracion, robustez a entradas mal formadas ni sobre seguridad del modelo base.
- Higiene del 92,6 % implica que aproximadamente un 7,4 % de las salidas no supera las comprobaciones AST o restricciones de red/prohibiciones.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSciPy
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset: https://huggingface.co/datasets/flintglass/PrismSciPy-Hard-Corpus
- Profesor 1: https://huggingface.co/google/gemma-4-26b-a4b-it
- Profesor 2: https://huggingface.co/openai/gpt-oss-120b
- Referencia a `deepseek/deepseek-v3.2`: https://huggingface.co/deepseek/deepseek-v3.2
- Referencia a `qwen/qwen3.8-27b`: https://huggingface.co/qwen/qwen3.8-27b
- Referencia a `qwen/qwen3.6-35b-a3b`: https://huggingface.co/qwen/qwen3.6-35b-a3b
- Repositorio, paper o demo adicionales: no disponibles
