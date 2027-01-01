# flintglass/PrismSciPy-4B

## Resumen

`flintglass/PrismSciPy-4B` (Wave 67) es un adaptador LoRA PEFT entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, especializado en computación científica y métodos numéricos con la biblioteca SciPy 1.x. Lo desarrolla el autor `flintglass` y se distribuye con licencia Apache-2.0. Resuelve un problema concreto: la generacion de codigo Python cientificamente correcto que importe y ejecute funciones reales de SciPy (`optimize`, `linalg`, `sparse`, `signal`, `integrate`, `interpolate`, `stats`, `spatial`, `fft`, `ndimage`) sin llamadas a red ni imports prohibidos.

El adaptador se entrena sobre `flintglass/PrismSciPy-Hard-Corpus`, un corpus sintetico en el que cada modulo candidato se valida por AST y se ejecuta en subprocesos aislados con SciPy 1.15.3 frente a pruebas numericas visibles y pruebas invariantes ocultas. Segun la model card, el Pass@1 agregado en todas las areas de SciPy sube del 27,40 % en el modelo base al 44,40 % tras el ajuste fino, con una reduccion del 24,5 % en tokens de salida medios (de 749,8 a 566,1).

Su relevancia ahora radica en que demuestra que un adaptador LoRA de bajo coste (el repositorio ocupa 0,2 GB) puede especializar un modelo de 4B en una tarea tecnica verificada por ejecucion, alcanzando un 44,40 % de Pass@1 en un dominio donde el base rinde mucho peor, aunque queda lejos de modelos frontera de 27B-120B que superan el 58-69 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (modelo base de 4B; tamano del repositorio 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de libreria `peft` cargado sobre `Qwen/Qwen3.5-4B`, por lo que hereda la arquitectura transformer y el tokenizador del modelo base; la model card no detalla rangos LoRA, modulos objetivo ni hiperparametros de entrenamiento, por lo que esos datos quedan como no disponibles. Se entrenó exclusivamente sobre `flintglass/PrismSciPy-Hard-Corpus`, un corpus sintetico generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado en vivo con SciPy 1.15.3.

La innovacion tecnica destacable es el pipeline de verificacion por ejecucion: cada modulo candidato se comprueba con analisis AST (imports reales de SciPy, cero llamadas a red o prohibidas) y se ejecuta en subprocesos aislados frente a pruebas numericas visibles y pruebas invariantes y de casos limite ocultas en diez submodulos de SciPy. La seleccion de checkpoint se hace estrictamente sobre validacion (`best_epoch=2`). La model card no indica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de codigo Python para computacion cientifica con SciPy 1.x en los submodulos `optimize`, `linalg`, `sparse`, `signal`, `integrate`, `interpolate`, `stats`, `spatial`, `fft` y `ndimage`.
- Resolucion de problemas numericos con casos limite e invariantes ocultas, orientado a correccion por ejecucion.
- Higiene de codigo: la model card reporta un 95,6 % de higiene (imports reales de SciPy, sin llamadas a red ni prohibidas).
- Reduccion de verbosidad: genera respuestas mas cortas que el base (566,1 frente a 749,8 tokens de salida medios).
- Capacidades generales del modelo base `Qwen/Qwen3.5-4B` (razonamiento, codigo general, multilingue) no documentadas en la model card; no disponibles.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo cientifico en notebooks: el adaptador genera codigo que importa funciones reales de SciPy para ajustes, integraciones o transformadas, evitando errores tipicos del modelo base (38,8 % de Pass@1 visible frente al 55,8 % del adaptador).
- Automatizacion de pipelines de analisis de senales: para tareas de `scipy.signal` (filtros, espectrogramas, deteccion de picos) el adaptador produce snippets verificables por ejecucion, reduciendo el tiempo de depuracion.
- Generacion de pruebas numericas y validaciones: dado un problema de optimizacion o algebra lineal, el modelo puede proponer codigo con aserciones de invariantes, util en entornos de evaluacion automatica.
- Prototipado en entornos con pocos recursos: con un modelo base de 4B y un adaptador de 0,2 GB puede desplegarse en GPU consumer o incluso CPU para asistencia offline de codigo cientifico.
- Educacion y formacion en metodos numericos: explicaciones y ejemplos ejecutables de `scipy.optimize` o `scipy.integrate` para docentes y estudiantes.
- Refactorizacion de scripts legacy de NumPy/SciPy: el modelo tiende a introducir imports validos y eliminar llamadas inseguras, util en procesos de limpieza de codigo heredado.
- Evaluacion comparativa de modelos especializados: util como referencia de bajo coste frente a modelos frontera en benchmarks sinteticos de SciPy (44,40 % frente a 69,40 % de Gemma-4-31B-IT).

## Benchmarks y rendimiento

Resultados de la model card sobre `PrismSciPy-Hard-Corpus` `hard_test` (`n=500`, comparacion identica entre modelo base y adaptado):

| Modelo | All-SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 69,40 % | 99,4 % | 81,8 % | 69,4 % | 703,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 66,40 % | 100,0 % | 79,6 % | 66,4 % | 649,8 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 64,60 % | 98,6 % | 74,6 % | 64,6 % | 850,4 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 61,20 % | 94,4 % | 71,8 % | 61,2 % | 836,6 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 58,60 % | 98,2 % | 72,8 % | 58,6 % | 913,4 |
| **`flintglass/PrismSciPy-4B` (4B Edge)** | **44,40 %** | 95,6 % | 55,8 % | 44,4 % | 566,1 |
| Identical Base (`Qwen/Qwen3.5-4B`) | 27,40 % | 88,6 % | 38,8 % | 27,4 % | 749,8 |

Mejora del adaptador frente a su base: +17,00 puntos en All-SciPy Pass@1, y reduccion del 24,5 % en tokens de salida medios. No se publican resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible; la propia model card advierte de que son benchmarks sinteticos autocontenidos y recomienda interpretarlos junto a benchmarks externos de computacion cientifica.

## Requisitos de hardware

- Modelo base de 4B con adaptador LoRA de 0,2 GB: cabe holgadamente en GPUs consumer de 8 GB en cuantizacion de 4-8 bits (VRAM estimada del orden de 3 a 5 GB para el base en 4 bits, mas el adaptador; dato no publicado en la model card).
- GPU recomendadas: no hay recomendaciones publicadas; para el modelo base de 4B serian adecuadas RTX 3060/4060/4090, L4, A10G o A100 para despliegue con vLLM.
- Preferencias de despliegue: PEFT (carga del adaptador sobre el base), vLLM con soporte de LoRA, TGI o llama.cpp/Ollama tras fusionar y convertir el adaptador. La model card no documenta ninguna de estas opciones.
- Latencia y throughput: no disponibles; solo se reporta la longitud media de salida (566,1 tokens) en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SciPy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismSciPy-4B` | 4B + adaptador LoRA (0,2 GB) | no disponible | 44,40 % | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | 4B | no disponible | 27,40 % | no disponible en la informacion | Hugging Face |
| `Qwen3.6-35B-A3B` | 35B (MoE, 3B activos segun nombre) | no disponible | 58,60 % | no disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | no disponible | 61,20 % | no disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 66,40 % | no disponible en la informacion | Hugging Face |
| `GPT-OSS-120B` | 120B | no disponible | 64,60 % | no disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B | no disponible | 69,40 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El rendimiento (44,40 % de Pass@1) es notablemente inferior a modelos frontera de 27B-120B (58-69 %) en el propio benchmark del autor.
- La evaluacion es sintetica y autocontenida; la model card advierte explicitamente de que los resultados deben interpretarse junto a benchmarks externos de computacion cientifica y no garantizan generalizacion en problemas reales.
- Idoneidad de idiomas no documentada; el adaptador esta orientado a codigo, no se garantiza calidad conversacional multilingue.
- Riesgo de alucinacion en APIs de SciPy o parametros de funciones que no aparecen en el corpus; la validacion por ejecucion reduce pero no elimina este riesgo.
- La higiene reportada (95,6 %) implica que aproximadamente 1 de cada 20 generaciones podria no cumplir las reglas de imports o llamadas prohibidas, por lo que se recomienda validar el codigo generado en produccion.
- Sin datos publicados de cuantizacion, contexto ni requisitos de hardware; conviene verificar el modelo base antes de desplegar.
- Descargas y likes nulos en el momento de la consulta; el modelo es reciente (creado el 2027-01-01) y no cuenta aun con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSciPy-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSciPy-Hard-Corpus
