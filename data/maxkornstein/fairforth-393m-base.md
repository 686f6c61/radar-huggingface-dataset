# maxkornstein/Fairforth-393M-Base

## Resumen

Fairforth-393M-Base es un modelo de lenguaje en ingles de 393.274.843 parametros (426.829.248 segun los metadatos del Hub) entrenado desde cero por el autor independiente maxkornstein sobre una unica maquina alquilada de 8 GPU RTX 5090, en aproximadamente 44 horas de entrenamiento. Es un transformer decoder-only de 28 capas, anchura 1024 y 16 cabezas de atencion, con contexto de 2.048 tokens y tokenizador BPE propio de 32.768 entradas que divide los numeros en digitos individuales.

El modelo se publica en dos checkpoints del mismo run: la version Base (checkpoint final de preentrenamiento) y la version Instruct (Base tras un ajuste fino corto sobre el dataset OpenThink). Su relevancia radica en que documenta de forma inusualmente transparente un entrenamiento de un modelo pequeno desde cero, incluyendo la composicion exacta del corpus (120.400 millones de tokens leidos sobre 48.170 millones de posiciones de entrenamiento), las tecnicas empleadas (Token-Superposition Training, en la que cada posicion cubre seis tokens) y las divulgaciones sobre datos sinteticos y cambios de mezcla a mitad de entrenamiento.

