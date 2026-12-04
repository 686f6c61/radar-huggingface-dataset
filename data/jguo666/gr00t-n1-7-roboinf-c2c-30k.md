# JGuo666/GR00T-N1.7-RoboInF-C2C-30K

## Resumen

GR00T-N1.7-RoboInF-C2C-30K es un checkpoint de inferencia derivado de NVIDIA GR00T-N1.7-3B, el modelo fundacional de NVIDIA para robótica humanoide (familia GR00T N1, vision-language-action). Lo publica el usuario JGuo666 como un fine-tune orientado a las tareas simuladas de RoboInF, un entorno de evaluación de políticas robóticas del laboratorio SJTU-DeepVisionLab. El modelo consume imágenes RGB de cabeza y muñeca, estado articular y de pinza de doble brazo, e instrucción de tarea, y emite chunks de 40 objetivos absolutos de 14 dimensiones (juntas y pinzas).

El interés de esta ficha no está en un uso general de lenguaje, sino en la evaluación reproducible de políticas VLA en simulación: el autor documenta una comparación pareada entre dos rutas de ejecución (RoboScope Kit y `roboinf run`) con 160 rollouts, 80 pares coincidentes y resultados idénticos en acciones ejecutadas y éxito de tarea. Es un artefacto de investigación, no un modelo de propósito general.

El checkpoint tiene 3.144.016.000 parámetros en formato safetensors (repo de 6,9 GB), se distribuye bajo NVIDIA Open Model License y depende de la configuración de `nvidia/Cosmos-Reason2-2B` como backbone, cuya licencia puede requerir un acuerdo separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7; backbone Cosmos-Reason2-2B |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles (entrada de instrucción en lenguaje natural, idioma no especificado) |
| Licencia | nvidia-open-model-license (license: other) |
| Formato de pesos | safetensors (dos shards, con SHA256SUMS) |

Datos adicionales: modelo base `nvidia/GR00T-N1.7-3B` en la revisión `373d34e2723d928870157d07dc216a19a624b5bb`; dataset de fine-tune `JGuo666/RoboInF-4K`; 30.000 updates con batch de 64; salida de 40 pasos de acción de 14 dimensiones; entradas de imagen de cabeza y muñeca más estado de juntas y pinzas.

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre el backbone `nvidia/Cosmos-Reason2-2B`, que actúa como torre de razonamiento visión-lenguaje, y una cabeza de política que decodifica acciones. La política recibe observaciones multimodales (RGB de cabeza y muñeca), estado propioceptivo de doble brazo (juntas y pinzas) y la instrucción de tarea original, y genera un chunk de 40 objetivos absolutos de 14 dimensiones. No se detalla en la información disponible la composición exacta del dataset de entrenamiento más allá de `JGuo666/RoboInF-4K`, ni si hubo RLHF, DPO u otras fases de alineamiento.

El fine-tune se realizó durante 30.000 updates con batch de 64 sobre tareas simuladas de RoboInF. El checkpoint es explícitamente de inferencia: no incluye estado del optimizador ni tokenizer upstream. La integración se valida con Isaac-GR00T en la revisión `708617f` y con las instrucciones de política de RoboInF en `fd4b824`. La evaluación reportada compara dos rutas de ejecución sobre ocho tareas en simulación clara y aleatorizada, con cuatro casos distintos por tarea y una repetición del primer caso, totalizando 160 rollouts y 80 pares nativo/Kit.

## Capacidades

- Control robótico de doble brazo en simulación: genera trayectorias de 40 pasos con 14 dimensiones de juntas y pinzas a partir de observaciones visuales y propioceptivas.
- Seguimiento de instrucciones de tarea en lenguaje natural como condicionamiento de la política.
- Fusión de percepción multimodal: imágenes RGB de cabeza y muñeca combinadas con estado articular.
- Ejecución determinista y reproducible: el autor reporta coincidencia exacta entre dos rutas de inferencia en acciones ejecutadas, éxito de tarea y éxito conjunto.
- Integración con el ecosistema Isaac-GR00T y RoboInF para servir la política en entornos CUDA.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito más allá del backbone Cosmos.

## Casos de uso

