# LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF

## Resumen

Kimi-K3.1-Pro-E8RM13-Coder-GGUF es una cuantización especializada del modelo base moonshotai/Kimi-K3.1-Pro, publicada por LuminaryAnalytics. Se trata de una familia de checkpoints GGUF obtenidos mediante la técnica GeoTier-DomainCarve, que poda expertos en frío de la arquitectura MoE del modelo original para especializarlo en cargas de trabajo de código y matemáticas, sin recuantizar los pesos supervivientes (bit-exact).

El modelo base es un MoE de aproximadamente 2,8 billones de parámetros totales con 104B activos, 896 expertos enrutados por capa y top-16 activos más un experto compartido, distribuidos en 92 capas MoE. La cuantización E8RM13 reduce el peso desde 5,6 TB en BF16 hasta 239,23 GB (variante 336E) o 383,40 GB (variante 560E), lo que permite ejecutarlo en equipos de escritorio con memoria unificada o GPUs de consumo alta con RAM del sistema.

Su relevancia radica en que demuestra que es posible servir modelos frontera de escala billonaria en hardware local mediante poda estructurada guiada por trazas reales de enrutamiento, manteniendo cobertura de calidad verificada en tareas de programación y álgebra multistep.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (92 capas MoE, 896 expertos enrutados + 1 compartido, top-16 activos, enrutamiento sigmoide sin agrupar) |
| Parametros totales | 1.077.579.296.032 (~1,08 billones en metadatos del Hub; la model card declara 2,8T) |
| Parametros activos | 104B (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | E8RM13 (formato propietario GeoTier); variantes 336E (0,68 bpw efectivo), 560E (1,09 bpw efectivo), 672E, 448E y full 896E |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (16 splits); checkpoint especulativo auxiliar DSpark-Q8_0 / DSpark-Q4_0 |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura MoE con enrutamiento sigmoide puro sin agrupación (`moe_renormalize = true`, `n_group = 0`), 896 expertos enrutados por capa y top-16 activos más un experto compartido, repartidos en 92 capas MoE. Esta cuantización no reentrena el modelo: aplica GeoTier-DomainCarve, que traza el router original con `p = 1.0` (sin poda) sobre 36 segmentos de calibración de código y matemáticas (4.227 tokens, 388.884 eventos de enrutamiento token-capa) que cubren Rust, Python, CUDA/C++, TypeScript, shell/DevOps y álgebra multistep, sin fuga de benchmarks. Con esas trazas se podan expertos en frío y se recortan los 460 tensores del eje de expertos (92 capas × 5: `ffn_gate_inp.weight`, `exp_probs_b.bias`, `ffn_gate_exps.weight`, `ffn_up_exps.weight`, `ffn_down_exps.weight`) de forma bit-exacta. Como los logits del router sigmoide se calculan de forma independiente por experto, eliminar expertos poco activados no altera los pesos ni los logits de los expertos supervivientes.

La cuantización E8RM13 se implementa con kernels CUDA fusionados zero-sync (`GeoTier v12.1`/`v12.13`, repositorio Luminary-Analytics/GeoTier-E8G2) y se acompaña de decodificación especulativa con un modelo borrador DSpark-Q8_0 (2,64 GB, `p_min=0.35`, `n_max=7`, `n_min=0`). La versión v12.13 añade fusión SiTU + `KIMI_RES_MIX` y reduce en 4.270 lanzamientos de GPU por token en Metal y CUDA `sm_120`. La v2 de los checkpoints (2026-12-21) se recortó con una traza combinada de chat XTML, tool-calling multiturno y código, lo que eleva la cobertura de enrutamiento XTML entre 18 y 32 puntos porcentuales.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Especialización en código: Rust, Python, CUDA/C++, TypeScript, shell y DevOps.
- Razonamiento matemático multistep (por ejemplo, resolución de ecuaciones y álgebra simbólica).
- Soporte de chat con plantilla Jinja XTML integrada y modo de razonamiento configurable (`thinking_effort`).
- Tool calling nativo con salida estructurada OpenAI `tool_calls`.
- Ejecución de agentes multiturno con múltiples llamadas a herramientas en paralelo (verificado con 3 llamadas paralelas).
- Decodificación especulativa compatible con modelo borrador DSpark y modo `ngram-mod`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de programación local en estación de trabajo: con la variante 336E (239,23 GB) cabe en memoria unificada de un Mac Studio M3 Ultra de 256 GB y permite editar ficheros de código de 128 tokens con latencias de 20-23 tok/s, suficiente para un flujo interactivo de edición agéntica sin depender de la nube.
- Agente de refactorización multistep en GPU de 96 GB: la variante 560E (383,40 GB) con caché Tier-2 en RAM y una RTX PRO 6000 Blackwell alcanza 23,01 tok/s en agregado de 6 turnos con 92,7% de aceptación del borrador especulativo, adecuado para pipelines de cambios encadenados sobre repositorios medianos.
- Servidor de completado de código en estación con RTX 5090 de 32 GB: la variante 336E mantiene el 99,8% de los pesos residentes en RAM (32,05 GiB de VRAM usada, 0,007 GiB/token de lectura NVMe) y rinde 15,10-19,04 tok/s, viable para autocompletado en IDE con latencia aceptable.
- Automatización de DevOps y scripting: las trazas de calibración cubren shell y DevOps, por lo que el modelo puede generar y revisar scripts de despliegue, ficheros de infraestructura y comandos de CI/CD con tool calling para ejecutar y validar pasos.
- Resolución de problemas matemáticos asistida: el modelo pasa las puertas de calidad de álgebra multistep (`3x+7=28 → x=7`), por lo que puede usarse como tutor o validador en pipelines de generación de ejercicios y comprobación simbólica.
- Evaluación de código en entornos aislados: al ser un GGUF MIT ejecutable con llama.cpp y soportar decodificación especulativa, puede desplegarse en un contenedor con O_DIRECT sobre NVMe para benchmarks reproducibles sin depender de servicios externos.
- Generación de kernels CUDA/C++: la especialización en CUDA/C++ y el soporte de tool calling permiten integrarlo en flujos que compilan, ejecutan y corrigen kernels en bucle.

## Benchmarks y rendimiento

| Variante y hardware | VRAM usada | Acierto Tier-2 RAM | Lectura NVMe sincronizada | 6 turnos agregado | Edición en caliente | Edición pico | Edición `lumi` 128t | Puerta de calidad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 336E (96 GB Blackwell + 180 GiB RAM, VRAM-First CC) | 93,3 GiB | 97,5% | 0,027 GiB/t | 23,01 tok/s | 29,23 tok/s | 33,02 tok/s | 20,37-22,99 tok/s | Pasa (`dijkstra`, `lumi`, `3x+7=28→x=7`) |
| 336E (límite estricto 32 GB RTX 5090 + 196 GiB RAM) | 32,05 GiB | 99,8% | 0,007 GiB/t | 15,10 tok/s | 18,35 tok/s | 19,04 tok/s | 9,40-11,03 tok/s | Pasa (`dijkstra`, `lumi`) |
| 560E (96 GB RTX PRO 6000 Blackwell) | no disponible | no disponible | no disponible | 18,38 tok/s | 25,92 tok/s | 29,55 tok/s | no disponible | 100% pass en puertas de código y álgebra |

Cobertura de enrutamiento medida sobre la curva Zipf de 896 expertos (código + matemáticas, held-out):

| Expertos mantenidos por capa | Fracción | Cobertura bruta top-16 | Cobertura ponderada por rango | Tamaño GGUF total |
|---:|---:|---:|---:|---:|
| 896 / 896 (completo) | 100,0% | 100,00% | 100,00% | 599,66 GB (558,48 GiB) |
| 672 / 896 | 75,0% | 97,07% | 97,90% | ~455 GB |
| 560 / 896 (`560E/`) | 62,5% | 93,57% | 95,21% | 383,40 GB (357,07 GiB) |
| 448 / 896 | 50,0% | 88,38% | 91,03% | ~311 GB |
| 336 / 896 (`336E/`) | 37,5% | 80,93% | 84,73% | 239,23 GB (222,80 GiB) |

Con la actualización v12.13 y `DSpark-Q8_0` sobre un Mac Studio M3 Ultra de 256 GB, la variante 336E-v2 alcanza 45,07 tok/s en prefill Lumi (2,11× frente a v12.2) y 8,41-14,98 tok/s en decode Lumi en vivo, reduciendo el tiempo de pared de 3 llamadas a herramientas en paralelo 2,29× (de 135,6 s a 59,25 s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32,05 GiB para la variante 336E con caché Tier-2 en RAM del sistema; 93,3 GiB para la 336E en configuración VRAM-First; la 560E requiere 96 GB de VRAM más RAM del sistema para la caché Tier-2 (357,07 GiB de pesos totales).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), NVIDIA RTX 5090 (32 GB) para la 336E con streaming desde RAM, y Apple Mac Studio M3 Ultra con 256 GB de memoria unificada para la 336E completa en memoria (sin streaming SSD).
- Cabe en GPU de consumo: la 336E cabe en una RTX 5090 de 32 GB con el 99,8% de los pesos residentes en RAM del sistema (196 GiB) y lectura NVMe de 0,007 GiB/token.
- Opciones de despliegue: llama.cpp con soporte GGUF y kernels GeoTier E8RM13 (Metal y CUDA `sm_120`), servidor compatible con `/v1/chat/completions` y `tool_calls` de OpenAI, y CLI `lumi geotier start kimi-k3.1-pro-coder-336e`. Para GPU discretas con cachés Tier-1 MoE hay que omitir `--spec-type ngram-mod` y usar `--spec-type draft-dspark --spec-draft-model Kimi-K3.1-Pro-DSpark-Q8_0.gguf --spec-draft-n-max 7 --spec-draft-n-min 0 --spec-draft-p-min 0.35`.
- Latencia y throughput estimados: 33,02 tok/s pico y 23,01 tok/s en 6 turnos sobre RTX PRO 6000 Blackwell (336E); 19,04 tok/s pico sobre RTX 5090 (336E); 29,55 tok/s pico sobre RTX PRO 6000 Blackwell (560E); 45,07 tok/s prefill y 8,41-14,98 tok/s decode Lumi en Mac Studio M3 Ultra con v12.13.
- Flags obligatorios para chat y tool calling: `--jinja --reasoning-format auto --chat-template-kwargs '{"thinking_effort":"low"}'` (la plantilla Jinja integrada usa `thinking_effort="max"` por defecto).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-E8RM13-Coder-GGUF (336E) | ~1,08T en metadatos Hub / 104B activos (model card declara 2,8T) | No disponible | MIT | GGUF en Hugging Face | 239,23 GB, 0,68 bpw efectivo, especialización en código y matemáticas |
| Kimi-K3.1-Pro-E8RM13-Coder-GGUF (560E) | ~1,08T en metadatos Hub / 104B activos | No disponible | MIT | GGUF en Hugging Face | 383,40 GB, 1,09 bpw efectivo, 95,21% de cobertura ponderada |
| Kimi-K3.1-Pro-E8RM13 completo (896E) | ~1,08T en metadatos Hub / 104B activos | No disponible | MIT | GGUF en Hugging Face | 599,66 GB, sin poda de expertos |
| Kimi-K3.1-Pro (BF16 original) | 2,8T / 104B activos (según model card) | No disponible | No disponible | No disponible en la información | 5,6 TB en BF16 |
| Kimi-K3.1-Pro (MXFP4 nativo) | 2,8T / 104B activos (según model card) | No disponible | No disponible | No disponible en la información | 1,56 TB en MXFP4 |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la cobertura de enrutamiento: la variante 336E cubre el 80,93% bruto y el 84,73% ponderado de las activaciones top-16 en código y matemáticas held-out, por lo que puede degradarse en dominios fuera de la calibración (lenguajes naturales no técnicos, razonamiento general, otros idiomas).
- La variante 560E cubre el 93,57% bruto y el 95,21% ponderado, lo que implica una pérdida residual de cobertura incluso en el dominio objetivo.
- El formato E8RM13 es propietario de GeoTier y requiere kernels CUDA/Metal específicos (`GeoTier v12.1`/`v12.13`); no es compatible con llama.cpp estándar sin esos kernels.
- La model card declara 2,8T de parámetros totales mientras que los metadatos del Hub indican ~1,08T; existe una discrepancia no resuelta sobre el tamaño real del modelo base.
- La plantilla Jinja integrada usa `thinking_effort="max"` por defecto, lo que dispara el coste computacional si no se pasa `thinking_effort="low"`.
- En GPU discretas con cachés Tier-1 MoE, el uso de `ngram-mod` provoca thrashing de caché; hay que cambiar a `draft-dspark` con el modelo borrador DSpark.
- La calidad verificada se limita a puertas concretas (`dijkstra`, `lumi`, álgebra `3x+7=28→x=7`); no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) que permitan comparación independiente.
- Licencia MIT declarada en la model card; conviene verificar las condiciones de la licencia del modelo base moonshotai/Kimi-K3.1-Pro antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.
- El tamaño del repo (1.249,3 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio de kernels GeoTier: https://github.com/Luminary-Analytics/GeoTier-E8G2 (referenciado en la model card como `Luminary-Analytics/GeoTier-E8G2`)
