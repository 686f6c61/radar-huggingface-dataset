# K-Ai-Official/AKIO-30M-small

## Resumen

AKIO-30M-small es un modelo de lenguaje causal de tipo decoder-only desarrollado por K-Ai (Kortex AI), entrenado desde inicialización aleatoria (sin pesos preentrenados de terceros) sobre texto en indonesio, inglés y japonés. Con 29.920.128 parámetros (29,92 M), 14 capas, dimensión oculta 384 y una longitud de contexto de 512 tokens, se publica como checkpoint de referencia de la ejecución corta ("small") del modelo principal AKIO-30M, que se entrenará con más tokens.

El modelo emplea una arquitectura Transformer estándar con pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados y sin sesgos, junto con un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback. Su relevancia es principalmente educativa y de investigación: permite estudiar el comportamiento de un LM pequeño entrenado íntegramente desde cero con un presupuesto de cómputo mínimo (Tesla T4, 3000 pasos, unos 49 M de tokens vistos).

No es un asistente conversacional ni está listo para producción. Las muestras publicadas por el autor muestran texto aparentemente fluido pero con hechos erróneos y repeticiones, coherente con su tamaño y longitud de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Indonesio (id), inglés (en), japonés (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), tokenizador SentencePiece (`akio_sp.model`), configuración en `config.json` |

Capas / dimensión oculta / cabezas / FFN: 14 / 384 / 6 / 1152. Tokenizador: SentencePiece BPE, 8000 piezas, byte-fallback (reutilizado de AKIO-10M).

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con normalización pre-norm RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU en la FFN (dimensión 1152), embeddings de entrada y salida atados y ausencia de términos de sesgo. La arquitectura es personalizada y no es compatible con `transformers`: se carga mediante el archivo `akio_model.py` incluido en el repositorio.

El entrenamiento se realizó desde inicialización aleatoria con objetivo de modelado de lenguaje causal (entropía cruzada por token), optimizador AdamW, warmup con decaimiento coseno y clipping de gradientes. La ejecución `small` consta de 3000 pasos con batch de 32 x 1 acumulación x 512 tokens, 47.125.334 tokens en el corpus y 49.152.000 tokens vistos, en precisión mixta float16 sobre una Tesla T4. El software empleado fue PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1, safetensors 0.8.0 y Python 3.13.18.

Los datos de entrenamiento provienen de `wikimedia/wikipedia` (configuraciones 20231101.id, .en y .ja), `roneneldan/TinyStories` (inglés) y `openai/gsm8k` (inglés, usado también como evaluación). No se usaron datos privados. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés y japonés.
- Modelado de lenguaje base: continuación de texto y perplejidad evaluable.
- Exposición limitada a matemáticas elementales por la inclusión de GSM8K en el entrenamiento, aunque el autor no reporta capacidad de resolución de problemas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- No es un modelo instruido: no sigue instrucciones ni mantiene conversaciones de forma fiable.

## Casos de uso

- Investigación educativa sobre entrenamiento desde cero: el modelo sirve para reproducir y analizar el pipeline completo (tokenizador, arquitectura, bucle de entrenamiento, evaluación de pérdida) con un coste de cómputo muy bajo.
- Estudio de escalado de parámetros: al compartir tokenizador y presupuesto de tokens con AKIO-10M, permite comparar el efecto del tamaño del modelo (10 M frente a 30 M) sobre la pérdida en los mismos conjuntos de validación.
- Experimentos de tokenización multilingüe: con 8000 piezas BPE y byte-fallback, es útil para estudiar cómo un vocabulario pequeño afecta a la compresión y a la perplejidad en indonesio, inglés y japonés.
- Base para ajuste fino de bajo coste: su tamaño (29,92 M) permite entrenar en una única GPU consumer para tareas muy acotadas, como clasificación de texto o generación de plantillas, siempre que se asuma su baja calidad base.
- Evaluación de técnicas de decodificación: sirve como banco de pruebas para comparar temperatura, top-k y top-p en un modelo pequeño con repeticiones frecuentes.
- Docencia sobre limitaciones de los LM: las muestras publicadas (hechos incorrectos, bucles de repetición) ilustran de forma directa los fallos típicos de modelos infraentrenados.
- Referencia de checkpoint intermedio: útil para comparar checkpoints durante el desarrollo del modelo principal AKIO-30M.

