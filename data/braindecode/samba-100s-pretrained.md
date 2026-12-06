# braindecode/samba-100s-pretrained

## Resumen

SAMBA-100s es un modelo fundacional para electroencefalografía (EEG) desarrollado por J. Hong, G. Mackellar y S. Ghane, presentado en NeurReps 2026. Este repositorio de braindecode contiene únicamente el codificador (encoder) del modelo original, convertido a la nomenclatura de parámetros de la librería `braindecode` 2.1 para su uso directo con `braindecode.models.SAMBA`. El modelo lee las posiciones de los electrodos mediante un embedding espacial guiado por coordenadas y modela la dimensión temporal con bloques Mamba-2 diferenciales, una variante de las arquitecturas de espacio de estados (SSM) que evita el coste cuadrático de la atención.

El modelo fue preentrenado mediante reconstrucción enmascarada con un codificador-decodificador en forma de U sobre ventanas de 100 segundos (12.800 muestras a 128 Hz) procedentes del Temple University Hospital Abnormal EEG Corpus (TUAB), con 16 canales bipolares. Esta versión contiene solo el codificador, sin cabeza de clasificación, por lo que debe utilizarse como extractor de características o someterse a fine-tuning o linear probing antes de cualquier tarea supervisada.

Su relevancia radica en que ofrece un punto de partida preentrenado para tareas de EEG clínico con una arquitectura moderna basada en Mamba, que escala linealmente con la longitud de la secuencia, algo crítico en señales de 100 segundos. El checkpoint es pequeño (391.987 parámetros) y cabe en cualquier GPU de consumo, lo que facilita la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Samba: embedding espacial guiado por coordenadas (CDSE) + bloques Mamba-2 diferenciales, codificador-decodificador en U (solo se distribuye el codificador) |
| Parametros totales | 391.987 (178 tensores float32 del codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 12.800 muestras (100 s a 128 Hz); admite cualquier ventana de al menos 8 muestras (el codificador conserva `n_times // 8` pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de senal EEG, no de texto) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (float32), cargable con PyTorch y braindecode |

## Arquitectura y entrenamiento

SAMBA combina dos innovaciones. Por un lado, un embedding espacial guiado por coordenadas (CDSE) que incorpora las posiciones físicas de los electrodos en el espacio del template `colin27_1005` de MNE, de modo que el modelo puede procesar montajes distintos a los vistos en entrenamiento proyectándolos sobre los 94 electrodos objetivo. Por otro, bloques Mamba-2 diferenciales que modelan la evolución temporal con un coste lineal respecto a la longitud de la secuencia, lo que permite procesar ventanas de 12.800 muestras sin la penalización cuadrática de un transformer estándar.

El preentrenamiento se realizó por reconstrucción enmascarada con una arquitectura en U sobre el corpus TUAB, filtrado en banda de 0.5 a 45 Hz y con 16 canales bipolares. Los pesos distribuidos aquí son el codificador del checkpoint original `Dcode-AI/SAMBA-100s` (revisión `3a235a13`), con las claves renombradas a la nomenclatura de braindecode y el decodificador de reconstrucción eliminado (24 de 202 tensores descartados). Los valores de los 178 tensores restantes son idénticos bit a bit a los originales, según verifica la model card comparando salidas con el port de referencia.

## Capacidades

- Extracción de características de EEG: produce un vector de 256 dimensiones por ventana (`return_features=True`), formado por la media y la desviación típica temporal de la salida del codificador (128 + 128).
- Procesamiento de ventanas largas de hasta 100 segundos (12.800 muestras a 128 Hz) gracias a los bloques Mamba-2 de coste lineal.
- Generalización entre montajes: cualquier conjunto de electrodos con posiciones en el template `colin27_1005` se mapea automáticamente sobre los 94 electrodos objetivo.
- Clasificación tras fine-tuning o linear probing: el modelo no incluye cabeza preentrenada; `from_pretrained` crea una nueva con inicialización por defecto de PyTorch para el `n_outputs` indicado.
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües: es un modelo específico de señal biomédica.

## Casos de uso

- Detección de anomalías en EEG clínico: extraer características de ventanas de 100 s y entrenar un clasificador lineal para distinguir EEG normal de anormal, el escenario del corpus TUAB con el que se preentrenó.
- Linear probing para investigación en neurociencia: congelar el codificador y ajustar solo una capa lineal sobre las 256 características, reduciendo el coste computacional y el riesgo de sobreajuste con datasets pequeños.
- Fine-tuning para tareas específicas de patología: ajustar el codificador completo sobre datasets etiquetados de epilepsia, trastornos del sueño o encefalopatía, aprovechando la representación preentrenada en 100 s de señal.
- Extracción de embeddings para búsqueda y agrupamiento de registros EEG: generar vectores de 256 dimensiones para indexar estudios y agrupar registros con patrones similares sin etiquetas.
- Adaptación a montajes reducidos: usar el mapeo por coordenadas para trabajar con subconjuntos de electrodos del sistema 10-20 (por ejemplo, 19 canales) en entornos con equipos limitados.
- Preprocesado en pipelines de investigación: integrar el modelo como extractor en flujos de `braindecode`/MNE para tareas posteriores de decodificación, sustituyendo características artesanales por representaciones aprendidas.
- Evaluación comparativa de arquitecturas SSM frente a transformers en EEG: servir de baseline reproducible por su pequeño tamaño y su verificación numérica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, AUC ni comparaciones numéricas con otros modelos; solo documenta la verificación de equivalencia numérica entre este checkpoint convertido y los pesos originales (diferencia máxima absoluta de 0.0 en float32 y float64 sobre las salidas del codificador).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32, dado que el checkpoint ocupa 391.987 parámetros; el consumo real vendrá dominado por las activaciones de la ventana de entrada (12.800 muestras × 94 canales).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con `braindecode.models.SAMBA.from_pretrained`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de otros modelos fundacionales de EEG (como EEGPT, LaBraM o BIOT) que permitan una comparación rigurosa con cifras.

## Limitaciones y advertencias

- No incluye cabeza de clasificación preentrenada: es obligatorio hacer fine-tuning o linear probing antes de cualquier uso supervisado.
- La normalización no está incluida en el modelo: hay que dividir cada canal de cada ventana por el percentil 95 de su valor absoluto, como en el preentrenamiento.
- Las posiciones de los electrodos deben provenir del template `colin27_1005` de MNE; usar `raw.set_montage` introduce desviaciones de hasta 5,7 cm y degrada el rendimiento.
- El preentrenamiento se hizo sobre TUAB, filtrado en 0.5-45 Hz; los autores advierten que su tarea de patología comparte dominio con los datos de preentrenamiento, lo que puede inflar los resultados en esa tarea concreta.
- Licencia "other": no se especifican los términos exactos en la información disponible; es imprescindible consultar la licencia del repositorio original `Dcode-AI/SAMBA-100s` antes de cualquier uso comercial.
- Riesgo de sesgo por dominio: el corpus TUAB tiene una distribución demográfica y clínica concreta; la generalización a otras poblaciones, equipos o protocolos de adquisición no está validada.
- Solo se distribuye el codificador: no es posible usar este checkpoint para la tarea de reconstrucción enmascarada original sin recuperar el decodificador del repositorio de los autores.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/braindecode/samba-100s-pretrained
- Repositorio original de pesos: https://huggingface.co/Dcode-AI/SAMBA-100s
- Paper (arXiv): https://arxiv.org/abs/2511.18571
- Código de los autores: https://github.com/Jiazhen-Hong/SAMBA
- Documentación de `braindecode.models.SAMBA`: https://braindecode.org/stable/generated/braindecode.models.SAMBA.html
