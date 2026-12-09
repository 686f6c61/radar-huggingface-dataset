# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit es una compilacion cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los mecanismos de rechazo (abliterated/uncensored) y optimizada para ejecucion en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, con una ventana de contexto de 1.048.576 tokens y torre de vision conservada, lo que le permite procesar entradas image-text-to-text.

La relevancia de esta ficha reside en dos factores. Primero, demuestra el estado del arte en cuantizacion para Apple Silicon: el autor documenta con detalle el impacto de distintas recetas de cuantizacion sobre la perplejidad, identificando que los modulos hyper-connection mixers son los mas sensibles y deben mantenerse en bf16. Segundo, incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, alcanzando 198,2 tok/s en un M3 Ultra.

El modelo requiere una version parcheada de mlx-lm que aun no ha sido fusionada en la rama principal, lo que limita su adopcion a usuarios dispuestos a instalar desde un fork concreto. La licencia es Apache 2.0, pero la eliminacion de rechazos tiene implicaciones de seguridad que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); disponibles tambien 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (libreria mlx) |
| Tamano en disco | 46,8 GB (46,1 GB segun tabla de medidas) |
| Memoria pico | 48,7 GB a 16K de contexto |
| Vision | si, torre de vision conservada en bf16 |
| Decodificacion especulativa | si, cabeza MTP incluida (31 tensores, una capa MoE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante modulos hyper-connection mixers, una torre de vision para entradas multimodales y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Esta compilacion MLX conserva la torre de vision en bf16 y mantiene los hyper-connection mixers en bf16, ya que el autor comprobo que cuantizarlos degrada la perplejidad de forma desproporcionada respecto al ahorro de espacio que suponen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card de esta compilacion se centra en el proceso de cuantizacion y edicion. La edicion del autor consiste en leer las direcciones de rechazo del modelo original y aplicar una ablacion cuya intensidad se ajusto contra un presupuesto de deriva medido, verificando el resultado en cada precision con el modo thinking activado y desactivado. La receta de cuantizacion a 6 bits es uniforme y, segun el autor, ya iguala a bf16 en perplejidad (9,042 frente a 9,069).

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional (etiquetas think en la plantilla de chat, activadas por defecto).
- Comprension de imagenes: pipeline image-text-to-text con torre de vision funcional; verificado con una prueba sintetica de formas y texto (4/4 aciertos).
- Generacion de codigo, aritmetica e instrucciones estructuradas (JSON), segun las pruebas de sanidad del autor (6/6).
- Capacidades multilingues parciales: las pruebas de sanidad incluyen turco y ruso, pero no se documenta la lista completa de idiomas.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion aproximadamente un 70 % en el hardware medido.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Procesamiento de documentos extensos en local: con 1M de tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, en un Mac Studio con suficiente memoria unificada.
- Analisis de imagenes en flujos de trabajo de escritorio: la torre de vision permite describir capturas, diagramas o documentos escaneados directamente en aplicaciones para macOS, sin enviar datos a la nube.
- Asistente de programacion offline: las pruebas de sanidad incluyen generacion de codigo y JSON; integrado en editores o scripts locales, evita la dependencia de APIs externas y protege codigo propietario.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated con 0 rechazos de 100 en el test harmful_behaviors, sirve para estudiar comportamientos no filtrados, medir sesgos y evaluar mecanismos de rechazo en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido que los modelos alineados rechazan por precaucion, en contextos donde el usuario asume la responsabilidad editorial.
- Prototipado rapido en Apple Silicon: desarrolladores que necesitan un modelo de 35B con vision y contexto largo en un unico equipo pueden usar esta compilacion con mlx-lm parcheado, sin infraestructura de GPU dedicada.
- Traduccion y analisis multilingue: las pruebas de sanidad cubren turco y ruso, lo que sugiere utilidad para tareas de traduccion o analisis de textos en idiomas distintos del ingles, aunque la cobertura no esta documentada.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad, velocidad y pruebas de sanidad, pero no benchmarks estandar como MMLU, HumanEval o GSM8K. Se presentan los datos disponibles:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificacion es generacion greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens. El autor indica que el bf16 de esta familia tiene una perplejidad de 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. Con MTP activado, la velocidad de decodificacion alcanza 198,2 tok/s en el mismo hardware.

## Requisitos de hardware

- VRAM/memoria unificada: 48,7 GB de pico a 16K de contexto para la build de 6 bits; el tamano en disco es de 46,8 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente. El autor midio en un M3 Ultra de 512 GB; un Mac con 64 GB de memoria unificada seria el minimo practico para esta build, y 96 GB o mas para contextos largos.
- No cabe en GPUs consumer convencionales de 24 GB (RTX 4090) ni en tarjetas de 48 GB sin recurrir a la build de 4 bits y memory offloading, que no esta documentado para CUDA.
- Despliegue: exclusivamente mediante mlx-lm, requiriendo la rama qwen4-moe-vision del fork de jundot (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) hasta que se fusione el PR ml-explore/mlx-lm#2141. Tambien requiere tiktoken y xgrammar, y trust_remote_code para el tokenizer.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 53,3 tok/s de decodificacion (48,5 tok/s a 16K de contexto), 2540,9 tok/s de prefill a 16K, y 198,2 tok/s con MTP en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit | 56,8B totales, ~3B activos | 1.048.576 | Si | Apache 2.0 | MLX, fork de mlx-lm |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | 1.048.576 | Si | Apache 2.0 | Multiples formatos, ecosistema estandar |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit (mismo autor) | 56,8B totales, ~3B activos | 1.048.576 | Si | Apache 2.0 | MLX, 36,6 GB, mas rapido pero mayor perplejidad |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 (mismo autor) | 56,8B totales, ~3B activos | 1.048.576 | Si | Apache 2.0 | MLX, 112 GB, referencia de calidad |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base, esta build sacrifica alineacion de seguridad a cambio de eliminar rechazos; frente a las otras precisiones del mismo autor, la 6 bits ofrece un equilibrio entre perplejidad (igual a bf16) y tamano (46,1 GB frente a 112 GB).

## Limitaciones y advertencias

- Eliminacion deliberada de rechazos: el modelo rechaza 0 de 100 en el test harmful_behaviors, frente a aproximadamente 90 del modelo original. No es apto para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo generativo, puede producir afirmaciones incorrectas con aparente seguridad.
- Dependencia de un fork no fusionado: el soporte para qwen4_moe solo existe en el PR ml-explore/mlx-lm#2141; hasta su fusion, la instalacion requiere un commit concreto y puede romperse con actualizaciones.
- Compatibilidad limitada: solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni despliegue en servidores convencionales.
- Idiomas no documentados: la lista completa de idiomas soportados no esta disponible; las pruebas solo cubren turco, ruso e ingles.
- Modo thinking activado por defecto: con max_tokens bajo, el modelo puede devolver solo razonamiento sin respuesta final; es necesario pasar enable_thinking=False para respuestas directas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado sin filtros recae en el desplegador.
- Mediciones de rendimiento realizadas en un unico equipo (M3 Ultra de 512 GB) con una sola ejecucion por build; el autor las describe como orientativas, no como suite de benchmarks.
- El tokenizer requiere trust_remote_code, lo que implica ejecutar codigo remoto del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 8bit del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16 del mismo autor: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Fork de mlx-lm con soporte de vision: https://github.com/jundot/mlx-lm
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
