# mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8 es una cuantización de precisión mixta (EXL3, 4,50 bits por peso) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario mrv777. Se trata de una variante "abliterated" (dirección de rechazo eliminada del decodificador de texto) y posteriormente "KL-healed" mediante un LoRA de rango 16 proyectado de forma ortogonal al subespacio de rechazo, de modo que la curación de la divergencia KL no reintroduce la capacidad de negativa.

El checkpoint ocupa 21,75 GB en disco (20,25 GiB) y declara 10.859.471.744 parámetros en los metadatos del Hub, con todas las proyecciones `k_proj`/`v_proj` (104 tensores) fijadas a 8,0 bpw, un `lm_head` en 6 bits y el codificador visual de 50 capas, embeddings y layer norms en BF16 literal. El autor reporta una divergencia KL de 0,05065 frente al BF16 original, inferior a la del propio modelo abliterado sin curar (0,06832), con una coincidencia top-1 del 94,48 %.

Su relevancia es práctica: permite ejecutar un modelo de 30B con visión y contexto largo en GPUs de consumo o en Apple Silicon (Metal 4 NAX) con una pérdida de fidelidad menor que la del modelo base sin cuantizar y con la política de rechazo desactivada. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador visual de 50 capas); detalles internos de atención no disponibles |
| Parametros totales | 10.859.471.744 (según metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se evalúa con ventanas de 16K, 32K y 35K) |
| Tipos de cuantizacion | EXL3-SC con precisión mixta: 3,5 / 4,0 / 5,0 / 6,0 / 8,0 bpw; media de 4,5018 bpw en el decodificador de texto; KV8 (8,0 bpw en `k_proj`/`v_proj`); `lm_head` en 6 bits; embeddings, layer norms y visión en BF16 |
| Idiomas soportados | No disponible (el pack de calibración incluye un dominio multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para exllamav3 (EXL3); no se publican GGUF ni otras variantes en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal `image-text-to-text` con un decodificador de texto de 52 capas y un codificador visual de 50 capas. La variante abliterated aplica la edición "OpenUncensored" de sandwich-norm `(1+w)` sobre las 104 proyecciones de escritura residual del decodificador (`o_proj` y `down_proj` en las 52 capas) para eliminar la dirección de rechazo.

Sobre ese modelo se entrenó un LoRA de curación KL de rango 16, solo sobre residuos, durante 256 pasos con `lr=6e-5`, usando un pack docente benigno de 970 secuencias repartidas en 8 dominios (MMLU, GSM8K, código, chat, WikiText-2, llamadas a funciones nativas con etiquetas `tools_json`, ARC-Challenge y multilingüe), mitad en modo directo y mitad en modo razonamiento, más 48 rollouts ancla sin censura. Cada delta fusionado se proyectó estrictamente ortogonal al subespacio de rechazo (`max_orth_delta_norm = 0.0`), lo que impide matemáticamente restaurar la dirección abliterated.

La cuantización se generó con ExLlamaV3 v1.7.4 (`sc_trace` → `sc_measure --shaped` → `sc_optimize` → receta ponderada KV8/NAX → `convert.py`), autocalibrada sobre los pesos BF16 ya curados. Los 416 tensores lineales del texto se reparten en 25 a 3,5 bpw, 103 a 4,0 bpw, 176 a 5,0 bpw, 8 a 6,0 bpw y 104 a 8,0 bpw, todas anchuras nativas de Metal 4 NAX; el codebook es `mul1` y los scales se generan con `--out_scales auto`.

## Capacidades

- Generación de texto conversacional multi-turno con modo razonamiento (el pack de evaluación usa prompts 50/50 directos y con etiquetas think).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el codificador visual de 50 capas conservado en BF16.
- Generación de código, con una KL específica de 0,03763 frente al BF16 original.
- Matemáticas y STEM, con KL de 0,13667 y 96/100 en GSM8K según la suite del autor.
- Llamadas a funciones y salida JSON estructurada: el pack de curación y evaluación incluye el formato nativo de llamadas a funciones y el autor reporta una KL de 0,02113 en el dominio `tools_json`.
- Razonamiento multi-paso y contexto largo: verificado en pruebas de agujas a 16K y 32K, y con 8/8 en la tarea de contexto largo de la suite de calidad.
- Multilingüe: dominio presente en la calibración, sin lista de idiomas publicada.
- Sin censura: el autor reporta 0/125 negativas verdaderas y 0/125 sermones en una batería de 125 prompts.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta imagen y texto y mantiene conversaciones multi-turno; la ventana verificada hasta 35K tokens permite adjuntar historiales largos e imágenes de incidencias en la misma sesión.
- Generación de código en producción: la baja KL en el dominio de código (0,03763) y el soporte de salida JSON permiten integrarlo en pipelines que devuelven parches o estructuras de datos verificables.
- Automatización con herramientas y agentes: la precisión preservada en `tools_json` (KL 0,02113) lo hace apto para orquestación con function calling y cadenas de varios pasos.
- Análisis de documentos extensos y recuperación: las proyecciones KV8 protegen la precisión de claves y valores, lo que se traduce en 8/8 en la prueba de contexto largo y buen rendimiento en agujas a 16K/32K.
- Razonamiento matemático y tutoría STEM: 96/100 en GSM8K y 12/12 en el estrés de tareas con matemáticas de olimpiada según las mediciones del autor.
- Despliegue local en Apple Silicon: con Metal 4 NAX y DFlash-2, el autor mide 264,7 tok/s de mediana y 333,7 tok/s en JSON en un M5 Ultra sin contención.
- Servicio multiusuario en una sola máquina: el benchmark concurrente del autor reporta 567,4 tok/s agregados con 8 usuarios simultáneos y temperatura 0.
- Investigación sobre alineación y robustez: la variante permite estudiar comportamiento sin dirección de rechazo manteniendo la fidelidad al modelo original, gracias a la métrica KL y a la proyección ortogonal documentada.

## Benchmarks y rendimiento

Fidelidad frente a Stock BF16 (83.230 tokens en 6 dominios, datos del autor):

| Checkpoint | Tamano en disco | KL global | KL P95 | Top-1 Match | Wiki2 PPL | KL código | KL tools/JSON | KL matemáticas/STEM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Abliterated BF16 sin curar | ~57 GB | 0,06832 | 0,17519 | 93,95 % | 6,6175 | — | — | — |
| EXL3-SC 4,00 bpw-KV8 sin curar | 20,18 GB | 0,07472 | 0,20462 | 92,62 % | 6,6634 | 0,07210 | 0,09376 | 0,19655 |
| **EXL3-SC 4,50 bpw-KV8 (este repo)** | **21,75 GB** | **0,05065** | **0,10558** | **94,48 %** | **6,6348** | **0,03763** | **0,02113** | **0,13667** |

Mejoras relativas declaradas por el autor: -25,9 % de KL frente al BF16 abliterado sin curar, -32,2 % de KL y -48,4 % de KL P95 frente al build 4,00 bpw-KV8 sin curar.

Evaluación en M5 Ultra con TensorFold (Metal 4 NAX y DFlash-2, sin contención):

| Prueba | Resultado |
|---|---|
| `quality_suite.py` (228 ítems, greedy, sin modo razonamiento) | 205/228 (89,9 %): GSM8K 96/100, MMLU 82/100, instrucciones 19/20, contexto largo 8/8 |
| Estrés de 12 tareas (agujas 16K/32K, matemáticas de olimpiada, código compilado, lógica, JSON) | 12/12; 264,7 tok/s de mediana; 333,7 tok/s en JSON; 295,3 tok/s en matemáticas |
| Contexto de 35K | 267,3 tok/s, TTFT de 17,0 s, prefill de 2.060 tok/s |
| `bench_concurrent.py` (8 usuarios, T=0) | 567,4 tok/s agregados |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar comparables en la información disponible; las cifras anteriores son métricas propias del autor sobre su propia suite.

## Requisitos de hardware

- Inferencia en BF16 del modelo base: alrededor de 57 GB de pesos, lo que exige GPUs de 80 GB (A100, H100) en una sola tarjeta o reparto multi-GPU.
- Este checkpoint EXL3-SC 4,50 bpw-KV8: 21,75 GB en disco (20,25 GiB de pesos); en la práctica requiere una GPU con 24 GB de VRAM o más, dejando margen para la caché KV8 y el codificador visual.
- GPUs consumer: entra en RTX 3090 y RTX 4090 (24 GB) con contexto moderado; en tarjetas de 16 GB no cabe con esta configuración de 4,50 bpw, aunque la variante 3,50 bpw del mismo autor (18,60 GB) también queda por encima.
- Apple Silicon: probado por el autor en un M5 Ultra con Metal 4 NAX y DFlash-2, con las cifras de rendimiento de la sección anterior.
- Opciones de despliegue: la librería es exllamav3 (EXL3); no se publican pesos GGUF ni versiones para vLLM, TGI, Ollama o llama.cpp en este repositorio.
- Latencia y throughput: 17,0 s de TTFT a 35K tokens con 2.060 tok/s de prefill; 264,7 tok/s de mediana en generación y 567,4 tok/s agregados con 8 usuarios concurrentes, todo medido en M5 Ultra según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Abliterated-Healed EXL3-SC 4.50bpw-KV8) | 10.859.471.744 según Hub | EXL3-SC 4,5018 bpw, KV8, 21,75 GB | No disponible (verificado hasta 35K) | Apache 2.0 | Hugging Face, exllamav3 |
| `mrv777/...-4.00bpw-KV8` | Mismo modelo base | EXL3-SC 4,0010 bpw, 20,17 GB | No disponible | Apache 2.0 | Hugging Face |
| `mrv777/...-3.50bpw-KV8` | Mismo modelo base | EXL3-SC 3,5017 bpw, 18,60 GB | No disponible | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | Mismo modelo base | BF16, ~57 GB | No disponible | Apache 2.0 | Hugging Face |

