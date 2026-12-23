# finetunes/multiberts-seed_4-ag_news

## Resumen

`finetunes/multiberts-seed_4-ag_news` es un modelo BERT base afinado para clasificación de texto en cuatro categorías sobre el conjunto de datos AG News. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones reproducibles sobre la misma tarea, donde la ejecución `k` combina la semilla de preentrenamiento `k` de MultiBERTs con la semilla de ajuste fino `k`, de modo que las diferencias entre ejecuciones reflejan dos fuentes de aleatoriedad simultáneas.

El modelo parte de `google/multiberts-seed_4`, un checkpoint BERT base de la familia MultiBERTs de Google Research, y se ajusta durante 2 épocas con longitud máxima de 128 tokens, AdamW a learning rate 2e-05 y precisión bf16. Con 109.485.316 parámetros y una licencia Apache 2.0, es un modelo pequeño y ligero pensado para experimentación sobre variabilidad entre semillas más que para despliegue en producción de alta exigencia.

Su relevancia actual es metodológica: proporciona un punto de referencia reproducible (semillas, commits, versiones de librerías y hardware documentados) para estudiar cuánta varianza introduce el azar en el ajuste fino de clasificadores de texto. En la partición de test de AG News declara una accuracy de 0,9457 y un macro F1 de 0,9457.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas, 768 dimensiones ocultas, 12 cabezas de atención) |
| Parametros totales | 109.485.316 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrenado con max_length 128 y truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers/ONNX no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estándar: encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, sobre el que se añade una cabeza de clasificación lineal para 4 clases. El checkpoint base es `google/multiberts-seed_4` en la revisión `8e1f8267eedb194a9779d1010656fc19e30b4e69`, perteneciente a la familia MultiBERTs, que replica el preentrenamiento de BERT con distintas semillas para permitir estudios de reproducibilidad.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (revisión `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con la partición `train` y evaluando en `test`. La configuración fue: `max_length` 128 con truncado, 2 épocas, batch de 32 con 1 paso de acumulación, optimizador AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo por validación: se publica el modelo resultante de la última época. El entrenamiento completo duró 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad está documentada con detalle: semilla de preentrenamiento 4, semilla de ajuste fino 4 (inicialización de la cabeza, dropout y orden de datos), commit del repositorio `a7533786e6d7128db66f1996710a268653e24c07` y versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5 y `huggingface-hub` 2.8.0. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. Un detalle relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` del kernel produce resultados idénticos bit a bit a los usados en este entrenamiento.

## Capacidades

- Clasificación de texto en inglés en 4 categorías (World, Sports, Business, Sci/Tech, según el esquema de AG News).
- Generación de etiquetas de clase con puntuaciones de confianza mediante la pipeline `text-classification` de transformers.
- Entrada de hasta 512 tokens, aunque el modelo se entrenó con truncado a 128 tokens.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es un clasificador discriminativo puro.
- Multilingüismo: no soportado; solo inglés.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo forma parte de una serie de 5 ejecuciones con semillas emparejadas de preentrenamiento y ajuste fino; se usaría para medir la dispersión de métricas entre semillas y cuantificar la incertidumbre experimental en ajuste fino de BERT.
- Clasificación de titulares y noticias en inglés: con 0,9457 de accuracy en AG News, es adecuado para enrutar titulares hacia secciones (deportes, negocios, ciencia/tecnología, mundo) en agregadores o alertas de monitorización de medios.
- Etiquetado de corpus para preentrenamiento o destilación: al ser pequeño (109 M de parámetros) y rápido, puede generar etiquetas débiles sobre grandes volúmenes de titulares en inglés para construir conjuntos de entrenamiento de modelos mayores.
- Filtrado de contenido en pipelines de datos: clasificar flujos de noticias o feeds RSS por temática antes de almacenarlos o indexarlos, con inferencia en CPU o GPU de gama baja.
- Línea base de referencia en experimentos de reproducibilidad: sirve como punto de comparación controlado (mismo dataset, mismas hiperparámetros, distinta semilla) frente a otros checkpoints de la serie MultiBERTs.
- Servicio de clasificación de baja latencia: desplegado con Text Embeddings Inference o la pipeline de transformers, puede atender peticiones de clasificación de textos cortos con un coste de cómputo muy reducido.
- Validación de infraestructura de entrenamiento determinista: por su documentación exhaustiva de versiones y kernels, es útil para comprobar que un entorno reproduce resultados bit a bit antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|---|
| AG News | Text classification | `fancyzhx/ag_news` / test | Accuracy | 0,9457 |
| AG News | Text classification | `fancyzhx/ag_news` / test | Macro F1 | 0,9457 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (109,5 M de parámetros), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: alrededor de 0,22 GB de pesos, con un pico de memoria muy bajo para secuencias de 128-512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó en una NVIDIA GeForce RTX 5070 Ti (3,6 minutos para 2 épocas). Para inferencia basta una RTX 3060, RTX 4090, T4, L4 o incluso CPU.
- Cabe en GPU consumer y en CPU: con 109 M de parámetros es viable en portátiles y entornos sin GPU.
- Opciones de despliegue: pipeline `text-classification` de transformers, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints de Hugging Face (`endpoints_compatible`); no se documenta soporte GGUF/llama.cpp ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato de tiempo es el entrenamiento (3,6 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AG News (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_4-ag_news` | 109,5 M | 512 tokens | 0,9457 (test, declarado) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_4` (base sin ajustar) | 109,5 M | 512 tokens | no disponible (no es clasificador) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/multiberts-seed_k-ag_news` | 109,5 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado en otros idiomas.
- Dominio restringido: ajustado exclusivamente sobre AG News (titulares de noticias en 4 clases); su rendimiento fuera de ese dominio o con textos largos no está medido.
- Truncado a 128 tokens durante el entrenamiento: aunque la arquitectura admite 512, la evidencia de rendimiento solo cubre entradas cortas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o fuera de distribución.
- Sesgos: no se documenta ningún análisis de sesgos; al derivar de BERT preentrenado en corpus web en inglés, hereda los sesgos habituales de esos datos.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con el mismo modelo de GPU, stack de software y revisión del kernel GELU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor por validación, lo que puede no ser óptimo para producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Métricas no verificadas: accuracy y macro F1 de 0,9457 están declaradas por el autor en el `model-index` con `verified: false`.
- Uso previsto experimental: el propio autor lo enmarca en estudios de variación entre semillas, no como modelo de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_4-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_4
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
