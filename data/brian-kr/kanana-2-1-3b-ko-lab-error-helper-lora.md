# Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA

## Resumen

Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario Brian-kr sobre el modelo base kakaocorp/kanana-2-1.3b-instruct, desarrollado por Kakao. Su proposito es acotado y practico: asistir en coreano a principiantes que encuentran errores durante practicas de Python, Jupyter, Linux y llama.cpp, indicando que comprobar o ejecutar a continuacion. No es un modelo generalista, sino un especialista de dominio entrenado para responder con una estructura fija de tres lineas: causa, comprobacion y solucion.

El adaptador se apoya en un transformer decoder-only de 1.300 millones de parametros (Kanana-2-1.3B-Instruct) y anade 7,86 millones de parametros entrenables mediante LoRA sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. El entrenamiento se realizo en BF16 sobre una NVIDIA L40 en RunPod, con 4 epocas y 52 pasos, y un consumo maximo de memoria GPU de 5,51 GiB asignada por PyTorch.

Su relevancia actual es doble: por un lado, demuestra un flujo de trabajo reproducible de ajuste fino de bajo coste sobre un modelo coreano abierto; por otro, documenta de forma inusualmente honesta un fenomeno de sensibilidad al formato de entrada (saltos de linea frente a espacios) que altera las respuestas, y que motivo un reentrenamiento completo con preguntas de una sola linea. La licencia aplicable es la Kanana Open License Agreement, con restricciones de uso y condiciones de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kanana-2-1.3B-Instruct) + adaptador LoRA |
| Parametros totales | 1.300 millones (modelo base); 7,86 millones entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso maximo 512 tokens) |
| Tipos de cuantizacion | no disponible (adaptador publicado en safetensors; el modelo base admite las cuantizaciones habituales de Transformers, sin datos publicados) |
| Idiomas soportados | coreano (ko) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Kanana-2-1.3B-Instruct (revision `bf4786aa2a1908adce942d53976270132732f720`), un transformer decoder-only de 1.300 millones de parametros de Kakao. El ajuste fino emplea LoRA con rango 16, alpha 32 durante el entrenamiento y alpha 16 en inferencia, learning rate 0,0002, longitud maxima de 512 tokens y semilla 71. Las matrices adaptadoras se insertan en `q_proj`, `k_proj`, `v_proj` y `o_proj`. La perdida se calcula unicamente sobre los tokens de respuesta, y el entrenamiento consta de 4 epocas y 52 pasos en BF16 sobre una NVIDIA L40, con 23,2 segundos de tiempo de entrenamiento y 5,51 GiB de memoria GPU maxima.

Los datos son 80 escenarios sinteticos de error construidos manualmente. Para el entrenamiento se usan 40 escenarios con cinco variantes de formulacion cada uno, generando 200 filas; validacion y test emplean 20 escenarios independientes cada uno. Los temas cubren rutas, entornos virtuales y dependencias, disco y cache, carga de modelos y estado de servidores. Todas las preguntas de los tres conjuntos (240 en total) se reformularon a una sola linea tras detectar que la version original contenia saltos de linea y que ese detalle cambiaba las respuestas en 11 de 20 casos del test. El modelo se entreno con formato de respuesta fijo de tres lineas.

## Capacidades

- Generacion de texto en coreano con registro formal (존댓말) y respuestas breves de tres lineas: causa, comprobacion y solucion.
- Diagnostico de errores en practicas de Python, Jupyter, Linux y llama.cpp: rutas incorrectas, entornos virtuales, dependencias, disco y cache, carga de modelos y estado de servidores.
- Peticion de informacion adicional cuando los datos del enunciado no bastan para identificar la causa, en lugar de inventar una solucion.
- Instruccion explicita de no asumir entornos ni opciones de comando no verificados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de un unico turno de diagnostico.
- Capacidades multilingues: solo coreano.
- Capacidades especiales: ninguna adicional (sin vision, audio ni modo de razonamiento extendido).

## Casos de uso

- Asistente de soporte para alumnos en cursos de Python y ciencia de datos: el adaptador responde a errores tipicos de entorno (por ejemplo, ejecutar un binario desde el directorio raiz) con la secuencia causa-comprobacion-solucion, adecuada para un chat de ayuda en un LMS.
- Ayuda integrada en terminal o bot de laboratorio: al recibir una pregunta de una sola linea con el mensaje de error y la ruta implicada, devuelve comandos concretos de verificacion; el modelo fue reentrenado especificamente para este formato de entrada.
- Resolucion de problemas de llama.cpp: diagnostico de fallos de carga de modelos, rutas de ejecutables y estado del servidor, con sugerencias de comprobacion como ejecutar `--version` o `pwd`.
- Soporte en entornos Jupyter: identificacion de problemas de kernel, dependencias y entornos virtuales, guiando al usuario sobre que comprobar antes de reinstalar paquetes.
- Base para un sistema de triaje de incidencias docentes: clasificacion y primera respuesta automatica a errores recurrentes de estudiantes, con derivacion a un humano cuando falta informacion.
- Prototipo de asistente interno para equipos noveles de infraestructura: respuestas acotadas y verificables sobre disco, cache y estado de servicios, utiles como primera linea antes de escalar a soporte tecnico.
- Experimentacion y docencia sobre fine-tuning: el repositorio sirve como ejemplo reproducible de LoRA con PEFT, incluida la evaluacion de sensibilidad al formato de entrada.

