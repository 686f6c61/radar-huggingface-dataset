# bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el desarrollador independiente bpx03 para su propio motor de inferencia, QEngine. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento y tareas de agente. Este checkpoint concreto emplea una cuantizacion mixta: expertos enrutados a 4 bits con una rejilla simetrica no uniforme de 16 niveles (denominada "kf"), experto compartido y proyecciones densas en INT8, y cabezas de atencion con claves y valores por capa tambien en INT8.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es posible ejecutar un MoE de 35B con contexto de 262.144 tokens en una unica GPU de 24 GB (RTX 3090) a velocidades de aproximadamente 450 tok/s en codigo y 290 tok/s en texto narrativo, gracias a un formato de pesos propietario y a un motor optimizado. Por otro, la revision del 11 de diciembre de 2026 introduce una correccion dirigida de pesos para mitigar los bucles de razonamiento que afectaban al modelo en contextos largos, reduciendo los casos de bucle de 32 de 36 a 1 de 24 en las pruebas del autor.

El checkpoint solo funciona en QEngine 1.7.3 o superior y no es compatible con llama.cpp, vLLM ni otros motores, lo que limita su portabilidad pero habilita un rendimiento dificil de alcanzar con formatos estandar. El repositorio ocupa 46,3 GB y acumula 681 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion Gated DeltaNet y cabeza MTP; modelo base Qwen4-35B-A3B |
| Parametros totales | 25.051.048.339 (segun safetensors); el nombre comercial indica 35B nominales |
| Parametros activos | Aproximadamente 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (262K); en modo small-VRAM con 8 GB: 57.344 tokens en Linux (QEngine 2.1.0), 40.960 en Windows |
| Tipos de cuantizacion | Expertos enrutados: 4 bits con rejilla kf de 16 niveles simetricos no uniformes, escala fp16 por grupo de 128, redondeo GPTQ; experto compartido, proyecciones densas y claves/valores por capa: INT8 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen4 presumiblemente multilingue, pero no se detalla) |
| Licencia | No disponible |
| Formato de pesos | safetensors con formato propietario de QEngine; no carga en llama.cpp, vLLM ni otros motores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token. La arquitectura incorpora proyecciones Gated DeltaNet (una variante de atencion lineal con estado recurrente) y una cabeza MTP (multi-token prediction) que el checkpoint conserva tal como la distribuye el modelo original. El checkpoint incluye ademas los ficheros que QEngine utiliza para borradores de decodificacion especulativa y para prompt lookup, y opcionalmente una torre de vision que se activa con el flag `--vision 1`.

El proceso de cuantizacion es el elemento diferenciador. Los expertos enrutados se comprimen a 4 bits mediante una rejilla simetrica no uniforme de 16 niveles ("kf"): un bit de signo mas 8 magnitudes colocadas para pesos con distribucion normal, sin nivel cero, con escala fp16 por grupo de 128 y redondeo GPTQ. El experto compartido, las proyecciones densas (atencion, Gated DeltaNet) y las claves y valores por capa se mantienen en INT8. El resultado ocupa los mismos bytes que el checkpoint A con expertos INT4, pero logra una divergencia KL frente al modelo BF16 de 0,072 (frente a 0,088 del checkpoint A) y una concordancia top-1 del 90,0 % (frente al 88,9 %). No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

