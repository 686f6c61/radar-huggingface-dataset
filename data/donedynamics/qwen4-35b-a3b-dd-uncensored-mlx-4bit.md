# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por el usuario donedynamics mediante una tecnica de "abliteracion" de rechazos (eliminacion de las direcciones de rechazo del modelo original). El resultado es un modelo de 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE), pensado exclusivamente para inferencia en Apple Silicon a traves de la libreria MLX.

El modelo parte de la arquitectura qwen4_moe del modelo base, con una ventana de contexto de 1.048.576 tokens y capacidad solo de texto (sin vision). La edicion elimina los mecanismos de rechazo del modelo original: segun el autor, en una prueba de 100 prompts de comportamientos daninos el modelo editado rechaza 0, frente a los aproximadamente 90 rechazos del modelo original.

Es relevante porque combina tres elementos poco habituales: un modelo MoE de gran contexto (1M tokens) adaptado a hardware de consumo de Apple, una receta de cuantizacion mixta que preserva la perplejidad casi intacta (9,173 frente a 9,069 del bf16), y soporte de decodificacion especulativa mediante cabecera de prediccion multi-token (MTP), que eleva el throughput de 120,1 a 212,8 tok/s en un M3 Ultra. Su licencia Apache 2.0 permite uso comercial, aunque la eliminacion de rechazos introduce riesgos relevantes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con mezcladores de hiperconexion sobre cuatro flujos residuales |
| Parametros totales | 57.393.809.315 (segun safetensors); el autor indica 35B nominales, 3B activos por token |
| Parametros activos | 3B por token (aproximado) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits por peso); embeddings y lm_head en 8 bits; mezcladores de hiperconexion en bf16; grupo 32. Existen builds 6bit, 8bit y bf16 |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas; las pruebas de cordura incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no GGUF) |
| Tamano en disco | 36,3 GB (repo de 72,0 GB) |
| Vision | No (existe un modelo hermano VL) |
| Cabecera MTP | Si (una capa MoE, 31 tensores) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, sobre la arquitectura qwen4_moe del modelo base Qwen4-35B-A3B. Una particularidad estructural es el uso de mezcladores de hiperconexion que combinan cuatro flujos residuales; estos modulos son pequenos pero muy sensibles a la cuantizacion, y el autor los mantiene en bf16 para evitar la degradacion de perplejidad. El modelo incorpora una cabecera de prediccion multi-token (MTP) de una capa MoE con 31 tensores, que actua como borrador especulativo: propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que cada token aceptado cuesta un paso en lugar de varios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. La edicion del autor consiste en leer las direcciones de rechazo del modelo original, buscar la intensidad de edicion frente a un presupuesto de deriva medido y verificar el resultado en cada precision con el modo de razonamiento activado y desactivado. La cuantizacion se realizo con una receta mixta: 4 bits con grupo 32 para la mayoria de modulos, embeddings y lm_head en 8 bits, y mezcladores de hiperconexion en bf16, lo que reduce la perplejidad de 11,945 (4 bits uniforme con grupo 64) a 8,926, practicamente igual al bf16 (8,913).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Modo de razonamiento ("thinking mode") activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`.
- Generacion de codigo y estructuras JSON (verificado en las pruebas de cordura del autor).
- Aritmetica basica y tareas de instrucciones (verificado en las pruebas de cordura).
- Capacidades multilingues parciales: las pruebas de cordura incluyen turco y ruso; no hay lista oficial de idiomas.
- Decodificacion especulativa mediante cabecera MTP, que acelera la generacion.
- Sin soporte de vision (el autor remite al modelo hermano VL).
- Sin soporte declarado de tool calling ni function calling en la model card.
- Sin soporte declarado de agentes o razonamiento multi-paso mas alla del modo de razonamiento interno.

## Casos de uso

- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada y responder preguntas sobre ellos sin chunking.
- Asistente de analisis de codigo en local: sobre un Mac Studio con M3 Ultra, permite revisar repositorios grandes, generar parches y explicar fragmentos de codigo sin enviar datos a la nube, gracias a su naturaleza text-only y su despliegue via MLX.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de CI/CD para generar tests, documentacion o mensajes de commit, con la ventaja de ejecutarse en hardware Apple local y evitar costes de API.
- Investigacion sobre seguridad y alineacion: al ser un modelo con rechazos eliminados, sirve para estudiar comportamientos del modelo sin filtros, analizar sesgos y evaluar mecanismos de seguridad en entornos controlados de laboratorio.
- Prototipado de chatbots sin restricciones de contenido: para aplicaciones creativas o de ficcion que requieran respuestas sin rechazos tematicos, aunque con las advertencias de la seccion de limitaciones.
- Traduccion y procesamiento multilingue: con contexto largo y capacidades verificadas en turco y ruso, adecuado para traduccion de documentos extensos o analisis de corpus multilingues.
- Generacion de resumenes de reuniones o transcripciones largas: el contexto de 1M tokens permite procesar transcripciones completas de horas de duracion sin truncar.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La decodificacion es generacion codiciosa de 128 tokens; la perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de referencia de esta familia es 9,069 ± 0,154.

| Build | Tamano | Decodificacion | Decodificacion @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

Con MTP activado en oMLX, el autor reporta 212,8 tok/s frente a 120,1 tok/s sin MTP (M3 Ultra, prompt de 4K, thinking off). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 38,3 GB de memoria pico a 16K de contexto para el build 4bit; el modelo ocupa 35,7 GB en disco y 36,3 GB en el repo.
- Hardware objetivo: Apple Silicon. El autor mide sobre un Mac Studio con M3 Ultra y 512 GB de RAM unificada; no se documentan pruebas en otras plataformas.
- No es compatible con GPUs NVIDIA de forma nativa: el formato es MLX (safetensors MLX), no GGUF, por lo que no se puede usar directamente con llama.cpp, vLLM, TGI u Ollama.
- Opciones de despliegue: `mlx-lm` (version de desarrollo, requiere el PR ml-explore/mlx-lm#2140 y la rama `qwen4-moe`), y oMLX con soporte de MTP.
- Latencia y throughput: 61,4 tok/s en decodificacion y 2608 tok/s en prefill a 16K de contexto (4bit, M3 Ultra); 212,8 tok/s con MTP en oMLX.
- Requiere `trust_remote_code` por el tokenizer de codigo remoto.
- Para builds mayores: 6bit requiere 47,8 GB de memoria pico; 8bit, 61,6 GB; bf16, 113,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B (3B activos) | 1.048.576 | MLX 4bit | Apache 2.0 | Hugging Face, 88 descargas |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | safetensors | Apache 2.0 | Hugging Face |
| Builds 6bit/8bit/bf16 del mismo autor | 35B (3B activos) | 1.048.576 | MLX | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa natural es con el modelo base sin editar, que mantiene los rechazos (aproximadamente 90 de 100 en la prueba de comportamientos daninos) y no incluye la receta de cuantizacion mixta ni el soporte MTP empaquetado.

## Limitaciones y advertencias

- Modelo "abliterated" (sin rechazos): responde a practicamente cualquier solicitud, incluidos contenidos daninos. No es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion: no se han publicado benchmarks de fidelidad factual; el modo de razonamiento por defecto puede devolver solo razonamiento si `max_tokens` es pequeno.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base, agravados por la eliminacion de rechazos.
- Limitaciones de idioma: no hay lista oficial de idiomas soportados; las pruebas solo cubren turco y ruso ademas del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado.
- Dependencia de una version de desarrollo de `mlx-lm`: la version publicada (0.32.2) no reconoce la arquitectura qwen4_moe; hasta que se fusione el PR, requiere instalar desde una rama concreta.
- Solo Apple Silicon: no hay soporte para CUDA, ROCm ni CPU generica en este formato.
- Solo texto: no procesa imagenes; para vision hay que usar el modelo hermano VL.
- El modelo base tiene 57.393.809.315 parametros reales segun safetensors, aunque el autor lo denomine 35B; conviene verificar el conteo antes de planificar recursos.
- Sin soporte declarado de tool calling ni function calling, lo que limita su uso en pipelines de agentes.
- El rendimiento medido corresponde a una sola maquina y ejecuciones unicas; el propio autor lo califica de guia, no de suite de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
