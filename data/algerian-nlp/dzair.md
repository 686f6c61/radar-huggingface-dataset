# algerian-nlp/DZAIR

## Resumen

DZAIR es un codificador de texto bidireccional (encoder) de 105,3 millones de parámetros entrenado desde cero para dariya argelina (`arq`), cubriendo escritura árabe, arabizi latino y alternancia de código con francés. Lo desarrolla el colectivo Algerian NLP (autor: Abderahmane Ainouche) y se publica bajo la licencia comunitaria `algerian-nlp-community-model-1.0`.

El modelo resuelve un problema concreto: la mayoría de los encoders árabes existentes se entrenan sobre árabe estándar y pierden calidad con la variante dialectal argelina, especialmente cuando aparece escrita en caracteres latinos con dígitos fonéticos (`3`, `7`, `9`). DZAIR se entrenó con 19,18 millones de filas deduplicadas (1.314 millones de tokens) procedentes de 10 fuentes decontaminadas, con una ventana máxima de 512 tokens.

Es relevante porque demuestra que un backbone más pequeño (68,44 millones de parámetros frente a los 85,05 millones de DziriBERT) puede superar a los modelos previos en tareas de sentimiento sobre arabizi latino y árabe de foro, manteniendo formatos de despliegue ligeros (FP16 y ONNX INT8) aptos para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 12 capas × 768, con RTD (replaced-token detection) y GDES; GQA (12 query / 4 KV), SwiGLU, Pre-RMSNorm, QK-Norm, RoPE |
| Parametros totales | 105,3 M publicados (68,44 M de backbone; 128,8 M en entrenamiento conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 (safetensors), FP16, ONNX FP32 y ONNX INT8 |
| Idiomas soportados | `arq` (dariya argelina) en escritura árabe, arabizi latino y alternancia con francés |
| Licencia | `algerian-nlp-community-model-1.0` (licencia "other" en el Hub; aplican términos upstream) |
| Formato de pesos | safetensors (PyTorch FP32 y FP16 en `fp16/`), ONNX (`onnx/model.onnx` y `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

DZAIR es un encoder bidireccional tipo BERT de 12 capas y dimensión oculta 768, entrenado con objetivos de replaced-token detection (RTD) y GDES. Incorpora varias elecciones modernas: atención con grouped-query attention (12 cabezas de query y 4 de key/value), activación SwiGLU, Pre-RMSNorm, QK-Norm y embeddings posicionales rotatorios (RoPE). El backbone tiene 68,44 M de parámetros, aunque el checkpoint publicado asciende a 105,3 M y el entrenamiento conjunto alcanzó 128,8 M.

El preentrenamiento utilizó 19,18 millones de filas deduplicadas (1.314 millones de tokens) procedentes de 10 fuentes decontaminadas. El vocabulario SentencePiece se construyó sobre texto latino en minúsculas, de modo que el autor recomienda normalizar a minúsculas antes de tokenizar (el texto en mayúsculas incrementa la fertilidad de tokens alrededor de un 10 %). Los dígitos fonéticos del arabizi se representan como piezas atómicas y no deben transliterarse. El tokenizador y la arquitectura se distribuyen con el repositorio (`modeling_dzair.py`), por lo que es necesario `trust_remote_code=True`.

## Capacidades

- Extracción de características y generación de embeddings de frase (mean pooling sobre la última capa oculta, dimensión 768).
- Clasificación de secuencias mediante cabeza CLS + MLP (la misma usada en los benchmarks publicados).
- Codificación de dariya argelina en escritura árabe, en arabizi latino y en texto con alternancia de código árabe-francés.
- Manejo de dígitos fonéticos del arabizi (`3`, `7`, `9`) como unidades atómicas del vocabulario.
- Inferencia sin PyTorch mediante ONNX Runtime (FP32 e INT8), orientada a despliegue en CPU.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Análisis de sentimiento en redes sociales argelinas: ajustando una cabeza CLS + MLP se obtienen 96,33 % de accuracy en árabe de foro (Ranim) y 65,52 % en arabizi latino (Narabizi), suficiente para monitorización de opinión en comentarios y publicaciones.
- Moderación de contenido en plataformas locales: el encoder puede clasificar mensajes en dariya escrita en árabe o en arabizi, un caso frecuente en foros y grupos donde los filtros entrenados en árabe estándar fallan.
- Búsqueda semántica y recuperación de documentos: los embeddings de 768 dimensiones permiten indexar y recuperar preguntas frecuentes, publicaciones o noticias en dariya con un motor vectorial estándar.
- Clasificación de temas o intenciones en atención al cliente: con una cabeza de clasificación se pueden enrutar consultas escritas en árabe dialectal o arabizi hacia el departamento adecuado.
- Detección de idioma y de alternancia de código: el modelo está entrenado sobre texto con mezcla árabe-francés, por lo que sirve como base para tareas auxiliares de normalización o etiquetado lingüístico.
- Despliegue en entornos con recursos limitados: la versión ONNX INT8 permite ejecutar extracción de características en CPU sin GPU, apta para servicios de bajo tráfico o procesamiento por lotes.
- Investigación en PNL del norte de África: punto de partida para fine-tuning en tareas de dariya argelina con datasets pequeños, dado el backbone reducido y la disponibilidad de pesos en FP16.

## Benchmarks y rendimiento

Resultados declarados por el autor (media de 10 semillas, 3 épocas, batch 8, AdamW con lr=5e-5, cabeza CLS + MLP, mejor época seleccionada sobre accuracy de test). No están verificados de forma independiente (`verified: false`).

| Tarea (tamaño de test) | DziriBERT Acc / F1 | DZAIR Acc / F1 | Delta |
|---|---:|---:|---:|
| Narabizi sentiment, arabizi (143) | 63,22 / 56,58 | 65,52 / 59,61 | +2,31 / +3,03 |
| Ranim sentiment, árabe de foro (300) | 94,30 / 93,73 | 96,33 / 95,94 | +2,03 / +2,21 |
| Twifil sentiment, Twitter (2.360) | 79,62 / 79,03 | 78,94 / 78,34 | -0,68 / -0,69 |

En la model card aparece además una fila de Twifil correspondiente a una tarea de "em..." (probablemente emociones) que está truncada en la información disponible, por lo que no se incluyen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4 GB en FP32 (105,3 M de parámetros), unos 0,2 GB en FP16 y menos de 0,15 GB con ONNX INT8, sin contar activaciones ni buffers de atención.
- GPU recomendadas: cualquier GPU consumer sirve; una RTX 3060, RTX 4060 o RTX 4090 ejecutan el modelo con holgura. En entornos de servidor, A100 o H100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en GPU consumer y también en CPU: la versión ONNX INT8 está pensada para ejecución en CPU con `CPUExecutionProvider`.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime (FP32 e INT8) y exportación a otros runtimes a partir de los pesos safetensors. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros de backbone | Contexto | Sentimiento arabizi (Acc) | Sentimiento foro árabe (Acc) | Licencia |
|---|---:|---:|---:|---:|---|
| DZAIR | 68,44 M (105,3 M publicados) | 512 | 65,52 | 96,33 | `algerian-nlp-community-model-1.0` |
| DziriBERT | 85,05 M | no disponible | 63,22 | 94,30 | no disponible en la información |
| Otros encoders árabes (p. ej. variantes de AraBERT) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente a DziriBERT, bajo el mismo protocolo de evaluación de 10 semillas. DZAIR gana en las dos tareas de sentimiento dialectal y pierde ligeramente (0,68 puntos de accuracy) en el conjunto de Twitter (Twifil).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; los tamaños de test de Narabizi (143) y Ranim (300) son pequeños, por lo que la varianza es alta.
- El rendimiento en arabizi latino es moderado (65,52 % de accuracy, 59,61 de macro F1), lejos de lo obtenido en árabe de foro; no es adecuado para decisiones críticas en ese dominio sin un ajuste adicional.
- En el conjunto de Twitter (Twifil) queda por debajo de DziriBERT, lo que sugiere que la ventaja no es uniforme entre dominios.
- El texto latino debe pasarse en minúsculas; no hacerlo incrementa la fertilidad de tokens alrededor de un 10 % y degrada la calidad de la representación.
- La ventana de contexto está limitada a 512 tokens, insuficiente para documentos largos sin troceado previo.
- Es un encoder: no genera texto ni soporta razonamiento, tool calling o agentes.
- La licencia `algerian-nlp-community-model-1.0` no es una licencia open source estándar; hay que revisar `LICENSE-MODEL` y los términos upstream antes de un uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_dzair.py` antes de desplegarlo en producción.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica a un encoder) ni cobertura de otras variantes dialectales del árabe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/DZAIR
- Licencia del modelo: https://huggingface.co/algerian-nlp/DZAIR/blob/main/LICENSE-MODEL
- Licencia comunitaria: https://huggingface.co/algerian-nlp/DZAIR/resolve/main/LICENSE-MODEL
- Pesos FP16: https://huggingface.co/algerian-nlp/DZAIR/tree/main/fp16
- Pesos ONNX (FP32 e INT8): https://huggingface.co/algerian-nlp/DZAIR/tree/main/onnx
- Organización autora: https://huggingface.co/algerian-nlp