La revision del 11 de diciembre de 2026 aplica una correccion dirigida de pesos para reducir los bucles de razonamiento. Segun las pruebas del autor, los bucles en 6 prompts de agente propensos a bucles con 111K-207K tokens de contexto y esfuerzo de razonamiento xhigh bajan de 32 de 36 a 1 de 24; los bucles en 21 prompts de agente de contexto largo por 4 muestras bajan de 24 de 84 a 1 de 84; y las repeticiones de un solo token a temperatura 0,6 bajan de 18 de 100 a 4 de 100. El coste es un aumento de la KL de 0,0717 a 0,0771 (0,005 adicional).

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo de razonamiento configurables (incluido xhigh).
- Generacion de codigo en multiples lenguajes, con velocidades de aproximadamente 450 tok/s en una RTX 3090.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Soporte de tool calling y function calling, evaluado en la suite de tareas del autor (escenarios de llamadas a herramientas).
- Tareas de agente multi-paso con contexto largo: prompts de 111K-207K tokens en las pruebas de bucle.
- Salida estructurada y extraccion de informacion (incluidas en la suite de 150 escenarios).
- Capacidades de vision a traves de la torre de vision incluida, activable con `--vision 1`.
- Capacidades multilingues: el modelo base Qwen4 es presumiblemente multilingue, pero no se detalla en la informacion disponible.
- Decodificacion especulativa acelerada mediante la cabeza MTP y borradores opcionales (Dflash2 de RadixArk).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: con aproximadamente 450 tok/s en una RTX 3090 y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Agentes autonomos de contexto largo: los prompts de 111K-207K tokens usados en las pruebas de bucle reflejan casos reales de agentes que navegan repositorios o documentacion extensa; la correccion de pesos reduce los bucles que rompen la ejecucion.
- Extraccion de informacion estructurada: la suite de tareas del autor incluye escenarios de extraccion y salida estructurada, adecuados para procesar documentos largos y devolver JSON validado.
- Asistencia matematica y analisis: el modelo cubre matematicas en la suite de evaluacion, util para tutoria, verificacion de calculos o generacion de problemas resueltos.
- Despliegue en hardware de consumo: con modo small-VRAM en tarjetas de 8, 12 o 16 GB (aproximadamente 80, 136 y 240 tok/s en narrativa respectivamente), es viable en estaciones de trabajo modestas o en Windows mediante el instalador de un clic.
- Procesamiento de imagenes con la torre de vision: activando `--vision 1` puede abordar tareas de descripcion o analisis de imagenes combinadas con texto.
- Servicio multi-conversacion: QEngine 2.1.0 alcanza aproximadamente 1.660 tok/s agregados en 16 conversaciones simultaneas, adecuado para un backend de chat con varios usuarios.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas internas de QEngine reportadas por el autor, no de benchmarks academicos estandar. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

| Prueba (este checkpoint) | Revision anterior | Revision actual |
|---|---:|---:|
| Bucles de pensamiento: 6 prompts de agente propensos a bucles, 111K-207K tokens, xhigh, respuestas con bucle | 32 de 36 | 1 de 24 |
| Mismos prompts: respuestas que agotan el limite de pensamiento (22K tokens) | 25 de 36 | 1 de 24 |
| Bucles de pensamiento: 21 prompts de agente de contexto largo x 4 muestras, xhigh | 24 de 84 | 1 de 84 |
| Bucles de pensamiento: 32 prompts cotidianos x 2 muestras x 2 niveles de esfuerzo | 0 de 128 | 0 de 128 |
| Repeticion de un solo token (un token 4+ veces seguidas en 64 tokens muestreados), temperatura 0,6 | 18 de 100 | 4 de 100 |
| Misma prueba, temperatura 1,0 | 5 de 100 | 1 de 100 |
| KL del siguiente token frente a BF16, 10 casos de prueba (menor es mejor) | 0,0717 | 0,0771 |
| Suite de tareas (150 escenarios), aprobados con thinking off / on | 112 / 120 de 150 | 117 / 123 de 150 |

Calidad frente a otros checkpoints del mismo autor:

| Checkpoint | Expertos | KL siguiente token vs BF16 | Velocidad vs A | Tarjetas |
|---|---|---:|---|---|
| A-KF (este) | 4 bits rejilla kf | 0,072 | similar (paso de decodificacion +1-2 %) | 1 o 2 |
| A-INT6 | 6 bits | 0,041 | 2 tarjetas: -8 a -10 % con una conversacion, -25 % con 4 | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, denso INT4 | 0,131 | mas rapido que A | 1 o 2 |

