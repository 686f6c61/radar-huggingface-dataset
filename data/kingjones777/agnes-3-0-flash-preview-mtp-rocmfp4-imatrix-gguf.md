# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo Agnes-3.0-Flash (versión Preview) publicada por el usuario kingjones777. El modelo base, desarrollado por Agnes-AI, es un transformer denso de 33.000 millones de parámetros con una ventana de contexto de 262.144 tokens y capacidad multimodal de texto e imagen. Esta variante concreta está optimizada para hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con GPU Radeon 8060S), empleando el formato de cuantización ROCmFP4 con calibración mediante matriz de importancia (imatrix).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware AMD de consumo o semi-profesional con 128 GB de memoria unificada, algo poco habitual en modelos de 33B con contexto de 262K. La cuantización imatrix reduce la divergencia KL respecto al modelo BF16 en un 11,6 % (tier STRIX_LEAN) y un 16,4 % (tier COHERENT) sin aumentar el tamaño del archivo. Incluye además una cabeza MTP (multi-token prediction) integrada para decodificación especulativa y un proyector de visión en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 72 capas de tronco (54 capas delta-rule y 18 capas globales), cabeza MTP integrada para decodificación especulativa, proyector de visión |
| Parametros totales | 33B (dato de la model card del cuantizador; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); 131.072 tokens cargados en la medición de referencia |
| Tipos de cuantizacion | ROCmFP4 en dos tiers: Q4_0_ROCMFP4_STRIX_LEAN (16,82 GiB) y Q4_0_ROCMFP4_COHERENT (17,77 GiB); proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo imatrix separado en formato GGUF |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash es un transformer denso de 33B parámetros con 72 capas de tronco, de las cuales 54 son capas delta-rule y 18 son capas globales. La model card del cuantizador menciona que el modelo incorpora una cabeza MTP (multi-token prediction) integrada que actúa como drafter para decodificación especulativa, y un proyector de visión para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta variante es la calibración mediante matriz de importancia (imatrix) sobre el formato ROCmFP4. El cuantizador ROCmFP4 dispone de una ruta de cuantización ponderada por importancia: con `--imatrix`, la escala de cada bloque se elige mediante una búsqueda exhaustiva que minimiza el error ponderado por la intensidad con que las activaciones de calibración usan cada peso, en lugar de la selección no ponderada por defecto. La calibración se realizó sobre el GGUF BF16 con 129 chunks de 512 tokens (calibration_datav3.txt de bartowski), cubriendo 558 entradas (todos los pesos matmul de las 72 capas del tronco). El archivo imatrix resultante tiene sha256 `eb66b219d8bb057b78b933e5b78042fc47e028415d626690883c8c8f72707a09`.

## Capacidades

- Generación de texto y razonamiento con modo thinking opcional (activado por petición mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo).
- Capacidad multimodal de texto e imagen (pipeline `image-text-to-text`), con proyector de visión en BF16.
- Generación de código: la medición de referencia reporta 32,6 tok/s en prompts de código.
- Tool calling / function calling: la medición reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Decodificación especulativa mediante cabeza MTP integrada (drafter `mtp`, profundidad 3 en el comando de ejemplo).
- Caché de prompt: la medición reporta 6.961 tokens cacheados de 6.986 en el segundo turno.
- Contexto largo: 131.072 tokens cargados en la medición de referencia, con 262.144 tokens de ventana en el modelo base.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: el modelo gestiona conversaciones multi-turno con caché de prompt (6.961 de 6.986 tokens reutilizados en el segundo turno) y contexto de hasta 131.072 tokens, lo que permite mantener historiales largos sin reenvío completo.
- Análisis de documentos e imágenes en local: al ser multimodal con proyector de visión BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo en un único flujo, sin depender de APIs externas.
- Generación de código asistida en IDE: con tool calling (7/8 en la medición) y 32,6 tok/s en prompts de código, es adecuado para autocompletado, refactorización y llamadas a herramientas en pipelines de desarrollo locales.
- Agentes multi-paso con decodificación especulativa: la cabeza MTP integrada acelera la generación en tareas de razonamiento encadenado, útil para agentes que ejecutan varias llamadas a herramientas por petición.
- Procesamiento de contexto largo para investigación: 131.072 tokens cargados permiten resumir o consultar corpus extensos (artículos, informes, transcripciones) en una sola ventana sin fragmentación agresiva.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en hardware local con llama.cpp o Super Roc y licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la máquina.
- Evaluación comparativa de cuantizaciones: los tiers STRIX_LEAN y COHERENT con y sin imatrix permiten medir el impacto de la calibración en calidad (KLD, PPL, acuerdo top-1) sobre el mismo modelo y hardware.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización frente al GGUF BF16 sobre wikitext-2 test (40 chunks × 1.023 tokens puntuados = 40.920 tokens, `-c 2048`):

