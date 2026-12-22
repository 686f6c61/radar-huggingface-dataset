# ANTRUhub/ANTRU-2-Pilot

## Resumen

ANTRU 2 Pilot v0.2 es un modelo de vision-lenguaje de aproximadamente 8.000 millones de parametros desarrollado por ANTRUhub, obtenido mediante un ajuste fino QLoRA de 4 bits sobre Qwen/Qwen3-VL-8B-Instruct. Su proposito es actuar como agente local de programacion capaz de seleccionar herramientas, escribir llamadas a funciones en formato correcto, editar codigo en repositorios y leer capturas de pantalla.

El modelo se distribuye en formato GGUF para su uso con llama.cpp, LM Studio y otras herramientas compatibles, lo que permite ejecutarlo en equipos locales. Esta orientado a servir de motor detras de aplicaciones de agente como OpenCode, priorizando la fiabilidad en la seleccion y formateo de llamadas a herramientas sobre la capacidad generalista.

Es relevante ahora porque demuestra un enfoque de ajuste incremental (v0.1, v0.2 y futuras versiones) entrenado exclusivamente con datos abiertos posteriores a la fecha de corte del modelo base, con filtrado por dificultad y deduplicacion, y publicado bajo licencia Apache-2.0. No obstante, es una version preliminar: la precision exacta de argumentos sigue siendo baja y la capacidad de clic en interfaces graficas no ha mejorado respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (Qwen3-VL-8B-Instruct) |
| Parametros totales | Aproximadamente 8.000 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 8.192 tokens) |
| Tipos de cuantizacion | GGUF; ajuste entrenado en QLoRA de 4 bits (el detalle de cuantizaciones GGUF publicadas no esta disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje denso de unos 8.000 millones de parametros, y se ajusta mediante QLoRA sobre la base cuantizada a 4 bits, con el codificador de vision congelado. Los hiperparametros declarados son rango de LoRA 32, alpha 32, dropout 0, tasa de aprendizaje 5e-5 con programacion coseno y 3% de calentamiento, tamano de lote 1 por dispositivo con 16 pasos de acumulacion de gradiente, longitud maxima de secuencia de 8.192 tokens, tamano maximo de imagen de 1280 x 800 pixeles, 1 epoca (92 pasos para v0.2) y perdida final de entrenamiento de 0,415. El entrenamiento se realizo en GPUs gratuitas de Kaggle, en dos sesiones reanudadas desde checkpoints, y el adaptador LoRA se fusiono tras el entrenamiento.

El entrenamiento es incremental: v0.2 se construye sobre v0.1 y conserva lo aprendido en la version anterior. Los datos provienen de cuatro fuentes abiertas: nvidia/Nemotron-SFT-OpenCode-v1 (CC-BY-4.0, 15,7M tokens retenidos), TIGER-Lab/SWE-Next-SFT-Trajectories (MIT, 4,7M), nvidia/SWE-Hero-openhands-trajectories (CC-BY-4.0, 17,7M) y vyokky/GUI-360 (MIT, 2,9M). El filtrado aplica deduplicacion exacta y casi duplicados mediante MinHash LSH con similitud 0,8, y un filtro de dificultad basado en la perdida del modelo base que descarta el 30% mas facil y el 2% mas dificil de cada fuente; los ejemplos de capturas de pantalla no se puntuan. La mezcla de v0.2 tomo 1.470 ejemplos, unos 10 millones de tokens, con un 30% de ejemplos de v0.1 reproducidos para evitar olvido.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3-VL-8B-Instruct.
- Comprension de imagenes: capturas de pantalla, disenos de interfaz y diagramas, con tamano maximo de 1280 x 800 pixeles durante el entrenamiento.
- Llamada a herramientas (tool calling): seleccion de herramienta correcta en el 49,0% de 49 turnos de agente reservados y llamada con formato valido en el 87,8%.
- Uso como agente en aplicaciones tipo OpenCode, incluyendo edicion de repositorios y recuperacion de errores (aprendido en v0.1).
- Correccion de codigo verificada por ejecucion (aprendida en v0.2).
- Acciones de interfaz grafica en Windows a partir de capturas, aunque con precision muy baja (4,0% de clics dentro del objetivo).
- Capacidad multilingue limitada: el modelo declara unicamente ingles.
- No se documentan modo de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Agente de programacion en editor: el modelo puede integrarse detras de OpenCode para elegir herramientas de edicion y ejecutar cambios en un repositorio, aprovechando que escribe llamadas con formato valido en casi 9 de cada 10 intentos.
- Correccion automatica de errores en pipelines de integracion continua: con los datos de SWE-Hero y SWE-Next, puede proponer parches verificados por ejecucion y recuperarse de fallos intermedios en tareas acotadas.
- Asistente de revision de codigo con contexto visual: al aceptar capturas de pantalla, puede analizar un error mostrado en una terminal o en un IDE junto con el texto del informe.
- Generacion de llamadas a funciones en aplicaciones propias: sirve como capa de enrutamiento de herramientas cuando el sistema tolera que los argumentos no sean exactos y valida el esquema antes de ejecutar.
- Analisis de disenos de interfaz y diagramas: puede describir o extraer informacion de imagenes de hasta 1280 x 800 pixeles, util para documentacion tecnica.
- Prototipado local sin conexion: al distribuirse en GGUF, permite probar flujos de agente en portatiles o estaciones sin GPU de datacenter, aunque con las limitaciones de precision descritas.
- Automatizacion de escritorio en fase experimental: solo como base de evaluacion, dado que la tasa de clic correcto es del 4,0% y no debe usarse en produccion para controlar interfaces.

## Benchmarks y rendimiento

Los resultados publicados corresponden a pruebas propias del autor sobre conjuntos reservados, no a benchmarks estandar como MMLU o HumanEval.

| Prueba | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.1 | ANTRU 2 Pilot v0.2 |
|---|---|---|---|
| Herramienta correcta elegida (49 turnos reservados) | 30,6% | 28,6% | 49,0% |
| Llamada a herramienta valida (formato correcto) | 38,8% | 67,3% | 87,8% |
| Argumentos de herramienta exactos | 2,7% | 6,0% | 7,1% |
| Clic GUI dentro del objetivo (100 capturas GUI-360 reservadas) | 6,0% | 5,0% | 4,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los conjuntos de prueba son pequenos (49 y 100 elementos), por lo que diferencias de pocos puntos pueden ser ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de unos 8.000 millones de parametros en GGUF, las cuantizaciones de 4 a 5 bits suelen requerir del orden de 5 a 6 GB, y las de 8 bits unos 8 a 9 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en GPUs de Kaggle, sin especificar modelo.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano, es plausible en GPUs de consumo con 8 GB o mas en cuantizacion de 4 bits, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp y LM Studio, segun la model card; tambien herramientas compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU 2 Pilot v0.2 | Aprox. 8B | No disponible (entrenamiento a 8.192) | Vision-lenguaje ajustado para agentes y tool calling | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-8B-Instruct (base) | Aprox. 8B | No disponible | Vision-lenguaje generalista | Apache-2.0 | Hugging Face |
| ANTRU 2 Pilot v0.1 | Aprox. 8B | No disponible | Version anterior del mismo ajuste | Apache-2.0 | No disponible como descarga independiente (integrada en v0.2) |

Frente a su modelo base, ANTRU 2 Pilot v0.2 mejora la seleccion de herramienta (49,0% frente a 30,6%) y el formato valido de llamada (87,8% frente a 38,8%), pero empeora ligeramente el clic en GUI (4,0% frente a 6,0%). No se dispone de datos para comparar con otros modelos de agentes de tamano similar.

## Limitaciones y advertencias

- Precision baja en argumentos exactos de herramientas: solo el 7,1% coincide exactamente con la referencia, por lo que conviene validar esquemas antes de ejecutar acciones.
- Capacidad de interfaz grafica practicamente nula: 4,0% de clics dentro del objetivo; el propio autor advierte que no debe confiarse en el modelo para hacer clic en pantallas.
- Version preliminar: v0.2 es una vista previa de una serie de lanzamientos planificados.
- Solo ingles: el modelo declara un unico idioma, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: no cuantificado por el autor; al ser un ajuste de un modelo de lenguaje, persiste el riesgo habitual de inventar llamadas o argumentos.
- Evaluacion limitada: los conjuntos de prueba tienen 49 y 100 elementos, con posible ruido en las diferencias.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tambien es Apache-2.0, por lo que no se anaden restricciones conocidas.
- Longitud de contexto operativa no documentada: solo se conoce el limite de 8.192 tokens usado durante el entrenamiento.
- Tamano maximo de imagen de 1280 x 800 pixeles en entrenamiento; imagenes mayores pueden degradar el rendimiento.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset nvidia/Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset TIGER-Lab/SWE-Next-SFT-Trajectories: https://huggingface.co/datasets/TIGER-Lab/SWE-Next-SFT-Trajectories
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset vyokky/GUI-360: https://huggingface.co/datasets/vyokky/GUI-360
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
