# artha-agastya/indonesian-sentiment-edge

## Resumen

`indonesian-sentiment-edge` es un clasificador de sentimiento para indonesio distribuido en formato ONNX por el usuario artha-agastya, pensado para despliegue en dispositivos periféricos (*edge*). Se construye sobre IndoBERT-base (familia BERT, ~110 millones de parámetros) y se exporta a ONNX (opset 14) con un tamaño de repositorio de 0,5 GB, lo que facilita la inferencia con ONNX Runtime en entornos sin GPU o con recursos muy limitados.

El punto crítico de esta ficha es que, según la propia model card del autor, **el modelo no ha sido ajustado para clasificación de sentimiento**: se trata del modelo base IndoBERT exportado a ONNX con una cabeza clasificadora inicializada aleatoriamente. Las métricas declaradas (Macro F1 de 0,394 y accuracy de 0,402 sobre el modelo base sin ajustar) confirman un rendimiento cercano al azar en una tarea de tres clases. Es, por tanto, un punto de partida o plantilla de despliegue, no un clasificador listo para producción.

Su relevancia actual es acotada pero concreta: muestra un flujo de trabajo reproducible (descarga desde Hugging Face, tokenizador, ONNX Runtime, servidor FastAPI y contenedor Docker) para llevar un modelo de linguística indonesia a entornos *edge*. Cualquier uso real exige ajuste fino previo sobre un corpus de sentimiento en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndoBERT-base (transformer tipo BERT) |
| Parametros totales | ~110 millones |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de uso truncan a `max_length=128` |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX sin cuantizar) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 14), ~498 MB |
| Etiquetas de salida | negative, neutral, positive |
| Framework de origen | PyTorch exportado a ONNX |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a IndoBERT-base, un transformer encoder de tipo BERT con unos 110 millones de parámetros. El autor no documenta un proceso de entrenamiento propio: el modelo se obtiene exportando el peso base de IndoBERT a ONNX (opset 14) y añadiendo una cabeza de clasificación con tres etiquetas (negativo, neutro, positivo). No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino, RLHF o DPO; la model card afirma explícitamente que no se ha realizado ajuste fino para sentimiento y que la cabeza clasificadora está inicializada de forma aleatoria.

No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, mezcla de expertos, etc.). La aportación práctica es de ingeniería de despliegue: exportación ONNX, tokenizador empaquetado en subcarpeta y scripts de instalación para ONNX Runtime.

## Capacidades

- Clasificación de texto en indonesio con tres etiquetas de sentimiento: `negative`, `neutral`, `positive`.
- Inferencia sobre ONNX Runtime, con entrada estándar `input_ids` y `attention_mask`.
- Exportación ONNX (opset 14) optimizada para despliegue en dispositivos periféricos.
- Servidor de inferencia HTTP con FastAPI (endpoint `/predict`).
- Empaquetado en Docker para despliegue reproducible.
- Soporte de truncado y relleno (*padding*) en el tokenizador, con longitud máxima configurable.
- Capacidad potencial tras ajuste fino: clasificación de sentimiento multietiqueta definida por el usuario, sustituyendo la cabeza aleatoria por una entrenada.
- No soporta generación de texto, razonamiento abierto, tool calling, agentes, visión ni audio.
- No es multilingüe: está orientado exclusivamente a indonesio.

## Casos de uso

- Plantilla de despliegue *edge*: integrar un transformer indonesio en un dispositivo con CPU ARM o un servidor pequeño mediante ONNX Runtime, evitando la dependencia de PyTorch. Es adecuado porque el paquete ONNX elimina el runtime de entrenamiento y reduce la huella de memoria.
- Punto de partida para ajuste fino: usar el checkpoint base como inicialización y entrenar la cabeza clasificadora con un corpus propio de reseñas o menciones en indonesio. El modelo base IndoBERT ya incorpora representaciones del idioma.
- Clasificación de reseñas de producto o comercio electrónico: tras el ajuste fino, puntuar automáticamente reseñas en indonesio y agregar el sentimiento a nivel de producto. Requiere validación previa con un conjunto etiquetado propio.
- Monitorización de menciones en redes sociales: procesar en lote comentarios y publicaciones en indonesio para detectar tendencias negativas. El coste de inferencia es bajo al ejecutarse en CPU.
- Enrutamiento de tickets de soporte: etiquetar mensajes de clientes como positivos, neutros o negativos para priorizar aquellos con sentimiento negativo. Útil como componente de un pipeline mayor.
- Servicio interno de análisis de sentimiento: desplegar el servidor FastAPI en un entorno interno (endpoint `/predict`) para ofrecer clasificación a otros servicios sin exponer el modelo en la nube.
- Prototipado rápido en entornos sin GPU: como el modelo corre sobre ONNX Runtime, permite experimentar con la tubería completa antes de invertir en ajuste fino o en infraestructura.
- Validación de pipelines de ONNX en CI: comprobar exportación, carga del tokenizador y respuestas del servidor como prueba de humo en un flujo de integración continua.

