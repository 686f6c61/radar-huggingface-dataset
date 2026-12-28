# MuneK/wrime-emotion-modernbert-calibrated

## Resumen

`MuneK/wrime-emotion-modernbert-calibrated` es un modelo de clasificación de texto en japonés para análisis de emociones, derivado de `MuneK/wrime-emotion-modernbert-model`, que a su vez se basa en el encoder ModernBERT-ja de 310 millones de parámetros de SB Intuitions. El modelo predice simultáneamente la intensidad de ocho emociones (joy, sadness, anticipation, surprise, anger, fear, disgust y trust) en una escala continua de 0 a 1, normalizando los valores originales de 0 a 3 del dataset WRIME ver2 mediante el máximo teórico de 3,0.

Lo relevante de este checkpoint no es un entrenamiento nuevo, sino una edición en el espacio de pesos (weight-space editing) sobre el modelo base: se corrige un fallo de tokenizer que fragmentaba el japonés carácter a carácter y se recalibran 16 parámetros de la capa de regresión lineal final (`emotion_regressors`, de 768 a 8) para alinear las escalas de logit entre emociones. El encoder no se modifica en absoluto. El resultado mejora la precisión de emoción dominante del 0,8044 al 0,8408 en el test oficial de WRIME ver2 (2.500 ejemplos), manteniendo prácticamente intacto el error de regresión.

