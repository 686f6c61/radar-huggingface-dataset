# hjyoo811/NECTAR

## Resumen

NECTAR es un conjunto de checkpoints preentrenados para extracción de hablante objetivo (target speaker extraction, TSE), es decir, aislar la voz de un hablante concreto dentro de una mezcla de audio a partir de una grabación de referencia (enrollment) de ese mismo hablante. Lo desarrolla hjyoo811 (Hyungjun Yoo) y acompaña al artículo "NECTAR: Automatic Negative Clue Estimation via Centroid-Space Mapping for Target Speaker Extraction", enviado a ICASSP 2027. El repositorio contiene tanto el backbone de extracción (BSRNN) como un mapeador de espacio de centroides (Centroid-Space Mapper) que estima automáticamente pistas negativas, junto con varios checkpoints de referencia y baselines para reproducir los experimentos del paper.

La innovación central es la estimación automática de "negative clues": en lugar de depender únicamente de la pista positiva del hablante objetivo, NECTAR deriva información sobre los hablantes interferentes mediante un mapeo al espacio de centroides de embeddings de hablante. Los checkpoints se distribuyen en formato PyTorch (`.ckpt`) y el uso previsto es la inferencia audio-a-audio en inglés. El tamaño del repositorio es de 0,5 GB y no incluye los codificadores de hablante congelados (CAM++ / ECAPA-TDNN), que se descargan por separado desde ModelScope mediante el script del repositorio de código.

Se trata de un artefacto de investigación con licencia "other" y sin descargas registradas en el momento de la consulta, orientado a investigadores que quieran reproducir o extender los resultados del artículo, no a un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRNN (backbone de extracción) + Centroid-Space Mapper sobre embeddings de hablante (CAM++ o ECAPA-TDNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por segmentos de audio; no se especifica) |
| Tipos de cuantizacion | no disponible (checkpoints en precisión original de PyTorch) |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | PyTorch `.ckpt` (diccionario con claves `model`, `epoch`, `best_val`; estado del optimizador eliminado) |

## Arquitectura y entrenamiento

NECTAR combina un backbone de separación BSRNN con un módulo de mapeo al espacio de centroides (Centroid-Space Mapper) que opera sobre embeddings de hablante extraídos por codificadores congelados CAM++ o ECAPA-TDNN. La idea es estimar automáticamente pistas negativas (información sobre los hablantes interferentes) proyectando la pista positiva del hablante objetivo en el espacio de centroides, en lugar de depender solo de la pista positiva. El repositorio incluye checkpoints para el backbone NECTAR en condiciones limpias y ruidosas, así como baselines (solo pista positiva, mixture clue) para comparación.

No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF/DPO (no aplicables típicamente a TSE). Los codificadores de hablante están congelados y no se incluyen en el repositorio; se descargan desde ModelScope. Los checkpoints BSRNN contienen el estado del modelo, la época y el mejor valor de validación, con el estado del optimizador eliminado, lo que indica que están pensados para inferencia y fine-tuning, no para reanudar el entrenamiento tal cual.

## Capacidades

- Extracción de hablante objetivo (TSE): aísla la voz de un hablante concreto a partir de una mezcla y una grabación de enrollment.
- Procesamiento audio-a-audio: entrada de mezcla y enrollment, salida de audio del hablante objetivo.
- Estimación automática de pistas negativas mediante mapeo al espacio de centroides.
- Variantes para condiciones limpias y ruidosas (checkpoints `nectar` y `nectar_noisy`).
- Soporte de dos codificadores de hablante: CAM++ y ECAPA-TDNN (checkpoints de mapeador separados).
- Incluye baselines (solo pista positiva, mixture clue) para comparación experimental.
- No se documentan capacidades de tool calling, agentes, visión, audio general ni multilingüismo más allá del inglés.

## Casos de uso

- Reproducción de experimentos del paper: cargar los checkpoints `nectar` y `baseline` y ejecutar `inference.py` con mezclas y enrollments para verificar las tablas 1 y 3 del artículo.
- Investigación en separación de fuentes: usar el Centroid-Space Mapper con CAM++ o ECAPA-TDNN para estudiar el efecto de las pistas negativas en la extracción.
- Evaluación comparativa de codificadores de hablante: comparar los checkpoints `csm` y `csm_ecapa` para analizar el impacto del codificador en el mapeo de centroides.
- Desarrollo de sistemas de transcripción selectiva: integrar la extracción previa a un ASR para transcribir solo al hablante de interés en reuniones o grabaciones multi-hablante.
- Filtrado de audio en entornos ruidosos: emplear la variante `nectar_noisy` para aislar la voz objetivo en grabaciones con ruido de fondo.
- Fine-tuning sobre datos propios: partir de los checkpoints (sin estado del optimizador) para adaptar el modelo a dominios o idiomas específicos, dado que la licencia "other" debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 1, 3 y 4 y a las figuras 1 y 2 del artículo (arXiv:2610.32133) para los resultados numéricos, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible; por el tamaño del artefacto, una GPU consumer (p. ej. RTX 3060 o superior) podría ser suficiente, sin datos oficiales.
- ¿Cabe en GPU consumer? Probablemente sí por el tamaño del repositorio, aunque no se especifica.
- Opciones de despliegue: inferencia vía el repositorio oficial con `uv` y `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de extracción de hablante objetivo (por ejemplo, variantes de BSRNN, SpEx+ o VoiceFilter), más allá de los baselines internos del propio paper (solo pista positiva y mixture clue).

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; no se especifican restricciones concretas.
- Solo inglés: el modelo está etiquetado únicamente para `en`, lo que limita su uso en otros idiomas sin adaptación.
- Artefacto de investigación: sin descargas ni validación comunitaria en el momento de la consulta; no hay garantías de robustez en producción.
- Dependencia de codificadores externos: los codificadores CAM++ y ECAPA-TDNN no se incluyen y deben descargarse desde ModelScope, lo que añade una dependencia de red y de terceros.
- Riesgo de alucinación de audio: como todo modelo generativo/separador, puede introducir artefactos o reconstruir componentes no presentes en la mezcla, especialmente en condiciones ruidosas.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de hablante, acento o género.
- Sin datos de benchmarks ni latencia: imposible estimar rendimiento real sin consultar el paper y ejecutar la inferencia.
- Formato `.ckpt` de PyTorch: requiere el código del repositorio para cargar los pesos; no hay conversión a GGUF u otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/hjyoo811/NECTAR
- Paper (arXiv): https://arxiv.org/abs/2610.32133
- Repositorio de código y documentación: https://github.com/Hyungjun-Yoo811/NECTAR