| Tier | Build | Tamano | KLD vs BF16 | Same top-1 | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| Q4_0_ROCMFP4_STRIX_LEAN | standard | 16,82 GiB | 0,0438 ± 0,0010 | 91,29 % | 6,4877 ± 0,0792 (x1,0250) | 0,4262 |
| Q4_0_ROCMFP4_STRIX_LEAN | imatrix | 16,82 GiB | 0,0387 ± 0,0010 | 91,52 % | 6,4269 ± 0,0777 (x1,0154) | 0,3863 |
| Q4_0_ROCMFP4_COHERENT | standard | 17,77 GiB | 0,0385 ± 0,0009 | 91,39 % | 6,4290 ± 0,0780 (x1,0157) | 0,3765 |
| Q4_0_ROCMFP4_COHERENT | imatrix | 17,77 GiB | 0,0322 ± 0,0008 | 92,11 % | 6,4004 ± 0,0772 (x1,0112) | 0,3131 |

La mejora imatrix es de -11,6 % en KLD medio para STRIX_LEAN (3,5σ) y -16,4 % para COHERENT (5,4σ), con mejora en el percentil 99 de -9,3 % y -16,8 % respectivamente.

Métricas de inferencia medidas en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez:

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 446,3 |
| Prompt tok/s (p8k) | 440,5 |
| Generación tok/s (p1k) | 25,5 |
| Generación tok/s (p8k) | 34,86 |
| Generación de código tok/s | 32,6 (media de 2 prompts) |
| Tool calls (requeridos / automáticos) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheados / prompt) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | mtp |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 16,82 GiB para el tier STRIX_LEAN y 17,77 GiB para COHERENT (solo pesos del modelo); hay que sumar el proyector de visión BF16, el archivo imatrix y la caché KV para 131.072 tokens.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, 128 GB de memoria unificada, GPU Radeon 8060S, gfx1151). Las mediciones se realizaron en esta configuración.
- GPU recomendadas: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) es el objetivo declarado. No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en hardware AMD Strix Halo con 128 GB de memoria unificada; no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo, con soporte de decodificación especulativa MTP), Lemonade (configuración de binario ROCm y pull del modelo), y llama.cpp/ggml como base. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 446,3 tok/s de prompt processing (p1k), 440,5 tok/s (p8k), 25,5 tok/s de generación (p1k), 34,86 tok/s (p8k), 32,6 tok/s en código, con carga en 4 s.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación más directa disponible es con la build estándar del mismo modelo y tier (sin imatrix), cuyos resultados se incluyen en la tabla de benchmarks: el tier imatrix STRIX_LEAN (KLD 0,0387) iguala dentro del margen de error al tier estándar COHERENT (KLD 0,0385) con 0,95 GiB menos de tamaño. Otras alternativas de 33B con contexto de 262K y licencia Apache 2.0 no están documentadas en la información disponible.

## Limitaciones y advertencias

- El recuento de parámetros del repo no está verificado; el dato de 33B proviene de la model card del cuantizador y no debe usarse para inferir tamaño de pesos o VRAM.
- Es una cuantización de 4 bits: existe pérdida de calidad frente al BF16 (KLD de 0,0322 a 0,0438 según tier), y el percentil 99 de KLD alcanza 0,3131–0,4262, lo que indica colas de error no despreciables en algunos tokens.
- El rendimiento medido corresponde exclusivamente a Ryzen AI Max+ 395 con Super Roc 0.20.0; no hay datos de latencia o throughput en otras GPU o motores.
- La calibración imatrix se realizó sobre un corpus comunitario (calibration_datav3.txt de bartowski) y la evaluación sobre wikitext-2 test; el comportamiento en dominios muy alejados (código, multilingüe, visión) no está cuantificado.
- El modelo base es una versión Preview; puede cambiar y no se garantiza estabilidad de la API o del comportamiento.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.0-Flash y de las herramientas ROCmFPX/llama.cpp utilizadas.
- El comando de ejemplo desactiva el modo thinking por defecto; para razonamiento explícito debe activarse por petición, lo que incrementa el número de tokens generados y reduce el throughput efectivo.
- La caché KV para 131.072 tokens consume memoria adicional no cuantificada en la model card; en configuraciones con menos de 128 GB puede ser necesario reducir el contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build estándar (sin imatrix): https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
