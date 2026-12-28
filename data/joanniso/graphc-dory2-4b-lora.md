# JoannisO/GraphC-Dory2-4B-LoRA

## Resumen

GraphC-Dory2-4B-LoRA es un adaptador LoRA experimental publicado por el usuario JoannisO sobre el modelo base NVIDIA Nemotron Labs Dory2.0 4B en BF16, desarrollado por NVIDIA. Su proposito concreto es reescribir expresiones de enteros con signo de 64 bits unarios mediante GraphC, un formato de representacion intermedia orientado a grafos. No es un modelo generalista, sino un experimento de ajuste fino muy acotado a una tarea de compilacion.

El adaptador consta de 491.520 parametros en FP32 distribuidos en 24 matrices, aplicadas sobre las proyecciones de query y value de las capas de atencion completa 5, 12, 19, 26, 33 y 42 del modelo base. El entrenamiento consistio en ocho actualizaciones de AdamW con rango 8 y alpha 16 sobre cuatro demostraciones sinteticas verificadas por compilador.

Su relevancia actual es metodologica mas que practica: la evaluacion del propio autor muestra que el adaptador reproduce exactamente las mismas secuencias de tokens que el modelo base, sin ventaja medible. Es un caso util para estudiar protocolos de evaluacion de adaptadores sobre tareas de reescritura verificada por compilador y para entender los limites de un ajuste con muy pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer con capas recurrentes (Dory2.0 4B); atencion completa en capas 5, 12, 19, 26, 33 y 42 |
| Parametros totales | 491.520 parametros del adaptador (FP32, 24 matrices); el modelo base tiene 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en FP32; el base en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW 1.1 (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (`adapter.safetensors`), con layout de tensores personalizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base NVIDIA Nemotron Labs Dory2.0 4B BF16, que emplea un diseno con capas de atencion completa intercaladas con bucles recurrentes (el autor menciona "two recurrent loops" en la generacion greedy). El LoRA se inserta unicamente en las proyecciones `q_proj` y `v_proj` de las capas 5, 12, 19, 26, 33 y 42, reutilizando las mismas matrices en cada pasada recurrente. La escala aplicada es 2.0 (equivalente a alpha 16 con rango 8), y el runtime de referencia castea el checkpoint BF16 congelado a FP32.

El entrenamiento utilizo cuatro demostraciones sinteticas de edicion verificadas por compilador, dos pasadas, 2.848 tokens en total incluyendo contexto enmascarado, con supervision sobre acciones del asistente y marcadores de fin. Se realizaron ocho actualizaciones de AdamW con tasa de aprendizaje 0,0001, rango 8 y alpha 16. La perdida media de entrenamiento paso de 0,4592 a 0,3611. El runtime adapto las ecuaciones de referencia de NVIDIA NeMo AutoModel para Dory2, disponibles en el repositorio de Automodel.

## Capacidades

- Reescritura de expresiones de enteros con signo de 64 bits unarios a GraphC, incluyendo conmutacion, cambios de signo, cancelacion, plegado de constantes y division de expresiones.
- Generacion de texto y razonamiento heredados del modelo base Dory2.0 4B, aunque no evaluados en la model card.
- Protocolo de edicion suministrado por el host: el modelo propone la reescritura y el entorno ejecuta las llamadas de test y verificacion.
- Generacion greedy con razonamiento desactivado y limite de 80 tokens por intento en la evaluacion.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Investigacion sobre adaptadores de bajo rango: el modelo sirve como caso de estudio reproducible para medir si un LoRA de 491.520 parametros aporta algo frente al modelo base en una tarea estrecha. La propia evaluacion muestra que no hay ganancia medible.
- Evaluacion de protocolos de reescritura verificada por compilador: permite reproducir el flujo completo (prompt infijo, demostraciones, reintento con aviso de fallo generico, prueba de equivalencia fresca y dos tests ejecutados) sobre veinte casos sinteticos.
- Punto de partida para experimentos de ajuste con datos escasos: cuatro demostraciones y ocho pasos de optimizacion sirven como linea base minima para comparar con ajustes mas largos o con mas datos.
- Integracion en pipelines de reescritura de codigo con verificacion formal: el esquema host-lado (el host aporta el protocolo de edicion, las llamadas de test y de verificacion) es reutilizable para otras transformaciones de expresiones si se sustituye el adaptador.
- Estudio de layouts de tensores personalizados: el adaptador no carga con PEFT, GGUF ni proveedores de inferencia estandar, por lo que es un ejemplo practico de empaquetado manual de pesos LoRA y verificacion por SHA-256.
- Docencia y divulgacion sobre limites del fine-tuning: la tabla de resultados (16/20 en primer intento, 19/20 con un reintento, identica en base y adaptador) ilustra por que hay que medir antes de asumir mejora.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden a reescrituras verificadas por compilador sobre veinte casos sinteticos (cuatro de conmutacion, cuatro de cambios de signo, cuatro de cancelacion, cuatro de plegado de constantes y cuatro de division), con cinco demostraciones en el prompt, generacion greedy, razonamiento desactivado y limite de 80 tokens por intento.

| Metrica | Base | Adaptador |
|---|---:|---:|
| Reescrituras verificadas por compilador, primer intento | 16/20 | 16/20 |
| Reescrituras verificadas por compilador, con un reintento como maximo | 19/20 | 19/20 |

El autor indica explicitamente que no hay ventaja medida por el ajuste: ambos produjeron secuencias de tokens identicas. La aceptacion exigia la expresion y el test solicitados, un commit de politica critica correcto, una prueba de equivalencia fresca, un contrato demostrado y dos tests ejecutados de nuevo. El replay independiente reprodujo los 48 juicios. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 491.520 parametros en FP32 (menos de 2 MB), pero requiere cargar el modelo base Dory2.0 4B en BF16, cuyo requisito exacto de VRAM no se detalla.
- GPU recomendadas: no disponibles. El modelo base es de 4B parametros, por lo que en BF16 deberia caber en GPUs de gama alta de consumo con suficiente memoria, pero el autor no publica mediciones.
- Cabe en GPU de consumo: no confirmado. El adaptador en si es trivial; el limite lo marca el modelo base.
- Opciones de despliegue: el autor advierte que la carga automatica con PEFT, GGUF y proveedores de inferencia no esta verificada. El uso documentado es cargar el base fijado por separado, descargar `adapter.safetensors` con `huggingface_hub` y aplicar manualmente la funcion de proyeccion sobre `mixer.q_proj` y `mixer.v_proj` en las capas 5, 12, 19, 26, 33 y 42, con entradas en FP32.
- Latencia y throughput: no disponibles. La evaluacion uso un limite de 80 tokens por intento y dos bucles recurrentes, sin metricas de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphC-Dory2-4B-LoRA (este) | 491.520 en el adaptador; base de 4B | no disponible | 16/20 primer intento, 19/20 con reintento | OpenMDW 1.1 | Hugging Face, repo de 0.0 GB, 0 descargas |
| NVIDIA Nemotron Labs Dory2.0 4B BF16 (base) | 4B | no disponible | 16/20 primer intento, 19/20 con reintento | no disponible en la informacion proporcionada | Hugging Face, revision fijada d6a003a |
| Otros adaptadores LoRA sobre Dory2.0 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores LoRA para reescritura de expresiones a GraphC), por lo que la comparativa se limita al propio modelo base.