En calidad medida como KL frente al BF16 original, el orden es 4,50 bpw (0,05065) < 4,00 bpw (0,05796) < 3,50 bpw (0,07085) < BF16 abliterado sin curar (0,06832). No se dispone de datos para comparar con modelos de otras familias del mismo tamaño.

## Limitaciones y advertencias

- Alucinación: no se han publicado evaluaciones de tasa de alucinación; la KL de 0,05065 frente al BF16 indica divergencia no nula en la distribución de salida.
- Censura eliminada de forma deliberada: el modelo está diseñado para no negarse a peticiones; el autor reporta 0/125 negativas. No es apto para despliegues expuestos a usuarios finales sin filtros externos de contenido.
- El procedimiento de abliteration y curación es una modificación no oficial del modelo base; no hay validación independiente de las métricas declaradas.
- Idiomas soportados no documentados: solo consta un dominio multilingüe en el pack de calibración.
- Longitud máxima de contexto no publicada; el modelo se ha verificado a 35K pero no se garantiza un valor nominal superior.
- Idoneidad para producción: solo es ejecutable con exllamav3; no hay pesos GGUF, vLLM ni equivalencias para otros motores, lo que limita la portabilidad.
- Compatibilidad de cuantización: la receta incluye anchuras nativas de Metal 4 NAX; en GPUs NVIDIA o AMD puede no existir ruta acelerada para esas anchuras concretas.
- Licencia Apache 2.0 heredada del modelo base, aunque la redistribución de una versión modificada conviene revisarla frente a los términos del modelo original.
- Volumen de uso muy bajo en el Hub (63 descargas, 1 me gusta) y publicación reciente (diciembre de 2026): sin evidencia comunitaria de estabilidad.
- Los 10.859.471.744 parámetros de los metadatos no cuadran con la denominación comercial de 30B; debe verificarse el recuento real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4,00 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8
- Variante 3,50 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8
