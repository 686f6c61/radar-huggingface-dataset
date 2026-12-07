# gatilin/MiniCPM5-15B-A2.5B-URRA

## Resumen

MiniCPM5-15B-A2.5B-URRA es una conversión de arquitectura, sin reentrenamiento, del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario gatilin en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una modificación estructural del modelo original que combina varias técnicas: una auditoría geométrica ConeFisher que reduce la dimensionalidad de 140 a 28 dimensiones, la conversión del 50% de las capas de atención a sliding-window attention con ventana de 128 tokens y 4 tokens sink, la compresión del Top-K activo del MoE de 16 a 12 expertos y la introducción de un bucle en las capas 14 a 17 con R=2.

El objetivo declarado es reducir el coste de inferencia manteniendo el rendimiento del modelo base: la conversión a sliding-window attention reduce a la mitad la KV cache global (de 14,34 GB a 7,17 GB con contexto de 512k), mientras que la compresión del Top-K reduce un 25% el FFN enrutado activo. El autor reporta una retención del 100% en su suite de razonamiento de 112 ítems y un 100% en Passkey con T=1024 para la variante compuesta.

El modelo tiene 15.002.556.640 parámetros totales según los safetensors, es de tipo MoE con arquitectura minicpm5_moe, se distribuye bajo licencia Apache 2.0 y está pensado para generación de texto conversacional. Es relevante para quienes quieran evaluar técnicas de compresión de arquitectura zero-shot sobre modelos MoE, aunque la información pública es escasa y proviene únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpm5_moe (transformer MoE con sliding-window attention, looped transformer y atención completa híbrida) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | no disponible (el modelo base se denomina A2.5B, pero el autor no detalla el recuento activo tras la compresión Top-12) |
| Longitud de contexto | no disponible de forma explícita; la model card menciona evaluaciones a 512k de contexto y Passkey a T=1024 |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (gatilin/MiniCPM5-15B-A2.5B-URRA-GGUF); niveles concretos no especificados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte del MiniCPM5-15B-A2.5B de OpenBMB, una arquitectura MoE con 15.000 millones de parámetros totales. La conversión URRA aplicada por gatilin es zero-training y zero-shot: no se ha reentrenado el modelo, sino que se han modificado capas y configuración. La auditoría ConeFisher 140D→28D identifica una singularidad de cono en w_r = 0 con rank(F) = 28/140 y detecta un acantilado de curvatura en profundidad en forma de U de 147,88× (L2 = 0,120464 frente a L15 = 0,000815). A partir de ese análisis se conservan 14 capas de atención completa como anclas (índices 0 a 7, 9, 13, 19, 20, 21 y 27) y se convierten 14 capas de baja curvatura a sliding-window attention con W=128 y sink=4 (índices 8, 10, 11, 12, 14, 15, 16, 17, 18, 22, 23, 24, 25 y 26).