## Benchmarks y rendimiento

El autor reporta métricas de pérdida y perplejidad, no benchmarks de tareas estándar.

| Metrica | Valor |
|---|---|
| Pérdida de validación (todos los idiomas) | 2,902 |
| Perplejidad de validación (por token) | 18,207 |
| Pérdida en texto held-out de GSM8K-test | 1,903 |

Comparación con AKIO-10M (mismo tokenizador y mismas ventanas held-out, pérdida media por token, menor es mejor):

| Conjunto held-out | AKIO-10M | AKIO-30M-small |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

No se han publicado resultados de benchmarks de comprensión lectora, código ni seguimiento de instrucciones en la información disponible. La perplejidad por token depende del tokenizador y no debe compararse con modelos que usen otro tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (29,92 M de parámetros, unos 60 MB de pesos) más el overhead de activaciones y el tokenizador; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en una Tesla T4. Para inferencia son suficientes GPUs consumer como GTX 1650, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp de forma nativa; debe cargarse con `akio_model.py` y safetensors, o adaptarse manualmente a otros runtimes. No se documenta integración con Ollama.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, la generación en GPU consumer debería ser muy rápida, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKIO-30M-small | 29,92 M | 512 | Pérdida de validación 2,902; perplejidad 18,207 | cc-by-sa-4.0 | Hugging Face, arquitectura personalizada |
| AKIO-10M | 10 M (aprox., según nombre) | No disponible | Pérdida de validación 3,169 | cc-by-sa-4.0 (según repositorio del autor) | Hugging Face, mismo tokenizador |
| AKIO-30M (principal) | 30 M (aprox.) | No disponible | No disponible (release pendiente) | No disponible | Pendiente de publicación según la model card |
| TinyStories-based LMs (p. ej. modelos de 10-30 M) | 10-30 M | Variable | No disponible en la información proporcionada | Variable | No disponible |

La comparación más directa es con AKIO-10M, que comparte tokenizador y presupuesto de tokens; AKIO-30M-small obtiene pérdidas inferiores en todos los conjuntos held-out reportados. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad base muy limitada: las muestras del autor contienen hechos incorrectos y repeticiones; no es apto para producción ni para uso como asistente.
- Riesgo alto de alucinación: el modelo genera texto fluido pero factualmente erróneo.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo tres idiomas (indonesio, inglés, japonés) y sin garantías de cobertura fuera de ellos.
- No está ajustado por instrucciones ni con RLHF/DPO; no sigue instrucciones de forma fiable.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y compartir-igual, lo que puede obligar a licenciar obras derivadas bajo la misma licencia; conviene revisar las condiciones antes de redistribuir.
- Licencias de los datasets de entrenamiento (Wikipedia cc-by-sa-3.0/gfdl, TinyStories cdla-sharing-1.0, GSM8K mit) pueden imponer condiciones de atribución o share-alike adicionales; el autor recomienda verificar `license_report.md` y `dataset_manifest.json`.
- Arquitectura personalizada no compatible con `transformers`: requiere código propio (`akio_model.py`) para cargar el modelo, lo que complica su integración en ecosistemas estándar.
- La perplejidad reportada depende del tokenizador y no es comparable con modelos de otros vocabularios.
- No se han evaluado benchmarks de comprensión lectora, código ni seguimiento de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M-small
- Modelo principal AKIO-30M (enlace indicado en la model card, pendiente de publicación): https://huggingface.co/K-Ai-Official/AKIO-30M
- Modelo hermano AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
