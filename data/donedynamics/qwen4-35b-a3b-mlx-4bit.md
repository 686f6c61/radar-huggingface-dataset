# donedynamics/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Emplea una arquitectura hibrida de atencion lineal y dispersa, soporta un contexto de 1.048.576 tokens y esta disenado exclusivamente para texto. Esta ficha cubre la conversion a 4 bits en formato MLX publicada por el usuario donedynamics, orientada a ejecucion local en Apple Silicon.

La relevancia de esta build concreta reside en su receta de cuantizacion no uniforme: un `mlx_lm.convert -q` estandar degrada la perplejidad del modelo en torno a un tercio en esta arquitectura, mientras que la receta publicada mantiene los mixers de hiperconexion en bf16, embeddings y `lm_head` en 8 bits y el resto en 4 bits con grupo de 32, logrando una perplejidad de 8,926 frente a los 8,913 del modelo en bf16.

El paquete incluye la cabeza de prediccion multi-token (MTP) de Qwen, que permite decodificacion especulativa con aceleraciones medidas de hasta 4,37x en tareas de edicion de copia. Requiere una rama especifica de `mlx-lm` no publicada en la version estable en el momento de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa (`qwen4_moe`) |
| Parametros totales | 57.393.809.315 (segun safetensors); 35B nominales, 3B activos por token |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media): mixers de hiperconexion en bf16, embeddings y `lm_head` en 8 bits, resto 4 bits con grupo 32. Existen builds 6 bits y 8 bits uniformes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 36,3 GB en disco (repo de 72,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante mixers de hiperconexion, atencion hibrida que alterna mecanismos lineales y dispersos, y una ventana de contexto de 1M tokens. La build MLX anade una cabeza de prediccion multi-token compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que actua como modelo borrador para decodificacion especulativa: propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que cada token emitido sigue siendo decision del modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica destacable de esta conversion es la receta de cuantizacion selectiva descrita en el resumen, junto con la integracion de la cabeza MTP en el layout de ejecucion de oMLX.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking activado por defecto en la plantilla de chat (etiquetas think); desactivable con `enable_thinking=False`.
- Generacion de codigo y salida estructurada en JSON (verificado en las pruebas de sanidad del autor).
- Aritmetica basica y tareas de instrucciones cortas (verificado en las pruebas de sanidad).
- Capacidades multilingues parciales: las pruebas de sanidad incluyen turco y ruso con resultado correcto, aunque no hay listado oficial de idiomas.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de 1,52x a 4,37x segun el tipo de prompt.
- Sin soporte de vision: el autor remite a la variante VL para imagenes.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo extensas en una sola pasada sobre un Mac Studio con memoria unificada suficiente.
- Asistente de programacion en Apple Silicon: la build 4 bits ocupa 35,7 GB y genera codigo a 61,3 tok/s en decodificacion, lo que permite integrarla en editores locales sin depender de la nube.
- Edicion y reescritura de texto a alta velocidad: con MTP activado, tareas de edicion de copia alcanzan 487,1 tok/s con 100% de aceptacion de borradores, adecuado para pipelines de revision masiva de textos.
- Servicio de inferencia con API compatible con OpenAI: mediante `omlx serve`, el modelo se expone como endpoint local para integrarse en aplicaciones existentes que ya consumen la API de OpenAI.
- Analisis de conversaciones y atencion al cliente: el contexto de 1M tokens permite mantener historiales completos de interaccion sin truncamiento, con respuestas directas si se desactiva el modo thinking.
- Prototipado e investigacion en entornos con privacidad estricta: al ejecutarse integramente en local con licencia Apache 2.0, es apto para datos que no pueden salir de la maquina.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye builds 4, 6, 8 bits y bf16 con el mismo harness, util para estudiar el impacto de la cuantizacion en arquitecturas MoE hibridas.

## Benchmarks y rendimiento

El autor publica mediciones propias en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La decodificacion es generacion greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens (bf16 de referencia: 8,913 ± 0,151).

| Build | Tamano | Decodificacion | Decodificacion @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con cabeza MTP (4 bits, thinking desactivado):

| Prompt | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|
| 4K | 119,4 tok/s | 181,7 tok/s | 1,52x | 87% |
| Edicion de copia | 111,5 tok/s | 487,1 tok/s | 4,37x | 100% |

El autor advierte que son ejecuciones unicas en una sola maquina, orientativas y no una suite de benchmarks. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 38,3 GB de pico con contexto de 16K en la build 4 bits; el bf16 requiere 113,6 GB.
- Hardware medido: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada. No hay mediciones en otros chips.
- Viabilidad en consumer: la build 4 bits (35,7 GB en disco) encaja en equipos Apple Silicon con 48 GB o mas de memoria unificada; la 6 bits requiere al menos 64 GB y la 8 bits al menos 96 GB.
- Despliegue: `mlx-lm` con la rama `qwen4-moe` (PR ml-explore/mlx-lm#2140) y `trust_remote_code`, o oMLX con API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`.
- Throughput: 61,3 tok/s en decodificacion y 2608,9 tok/s en prefill a 16K sin MTP; hasta 181,7 tok/s con MTP en prompts de 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Perplejidad (medida del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX 4bit (esta ficha) | 57,4B | ~3B | 1.048.576 | 8,926 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B MLX 6bit | 57,4B | ~3B | 1.048.576 | 8,923 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B MLX 8bit | 57,4B | ~3B | 1.048.576 | 8,920 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B bf16 | 57,4B | ~3B | 1.048.576 | 8,913 | Apache 2.0 | Hugging Face, MLX |

Las unicas alternativas documentadas en la informacion proporcionada son las otras builds de cuantizacion del mismo modelo; no hay datos de modelos de terceros comparables (por ejemplo, otras familias MoE de tamano similar) en la informacion disponible.

## Limitaciones y advertencias

- Requiere una rama no fusionada de `mlx-lm` (PR #2140); la version estable 0.32.2 no reconoce la arquitectura `qwen4_moe`. Esto implica dependencia de un commit fijo y riesgo de ruptura en actualizaciones.
- El tokenizador es codigo remoto y exige `trust_remote_code`, con el riesgo de seguridad asociado.
- Solo texto: no procesa imagenes; para vision hay que usar la variante VL.
- El modo thinking esta activado por defecto; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final.
- La cuantizacion uniforme a 4 bits degrada la perplejidad en torno a un tercio en esta arquitectura; usar la receta publicada o builds de mayor precision si la calidad es critica.
- Las mediciones provienen de una sola maquina (M3 Ultra) y ejecuciones unicas; no deben extrapolarse a otro hardware.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La lista de idiomas soportados no esta publicada; las pruebas multilingues se limitan a turco y ruso en seis prompts cortos.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias (rama de mlx-lm, oMLX) deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Harness de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