Sobre esa base se aplica una compresión del Top-K activo del MoE de 16 a 12 expertos, horneada en config.json, que reduce un 25% el FFN enrutado activo tanto en transformers como en llama.cpp. Además se introduce un bucle en el "belly" de capas L14–L17 con R=2 y g=0,10, seleccionado automáticamente por el valle KL-Fisher (core_mean_trace = 0,002582 frente a Prelude 0,021306). La composición de las tres técnicas (ConeFisher-SWA-14 + MoE-top12 + Belly Loop R=2) es la variante completa que el autor reporta con retención del 100% en su suite de 112 ítems (McNemar p = 1,0). No se detallan datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO, ya que la conversión no implica entrenamiento adicional.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Razonamiento de múltiples pasos: el autor evalúa una suite de razonamiento de 112 ítems, aunque no detalla su composición.
- Recuperación de información en contexto largo: Passkey con T=1024 reportado al 100% en la variante compuesta.
- Capacidad multilingüe: no disponible (los idiomas no están especificados en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Modo de bucle en capas internas (looped transformer) activable mediante urra_config.json y load_urra.py.

## Casos de uso

- Evaluación de técnicas de compresión de arquitectura: el modelo sirve como banco de pruebas para medir el impacto de sliding-window attention, reducción de Top-K en MoE y bucles internos sobre un modelo base conocido, usando la suite de 112 ítems y Passkey del autor.
- Despliegue con memoria KV reducida: la variante ConeFisher-SWA-14 reduce la KV cache de 14,34 GB a 7,17 GB a 512k de contexto, lo que permite servir contextos largos en GPUs con menos VRAM que el modelo base.
- Inferencia en hardware de consumo: la disponibilidad de pesos GGUF en un repositorio separado permite ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de consumo, aunque el tamaño de 15B totales exige cuantización agresiva.
- Generación de texto conversacional en producción: al mantener el pipeline text-generation y la licencia Apache 2.0, puede integrarse en servicios de chat multi-turno con contexto largo.
- Investigación sobre geometría de representaciones: la auditoría ConeFisher 140D→28D y el análisis de curvatura en profundidad son reproducibles y sirven para estudiar la estructura interna de modelos MoE.
- Comparación de variantes de inferencia: el autor publica cinco variantes (baseline, SWA-14, MoE Top-12, Looped Belly y compuesta) que permiten medir el compromiso entre coste de KV cache, FFN activo y calidad en tareas de razonamiento y Passkey.
- Fine-tuning posterior sobre la arquitectura comprimida: al ser Apache 2.0 y estar en formato safetensors compatible con transformers, puede servir de punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M3 Max, BF16 nativo y zero-shot:

| Variante | WT103 T=256 | WT103 T=512 | PTB OOD | All-112 Acc (retención) | McNemar p | Passkey T=1024 | KV cache 512k |
|---|---|---|---|---|---|---|---|
| Baseline (top_k=16, 28 Full) | 6,761 | 4,856 | 50,714 | 67,86% (100,0%) | 1,0000 | 100,0% | 14,34 GB |
| ConeFisher-SWA-14 (-50% KV) | 6,663 | 5,063 | 53,553 | 67,86% (100,0%, 112/112 ties) | 1,0000 | 75,0% (87,5% tok) | 7,17 GB |
| MoE Top-12 (-25% Routed FFN) | 7,283 | 5,300 | 56,881 | 71,43% (105,3%) | 0,2188 | 100,0% | 14,34 GB |
| URRA-Looped Belly L14–17 (R=2) | 6,725 | 4,828 | 50,432 | 66,96% (98,7%, 111/112 ties) | 1,0000 | 100,0% | 14,34 GB |
| Composed URRA (CF-SWA-14 + MoE12 + Loop R=2) | 7,204 | 5,470 | 59,342 | 67,86% (100,0%) | 1,0000 | 100,0% | 7,17 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 15.000 millones de parámetros en BF16, el peso del modelo ocupa aproximadamente 30 GB, por lo que se necesita al menos una GPU de 40 GB (A100 40GB, A6000) o dos de 24 GB para BF16 sin cuantizar. Con cuantización GGUF de 8 bits el peso baja a unos 15 GB y con 4 bits a unos 8-9 GB.
- GPU recomendadas: A100 40GB u 80GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB cada una). El autor reporta pruebas en Apple M3 Max en BF16 nativo.
- ¿Cabe en GPU de consumo? En cuantización GGUF de 4 bits sí cabe en una RTX 4090 de 24 GB, aunque el contexto largo incrementa la KV cache (7,17 GB a 512k en la variante compuesta).
- Opciones de despliegue: transformers (con dtype bfloat16 y device_map auto), llama.cpp mediante los pesos GGUF del repositorio separado, y presumiblemente Ollama u otros frontends compatibles con GGUF. No se especifica soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de evaluación en Apple M3 Max sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-URRA | 15,0B (MoE) | no disponible (evalúa a 512k) | Apache 2.0 | Hugging Face (transformers + GGUF) | Conversión zero-training con SWA, Top-12 y bucle |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo original sin compresión; KV cache 14,34 GB a 512k |
| Alternativas de 15B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación consultada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas; los idiomas soportados no están especificados.
- El modelo es una conversión zero-training: no se ha validado mediante entrenamiento adicional, y los benchmarks reportados proceden únicamente del autor, sin replicación independiente.
- La compresión del Top-K de 16 a 12 expertos y la conversión de 14 capas a sliding-window attention degradan la perplejidad en algunas métricas (WT103 T=512 pasa de 4,856 a 5,470 y PTB OOD de 50,714 a 59,342 en la variante compuesta), lo que puede afectar a tareas fuera de la suite evaluada.
- Passkey T=1024 cae al 75% en la variante SWA-14 aislada, aunque se recupera al 100% en la variante compuesta; conviene validar el comportamiento en contextos largos antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni auditoría externa.
- Aunque la licencia es Apache 2.0, es recomendable verificar la licencia del modelo base openbmb/MiniCPM5-15B-A2.5B antes de uso comercial, ya que la conversión hereda sus términos.
- La variante completa requiere cargar urra_config.json y load_urra.py; el uso estándar con transformers solo aplica el Top-12, no la SWA ni el bucle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/MiniCPM5-15B-A2.5B-URRA
- Repositorio GGUF: https://huggingface.co/gatilin/MiniCPM5-15B-A2.5B-URRA-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Configuración URRA: urra_config.json (en el repositorio)
- Script de carga: load_urra.py (en el repositorio)