Es un modelo orientado a investigacion y experimentacion con modelos de lenguaje pequenos, no a produccion: su ventana de contexto es corta, solo soporta ingles y sus resultados en benchmarks son propios de un modelo de menos de 500 millones de parametros entrenado con un presupuesto de computo modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 capas, anchura 1024, 16 cabezas, SwiGLU con hidden 2816, posiciones rotatorias, RMS-norm en queries y keys, value residual desde la primera capa, embeddings de entrada/salida atados) |
| Parametros totales | 393.274.843 (426.829.248 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los benchmarks se publican en float32 y bfloat16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code y trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar con varias modificaciones: normalizacion RMS aplicada a queries y keys, una conexion de value residual desde la primera capa, embeddings de entrada y salida atados, y un tokenizador BPE propio de 32.768 entradas entrenado sobre el texto de preentrenamiento que separa los numeros en digitos individuales. El codigo del modelo y del tokenizador vive en el propio repositorio, de modo que no se necesitan cambios en el arnes de evaluacion, y el token de fin de texto que el modelo espera al inicio lo inserta el codigo del modelo.

El preentrenamiento leyo 120.400 millones de tokens para 48.170 millones de posiciones de entrenamiento, porque durante el Token-Superposition Training cada posicion cubre seis tokens. La mezcla de datos fue: ClimbMix (karpathy/climbmix-400b-shuffle) del 85% bajando al 52% (95.400 millones de tokens), FineMath finemath-3plus del 8-9% (9.800 millones), UltraData-Math L3 del 7% subiendo al 14% (9.900 millones), Cosmopedia v2 del 0% subiendo al 20% en la segunda mitad (4.100 millones), y problemas de palabras de OpenMathInstruct-2 (subconjunto gsm8k/augmented_gsm8k) y Orca-Math del 0% hasta el paso 46.935 y luego 4-5% (1.260 millones de tokens). Cada documento de ClimbMix se uso como maximo una vez; las fuentes pequenas se repartieron por archivo entre las ocho GPU, con relecturas parciales de hasta 1,4 pasadas en FineMath, 1,5 en UltraData-Math y 1,9 de media en los problemas de palabras. El autor declara que parte del corpus es texto generado por otros modelos (Cosmopedia v2, parte de UltraData-Math, el subconjunto de OpenMathInstruct-2 y Orca-Math) y que la mezcla se modifico a mitad de entrenamiento tras observar que la suma y la resta simples estaban cerca del azar en ArithMark-3.

## Capacidades

- Generacion de texto en ingles con contexto de 2.048 tokens.
- Razonamiento aritmetico basico: la version Base responde casi perfectamente a expresiones desnudas del estilo `a + b =` (ArithMark-2), y la version Instruct traslada esa habilidad a problemas de palabras en frases (ArithMark-3).
- Resolucion de problemas de palabras de nivel escolar, gracias al ajuste fino sobre OpenThink y a la inclusion de datos de OpenMathInstruct-2 y Orca-Math en la mezcla de preentrenamiento.
- Comprension lectora y sentido comun a nivel basico (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion sobre entrenamiento de modelos pequenos desde cero: el modelo sirve como referencia reproducible para estudiar el efecto de tecnicas como Token-Superposition Training, el value residual o el tokenizador con digitos separados, ya que el autor publica la receta completa, la mezcla de datos y las divulgaciones.
- Experimentos academicos de scaling laws a escala de 400 millones de parametros: permite comparar curvas de aprendizaje y comportamiento en benchmarks con otros modelos del mismo orden de magnitud entrenados con presupuestos de computo conocidos.
- Evaluacion de tecnicas de ajuste fino: la pareja Base/Instruct del mismo run permite medir de forma controlada cuanto aporta un ajuste fino corto sobre OpenThink, sin la variable de pesos fusionados o inicializados de otro modelo.
- Prototipado de tareas de aritmetica escolar en ingles: la version Instruct responde problemas de palabras de suma y resta con una tasa de acierto del 71,6% en ArithMark-3 y del 69,8% en un conjunto propio de 500 problemas fuera de plantilla, suficiente para demos y validacion de pipelines de evaluacion.
- Banco de pruebas de infraestructura de inferencia: con 393 millones de parametros cabe en cualquier GPU consumer y permite validar integraciones con transformers, cuantizaciones o servidores de inferencia antes de pasar a modelos mayores.
- Generacion de texto ingles de proposito general en entornos con recursos muy limitados: su tamano permite ejecutarlo en CPU en float32 con resultados identicos a GPU, segun las comprobaciones del autor, lo que lo hace util para entornos sin acelerador.
- Estudio de sesgos y comportamiento de modelos entrenados con datos sinteticos: al declararse explicitamente la proporcion de texto generado por LLM (Cosmopedia v2, parte de UltraData-Math, OpenMathInstruct-2 y Orca-Math), es un caso de analisis para investigar el impacto de datos sinteticos en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-eval 0.4.13, zero-shot, float32 y `acc_norm` (ArithMark-2 se ejecuto en bfloat16 con los valores por defecto de su script):

| Tarea | Base | Instruct |
|---|---|---|
| HellaSwag | 54,28 | 56,94 |
| ARC-Easy | 63,76 | 71,38 |
| ARC-Challenge | 34,64 | 44,03 |
| PIQA | 73,56 | 73,94 |
| ArithMark-3 | 48,10 | 71,60 |
| ArithMark-2 | 67,92 | 73,28 |

En recuentos absolutos: Base 5.451/10.042, 1.515/2.376, 406/1.172, 1.352/1.838, 481/1.000 y 1.698/2.500; Instruct 5.718/10.042, 1.696/2.376, 516/1.172, 1.359/1.838, 716/1.000 y 1.832/2.500. El autor verifico que los resultados en CPU en float32 coinciden exactamente con los de GPU (ejecucion completa para Instruct, subconjunto de 300 items por tarea para Base), que son estables frente al tamano de batch (1, 7, 13 y 64) y que coinciden al descargar los checkpoints del Hub con transformers 5.27 y 4.57. En 500 problemas de palabras escritos con plantillas propias (solo evaluacion): Base 46,8%, Instruct 69,8%. No hay resultados publicados de ArithMark-4.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,7 GB en float32 (el repo ocupa 1,7 GB), aproximadamente 0,85 GB en bfloat16/fp16 y del orden de 0,4-0,5 GB en cuantizacion de 8 bits o 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entreno en 8xRTX 5090, pero para inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede asumir soporte directo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fairforth-393M-Base | 393M | 2.048 | Apache 2.0 | Entrenado desde cero, solo ingles, benchmarks propios (HellaSwag 54,28, ARC-C 34,64, PIQA 73,56) |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Referencia de la misma escala; contexto mucho mayor y ecosistema de despliegue amplio (no se dispone aqui de sus cifras exactas para comparar) |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Multilingue, contexto muy superior y soporte de tool calling (no se dispone aqui de sus cifras exactas) |

No se han publicado en la informacion disponible comparativas directas de Fairforth-393M frente a estos modelos; la tabla recoge solo los datos conocidos de cada uno.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto de 2.048 tokens, muy inferior a la de modelos contemporaneos de tamano similar.
- Riesgo de alucinacion alto por escala y presupuesto de entrenamiento: los resultados en ARC-Challenge (34,64 en Base, 44,03 en Instruct) y HellaSwag (54,28/56,94) indican un conocimiento factual y de sentido comun limitado.
- La aritmetica en problemas de palabras depende en parte de las plantillas de ArithMark-3: en el conjunto propio fuera de plantilla el Instruct acierta el 69,8%, y la Base solo el 46,8%, por lo que no debe asumirse generalizacion solida.
- Parte del corpus de entrenamiento es texto generado por otros modelos (Cosmopedia v2, parte de UltraData-Math, subconjunto de OpenMathInstruct-2 y Orca-Math), lo que puede introducir sesgos y artefactos propios de datos sinteticos.
- La mezcla de datos se modifico a mitad de entrenamiento tras observar los resultados en ArithMark-3, lo que debe tenerse en cuenta al interpretar las cifras como referencia de un entrenamiento no completamente ciego a la evaluacion.
- Los pesos se cargan con `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; conviene revisarlo antes de usarlo en entornos sensibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion por su escala, contexto y rendimiento.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integraciones documentadas con servidores de inferencia de alto rendimiento.
- El modelo tiene 2 descargas y 0 likes en el Hub en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxkornstein/Fairforth-393M-Base
- Checkpoint Instruct: https://huggingface.co/maxkornstein/Fairforth-393M-Instruct
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