Rendimiento de inferencia medido en QEngine 2.1.0: aproximadamente 450 tok/s en codigo y 290 tok/s en narrativa con una RTX 3090 y contexto de 262K; aproximadamente 590 y 390 tok/s con dos tarjetas; aproximadamente 1.660 tok/s agregados en 16 conversaciones. En modo small-VRAM sobre una RTX 3090 con memoria limitada: aproximadamente 80, 136 y 240 tok/s en narrativa con 8, 12 y 16 GB respectivamente.

## Requisitos de hardware

- VRAM estimada: una tarjeta de 24 GB basta para el modelo completo con contexto de 262K; dos tarjetas de 24 GB permiten mayor throughput (no se requiere P2P entre GPUs).
- Modo small-VRAM: funciona en una tarjeta de 8, 12 o 16 GB con contexto reducido (57.344 tokens con 8 GB en Linux con QEngine 2.1.0; 40.960 en Windows) y velocidades de 80-240 tok/s en narrativa.
- GPUs soportadas: GeForce RTX series 3000, 4000 y 5000. No se mencionan GPUs de datacenter (A100, H100) en la informacion disponible.
- Sistemas operativos: Linux mediante Docker y Windows mediante instalador de un clic.
- Motor de despliegue: exclusivamente QEngine 1.7.3 o superior (2.1.0 o superior para el modo small-VRAM; 2.2.0 anade una proteccion contra repeticiones en el bloque de pensamiento). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: ver seccion de benchmarks (450/290 tok/s en una RTX 3090; 590/390 con dos; 1.660 tok/s agregados en 16 conversaciones).
- Borradores opcionales para decodificacion especulativa: `RadixArk/Qwen4-35B-A3B-Dflash2`, descargable en la subcarpeta `dflash2`.

## Comparativa con modelos similares

La comparacion mas directa es con los otros checkpoints del mismo autor para el mismo modelo base, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | KL vs BF16 | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| A-KF (este) | 25,05B reales (35B nominales, ~3B activos) | 262K | 0,072 | similar a A | no disponible | Hugging Face, solo QEngine |
| A-INT6 | mismo base | 262K | 0,041 | -8 a -25 % vs A | no disponible | Hugging Face, solo QEngine, requiere 2 tarjetas |
| A | mismo base | 262K | 0,088 | referencia | no disponible | Hugging Face, solo QEngine |
| B | mismo base | 262K | 0,131 | mas rapido que A | no disponible | Hugging Face, solo QEngine |

Frente a modelos de otras familias del mismo tamano (por ejemplo, otros MoE de 30-40B con ~3B activos), no se han publicado comparaciones en la informacion disponible.

## Limitaciones y advertencias

- Bucles de razonamiento: aunque la revision reduce drasticamente los bucles (de 32/36 a 1/24 en el peor caso), el autor advierte que pueden seguir ocurriendo. QEngine 2.2.0 anade una proteccion que corta el bloque de pensamiento cuando detecta un ciclo de tokens.
- Dependencia total del motor: el formato de pesos es propietario de QEngine y no carga en llama.cpp, vLLM ni otros motores, lo que impide migrar a infraestructura estandar o usar herramientas del ecosistema.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Idiomas no documentados: la model card no detalla los idiomas soportados; las pruebas de calidad mencionan texto en ingles, japones y chino, pero no hay lista oficial.
- Divergencia respecto al BF16: la KL de 0,0771 y la concordancia top-1 del 90,0 % implican que aproximadamente una de cada diez predicciones de siguiente token difiere del modelo original; en tareas sensibles puede requerir validacion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos generativos de este tamano; la suite de tareas del autor no mide factualidad.
- Contexto reducido en small-VRAM: con 8 GB el contexto baja a 57.344 tokens (Linux) o 40.960 (Windows), muy por debajo de los 262K nominales.
- Vision opcional: la torre de vision solo se usa con `--vision 1`; su calidad no se evalua en la model card.
- Revisiones anteriores: la revision previa sigue disponible mediante el hash `0fbdad1552017b2173dc9294707af86ed78ee1d8` si se necesita comparar comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Issues de QEngine (para reportar bucles): https://github.com/bpx03/QEngine/issues
- Borradores Dflash2 (opcional): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
