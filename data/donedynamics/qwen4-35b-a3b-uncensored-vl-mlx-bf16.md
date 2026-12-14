# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 es una conversion en precision bf16 para Apple Silicon (framework MLX) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edicion con rechazo ablacionado ("abliterated") del Qwen4-35B-A3B de Qwen. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, ventana de contexto de 1.048.576 tokens y torre de vision conservada, por lo que acepta entradas de imagen y texto.

El repositorio lo mantiene el usuario donedynamics y anade sobre la edicion original una medicion de la tasa de rechazo en cada precision, ademas de una receta de cuantizacion propia para MLX. La relevancia actual reside en que la arquitectura qwen4_moe aun no esta soportada en la version publicada de mlx-lm (0.32.2), por lo que requiere una rama concreta con un pull request abierto, y en que el modelo incorpora una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El checkpoint ocupa 113,7 GB en disco y esta pensado para equipos Apple Silicon de gran memoria (Mac Studio con M3 Ultra y 512 GB en las mediciones publicadas). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con torre de vision y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 35B (56.823.261.843 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 en este repo; el autor publica tambien builds 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponible (la model card menciona pruebas de sanity en turco y ruso, sin declarar lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, bf16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad de uno de 35B. Incluye una torre de vision que se mantiene en bf16 en todas las builds del autor, y una cabeza de prediccion multi-token (MTP) de una capa MoE con 31 tensores, subida por Qwen el 2026-12-07, que permite decodificacion especulativa: el autor reporta 119,3 tok/s con MTP frente a 63,5 tok/s sin MTP en un M3 Ultra con prompt de 4K y modo thinking desactivado.

El checkpoint es una edicion "abliterated" (ablacion de rechazo) realizada por OpenUncensored sobre el Qwen4-35B-A3B original, y despues convertida a MLX en bf16 por donedynamics. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card detalla la receta de cuantizacion del autor: mantener los mezcladores de hiperconexion (hyper-connection mixers) en bf16, embeddings y lm_head en 8-bit y grupo de tamano 32 para el resto, lo que reduce la perplexidad de 11,945 (4-bit uniforme) a 8,926 (receta publicada) frente a 8,913 del bf16 de referencia.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la plantilla de chat razona por defecto; se puede desactivar con enable_thinking=False).
- Comprension de imagenes (pipeline image-text-to-text) con torre de vision conservada; el autor verifica 4/4 aciertos en una imagen sintetica con formas y texto.
- Generacion de codigo y salida estructurada (JSON) segun las pruebas de sanity del autor.
- Multilingue parcial: las pruebas de sanity incluyen turco y ruso, aunque no se declara lista oficial de idiomas.
- Decodificacion especulativa mediante cabeza MTP (hasta 119,3 tok/s en M3 Ultra segun el autor).
- Sin filtros de rechazo (modelo "uncensored" / abliterated).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo acepta imagenes y texto con 1M de tokens de contexto, adecuado para analizar capturas, diagramas o documentos escaneados en un Mac Studio sin enviar datos a la nube.
- Analisis de documentos largos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, con 3B parametros activos que mantienen el coste de inferencia contenido.
- Generacion de codigo y salida estructurada: las pruebas de sanity del autor confirman respuestas correctas en prompts de codigo y JSON, util para pipelines de extraccion de datos o generacion de configuraciones.
- Investigacion sobre alineacion y rechazo: al ser una edicion abliterated con tasas de rechazo medidas en cada precision, sirve para estudiar como la cuantizacion afecta a la ablacion de rechazo en modelos MoE.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en tareas de razonamiento multi-paso donde la latencia importa.
- Evaluacion de recetas de cuantizacion MLX: el repositorio publica perplexidad, velocidad y memoria de las builds 4/6/8-bit y bf16, util como referencia para decidir el equilibrio entre calidad y recursos en despliegues locales.
- Procesamiento de imagenes en flujo conversacional: la combinacion de torre de vision y contexto largo permite mantener conversaciones multi-turno sobre varias imagenes (cada token image_pad consume una imagen en orden).

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5 (decodificacion greedy de 128 tokens; perplexidad sobre 64 muestras fijas de 512 tokens):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

El autor indica que el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estandar son ruido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 114,4 GB de pico a 16K de contexto para la build bf16; el repo ocupa 113,7 GB en disco (225,6 GB de tamano total del repo en el Hub).
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en Mac Studio con M3 Ultra y 512 GB. No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con al menos ~128 GB de memoria unificada para la build bf16. Las builds 4-bit (36,6 GB) y 6-bit (46,1 GB) del autor reducen el requisito.
- Opciones de despliegue: mlx-lm (rama qwen4-moe-vision del PR ml-explore/mlx-lm#2141, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) con tiktoken y xgrammar; el checkpoint usa el layout de runtime de oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son formatos MLX, no GGUF).
- Latencia y throughput: 46,9 tok/s en decode y 2603,0 tok/s en prefill a 16K para bf16; 63,5 tok/s sin MTP y 119,3 tok/s con MTP en prompt de 4K con thinking desactivado (M3 Ultra, oMLX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (este) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (modelo original) |
| Builds 4bit/6bit/8bit del mismo autor | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La version publicada de mlx-lm (0.32.2) no reconoce la arquitectura qwen4_moe; es necesario instalar la rama del PR ml-explore/mlx-lm#2141 con un commit concreto. El tokenizador es codigo remoto y requiere trust_remote_code.
- El modelo es una edicion abliterated: no aplica filtros de rechazo, lo que implica riesgos de contenido inapropiado o danino en produccion y responsabilidad del operador.
- La cuantizacion puede debilitar la ablacion de rechazo; el autor mide la retencion, pero no se detalla en la informacion disponible el metodo completo.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de evaluacion de fidelidad en la informacion proporcionada.
- Requisitos de memoria muy altos para la build bf16 (114,4 GB de pico), limitada a equipos Apple Silicon de gama alta.
- El modo thinking esta activado por defecto en la plantilla de chat: con max_tokens pequeno puede devolver solo razonamiento sin respuesta final.
- La cabeza MTP se almacena en el layout de oMLX y la rama fijada de mlx-lm la ignora, por lo que la decodificacion especulativa solo esta disponible en oMLX.
- No se declara lista oficial de idiomas soportados; las pruebas multilingues son limitadas (turco y ruso).
- Mediciones de rendimiento de una sola ejecucion en una sola maquina; el autor las califica como guia, no como suite de benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama qwen4-moe-vision: https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluacion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
