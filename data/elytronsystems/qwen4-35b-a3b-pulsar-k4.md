# ElytronSystems/Qwen4-35B-A3B-pulsar-k4

## Resumen

Qwen4-35B-A3B-pulsar-k4 es un contenedor de inferencia listo para servir del modelo Qwen4-35B-A3B de Qwen, publicado por ElytronSystems. No se trata de un modelo nuevo, sino de una cuantización EXL3 del checkpoint original (aproximadamente 4,1 bits por peso) empaquetada junto con el motor de inferencia pulsar, desarrollado por Tyler Wagler. El objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros con capacidades de visión y decodificación especulativa en una única GPU de 24 GB, en este caso una Quadro RTX 6000 con arquitectura Turing (sm_75).

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 256 expertos enrutados por capa (8 activos por token), torre de visión de 27 bloques ViT y un módulo MTP (multi-token prediction) que aquí se reutiliza como drafter para decodificación especulativa. El contenedor ocupa unos 62 GB: 21 GB de pesos (incluido 0,9 GB de la torre de visión) y un fichero de 41 GB con una tabla de n-gramas PLE que pulsar lee desde disco.

La relevancia de esta publicación es práctica: demuestra que un modelo MoE multimodal de esa escala puede servirse con 21,7 GiB de VRAM y una ventana de 32.768 tokens en hardware Turing, con 117 tok/s de decodificación gracias al drafter MTP. La contrapartida es que solo funciona con pulsar; ni Transformers, ni vLLM, ni llama.cpp pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa (8 activos), torre de visión ViT de 27 bloques, módulo MTP y componentes DeltaNet (proyecciones de compuerta) |
| Parametros totales | 35.000 millones (aproximado, según el nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, según el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (banco KV configurado en la medición) |
| Tipos de cuantizacion | EXL3 K4 (~4 bpw) en expertos enrutados y módulo MTP; EXL3 K5 (~5 bpw) en lineales densos y cabeza de salida; BF16 en embeddings, normas, router, torre de visión, pares gated-residual de bajo rango, proyecciones DeltaNet y claves/valores PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario de pulsar (safetensors EXL3 más fichero de filas PLE `ple-l1.rows`); no compatible con GGUF ni con safetensors estándar de Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y 8 activos por token, lo que da una ratio de activación de aproximadamente 3.000 millones de parámetros sobre 35.000 millones totales. Incorpora además una torre de visión de 27 bloques ViT con su merger, un módulo MTP (multi-token prediction) y proyecciones de compuerta de tipo DeltaNet. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aquí.

La contribución de ElytronSystems es la receta de cuantización `qwen4-35b-turing-e4-d5`, realizada con exllamav3 1.7.0 sobre la revisión `849378c8db0d4537b7c6731738147378729d8920`. Los expertos enrutados se cuantizan a 4 bits con gate y up fusionados; los lineales densos y la cabeza de salida a 5 bits; el resto se mantiene en BF16. El módulo MTP se conserva cuantizado a 4 bits en el último shard, con su cabeza de borrador (vocabulario de 82.304 filas) en `model-qhead.safetensors`. La tabla de n-gramas PLE de la capa 1 se deja sin cuantizar y se sirve desde un fichero de filas aparte. En tarjetas Turing, que carecen de tensor cores BF16, pulsar reescribe en el dispositivo los 230 lineales BF16 como F16 al cargar el contenedor.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes en formato PNG y JPEG, con un límite de 4.096 tokens por imagen (aproximadamente 2048 x 2048 píxeles); las imágenes mayores se rechazan.
- Razonamiento visual y lectura de texto en imágenes, con un punto débil documentado en imágenes pequeñas de texto grande.
- Tool calling y function calling, evaluado con `tool-eval-bench` (suite corta) con una puntuación de 97 sobre 100.
- Decodificación especulativa mediante el drafter MTP integrado, que eleva la velocidad de decodificación de 86 a 117 tok/s en la RTX 6000.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento explícito (etiquetas think) ni soporte de audio.

## Casos de uso

- Asistente conversacional con contexto largo: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso o documentos adjuntos, con un prefill de aproximadamente 2.550 tok/s en una RTX 6000.
- Extracción de información de documentos escaneados: la torre de visión lee imágenes de hasta 2048 x 2048 píxeles, adecuada para facturas, formularios y capturas de pantalla de tamaño medio o grande.
- Automatización de agentes con herramientas: la puntuación de 97/100 en `tool-eval-bench` y el soporte de function calling lo hacen apto para pipelines de agentes que encadenan llamadas a APIs.
- Servicio de inferencia en hardware legacy: es una de las pocas vías para ejecutar un MoE multimodal de 35B en una GPU Turing de 24 GB, útil para equipos con Quadro RTX 6000 o similares que no pueden migrar a Ampere o superior.
- Generación de código asistida en local: el modelo base Qwen es competente en código y el contenedor permite desplegarlo en una estación de trabajo sin depender de la nube.
- Prototipado de aplicaciones multimodales: al aceptar texto e imagen en un único contenedor, sirve para validar productos de image-text-to-text antes de invertir en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de divergencia (perplejidad 7,480 BF16 frente a 7,493 EXL3; KL medio 0,045), lo que lo convierte en referencia para estudiar el impacto de EXL3 K4/K5.

## Benchmarks y rendimiento

Datos medidos por el autor en una Quadro RTX 6000 (Turing, 24 GB), decodificación greedy, ensayo de 600 tokens y prompt de 13.000 tokens:

| Metrica | Valor |
|---|---|
| Decodificacion con drafter MTP | 117 tok/s |
| Decodificacion sin drafter | 86 tok/s |
| Prefill con prompt de 13k tokens | ~2.550 tok/s |
| Memoria GPU con banco de 32k y `--no-vision` | 21,7 GiB |
| tool-eval-bench, suite corta | 97 / 100 |

Calidad de la cuantización frente al modelo BF16 (exllamav3, 100 filas de 2.048 tokens, wikitext test):

| Metrica | BF16 | EXL3 |
|---|---|---|
| Perplejidad | 7,480 | 7,493 |
| Etiqueta en top-1 | 56,5 % | 56,5 % |

KL(BF16 ‖ EXL3): media 0,045, mediana 0,016 por token; acuerdo top-1 del 91,3 %. El autor advierte que esta métrica evalúa los pesos cuantizados, no los kernels de pulsar, y que no ha comparado la salida propia de pulsar contra una referencia BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 21,7 GiB con un banco KV de 32.768 tokens y sin torre de visión; la torre añade aproximadamente 0,9 GB.
- GPU validadas: Quadro RTX 6000 (Turing, sm_75, 24 GB) para texto; DGX Spark (GB10, sm_120f) para comprobación de imágenes.
- Cabe en GPU de consumo de 24 GB con arquitectura Turing o superior; no se documenta su comportamiento en tarjetas de 16 GB o menos.
- Almacenamiento: se requiere NVMe local con espacio para los 62 GB completos, ya que el fichero de filas PLE debe residir junto al contenedor.
- Despliegue: exclusivamente mediante pulsar, versión posterior a v0.5.0. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Compilación: `make pulsar-server CUDA_ARCH=sm_75` para Turing.
- Latencia y throughput: 117 tok/s de decodificación con drafter, 86 tok/s sin él, y aproximadamente 2.550 tok/s de prefill en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pulsar-k4 (este) | 35B totales, ~3B activos | 32.768 | Si | Apache-2.0 | Contenedor pulsar (EXL3) |
| Qwen4-35B-A3B (BF16 original) | 35B totales, ~3B activos | no disponible | Si | Apache-2.0 | Safetensors, Transformers |
| Alternativas MoE de ~30-40B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el checkpoint BF16 del que deriva: misma arquitectura y licencia, pero el original requiere aproximadamente 70 GB de pesos y no cabe en una GPU de 24 GB, mientras que este contenedor lo reduce a 21 GB con una pérdida de perplejidad de 0,013 puntos. No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Dependencia total de pulsar: no puede cargarse con Transformers, vLLM, llama.cpp ni Ollama, lo que limita la portabilidad y el ecosistema de herramientas disponible.
- El fichero de 41 GB de n-gramas PLE debe permanecer junto al contenedor en NVMe local; no se puede servir desde almacenamiento remoto o lento.
- Punto débil documentado en OCR de imágenes pequeñas: en 52 imágenes de 350 a 600 píxeles con un código de cuatro dígitos, acertó 18 frente a 17 del checkpoint BF16, con los mismos errores de lectura.
- Límite estricto de 4.096 tokens por imagen; las imágenes mayores se rechazan sin procesar.
- Divergencia entre prefill y decode: el enrutamiento de expertos está casi empatado en muchas posiciones, y la misma prompt puede dar resultados distintos según el camino (KL en torno a 0,01).
- La calidad de los kernels de pulsar no se ha validado contra una referencia BF16; solo se han evaluado los pesos cuantizados.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero aplicables al modelo base Qwen4-35B-A3B.
- Idiomas soportados no especificados en la model card.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base; conviene verificar los términos del modelo original de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElytronSystems/Qwen4-35B-A3B-pulsar-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de pulsar: https://github.com/tylerwagler/pulsar
- Licencia Apache-2.0: https://huggingface.co/ElytronSystems/Qwen4-35B-A3B-pulsar-k4/blob/main/LICENSE