## Benchmarks y rendimiento

Los datos declarados por el autor proceden del `model-index` de la model card. Aviso: el propio autor indica que reflejan el rendimiento del modelo base sin ajustar, con la cabeza clasificadora inicializada aleatoriamente.

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Macro F1 | 0,394 | Base IndoBERT (unfine-tuned) | No |
| Accuracy | 0,402 | Base IndoBERT (unfine-tuned) | No |

Para una tarea de tres clases, un accuracy de 0,402 está solo ligeramente por encima de la línea base aleatoria (0,333). No se publican resultados sobre MMLU, HumanEval, GSM8K, ni ningún otro benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El archivo ONNX ocupa ~498 MB; en ejecución en CPU el consumo de memoria es del orden de 0,5-1 GB aproximadamente, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se documentan. Con el modelo en ONNX Runtime puede ejecutarse en CPU sin hardware acelerado; no hay una recomendación específica de modelo (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no se proporcionan requisitos concretos; por tamaño (~0,5 GB), teóricamente cabe en cualquier GPU de consumo, pero el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime (Python), servidor FastAPI (puerto 8001 por defecto) y Docker (`Dockerfile` incluido). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `artha-agastya/indonesian-sentiment-edge` | ~110 M | no disponible | Macro F1 0,394 / Accuracy 0,402 (base sin ajustar) | Apache-2.0 | ONNX, Hugging Face |
| IndoBERT-base (modelo base subyacente) | ~110 M | no disponible | no disponible en la informacion proporcionada | no verificada en la informacion proporcionada | Hugging Face |
| Clasificadores de sentimiento indonesio ajustados (no se especifican en la informacion proporcionada) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos de modelos equivalentes en la información proporcionada. El único punto de comparación directo disponible es el propio IndoBERT-base sin ajustar, que es el origen de este modelo.

## Limitaciones y advertencias

- **No apto para producción sin ajuste fino**: la cabeza clasificadora está inicializada de forma aleatoria y el modelo no ha sido entrenado para sentimiento. El accuracy de 0,402 y el F1 de 0,394 son compatibles con una predicción casi aleatoria.
- **Sesgos conocidos**: no se documentan. Al derivar de IndoBERT-base, hereda los sesgos y sesgos de dominio del corpus de preentrenamiento original, no detallado en la información disponible.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero la asignación de etiquetas debe considerarse no fiable hasta que se realice un ajuste fino y una evaluación sobre el dominio de destino.
- **Idioma**: orientado exclusivamente a indonesio; no se garantiza rendimiento en lenguas regionales o aceptando registros no estándar (redes sociales, jerga).
- **Longitud de contexto**: no se documenta la ventana máxima oficial; los ejemplos truncan a 128 tokens, lo que limita entradas más largas.
- **Licencia**: Apache-2.0 permite uso comercial, pero la licencia del modelo base IndoBERT no se verifica en la información proporcionada; conviene confirmar la cadena de licencias antes de distribuir en producción.
- **Formato**: solo se distribuye el grafo ONNX; no hay pesos GGUF ni safetensors alternativos en la información disponible.
- **Reproducibilidad**: las métricas declaradas no están verificadas (`verified: false`).
- **Metadatos**: el repositorio registra 0 descargas y 0 me gusta en Huffing Face en el momento de la consulta, lo que indica una adopción muy baja y escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/indonesian-sentiment-edge
- Repositorio GitHub: https://github.com/arthaAgastya/indonesian-sentiment-edge
- Documentación de Hugging Face Hub CLI: https://huggingface.co/docs/huggingface_hub
- ONNX Runtime: https://onnxruntime.ai/
- Referencia de la cita BibTeX:
  - Título: Indonesian Sentiment Analysis for Edge Devices
  - Autor: Agastya, I Made Artha
  - Año: 2026
  - URL: https://github.com/arthaAgastya/indonesian-sentiment-edge
