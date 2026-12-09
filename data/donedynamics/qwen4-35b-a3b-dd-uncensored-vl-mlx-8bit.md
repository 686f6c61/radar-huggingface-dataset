# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por donedynamics para eliminar los comportamientos de rechazo (abliterated/uncensored). El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y una ventana de contexto de 1.048.576 tokens. Esta version anade capacidad de vision (torre visual conservada) y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado, demuestra el estado del arte en cuantizacion para Apple Silicon, con una receta que preserva la perplejidad casi intacta respecto a bf16 (9,042 frente a 9,069) en tan solo 59,9 GB de pesos. Por otro lado, la edicion de rechazos es un experimento de alineacion inversa: el autor afirma que el modelo rechaza 0 de 100 peticiones daninas frente a las aproximadamente 90 del modelo original. El resultado es un modelo de proposito general con vision y contexto masivo, pero con implicaciones eticas y de seguridad que deben tenerse en cuenta.

El modelo se distribuye bajo licencia Apache 2.0, esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y requiere una rama no fusionada de mlx-lm para funcionar, ya que la version publicada (0.32.2) no reconoce la arquitectura qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales, 3B activos por token |
| Parametros activos | 3.000 millones por token (aproximado, segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); existen builds 4-bit y 6-bit del mismo autor |
| Idiomas soportados | No disponible (la model card no detalla el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX; tamano en disco 60,9 GB (repo 120,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante mezcladores de hiper-conexion (hyper-connection mixers). Esta edicion conserva la torre visual del modelo original, por lo que acepta entradas image-text-to-text, y anade la cabeza de prediccion multi-token de Qwen (una capa MoE, 31 tensores, subida el 2026-12-07) almacenada en el layout de runtime de oMLX. La cuantizacion a 8 bits es uniforme y, segun el autor, ya iguala la perplejidad de bf16, por lo que no requiere la receta mixta del build de 4 bits.

El entrenamiento original del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica documentada de esta compilacion es la receta de cuantizacion: el autor identifico que los mezcladores de hiper-conexion concentran el dano de la cuantizacion a 4 bits y los mantiene en bf16 en esa variante; en 8 bits no es necesario. Tambien se documenta la preservacion de la torre visual en bf16 en los builds VL, ya que una primera version de 4 bits la cuantizaba y el modelo malinterpretaba formas. La cabeza MTP permite decodificacion especulativa: borrador de varios tokens por delante que luego se verifican, elevando la velocidad de 106,7 a 202,2 tok/s en M3 Ultra.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat y modo thinking activable o desactivable.
- Razonamiento explicito mediante etiquetas think; la respuesta comienza solo tras cerrar el bloque de razonamiento.
- Comprension de imagenes: la torre visual se conserva y el modelo acepta entradas image-text-to-text con marcadores de imagen en el prompt.
- Capacidades multilingues: la model card incluye pruebas de cordura en turco y ruso, ademas de aritmetica, codigo, JSON e instrucciones.
- Generacion de codigo y salida estructurada (JSON) verificada en las pruebas de sanidad.
- Aritmetica basica verificada por substring en el conjunto de pruebas.
- Decodificacion especulativa mediante cabeza MTP (hasta 202,2 tok/s en hardware de referencia).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion. Es adecuado por su ventana excepcionalmente amplia.
- Analisis de imagenes tecnicas: la torre visual permite describir, clasificar o extraer texto de capturas, diagramas y fotografias. Verificado en la prueba sintetica con formas y texto.
- Generacion de codigo en local: las pruebas de sanidad confirman salida de codigo correcta; al ejecutarse en Apple Silicon con MLX, encaja en flujos de desarrollo sin conexion ni coste de API.
- Asistente conversacional sin filtros: para investigacion sobre alineacion, red teaming o generacion creativa que el modelo original rechazaria. El autor documenta 0 rechazos en 100 peticiones daninas, lo que lo hace util para estudiar comportamientos de rechazo.
- Extraccion de datos estructurados: la salida JSON verificada permite usarlo en pipelines de parsing de documentos o formularios, con la ventaja de ejecucion local.
- Razonamiento con modo thinking en tareas complejas: activando el modo thinking por defecto, el modelo genera cadenas de razonamiento antes de responder, util para matematicas, logica o analisis multi-paso.
- Traduccion y procesamiento multilingue: las pruebas en turco y ruso sugieren capacidad multilingue, aunque el conjunto completo de idiomas no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de perplejidad, velocidad y pruebas de sanidad en hardware Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Con decodificacion especulativa MTP, el build de 8 bits alcanza 202,2 tok/s en M3 Ultra con prompt de 4K y thinking desactivado. La prueba de vision sintetica (640x480 con circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026") obtiene 4/4. El autor advierte que son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada: 62,5 GB de pico a 16K de contexto para el build de 8 bits; 60,9 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente, como M3 Ultra con 512 GB (configuracion medida). Para el build de 4 bits (36,6 GB) bastaria un Mac con 64 GB; el de 8 bits requiere al menos 96 GB para margen.
- GPU consumer: no aplica directamente, ya que MLX es exclusivo de Apple Silicon; en GPUs NVIDIA o AMD habria que reconvertir los pesos a otro formato (no documentado en la informacion disponible).
- Opciones de despliegue: mlx-lm (rama qwen4-moe-vision, PR ml-explore/mlx-lm#2141, commit 9e1accb) con tiktoken y xgrammar; requiere trust_remote_code. La version publicada de mlx-lm 0.32.2 no soporta la arquitectura.
- Latencia y throughput: 52,2 tok/s en decodificacion greedy (128 tokens) y 202,2 tok/s con MTP; prefill de 2596,5 tok/s a 16K de contexto en M3 Ultra.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 35B totales, 3B activos | 1.048.576 | Si | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit (mismo autor) | 35B totales, 3B activos | 1.048.576 | Si | Apache 2.0 | MLX, 36,6 GB, 61,3 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Si | Apache 2.0 | safetensors, sin edicion de rechazos |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparacion con el modelo base se limita al comportamiento de rechazo (0/100 frente a ~90/100) y a la perplejidad (9,042 frente a 9,069).

## Limitaciones y advertencias

- Modelo abliterated/uncensored: el autor documenta 0 rechazos en 100 peticiones de comportamiento danino. No es apto para despliegues publicos sin moderacion externa; el riesgo de generar contenido danino, ilegal o inseguro es elevado.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede producir afirmaciones falsas con seguridad aparente, especialmente en contexto largo.
- Requisito de software fragil: depende de una rama no fusionada de mlx-lm y de trust_remote_code para el tokenizer, lo que implica ejecutar codigo remoto y asumir riesgo de seguridad y de rotura en actualizaciones.
- Exclusividad de plataforma: MLX solo funciona en Apple Silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas en este repo.
- Idiomas no documentados: la model card no especifica el conjunto completo de idiomas soportados; las pruebas se limitan a turco, ruso e ingles.
- Modo thinking activado por defecto: con max_tokens bajo puede devolver solo razonamiento sin respuesta; hay que pasar enable_thinking=False para respuestas directas.
- Mediciones de rendimiento unicas en una sola maquina: no constituyen una suite de benchmarks reproducible.
- La edicion de rechazos puede degradar capacidades generales; el autor midio la deriva con un presupuesto de perplejidad, pero no hay evaluaciones de tareas estandar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