- Evaluación reproducible de políticas VLA: usar el checkpoint como referencia fija para comparar implementaciones de servidores de inferencia (RoboScope Kit frente a `roboinf run`) y verificar que las acciones decodificadas coinciden bit a bit.
- Investigación en manipulación bimanual simulada: probar el modelo en las ocho tareas de RoboInF en dominio claro y aleatorizado para estudiar robustez ante perturbaciones.
- Línea base para fine-tuning posterior: al ser un checkpoint de 3B parámetros con receta de 30K updates y batch 64, sirve como punto de partida para adaptar la política a nuevos conjuntos de tareas.
- Validación de pipelines de simulación a realidad: el modelo consume observaciones estándar (RGB más estado articular) y produce objetivos absolutos, lo que facilita integrarlo en bucles de control en simuladores compatibles.
- Depuración de integraciones: los hashes SHA-256 de los shards y el informe pareado permiten auditar que una instalación reproduce exactamente los resultados publicados.
- Docencia y reproducción de experimentos: el repositorio incluye comandos de servido (`examples/groot/serve.py`) y verificación de integridad, lo que reduce la barrera para replicar el estudio.

## Benchmarks y rendimiento

Los únicos resultados publicados son los del informe de integración pareada sobre la muestra congelada, no puntuaciones del benchmark completo de 861 casos.

| Dominio | Casos distintos por ruta | Éxito de tarea (TR) | Éxito conjunto (JR) |
|---|---:|---:|---:|
| Claro (`test`) | 32 | 8/32 | 3/32 |
| Aleatorizado (`test_random`) | 32 | 7/32 | 6/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es esperable al tratarse de un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.144 millones de parámetros en safetensors, los pesos ocupan aproximadamente 6,3 GB en precisión de 16 bits.
- GPU recomendadas: el autor indica un entorno CUDA; no se especifican modelos concretos. Por tamaño, una GPU con 16 GB o más debería alojar los pesos, aunque el backbone Cosmos-Reason2-2B y los buffers de inferencia añaden consumo no cuantificado.
- GPU de consumo: no confirmado; el checkpoint no incluye versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que no hay ruta documentada para GPUs de consumo.
- Opciones de despliegue: Isaac-GR00T en la revisión `708617f`, con el script `examples/groot/serve.py`; instrucciones de política de RoboInF. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-RoboInF-C2C-30K (este) | 3.144 M | no disponible | Política VLA bimanual en RoboInF | nvidia-open-model-license | Hugging Face, 29 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3.000 M | no disponible | Política VLA generalista | nvidia-open-model-license | Hugging Face (NVIDIA) |
| nvidia/Cosmos-Reason2-2B (backbone) | ~2.000 M | no disponible | Razonamiento visión-lenguaje | requiere acuerdo separado según el autor | Hugging Face (NVIDIA) |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de inferencia: no incluye estado del optimizador ni tokenizer upstream, por lo que no es directamente reentrenable sin recuperar esos artefactos.
- Dependencia de `nvidia/Cosmos-Reason2-2B`: el acceso a esta dependencia puede requerir un acuerdo de licencia separado, lo que condiciona el despliegue.
- Los resultados publicados corresponden a una muestra congelada de 32 casos por dominio, no al benchmark completo de 861 casos; no deben interpretarse como puntuaciones oficiales.
- La carga de la configuración portable desde una descarga limpia no ha sido verificada de forma independiente según el propio autor.
- El éxito de tarea es bajo en la muestra reportada (8/32 en claro, 7/32 en aleatorizado), lo que limita su uso fuera de investigación.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de las ocho tareas de RoboInF; la generalización a otras tareas o entornos no está validada.
- Uso comercial sujeto a NVIDIA Open Model License; conviene revisar los términos y la atribución en LICENSE y NOTICE antes de cualquier despliegue productivo.
- La aceptación upstream en RoboScope Kit está pendiente (PR #217), por lo que la integración con herramientas de terceros puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JGuo666/GR00T-N1.7-RoboInF-C2C-30K
- Revisión con hashes verificados: https://huggingface.co/JGuo666/GR00T-N1.7-RoboInF-C2C-30K/tree/8ef7a7426ebdf97c4b1e732a67a9e26e0677fbcd
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de fine-tune: https://huggingface.co/datasets/JGuo666/RoboInF-4K
- Isaac-GR00T (revisión usada): https://github.com/NVIDIA/Isaac-GR00T/tree/708617f5716c63fc0a327391492ea2b91977ae90
- Instrucciones de política RoboInF: https://github.com/SJTU-DeepVisionLab/RoboInF/blob/fd4b824dd19ab5a8c1cf3f5a00a76578e0ce445e/docs/policies.md
- Informe de integración pareada: https://github.com/SJTU-DeepVisionLab/RoboInF/tree/fd4b824dd19ab5a8c1cf3f5a00a76578e0ce445e/reports/groot-kit-native-review
- PR de RoboScope Kit: https://github.com/MINT-SJTU/RoboScope-Kit/pull/217
