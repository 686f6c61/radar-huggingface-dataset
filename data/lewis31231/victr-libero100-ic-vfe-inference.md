# Lewis31231/victr-libero100-ic-vfe-inference

## Resumen

VICTR LIBERO-100 es un checkpoint de inferencia del estimador de funcion de valor en contexto (in-context value function estimator, VFE) del proyecto VICTR, publicado por el usuario Lewis31231 en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un componente auxiliar de un sistema de robotica: una red que estima el progreso de una tarea a partir de observaciones visuales y de estado proprioceptivo, utilizada por la politica VICTR para consultar el avance en linea durante el control de un brazo robotico.

El modelo combina dos backbones Gemma 3 (vision de 4B y lenguaje de 270M) para procesar dos camaras (`agentview_rgb` y `eye_in_hand_rgb`) junto con un estado conjunto/pinza de 9 dimensiones. Su salida es un valor discretizado en 201 bins sobre el intervalo [-1, 0], que se transforma en una estimacion de progreso en [0, 1]. Esta pensado para el benchmark LIBERO-100 con un reparto concreto de tareas (70/30) y de demostraciones de consulta/contexto (40/10).

El checkpoint corresponde a la Tabla III del articulo VICTR (arXiv:2611.08698) y se distribuye como un unico fichero `checkpoint_step_30000.pt` de aproximadamente 1,51 GB que contiene solo el estado del modelo, su configuracion y cuatro ajustes de ejecucion portables. Es relevante para quienes quieran reproducir la evaluacion del articulo sin reentrenar el estimador de valor, aunque requiere acceso propio a los modelos Gemma 3 y un entorno con CUDA y OpenGL/EGL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VFE multimodal con backbones Gemma 3 vision (4B) y Gemma 3 lenguaje (270M); salida de valor con 201 bins |
| Parametros totales | no disponible (depende de los backbones Gemma 3 referenciados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 520 frames con stride 5 y 104 slots de contexto anclados al final |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, `checkpoint_step_30000.pt` con `model_state`, `model_config` y `run_config`) |

## Arquitectura y entrenamiento

El VFE es un estimador de funcion de valor que consume dos flujos de camara (`agentview_rgb` y `eye_in_hand_rgb`) y un vector de estado conjunto/pinza de 9 dimensiones. Internamente emplea un backbone de vision Gemma 3 de 4B y un backbone de lenguaje Gemma 3 de 270M. La representacion temporal se construye con 104 slots de contexto anclados al final sobre una ventana de 520 frames con stride 5, lo que permite condicionar la estimacion en demostraciones de contexto. La cabeza de salida produce una distribucion sobre 201 bins en el intervalo [-1, 0], que se convierte en un progreso en [0, 1].

El checkpoint publicado corresponde al paso 30.000 de entrenamiento y contiene unicamente `model_state`, `model_config` y cuatro ajustes de ejecucion portables en `run_config`; los tensores son identicos bit a bit al checkpoint evaluado. Se han excluido el estado del optimizador, el estado del generador aleatorio, el progreso de entrenamiento, metadatos internos y rutas especificas de maquina. No se detallan en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el entrenamiento se enmarca en el benchmark LIBERO-100 con un reparto de tareas 70/30 y de demostraciones consulta/contexto 40/10.

## Capacidades

- Estimacion de progreso de tarea en robotica de manipulacion a partir de observaciones visuales y estado conjunto/pinza.
- Procesamiento multimodal con dos camaras simultaneas (`agentview_rgb`, `eye_in_hand_rgb`).
- Condicionamiento en contexto mediante 104 slots de contexto sobre una ventana de 520 frames.
- Salida de funcion de valor discretizada en 201 bins sobre [-1, 0], convertible a progreso en [0, 1].
- Integracion como componente de consulta en linea dentro de la politica VICTR.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes genericos ni multilingueismo; el modelo es especifico para control robotico.

## Casos de uso

- Reproduccion de la Tabla III de VICTR: cargar el checkpoint y ejecutar el pipeline de evaluacion del repositorio `ai4ce/VICTR` (rama `IC-VFE`) para verificar los resultados publicados en LIBERO-100.
- Estimacion de progreso en linea en tareas de manipulacion: el VFE consume las dos camaras y el estado del robot para producir un progreso en [0, 1] que la politica usa como senal de avance.
- Investigacion en aprendizaje por imitacion con contexto: permite estudiar como influye el numero y la seleccion de demostraciones de contexto (reparto 40/10) en la calidad de la estimacion de valor.
- Evaluacion comparativa de estimadores de valor: sirve como referencia fija (checkpoint congelado en el paso 30.000) frente a nuevas propuestas de VFE en el mismo benchmark.
- Desarrollo de sistemas de robotica que requieren senales densas de recompensa o progreso sin reentrenar el estimador.
- Analisis de robustez multimodal: al usar dos vistas, permite estudiar la contribucion de cada camara a la estimacion de progreso en tareas de LIBERO-100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint corresponde a la Tabla III del articulo VICTR (arXiv:2611.08698), pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa aproximadamente 1,51 GB, pero la inferencia requiere ademas cargar los backbones Gemma 3 (vision 4B y lenguaje 270M), lo que eleva el consumo muy por encima del tamano del checkpoint.
- GPU recomendadas: no disponible; la model card exige CUDA y recursos de GPU, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion mediante el codigo de evaluacion del repositorio `ai4ce/VICTR` (rama `IC-VFE`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: OpenGL/EGL, acceso autenticado a `google/gemma-3-4b-pt` y `google/gemma-3-270m`, y descarga de demostraciones LIBERO desde la fuente oficial. Las pruebas de regresion en CPU pasan, pero no se ha completado una reproduccion completa en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (estimadores de valor para robotica en LIBERO-100) ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; ademas, el uso depende de los terminos de los backbones Gemma 3, a los que hay que solicitar acceso por separado.
- El checkpoint solo contiene pesos de inferencia; no incluye estado del optimizador ni metadatos de entrenamiento, por lo que no sirve para reanudar el entrenamiento.
- La reproduccion completa en GPU no se ha verificado; solo hay pruebas de regresion en CPU.
- Requiere un entorno complejo (CUDA, OpenGL/EGL, dependencias fijadas por revision, descarga de demostraciones LIBERO) y acceso autenticado a modelos de Google.
- Especifico del benchmark LIBERO-100 y de un reparto concreto de tareas y demostraciones; su generalizacion a otros entornos o robots no esta documentada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un estimador de valor, los errores se manifestarian como estimaciones de progreso inexactas.
- Sin soporte multilingue ni capacidades de texto generales; no debe emplearse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-ic-vfe-inference
- Articulo VICTR: https://arxiv.org/abs/2611.08698
- Repositorio VICTR (rama `IC-VFE`): https://github.com/ai4ce/VICTR/tree/IC-VFE
- Guia de evaluacion LIBERO-100: https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
- Backbone de vision: https://huggingface.co/google/gemma-3-4b-pt
- Backbone de lenguaje: https://huggingface.co/google/gemma-3-270m
