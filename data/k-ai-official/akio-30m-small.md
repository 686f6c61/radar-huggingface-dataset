# K-Ai-Official/AKIO-30M-small

## Resumen

AKIO-30M-small es un modelo de lenguaje causal de tipo decoder-only con 29.920.128 parámetros (29,92 M) desarrollado por K-Ai (Kortex AI) dentro de la generación Haru (春), la primera de la familia AKIO. Se entrenó desde inicialización aleatoria, sin pesos preentrenados de ningún otro modelo, sobre texto en indonesio, inglés y japonés. Es el hermano mayor de AKIO-10M y pertenece a una familia que también incluye AKIO-30M y AKIO-60M.

El objetivo del proyecto es disponer de un modelo base pequeño, auditable y reproducible para investigación y educación en torno al entrenamiento de LLM desde cero, no un asistente conversacional. La arquitectura es un transformer decoder-only con pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados y sin sesgos, con 14 capas, dimensión oculta 384, 6 cabezas de atención y FFN de 1152. La longitud de contexto es de 512 tokens y el tokenizador es SentencePiece BPE de 8000 piezas con byte-fallback.

Su relevancia actual es sobre todo metodológica: documenta de forma explícita el presupuesto de entrenamiento (49.152.000 tokens vistos, 3000 pasos de optimizador, una sola pasada sobre un corpus de 47.125.334 tokens) y publica métricas reales de pérdida y perplejidad. El propio autor advierte de que el checkpoint está infraentrenado respecto a la regla orientativa de unas 20 tokens por parámetro, por lo que su calidad factual y de razonamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; los pesos se distribuyen en safetensors) |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors), mas config.json, akio_model.py y tokenizador akio_sp.model (SentencePiece) |

Capas / oculto / cabezas / FFN: 14 / 384 / 6 / 1152. Tokenizador: SentencePiece BPE de 8000 piezas con byte-fallback, reutilizado de K-Ai-Official/AKIO-10M. Tamano del repositorio: 0,1 GB. Descargas en el Hub: 134; likes: 1. Creado el 2026-12-17, actualizado el 2027-01-01.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con normalización pre-norm mediante RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU en la FFN, embeddings de entrada y salida atados y ausencia de términos de sesgo. No es una arquitectura compatible con `transformers`: el autor distribuye un módulo propio (`akio_model.py`) con `AkioConfig` y `AkioModel`, y la carga se hace con `safetensors.torch.load_file`. El objetivo de entrenamiento es modelado de lenguaje causal con entropía cruzada next-token, optimizador AdamW con warmup y decaimiento coseno, y gradient clipping.

El entrenamiento se ejecutó en modo `small` con 3000 pasos de optimizador, batch de 32 con 1 acumulación y secuencias de 512 tokens, sumando 49.152.000 tokens vistos sobre un corpus de 47.125.334 tokens (aproximadamente una pasada). Se usó precisión mixta en torch.float16 sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1, safetensors 0.8.0 y Python 3.13.18. Los datos son públicos: `wikimedia/wikipedia` en configuraciones 20231101.id, 20231101.en y 20231101.ja para entrenamiento, `roneneldan/TinyStories` (inglés) para lenguaje general, y `openai/gsm8k` (config `main`) tanto en entrenamiento como en evaluación. No se usaron datos privados y no consta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en indonesio, inglés y japonés, con continuaciones de hasta 512 tokens de contexto.
- Modelado de lenguaje de tipo continuación de documento: es un modelo base, sin plantilla de chat ni ajuste por instrucciones.
- Capacidad incipiente de seguir el formato de artículos enciclopédicos y de relatos cortos, por la composición del corpus (Wikipedia y TinyStories).
- Exposición a problemas aritméticos de primaria por GSM8K, aunque el autor no reporta evaluación de precisión en GSM8K, solo pérdida.
- No soporta tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento explícito ni etiquetas think.
- No es multimodal: no procesa visión ni audio.
- Multilingüismo limitado a los tres idiomas del corpus, sin evaluación de cobertura fuera de ellos.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el repositorio permite reproducir un pipeline completo (tokenizador, datos, bucle de entrenamiento en T4, safetensors) y comparar curvas de pérdida entre los tamaños 10M, 30M y 60M de la misma familia.
- Docencia en cursos de LLM: sirve como ejemplo mínimo y legible de un transformer decoder-only moderno (RMSNorm, RoPE, SwiGLU, embeddings atados) con 29,92 M de parámetros y una implementación propia de pocas líneas.
- Estudio de leyes de escalado a pequeña escala: con el mismo tokenizador y los mismos datos que AKIO-10M, permite aislar el efecto del tamaño del modelo (pérdida en validación de 2,902 frente a 3,169 del 10M).
- Experimentos de eficiencia y cuantización: al ser un modelo de 30 M con 0,1 GB de pesos, es adecuado para probar cuantizaciones agresivas y medir el impacto en perplejidad antes de trasladar los resultados a modelos mayores.
- Evaluación de calidad de tokenizador: el BPE de 8000 piezas con byte-fallback sobre indonesio, inglés y japonés permite analizar fertilidad, cobertura de bytes y comportamiento en caracteres no latinos.
- Base para ablaciones de datos: al estar publicados los datasets y su papel (Wikipedia, TinyStories, GSM8K), se pueden reproducir mezclas y medir su efecto en la pérdida de validación por idioma y en el conjunto de matemáticas.
- Generación de texto de relleno en demostraciones o pruebas de infraestructura: su baja latencia en CPU permite usarlo como sustituto en pruebas de pipelines de inferencia sin consumir presupuesto de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K exactitud, etc.) en la información disponible. Las únicas métricas reportadas son de pérdida y perplejidad sobre texto retenido, con ventanas de 512 tokens y pérdida next-token media:

| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 2,902 |
| Perplejidad de validación (por token) | 18,207 |
| Pérdida en texto retenido de GSM8K-test | 1,903 |

Comparación con AKIO-10M sobre el mismo texto retenido y el mismo tokenizador (pérdida media next-token, menor es mejor):

| Conjunto retenido | Pérdida AKIO-10M | Pérdida AKIO-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

El autor indica explícitamente que no se evaluaron benchmarks de comprensión lectora, de código ni de seguimiento de instrucciones. La perplejidad por token depende del tokenizador y no es comparable con modelos que usen otro tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 60-70 MB para los pesos (29,92 M de parámetros), más la caché KV del contexto de 512 tokens, despreciable.
- Cabe en cualquier GPU consumer; también funciona en CPU, al ser un modelo de unos 30 M de parámetros.
- GPU recomendadas: no hay requisitos exigentes; el propio entrenamiento se hizo en una Tesla T4. Cualquier RTX 4090, A100 o H100 lo ejecuta con holgura y queda limitado por latencia de lanzamiento de kernels, no por memoria.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni Ollama de forma nativa. El autor proporciona `akio_model.py` con PyTorch y `AkioModel.generate`; para otros runners habría que exportar la arquitectura (por ejemplo a GGUF) por cuenta propia.
- Latencia y throughput: no disponibles en la información proporcionada. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AKIO-30M-small | 29,92 M | 512 | id, en, ja | cc-by-sa-4.0 | Entrenado desde cero, ~49 M tokens vistos; pérdida de validación 2,902 |
| AKIO-10M (misma familia) | no disponible en esta ficha (aprox. 10 M por nombre) | no disponible | id, en, ja | cc-by-sa-4.0 | Mismo tokenizador y datos; pérdida de validación 3,169 |
| AKIO-30M (hermano) | no disponible en esta ficha | no disponible | no disponible | cc-by-sa-4.0 | Listado por el autor como modelo hermano de la generación Haru |
| AKIO-60M (hermano) | no disponible en esta ficha | no disponible | no disponible | cc-by-sa-4.0 | Listado por el autor como modelo hermano de la generación Haru |

No se dispone de datos suficientes para comparar con modelos externos de la misma categoría (modelos de 30 M en indonesio, inglés y japonés); no disponible.

## Limitaciones y advertencias

- El autor declara que el modelo no es un asistente conversacional ni está listo para producción; es un modelo base de investigación y educación.
- Infraentrenamiento severo: 49.152.000 tokens vistos para 29,92 M de parámetros, aproximadamente 1,6 tokens por parámetro, frente a la regla orientativa de unas 20 tokens por parámetro. Aproximadamente una sola pasada sobre el corpus.
- Alucinación factual evidente en las muestras publicadas: ante "Indonesia adalah negara" genera contenido sobre África del Norte y Moscú; ante "The capital of France is" deriva a iglesias luteranas y referencias repetidas; ante "日本の首都は" produce fechas y países incorrectos.
- Repetición degenerativa y colapso de texto en las muestras oficiales, esperable a este tamaño y presupuesto de entrenamiento.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos, conversaciones multi-turno o tareas de agente.
- Cobertura lingüística limitada a indonesio, inglés y japonés; no hay evaluación fuera de esos idiomas.
- No se ha evaluado en comprensión lectora, código ni seguimiento de instrucciones; no hay datos de seguridad, sesgo o toxicidad.
- Restricción de licencia cc-by-sa-4.0: uso comercial permitido, pero con atribución y obligación de compartir obras derivadas bajo la misma licencia, lo que puede afectar a productos propietarios y a la redistribución.
- Licencias de los datasets intermedios (Wikipedia cc-by-sa-3.0/gfdl, TinyStories cdla-sharing-1.0, GSM8K MIT) pueden imponer condiciones de atribución o share-alike adicionales; el autor remite a `license_report.md` y `dataset_manifest.json`, y recomienda verificarlas.
- Integración no estándar: no funciona con `transformers`; requiere descargar el código del repositorio y confiar en `akio_model.py`, con la superficie de seguridad que implica ejecutar código de terceros (`sys.path.insert` y carga del módulo).
- La perplejidad publicada no es comparable con la de modelos que usen otro tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M-small
- Repositorio del modelo AKIO-30M: https://huggingface.co/K-Ai-Official/AKIO-30M
- Modelo hermano AKIO-30M: https://huggingface.co/K-Ai-Official/AKIO-30M (enlazado desde el repositorio AKIO-30M-small)
- Modelo hermano AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Modelo hermano AKIO-60M: https://huggingface.co/K-Ai-Official/AKIO-60M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
