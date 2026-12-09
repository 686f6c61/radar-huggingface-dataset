# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-6bit es una compilacion cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los comportamientos de rechazo (refusal abliteration). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y una ventana de contexto de 1.048.576 tokens.

La edicion consiste en la ablacion de las direcciones de rechazo leidas directamente del modelo original, con una fuerza de edicion calibrada contra un presupuesto de deriva medido. Segun la model card, el modelo rechaza 0 de 100 peticiones en el conjunto de prueba harmful_behaviors, frente a aproximadamente 90 de 100 del modelo original. Esta pensado exclusivamente para Apple Silicon y se distribuye en formato MLX de 6 bits, con un tamano en disco de 45,9 GB.

La relevancia actual del modelo reside en dos factores: por un lado, ofrece una via para ejecutar un MoE de 35B con contexto de un millon de tokens en hardware de Apple con memoria unificada; por otro, incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que eleva el rendimiento de decodificacion de 127,1 a 202,3 tokens por segundo en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cuatro flujos residuales y mezcladores de hiperconexion; cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.595 (dato de safetensors); la model card indica 35B |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso); la familia incluye tambien builds de 4, 8 y bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas de cordura en turco y ruso, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Una particularidad arquitectonica destacable es la presencia de cuatro flujos residuales combinados mediante mezcladores de hiperconexion, que segun la model card son los modulos mas sensibles a la cuantizacion: mantenerlos en bf16 reduce la perplejidad de 11,945 a 9,361 en el build de 4 bits. El modelo incorpora ademas una cabeza de prediccion multi-token (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que actua como modelo borrador para decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La edicion de donedynamics no reentrena el modelo: lee las direcciones de rechazo del modelo original, busca la fuerza de edicion contra un presupuesto de deriva medido y verifica el resultado en cada precision con el modo thinking activado y desactivado. La receta de cuantizacion a 6 bits es uniforme, ya que a esa precision el modelo iguala a bf16 en perplejidad (9,042 frente a 9,069 de bf16).

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking opcional (el template de chat razona por defecto; `enable_thinking=False` produce respuestas directas).
- Generacion de codigo y manejo de JSON, verificado en las pruebas de cordura del autor (6/6).
- Aritmetica basica, verificada en las pruebas de cordura.
- Capacidades multilingues parciales: las pruebas incluyen turco y ruso, aunque no se declara una lista formal de idiomas.
- Decodificacion especulativa mediante la cabeza MTP: el borrador propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios.
- Procesamiento de contexto largo: hasta 1.048.576 tokens.
- No soporta vision (la model card remite al modelo hermano VL para imagenes).
- No se menciona soporte de tool calling ni de function calling en la informacion disponible.
- No se menciona soporte de agentes ni de razonamiento multi-paso explicito en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, todo en un Mac con memoria unificada suficiente.
- Asistencia de codigo en el escritorio: las pruebas de cordura confirman generacion de codigo y JSON; el modelo puede integrarse en editores o scripts locales via mlx-lm u oMLX sin depender de la nube.
- Prototipado de aplicaciones conversacionales sin censura: util para investigacion sobre comportamiento de modelos, estudios de seguridad y evaluacion de mecanismos de rechazo, dado que el modelo rechaza 0 de 100 peticiones en el conjunto harmful_behaviors.
- Servicio de inferencia local con API compatible con OpenAI: oMLX expone el modelo mediante `omlx serve`, lo que permite sustituir llamadas a APIs comerciales en herramientas que hablan el protocolo de OpenAI.
- Procesamiento por lotes en Apple Silicon: la decodificacion a 53,2 tokens por segundo (127,1 con MTP) y el prefill de 2.542 tokens por segundo a 16K permiten trabajos de resumen o extraccion sobre volumenes moderados de texto en una sola maquina.
- Investigacion sobre cuantizacion: los builds de 4, 6, 8 y bf16 con mediciones de perplejidad, memoria y velocidad documentadas sirven como referencia para estudiar el impacto de la cuantizacion en arquitecturas MoE con hiperconexiones.
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite medir la tasa de aceptacion de borradores y el ahorro de pasos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de rendimiento y perplejidad en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decodificacion | Decodificacion a 16K | Prefill a 16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

La perplejidad de referencia bf16 de esta familia es 9,069 ± 0,154, medida sobre 64 muestras fijas de 512 tokens. Con MTP activado, la decodificacion del build de 6 bits alcanza 202,3 tokens por segundo (4K de prompt, thinking desactivado). El autor advierte que son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

## Requisitos de hardware

- Memoria: 47,8 GB de pico a 16K de contexto para el build de 6 bits; 45,9 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada; las mediciones se hicieron en un M3 Ultra con 512 GB. No hay soporte para GPU NVIDIA en este formato.
- GPU consumer: no aplica en el sentido habitual; en Apple Silicon requiere un equipo con al menos 48 GB de memoria unificada para 16K de contexto, y mas para contextos mayores.
- Despliegue: mlx-lm (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, commit 7b35ab5, con `trust_remote_code`) u oMLX (`brew install jundot/omlx/omlx`), que ademas permite activar MTP mediante `model_settings.json`.
- Dependencias adicionales: `tiktoken` y `xgrammar`.
- Rendimiento medido: 53,2 tok/s de decodificacion (127,1 con MTP segun el resumen de la model card; 202,3 tok/s con MTP en la configuracion indicada), 2.542,3 tok/s de prefill a 16K.
- Advertencia: la version publicada de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`; es imprescindible instalar la rama indicada hasta que se fusione el PR.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-6bit | 35B (56,4B en safetensors) | ~3B | 1.048.576 | MLX 6 bits | Apache 2.0 | Hugging Face, 254 descargas |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B | ~3B | 1.048.576 | MLX 4 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B | ~3B | 1.048.576 | MLX 8 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B | ~3B | 1.048.576 | safetensors | Apache 2.0 | Hugging Face |

Las alternativas directamente comparables son los otros builds de la misma familia y el modelo base sin editar. El build de 4 bits ocupa 35,7 GB y decodifica a 61,4 tok/s, con una perplejidad de 9,173; el de 8 bits ocupa 59,0 GB con 52,3 tok/s y perplejidad 9,042. El modelo base sin editar rechaza aproximadamente 90 de 100 peticiones en harmful_behaviors, frente a 0 del modelo editado. No se dispone de datos de benchmarks que permitan comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion de rechazo elimina los comportamientos de seguridad del modelo original. No es apto para despliegues publicos sin filtros externos y su uso conlleva riesgos legales y eticos.
- Riesgo de alucinacion: inherente al modelo base; la edicion no lo mitiga y la model card no documenta evaluaciones de veracidad.
- Sesgos: no documentados en la informacion disponible; el proceso de ablacion puede alterar el comportamiento del modelo mas alla del rechazo.
- Compatibilidad: requiere una rama no fusionada de mlx-lm o oMLX; la version estable de mlx-lm no carga la arquitectura. El tokenizador es codigo remoto y exige `trust_remote_code`.
- Plataforma: exclusivo de Apple Silicon; no hay pesos GGUF ni soporte para CUDA.
- Contexto: aunque la ventana es de 1.048.576 tokens, la memoria pico medida (47,8 GB) corresponde a 16K de contexto; contextos mucho mayores requieren equipos con mas memoria unificada.
- Modo thinking: el template razona por defecto, de modo que un `max_tokens` bajo puede devolver solo razonamiento sin respuesta; hay que desactivarlo explicitamente para respuestas directas.
- Idiomas: no se declara una lista formal; las pruebas solo cubren turco y ruso ademas del ingles.
- Tool calling y agentes: no documentados.
- Licencia: Apache 2.0 permite uso comercial, pero la condicion de modelo sin censura traslada al desplegador la responsabilidad sobre el contenido generado.
- Mediciones: los datos de rendimiento son ejecuciones unicas en una sola maquina, no una suite reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm (commit 7b35ab57159442082a64f0a8282ea61b4940cd17)
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