Es un modelo pequeño y de licencia MIT, orientado a tareas de clasificación de emociones en texto japonés, no a generación. Su utilidad práctica está en pipelines de análisis de sentimiento y emoción a nivel de oración o reseña, con un coste de cómputo muy bajo frente a modelos generativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT-ja (310M) con cabeza de regresión lineal de 8 salidas y activación sigmoid |
| Parámetros totales | 314.618.120 (310M encoder + cabeza 768→8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens en el ejemplo de uso (truncación configurada a `max_length=512`) |
| Tipos de cuantización | No disponible (checkpoint en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Japonés |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`, 1,3 GB en el repo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-only de tipo ModernBERT en su variante japonesa (`sbintuitions/modernbert-ja-310m`, 310M parámetros), con pooling sobre el token `[CLS]` (posición 0 de `last_hidden_state`), una capa `Dropout(0.3)` y una capa lineal `emotion_regressors` de 768 a 8 dimensiones con activación sigmoid. Cada salida representa la intensidad de una emoción en el rango 0-1.

No hay entrenamiento desde cero ni ajuste fino adicional en este checkpoint respecto al modelo base `MuneK/wrime-emotion-modernbert-model`. Las modificaciones son dos: (1) corrección del tokenizer, cambiando en `tokenizer_config.json` la clase `LlamaTokenizer` por `PreTrainedTokenizerFast` para que `AutoTokenizer` cargue `tokenizer.json` como `TokenizersBackend` en lugar de caer a la tokenización lenta carácter a carácter; el fallo se originaba porque `config.json` declaraba `model_type: "multi_emotion_intensity"`, desconocido para transformers, lo que hacía que la resolución por model_type fallase y se recurriera a la clase declarada en `tokenizer_config.json`; (2) edición de 16 parámetros de la cabeza (8 escalas `a_k` y 8 offsets `c_k`) mediante ascenso de coordenadas sobre el split de desarrollo de WRIME (2.500 ejemplos), sin descenso de gradiente, bajo la restricción de que el MSE no superase 1,10 veces el del modelo original. El split de test se usó solo para la medición final. El dataset de referencia es WRIME ver2, con etiquetas `Avg. Readers_*` y emoción dominante calculada como `argmax`.

## Capacidades

- Predicción simultánea de intensidad de 8 emociones (joy, sadness, anticipation, surprise, anger, fear, disgust, trust) en escala continua 0-1.
- Clasificación de emoción dominante mediante `argmax` sobre las 8 salidas.
- Procesamiento de texto en japonés a nivel de oración o fragmento corto, con ventana de hasta 512 tokens.
- Regresión de intensidad por emoción, útil para umbrales ajustables en lugar de etiquetas discretas.
- No soporta tool calling, function calling ni comportamiento de agente: es un modelo discriminativo, no generativo.
- No dispone de modo de razonamiento ni capacidades multimodales (visión, audio) ni de generación de texto.
- Soporte multilingüe limitado al japonés; el tokenizer corregido está diseñado para el japonés.

## Casos de uso

- Análisis de reseñas de producto en japonés: el modelo puntúa las 8 emociones de cada reseña, permitiendo segmentar opiniones por intensidad de decepción, enfado o satisfacción, con inferencia barata en CPU o GPU pequeña.
- Monitorización de redes sociales: clasificación de emoción dominante en publicaciones cortas en japonés para detectar brotes de anger o fear en tiempo casi real, aprovechando que el encoding y la cabeza lineal tardan milisegundos.
- Módulo de enrutado en atención al cliente: ante una queja en japonés, la puntuación de anger y disgust puede activar escalado a un agente humano; el modelo aporta intensidades, no solo etiqueta binaria.
- Investigación en psicología computacional o análisis de corpus: cuantificación reproducible de perfiles emocionales en datasets en japonés usando una escala 0-1 normalizada desde los 0-3 de WRIME.
- Filtrado de contenido y moderación: detección de mensajes con alta intensidad de anger, disgust o fear por encima de umbrales configurables por el usuario.
- Evaluación de respuestas de sistemas conversacionales: comparar el perfil emocional esperado y observado de textos generados en japonés en pruebas de calidad o de tono.
- Ranking de opiniones por carga emocional: ordenar documentos por intensidad de una emoción concreta manteniendo el orden interno de cada emoción, que el autor documenta como idéntico al del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split oficial de test de WRIME ver2 (2.500 ejemplos):

| Métrica | Modelo base | Este modelo (B) |
|---|---|---|
| Dominant Emotion Accuracy | 0,8044 | 0,8408 |
| Weighted F1 | 0,8091 | 0,8455 |
| Macro F1 | 0,7504 | 0,7814 |
| MCC (media, one-vs-rest) | 0,7307 | 0,7643 |
| MSE | 0,00724 | 0,00768 |
| MAE | 0,0438 | 0,0450 |

Desglose por emoción (test):

| Emoción | n | Precision | Recall | F1 | F1 modelo base |
|---|---|---|---|---|---|
| joy | 895 | 0,9448 | 0,8413 | 0,8901 | 0,8395 |
| sadness | 440 | 0,9057 | 0,7636 | 0,8286 | 0,8000 |
| anticipation | 535 | 0,8715 | 0,8617 | 0,8665 | 0,8285 |
| surprise | 368 | 0,7788 | 0,8804 | 0,8265 | 0,8105 |
| anger | 20 | 1,0000 | 0,7000 | 0,8235 | 0,8000 |
| fear | 164 | 0,5747 | 0,9146 | 0,7059 | 0,6773 |
| disgust | 69 | 0,5686 | 0,8406 | 0,6784 | 0,6591 |
| trust | 9 | 0,6000 | 0,6667 | 0,6316 | 0,5882 |

Referencia adicional del autor: el estado del modelo con el tokenizer defectuoso presentaba accuracy 0,5612 y macro F1 0,4335 en test. El autor indica que las clases anger (n=20) y trust (n=9) tienen intervalos de confianza amplios por su baja frecuencia. No se aportan comparativas con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1,3 GB en el repo para el peso en FP32 (`pytorch_model.bin`); en FP16/BF16 el encoder de 310M ronda 0,6-0,7 GB más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; es viable en RTX 3060, RTX 4060, RTX 4090, T4, L4 o A100. Cabe en GPU de consumo sin problema.
- Ejecución en CPU: viable gracias al bajo número de parámetros; el autor no publica latencias ni throughput.
- Opciones de despliegue: inferencia directa con `transformers` y PyTorch mediante `AutoModel`/`AutoTokenizer` y `load_state_dict`; se requiere `hf_hub_download` para obtener el `pytorch_model.bin` local antes de `torch.load`. No se documentan exportaciones a GGUF, Ollama ni vLLM con este checkpoint.
- Recomendación operativa: fijar `max_length=512` en el tokenizer, ejecutar en `model.eval()` y desactivar gradientes; el autor verifica la reproducción de la accuracy 0,8408 en el test.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | Licencia | Precisión documento |
|---|---|---|---|---|---|
| Este modelo | ModernBERT-ja 310M | 314.618.120 | Hasta 512 tokens en uso | MIT | Accuracy 0,8408 en test WRIME ver2 |
| MuneK/wrime-emotion-modernbert-model | ModernBERT-ja 310M | Mismo backbone | Mismo uso | MIT | Accuracy 0,8044 en test WRIME ver2 (tokenizer y cabeza sin corregir) |
| sbintuitions/modernbert-ja-310m | ModernBERT-ja 310M | 310M | No especificado | No disponible en la información | No disponible (es el backbone sin cabeza de emociones) |

No se dispone de datos de modelos externos de clasificación emocional en japonés en la información proporcionada para comparar.

## Limitaciones y advertencias

- El tokenizer del modelo base estaba roto: cualquier uso de `MuneK/wrime-emotion-modernbert-model` o de los pesos sin la configuración corregida degrada gravemente la accuracy (0,5612 frente a 0,8408). Es crítico cargar el tokenizer de este repositorio y no el del modelo base.
- `AutoTokenizer.from_pretrained` acepta el ID de repositorio, pero `torch.load` exige una ruta local: es necesario descargar `pytorch_model.bin` con `hf_hub_download` o clonar el repo; hacer `torch.load("<repo_id>/pytorch_model.bin")` produce `FileNotFoundError`.
- La carga con `model.load_state_dict(..., strict=True)` requiere definir correctamente el módulo con `bert: AutoModel`, `dropout` y `emotion_regressors`; los nombres de clave deben coincidir exactamente con el checkpoint.
- Las clases anger (n=20) y trust (n=9) tienen muy pocos ejemplos en test, por lo que sus métricas tienen alta incertidumbre; la precisión de fear (0,5747) y disgust (0,5686) es baja incluso tras la calibración.
- La calibración desplaza los niveles absolutos de algunas emociones: aunque cada emoción mantiene el mismo orden interno, los umbrales fijos de 0,5 para detección por emoción deben recalibrarse por emoción.
- La documentación advierte de que variantes más agresivas alcanzan accuracy 0,8736 pero hundían la detección a umbral 0,5 (fear F1 de 0,355 a 0,147). Este modelo B prioriza el equilibrio entre clasificación y puntuación absoluta.
- El modelo es solo para japonés; la precisión en otros idiomas no está garantizada ni documentada.
- No es un modelo generativo: no produce texto ni razonamiento, solo puntuaciones de intensidad por emoción.
- No se publican análisis de sesgos demográficos, de calidad de datos ni evaluación fuera de WRIME; el uso en producción en dominios no cubiertos por WRIME (reseñas, redes, chat) requiere validación propia.
- Licencia MIT: permite uso comercial con atribución según los términos de la licencia, pero el autor no ofrece garantías ni responsabilidad sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuneK/wrime-emotion-modernbert-calibrated
- Modelo base de emociones: https://huggingface.co/MuneK/wrime-emotion-modernbert-model
- Backbone japonés: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Dataset WRIME (referenciado en la model card): no se proporciona enlace directo en la información disponible
- Paper o blog del modelo: no disponible
