# donedynamics/Qwen4-35B-A3B-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mixtura de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, emplea una arquitectura hibrida de atencion lineal y dispersa, y admite una ventana de contexto de 1.048.576 tokens. Esta ficha corresponde a la conversion a formato MLX en bf16 realizada por donedynamics, optimizada para Apple Silicon, que conserva la torre de vision y el cabezal de prediccion multi-token (MTP) del modelo original.

La relevancia de esta publicacion radica en que el formato MLX permite ejecutar un modelo de esta escala en hardware de Apple con memoria unificada abundante, algo que las conversiones genericas a 4 bits degradan notablemente en esta arquitectura. El autor documenta una receta de cuantizacion especifica que preserva los mezcladores de hiperconexion en bf16, mantiene embeddings y `lm_head` en 8 bits y aplica tamano de grupo 32 al resto, reduciendo la perplejidad de 11,945 (cuantizacion uniforme a 4 bits) a 8,926, practicamente identica al bf16 de referencia (8,913).

El modelo cubre tareas de texto e imagen a texto, razonamiento con modo thinking, generacion de codigo y conversacion multi-turno, y se distribuye bajo licencia Apache 2.0. Su ecosistema de ejecucion depende de una rama no fusionada de `mlx-lm`, lo que condiciona su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B por token (segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4bit, 6bit y 8bit del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una mixtura de expertos con 35B parametros nominales y unos 3B activos por token, sobre una arquitectura denominada `qwen4_moe` en el ecosistema MLX. Incorpora atencion hibrida que combina mecanismos lineales y dispersos, y cuatro flujos residuales combinados mediante mezcladores de hiperconexion, modulos pequenos pero sensibles a la cuantizacion. Incluye una torre de vision que permite entrada image-text-to-text, y un cabezal de prediccion multi-token (MTP) de una capa MoE con 31 tensores, publicado por Qwen el 2026-12-07.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de esta conversion no los detalla. La innovacion tecnica destacable es el decodificado especulativo mediante el cabezal MTP: este propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. Segun las mediciones del autor, el MTP eleva la velocidad de decodificacion de 63,7 a 118,1 tokens por segundo en un M3 Ultra.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking activado por defecto en la plantilla de chat, con etiquetas think; puede desactivarse con `enable_thinking=False` para respuestas directas.
- Comprension de imagenes: la build conserva la torre de vision en bf16 y procesa entradas mediante tokens `<|image_pad|>`.
- Generacion de codigo y tareas de instrucciones estructuradas, incluyendo salida en JSON segun las pruebas de sanidad del autor.
- Aritmetica basica y razonamiento numerico, verificado en las pruebas de sanidad (6/6).
- Capacidades multilingues parciales: las pruebas de sanidad incluyen prompts en turco y ruso con resultado correcto.
- Decodificado especulativo mediante cabezal MTP para acelerar la inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion, lo que simplifica pipelines de resumen y extraccion.
- Asistencia sobre capturas y diagramas: la torre de vision permite describir interfaces, leer texto en imagenes y responder preguntas sobre figuras, util en herramientas de soporte y documentacion tecnica.
- Generacion de codigo en estacion de trabajo Apple: la build MLX se ejecuta de forma nativa en Apple Silicon, lo que permite integrarla en editores y scripts locales con velocidades de 42 a 46 tokens por segundo en bf16 y hasta 118 con MTP.
- Prototipado de agentes conversacionales: el modo thinking y el contexto largo permiten mantener historiales extensos y razonamientos intermedios antes de responder, adecuado para asistentes de investigacion.
- Evaluacion de calidad de cuantizacion: los scripts y resultados publicados por el autor sirven como referencia para equipos que necesiten medir el impacto de recetas de cuantizacion en arquitecturas MoE con hiperconexiones.
- Procesamiento por lotes en Mac Studio: con 114,4 GB de memoria pico a 16K de contexto, un equipo con 512 GB de memoria unificada puede alojar el modelo y ejecutar tareas de clasificacion, traduccion o extraccion de forma local sin GPU dedicada.
- Verificacion multimodal controlada: la prueba de vision sintetica (4/4 aciertos sobre formas y texto) respalda su uso en tareas de inspeccion visual sencilla donde se requiera validacion reproducible.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia y perplejidad, no resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son los siguientes, medidos en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5:

| Build | Tamano | Decodificacion | Decodificacion a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La perplejidad de referencia de la familia en bf16 es 8,913 ± 0,151, de modo que las diferencias inferiores a un error estandar se consideran ruido. El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como orientacion, no como suite de benchmarks. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 114,4 GB de memoria pico a 16K de contexto para la build bf16; las builds 4bit, 6bit y 8bit requieren 39,2 GB, 48,7 GB y 62,5 GB respectivamente.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se realizaron en un Mac Studio con M3 Ultra y 512 GB.
- Cabe en GPU de consumo: no en GPU dedicadas convencionales por el volumen de memoria; en el ecosistema Apple requiere equipos con memoria unificada de al menos 128 GB para bf16 y 64 GB para la build 4bit.
- Opciones de despliegue: `mlx-lm` mediante la rama `qwen4-moe-vision` del repositorio de jundot, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, con `tiktoken` y `xgrammar`; tambien oMLX, que lee el layout de runtime e integra el cabezal MTP. La version publicada de `mlx-lm` 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- Latencia y throughput: 46,6 tok/s de decodificacion en bf16 y 118,1 tok/s con MTP en M3 Ultra con prompt de 4K y thinking desactivado; prefill de aproximadamente 2600 tok/s a 16K.
- Tokenizer: requiere `trust_remote_code` por ser codigo remoto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (MLX bf16, esta build) | 56,8B totales, ~3B activos | 1.048.576 | 46,6 tok/s decodificacion en M3 Ultra; perplejidad 8,913 | Apache 2.0 | Hugging Face, requiere rama de `mlx-lm` |
| Qwen4-35B-A3B (MLX 4bit, mismo autor) | 56,8B totales, ~3B activos | 1.048.576 | 61,4 tok/s; perplejidad 8,926 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales, ~3B activos | 1.048.576 | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La version publicada de `mlx-lm` (0.32.2) no soporta la arquitectura `qwen4_moe`; es necesario instalar una rama no fusionada, lo que introduce riesgo de mantenimiento y de cambios incompatibles.
- El tokenizer es codigo remoto y exige `trust_remote_code`, con el riesgo de seguridad asociado.
- El modo thinking esta activado por defecto: con un `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta final.
- La cuantizacion uniforme a 4 bits degrada la perplejidad en aproximadamente un tercio; solo la receta especifica del autor (mezcladores en bf16, embeddings y `lm_head` a 8 bits, grupo 32) mantiene la calidad.
- Las mediciones de rendimiento provienen de ejecuciones unicas en una sola maquina y no constituyen una suite de benchmarks reproducible.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la model card.
- La lista de idiomas soportados no esta documentada; las pruebas multilingues se limitan a turco y ruso.
- El consumo de memoria (114,4 GB en bf16) limita el despliegue a equipos de gama muy alta.
- El soporte de tool calling y de agentes no esta confirmado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados en crudo: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
