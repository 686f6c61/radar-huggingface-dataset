# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 es una conversion a formato MLX en precision bf16 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edicion con el mecanismo de rechazo ablacionado (abliterated) del Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario donedynamics y esta orientado exclusivamente a Apple Silicon, con soporte de vision (torre visual conservada) y una ventana de contexto de 1.048.576 tokens.

La arquitectura es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite velocidades de decodificacion altas para su tamano en hardware de Apple. El repositorio anade sobre la edicion original mediciones de la tasa de rechazo (refusal) en cada precision, algo que los editores del modelo base habian dejado sin medir.

Su relevancia radica en tres puntos: es una de las primeras conversiones MLX de esta arquitectura `qwen4_moe` (que requiere una rama no fusionada de `mlx-lm`), incluye una receta de cuantizacion especifica que preserva los mixers de hiperconexion en bf16 para evitar la perdida de perplejidad, y documenta metricas de rendimiento reales en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 56.823.261.843 (metadatos Hub); ~35B segun model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (este repo); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pruebas en turco y ruso, pero no declara lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano en disco | 113,7 GB (bf16); el repo completo ocupa 225,6 GB |
| Pipeline | image-text-to-text |
| Requiere codigo remoto | Si (`trust_remote_code`), por el tokenizador |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con unos 35.000 millones de parametros totales de los que aproximadamente 3.000 millones se activan por token. Incluye una torre de vision que permite entrada de imagen y texto, y una cabeza de prediccion multi-token (MTP) compuesta por una capa MoE y 31 tensores, orientada a decodificacion especulativa. La model card menciona "hyper-connection mixers" que mezclan cuatro flujos residuales del modelo, un componente sensible a la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base Qwen4-35B-A3B. La edicion "uncensored" proviene de una ablacion de rechazo (refusal ablation) realizada por OpenUncensored sobre el modelo original; el autor de este repo no detalla la metodologia de esa ablacion. La innovacion tecnica documentada por donedynamics es la receta de cuantizacion: mantener los mixers de hiperconexion en bf16, embeddings y `lm_head` en 8 bits, y grupo de cuantizacion 32 en el resto, lo que reduce la perplejidad de 11,945 (4-bit uniforme) a 8,926 frente a 8,913 del bf16 original.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat; se puede desactivar con `enable_thinking=False`.
- Comprension de imagenes (image-text-to-text): la torre de vision se conserva en bf16.
- Generacion de codigo, matematicas y respuestas estructuradas (JSON), verificadas en las pruebas de "sanity" del autor (6/6 prompts superados).
- Capacidades multilingues parciales: se mencionan pruebas en turco y ruso.
- Decodificacion especulativa mediante cabeza MTP (hasta 120,7 tok/s en M3 Ultra segun la model card).
- El mecanismo de rechazo esta ablacionado, por lo que el modelo no rechaza peticiones que el Qwen4 original filtraria.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, adecuado para usuarios que quieren inferencia privada en Apple Silicon sin depender de la nube.
- Analisis de documentos largos con imagenes: gracias a la ventana de 1.048.576 tokens y a la torre de vision, permite procesar informes extensos con figuras o capturas en una sola pasada.
- Generacion de codigo en local: las pruebas de sanity incluyen generacion de codigo y JSON; puede integrarse en editores o scripts de automatizacion en equipos Mac Studio o Mac Pro con memoria unificada amplia.
- Investigacion sobre alineacion y seguridad: al ser una edicion abliterated con tasas de rechazo medidas por precision, sirve para estudiar el efecto de la ablacion sobre el comportamiento del modelo.
- Evaluacion de cuantizacion en MLX: el repo proporciona recetas y resultados de perplejidad por precision, util para ingenieros que quieran replicar el pipeline `convert_qwen4.py`.
- Prototipado de aplicaciones multimodal: la combinacion de vision y texto con pipeline `image-text-to-text` facilita demos de descripcion de imagenes, extraccion de texto en imagenes (OCR ligero) y respuesta a preguntas visuales.
- Benchmarking de decodificacion especulativa: la cabeza MTP incluida permite medir ganancias de throughput con y sin speculation en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas propias de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, `mlx` 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La model card indica 64,0 tok/s en decodificacion y 120,7 tok/s con MTP en M3 Ultra con oMLX (prompt de 4K, thinking desactivado). La perplejidad se midio con 64 muestras fijas de 512 tokens; el bf16 de la familia se situa en 9,035 ± 0,153, por lo que diferencias menores a un error estandar son ruido. La prueba de vision (imagen sintetica 640x480 con circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026") obtuvo 4/4.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 114,4 GB de pico en bf16 a 16K de contexto; 39,2 GB en 4-bit, 48,7 GB en 6-bit y 62,5 GB en 8-bit.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M3 Ultra de 512 GB es la configuracion de referencia). No es compatible con GPUs NVIDIA/AMD en este formato, al ser pesos MLX.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con al menos ~128 GB de memoria unificada para bf16, o ~64 GB para las variantes 4-bit/6-bit.
- Opciones de despliegue: `mlx-lm` (rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, commit 9e1accb) y oMLX. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 46,9 tok/s en bf16 (42,9 tok/s a 16K de contexto); prefill ~2600 tok/s a 16K. Con MTP se reportan hasta 120,7 tok/s.
- Dependencias adicionales: `tiktoken` y `xgrammar`, y `trust_remote_code` obligatorio para el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (este) | ~35B totales, ~3B activos | 1.048.576 | apache-2.0 | MLX, Apple Silicon | Vision, MTP, abliterated |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales, ~3B activos | no disponible | no disponible | HF (formato original) | Modelo base de esta conversion |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | no disponible | HF | Modelo original sin ablacion |
| Builds 4bit/6bit/8bit del mismo autor | ~35B totales, ~3B activos | 1.048.576 | apache-2.0 | MLX, Apple Silicon | Misma familia, menor huella de memoria |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al estar el mecanismo de rechazo ablacionado, el modelo puede generar contenido que el Qwen4 original bloquearia; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de tasas de alucinacion en la informacion disponible.
- La cuantizacion a 4 bits uniforme degrada la perplejidad un tercio (de 8,913 a 11,945); solo la receta especifica del autor (mixers en bf16, grupo 32) mantiene la calidad.
- Requiere una rama no fusionada de `mlx-lm` (PR #2141) y `trust_remote_code`; la API puede cambiar cuando se fusione el PR.
- El modo thinking esta activado por defecto; con `max_tokens` bajo se puede devolver solo razonamiento sin respuesta final.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar para GPUs convencionales en este repo.
- La lista de idiomas soportados no esta declarada oficialmente; solo hay evidencia anecdotica de pruebas en turco y ruso.
- La cabeza MTP se almacena en el layout de oMLX; `mlx-lm` la ignora, por lo que la decodificacion especulativa solo funciona en oMLX.
- El repo ocupa 225,6 GB en total, lo que exige espacio en disco considerable para descargar todas las variantes.

## Enlaces

- Repositorio principal: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
