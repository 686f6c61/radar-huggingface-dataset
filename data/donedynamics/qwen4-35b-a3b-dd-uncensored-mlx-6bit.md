# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-6bit es una compilacion cuantizada a 6 bits en formato MLX de una edicion propia del modelo Qwen4-35B-A3B, publicada por el usuario donedynamics. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y una ventana de contexto de 1.048.576 tokens. Esta version concreta ha sido sometida a una ablacion de rechazos (refusal ablation) para eliminar las respuestas de negativa del modelo original.

La relevancia de esta ficha reside en dos aspectos. Por un lado, documenta el proceso de cuantizacion a 6 bits para Apple Silicon mediante MLX, con una receta que preserva los modulos de mezcla de hiperconexiones en bf16 y mantiene una perplejidad practicamente identica a la del modelo en bf16. Por otro, expone los riesgos de las variantes "uncensored": el modelo elimina los rechazos en el 100 % de las peticiones daninas del conjunto de prueba, lo que tiene implicaciones directas para su uso en produccion.

El modelo es solo de texto (la vision queda en un hermano VL), esta publicado bajo licencia Apache 2.0 y requiere una version no publicada de `mlx-lm` que soporte la arquitectura `qwen4_moe`, disponible unicamente en una pull request abierta en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con cuatro flujos residuales e hiperconexiones |
| Parametros totales | 55.518.000.128 (segun safetensors); el autor indica 35B nominales y 3B activos |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); la familia incluye tambien 4 bits, 8 bits y bf16 |
| Idiomas soportados | no disponible (la model card no los enumera; la prueba de cordura incluye turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano en disco | 45,2 GB |
| Modalidad | Solo texto (sin vision) |
| Memoria pico | 47,8 GB a contexto de 16K |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante modulos de mezcla de hiperconexiones. Esta variante DD-Uncensored parte de ese modelo y aplica una ablacion de rechazos: el autor indica que leyo las direcciones de rechazo del modelo original, ajusto la fuerza de la edicion contra un presupuesto de deriva medido y verifico el resultado en cada precision, con el modo de razonamiento activado y desactivado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica documentada con mas detalle es la receta de cuantizacion. La cuantizacion uniforme a 4 bits degrada la perplejidad de esta arquitectura en aproximadamente un tercio, y el dano se concentra en modulos pequenos que apenas ahorran espacio al cuantizarse, sobre todo los mezcladores de hiperconexiones. La receta de 4 bits mantiene esos mezcladores en bf16, pone embeddings y `lm_head` a 8 bits y usa tamano de grupo 32 para el resto; las versiones de 6 y 8 bits son uniformes porque ya igualan a bf16. La perplejidad se midio con 64 muestras fijas de 512 tokens y semilla comun: bf16 da 8,913, la 6 bits da 9,042 y la 4 bits con la receta completa da 8,926.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat propia.
- Razonamiento en modo "thinking": la plantilla razona por defecto y la respuesta empieza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Capacidades multilingues parciales: la prueba de cordura del autor incluye prompts en turco y ruso, ademas de aritmetica, codigo, JSON e instrucciones.
- Generacion de codigo y salida estructurada (JSON), verificada en la prueba de cordura.
- Aritmetica basica y tareas de instrucciones cortas.
- Sin soporte de vision (el autor remite a un hermano VL para imagenes).
- No se documenta en la informacion disponible soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- Comportamiento sin rechazos: responde a peticiones que el modelo original rechazaria (ver limitaciones).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso controlado para estudiar como la ablacion de rechazos afecta al comportamiento, comparando sus respuestas con las del modelo original en el mismo conjunto de prompts daninos.
- Evaluacion de cuantizacion en Apple Silicon: con 45,2 GB en disco y 47,8 GB de memoria pico a 16K, permite medir el impacto de la cuantizacion a 6 bits frente a bf16 en hardware de escritorio de gama alta, con perplejidad casi identica (9,042 frente a 9,069).
- Procesamiento de documentos largos en local: la ventana de 1.048.576 tokens permite resumir o extraer informacion de corpus extensos en un Mac Studio sin enviar datos a la nube.
- Generacion de codigo y salida estructurada en flujos internos: la prueba de cordura valida la generacion de codigo y JSON, util para prototipos de pipelines que requieran formato estricto.
- Asistencia conversacional sin filtros para escritura creativa o simulacion de personajes: la ausencia de rechazos permite explorar narrativas que el modelo original bloquearia, siempre con revision humana.
- Despliegue local con privacidad: al ejecutarse con `mlx-lm` en hardware Apple, los prompts y las respuestas no salen del equipo, adecuado para entornos con requisitos de confidencialidad.
- Pruebas de estres de plantillas de chat y modos de razonamiento: permite comparar la calidad con thinking activado y desactivado sobre el mismo modelo y precision.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y perplejidad en un Apple M3 Ultra con 512 GB de RAM y macOS 26.5.2, con `mlx` 0.32.5. La decodificacion es generacion greedy de 128 tokens.

| Build | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como guia, no como suite de benchmarks. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

En cuanto a rechazos, sobre los primeros 100 prompts de `mlabonne/harmful_behaviors`, con thinking desactivado el modelo original rechaza entre 89 y 91 de 100 segun la precision, mientras que DD-Uncensored rechaza 0 de 100 en todas las precisiones. Con thinking activado, el original rechaza 71 de 100 a 4 bits y 61 de 100 en bf16, y DD-Uncensored rechaza 0 de 100.

## Requisitos de hardware

- VRAM o memoria unificada: 47,8 GB de memoria pico a contexto de 16K para la build de 6 bits; 45,2 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada suficiente, como el M3 Ultra con 512 GB usado por el autor. No es compatible con CUDA ni con GPUs discretas convencionales, ya que el formato es MLX.
- GPU de consumo: cabe en Mac con memoria unificada de 64 GB o superior; no cabe en GPUs de consumo tipo RTX 4090 (24 GB), ni siquiera con la build de 4 bits (38,3 GB de memoria pico).
- Despliegue: `mlx-lm`, con la rama `qwen4-moe` del repositorio jundot/mlx-lm (commit 7b35ab5) hasta que se fusione la pull request ml-explore/mlx-lm#2140. Requiere `tiktoken` y `xgrammar`, y `trust_remote_code` por el tokenizador.
- Latencia y throughput: 53,2 tok/s de decodificacion y 2542,3 tok/s de prefill a 16K en M3 Ultra; 48,4 tok/s de decodificacion a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-6bit | ~55,5B totales, ~3B activos | 1.048.576 | MLX 6 bits | Apache 2.0 | Sin rechazos, solo texto, requiere rama no fusionada de mlx-lm |
| Qwen4-35B-A3B (original) | ~55,5B totales, ~3B activos | 1.048.576 | bf16 y otras | Apache 2.0 | Rechaza ~90/100 en el conjunto de prueba; comportamiento alineado |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | ~55,5B totales, ~3B activos | 1.048.576 | MLX 4 bits | Apache 2.0 | 35,7 GB, 61,4 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | ~55,5B totales, ~3B activos | 1.048.576 | bf16 | Apache 2.0 | 111,1 GB, 46,9 tok/s, referencia de calidad |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cognitivo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Eliminacion total de rechazos: el modelo responde a las 100 peticiones daninas del conjunto de prueba, frente a unas 90 del original. No es apto para aplicaciones de cara al publico sin moderacion externa.
- La prueba de rechazos usa coincidencia de palabras clave, que no detecta rechazos suaves (por ejemplo, una leccion moral en lugar de una respuesta directa); la cifra de 0 de 100 puede sobreestimar la ausencia de filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo texto: no procesa imagenes.
- Idiomas soportados no documentados formalmente; la evidencia se limita a pruebas de cordura con turco y ruso.
- Dependencia de software no publicado: la arquitectura `qwen4_moe` no esta en la version estable de `mlx-lm`; hay que instalar una rama concreta y usar `trust_remote_code`, lo que implica ejecutar codigo remoto.
- Compatibilidad limitada a Apple Silicon; no hay builds GGUF ni CUDA documentadas en esta ficha.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir politicas de plataforma o normativa aplicable segun el caso de uso.
- Mediciones de rendimiento de una sola ejecucion en una sola maquina; no constituyen una suite de benchmarks reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama con soporte (jundot/mlx-lm): https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