## Benchmarks y rendimiento

Los unicos datos publicados son de conformidad de formato sobre 20 preguntas de test de una sola linea, con decodificacion greedy y maximo 160 tokens generados:

| Modelo | Conformidad con formato de tres lineas |
|---|---:|
| Kanana base (sin adaptador) | 0/20 |
| LoRA en su primera version publica | 20/20 |
| LoRA reentrenado con preguntas de una linea | 20/20 |

Datos adicionales de la evaluacion: entre la primera version del LoRA y la reentrenada, el texto de respuesta difirio en 11 de 20 casos. En la pregunta sobre `/health`, la primera version recomendaba `GET` (correcto) y la reentrenada recomendaba `POST` (incorrecto). Tambien se registro un fallo al no detectar una discrepancia de mayusculas y minusculas en un nombre de fichero. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La perdida en una pregunta de validacion de una linea fue 2,086.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GB en BF16 solo para los pesos del modelo base de 1.300 millones de parametros; el adaptador anade unos 16 MB en BF16. Con cache KV y overhead del runtime, el consumo practico se situa en torno a 4-6 GB en BF16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16; el entrenamiento se realizo en una NVIDIA L40. Para cuantizacion de 4 bits basta con GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits es viable en GPUs de 6-8 GB.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor), vLLM y TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama mediante conversion a GGUF del modelo fusionado. El autor advierte que con Transformers 5.27.0 y cache de generacion activada se observaron tokens repetidos, por lo que su evaluacion se ejecuto con `use_cache=False`.
- Latencia y throughput: no disponibles; solo se publica el tiempo de entrenamiento (23,2 s para 52 pasos en L40).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA | 1,3B + 7,86M LoRA | no disponible | Diagnostico de errores en coreano, salida de tres lineas | Kanana Open License | Hugging Face, 31 descargas |
| kakaocorp/kanana-2-1.3b-instruct (base) | 1,3B | no disponible | Instruccion general en coreano | Kanana Open License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instruccion general multilingue | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Instruccion general multilingue | Llama 3.2 Community License | Hugging Face |

La comparacion con alternativas generalistas es desigual: el adaptador esta especializado en una tarea estrecha y en un solo idioma, mientras que los modelos citados ofrecen cobertura multilingue y contextos mucho mayores, a costa de no seguir el formato de diagnostico sin ejemplos. No se dispone de datos de rendimiento comparables en tareas estandar.

## Limitaciones y advertencias

- Ambito muy restringido: solo cubre errores de practicas de Python, Jupyter, Linux y llama.cpp en coreano; fuera de ese dominio su utilidad es marginal.
- Sensibilidad al formato de entrada documentada por el autor: la presencia de saltos de linea frente a espacios en la pregunta altera la respuesta; el reentrenamiento mitiga el problema para entradas de una linea, pero no lo elimina en general.
- Errores factuales observados: recomendacion de `POST` en lugar de `GET` para `/health` y fallo al detectar diferencias de mayusculas en nombres de fichero.
- Riesgo de alucinacion en comandos y rutas: el modelo puede generar opciones o rutas no verificadas; el autor recomienda comprobarlas en el entorno real.
- Dependencia de versiones: los resultados de los comandos sugeridos pueden variar segun sistema operativo y versiones de librerias.
- Problema de generacion con Transformers 5.27.0 y cache activada (tokens repetidos); requiere `use_cache=False` o validacion en la version concreta del runtime.
- Idiomas: solo coreano; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia: Kanana Open License Agreement con restricciones de uso (seccion 2.2) y condiciones de redistribucion (seccion 3); es imprescindible revisar el texto antes de un uso comercial.
- Datos de entrenamiento sinteticos y de volumen reducido (40 escenarios de entrenamiento), lo que limita la cobertura de casos reales.
- Sin resultados publicados en benchmarks estandar, por lo que no es posible comparar su calidad general con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA
- Primera version publica del adaptador: https://huggingface.co/Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA/tree/df7417894698e9f6bdfc5a8dbb8a1a152b48e5f5
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct/tree/bf4786aa2a1908adce942d53976270132732f720
- Configuracion y agregacion de la evaluacion: evaluation.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso de copyright de Kakao: NOTICE (en el repositorio del modelo)
