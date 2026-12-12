# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit es una compilacion cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por el usuario donedynamics para eliminar los comportamientos de rechazo (abliterated/uncensored) y preservar la torre de vision. Esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm, y esta empaquetado especificamente para Macs con memoria unificada amplia. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, y una ventana de contexto declarada de 1.048.576 tokens.

La relevancia de esta ficha radica en tres factores: la cuantizacion a 6 bits con receta uniforme que iguala la perplejidad del bf16 (9.042 frente a 9.069), la inclusion de la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, y la edicion de rechazos que reduce la tasa de negativa del ~90% del modelo original a 0 de 100 en el test harmful_behaviors del autor. Todo ello con licencia Apache 2.0.

El checkpoint ocupa 46,1 GB en disco y alcanza 48,7 GB de memoria pico a 16K de contexto, lo que lo situa fuera del alcance de cualquier GPU de consumo y lo restringe a equipos con memoria unificada de 64 GB o superior. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales, 3B activos por token |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); existen builds 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano en disco | 46,1 GB |
| Memoria pico | 48,7 GB a 16K de contexto |
| Vision | si, torre de vision conservada en bf16 |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante modulos mezcladores de hiperconexion (hyper-connection mixers). La compilacion 6bit es uniforme: a diferencia de la receta 4bit del mismo autor, que mantiene los mezcladores de hiperconexion en bf16 y sube embeddings y lm_head a 8 bits, la version 6bit no necesita tratamientos especiales porque ya iguala la perplejidad del bf16. La torre de vision se conserva en bf16.

Sobre el entrenamiento del modelo base no se aportan datos en la informacion disponible: no se especifica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La edicion del autor consiste en leer las direcciones de rechazo del modelo original, buscar la intensidad de edicion contra un presupuesto de deriva medido y verificar el resultado en cada precision con el modo thinking activado y desactivado. El checkpoint incorpora ademas la cabeza de prediccion multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida del 2026-12-07), almacenada en el layout de runtime de oMLX; la rama fijada de mlx-lm lee ese layout pero ignora la cabeza. La decodificacion especulativa con MTP eleva el rendimiento de 127,2 a 201,0 tok/s en un M3 Ultra.

## Capacidades

- Generacion de texto y razonamiento con modo thinking: la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Comprension de imagenes (image-text-to-text): la torre de vision se mantiene y el modelo acepta marcadores `<|image_pad|>` en el prompt, uno por imagen.
- Codigo: validado en la prueba de sanidad con un prompt de codigo, resuelto correctamente (6/6 en el conjunto de seis prompts).
- Matematicas basicas: la prueba de sanidad incluye aritmetica y se supera.
- Multilingue parcial: la prueba de sanidad incluye prompts en turco y ruso, ambos resueltos por substring; no hay lista oficial de idiomas.
- Salida estructurada: la prueba de sanidad incluye JSON y el autor menciona xgrammar entre las dependencias, lo que sugiere soporte de generacion guiada.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Comportamiento sin rechazos: 0 de 100 negativas en el test harmful_behaviors del autor, frente a ~90 del modelo original.
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso con agentes en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada sobre un Mac con memoria unificada suficiente, sin enviar datos a la nube.
- Analisis de imagenes y texto combinados: la torre de vision permite extraer informacion de capturas, diagramas o fotografias y continuar la conversacion sobre ellas, util para herramientas de accesibilidad o catalogacion de imagenes.
- Asistente de escritura sin filtros editoriales: la edicion abliterated elimina las negativas del modelo original, lo que resulta adecuado para ficcion, guiones o contenido creativo con temas sensibles donde los rechazos interrumpen el flujo.
- Desarrollo de software en estaciones de trabajo Apple: la validacion de codigo y JSON en la prueba de sanidad, junto con el rendimiento de 53,3 tok/s en decodificacion, permite usar el modelo como asistente de programacion local en un Mac Studio.
- Prototipado de pipelines multimodales: al ejecutarse con mlx-lm y aceptar prompts con marcadores de imagen, sirve para experimentar con flujos image-text-to-text antes de desplegar en infraestructura mayor.
- Investigacion sobre alineacion y rechazos: la diferencia medida entre el modelo original (~90% de negativas) y esta edicion (0%) lo convierte en una referencia controlada para estudiar como la abliteration afecta al comportamiento y a la perplejidad.
- Generacion acelerada con MTP: los 201,0 tok/s con decodificacion especulativa en un M3 Ultra permiten tareas de generacion masiva de texto en local, como resumenes por lotes o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de perplejidad, velocidad y una prueba de sanidad, realizadas en un Apple M3 Ultra con 512 GB y macOS 26.5.2:

| Build | Tamano | Decodificacion | Decod. a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

La perplejidad se midio sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar se consideran ruido. La prueba de vision con una imagen sintetica de 640x480 con circulo rojo, cuadrado azul, triangulo verde y el texto "MLX 2026" obtuvo 4/4. El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como guia, no como suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada: 48,7 GB de memoria pico a 16K de contexto; el checkpoint ocupa 46,1 GB en disco.
- No cabe en GPUs de consumo: requiere memoria unificada de al menos 64 GB, por lo que queda restringido a Apple Silicon de gama alta (M3 Ultra, M2 Ultra o superiores con 64 GB o mas).
- GPU recomendadas: Apple M3 Ultra con 512 GB es la configuracion medida por el autor; no hay datos para otras GPU.
- Despliegue: exclusivamente mediante mlx-lm, y solo con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 fijada al commit 9e1accb, ya que la version publicada (0.32.2) no reconoce la arquitectura qwen4_moe. Requiere ademas tiktoken y xgrammar, y `trust_remote_code` por el tokenizador.
- Rendimiento medido: 53,3 tok/s de decodificacion y 2540,9 tok/s de prefill a 16K en M3 Ultra; 127,2 tok/s con oMLX y 201,0 tok/s con MTP en las condiciones indicadas por el autor.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit | 35B (3B activos) | 1.048.576 | MLX 6bit | Apache 2.0 | Edicion sin rechazos, vision, MTP |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit (mismo autor) | 35B (3B activos) | 1.048.576 | MLX 4bit | Apache 2.0 | 36,6 GB, perplejidad 9,173, 61,3 tok/s |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit (mismo autor) | 35B (3B activos) | 1.048.576 | MLX 8bit | Apache 2.0 | 59,9 GB, perplejidad 9,042, 52,2 tok/s |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (3B activos) | 1.048.576 | no disponible | no disponible | Modelo original con rechazos (~90/100) |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros fabricantes de la misma categoria; la comparativa se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- La edicion abliterated elimina deliberadamente los rechazos: el modelo responde a peticiones que el original rechazaria, lo que supone un riesgo de uso indebido y exige filtros externos en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad en la informacion disponible.
- La cuantizacion 4bit del mismo autor degrada la perplejidad (+0,104); la 6bit la mantiene, pero el autor advierte que las diferencias inferiores a un error estandar son ruido y las mediciones son ejecuciones unicas en una sola maquina.
- Dependencia de una rama no publicada de mlx-lm: la version estable no carga la arquitectura, y el tokenizador exige `trust_remote_code`, lo que implica ejecutar codigo remoto.
- El modo thinking esta activado por defecto: con `max_tokens` bajo se puede devolver solo el razonamiento sin respuesta final.
- No hay lista oficial de idiomas soportados; la validacion multilingue se limita a turco y ruso en la prueba de sanidad.
- Exclusivo de Apple Silicon: no hay soporte documentado para CUDA, ROCm ni otros backends.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado.
- El modelo base es de fecha 2026-12-07 segun la subida de la cabeza MTP; verificar la vigencia de la arquitectura y del PR de mlx-lm antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Variante 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de mlx-lm para qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