## Limitaciones y advertencias

- El adaptador no aporta ninguna mejora medible sobre el modelo base: las secuencias de tokens generadas fueron identicas en la evaluacion.
- La evaluacion se basa en veinte casos sinteticos y relacionados entre si; los resultados no permiten extrapolar un rendimiento autonomo en proyectos de mayor tamano.
- El layout de tensores es personalizado: no se ha verificado la carga con PEFT, GGUF ni proveedores de inferencia estandar, lo que exige implementar la funcion de proyeccion manualmente.
- El protocolo de edicion, las llamadas de test y verificacion, y la normalizacion de enteros entrecomillados y arrays de argumento unico los aporta el host; el modelo no funciona de forma autonoma.
- La licencia OpenMDW 1.1 aparece con la etiqueta `other` en Hugging Face; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo base y el tokenizador se distribuyen por separado desde NVIDIA y estan sujetos a su propia licencia, no cubierta en esta ficha.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y el autor lo etiqueta como experimental; no hay senales de mantenimiento ni de uso en produccion.
- La integridad del archivo puede comprobarse con el SHA-256 publicado: `bf3b37035c6e7ac52ecd54c3f836bc6b4ebb64396a3f74fb7a396a1e7e600358`.

## Enlaces

- Hugging Face: https://huggingface.co/JoannisO/GraphC-Dory2-4B-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Ecuaciones de referencia de NVIDIA NeMo AutoModel para Dory2: https://github.com/NVIDIA-NeMo/Automodel/blob/74edbde1728f525e1c9339216034f70555565ceb/tests/unit_tests/models/dory2/fixtures/generate_reference.py
- Resultados por intento: `results.json` en el repositorio del modelo
- Archivo de pesos: `adapter.safetensors` en el repositorio del modelo
