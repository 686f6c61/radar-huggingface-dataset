# aslieroll/berturk-offensive-tr

## Resumen

BERTurk-offensive-tr es un modelo de clasificación de texto en turco especializado en la detección de comentarios ofensivos. Se trata de un ajuste fino (fine-tuning) del modelo base dbmdz/bert-base-turkish-cased, un BERT en variante cased entrenado específicamente para turco, y ha sido desarrollado por el usuario aslieroll en el contexto de un proyecto académico (CIF425, estudiante 220602061). El modelo resuelve una tarea binaria: clasificar un texto turco como no ofensivo (etiqueta NOT) u ofensivo (etiqueta OFF).

El modelo emplea una arquitectura transformer encoder tipo BERT con 110,6 millones de parámetros totales, una longitud máxima de secuencia de 128 tokens durante el entrenamiento y un tamaño de repositorio de 0,4 GB en formato safetensors. Está pensado como una herramienta de apoyo a la moderación de comentarios en redes sociales, concretamente para que gestores de marcas puedan identificar comentarios ofensivos en publicaciones.

Su relevancia es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, entrenado sobre el corpus OffensEval-TR 2020 y con métricas publicadas sobre el conjunto de test oficial. Resulta útil como referencia de un pipeline de clasificación de toxicidad en turco, pero no debe considerarse un sistema de moderación autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTurk, variante cased) |
| Parametros totales | 110.618.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (NOT / OFF) |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un BERT base en variante cased adaptado al turco, y se ajusta como clasificador de secuencias para una tarea binaria de detección de lenguaje ofensivo. La cabeza de clasificación produce dos etiquetas: NOT (no ofensivo) y OFF (ofensivo). El entrenamiento se realizó con max_length de 128 tokens, batch size 32, learning rate 2e-05 y 3 épocas, conservando la época con mejor macro F1 en validación.

Los datos provienen del corpus OffensEval-TR 2020 (Çöltekin, LREC 2020, licencia CC BY 2.0). El autor indica que se eliminaron duplicados y ejemplos con etiquetas contradictorias, y que el conjunto de entrenamiento oficial se dividió 90/10 en train/validación con semilla 42. El conjunto de test empleado es el test oficial de OffensEval-TR 2020, compuesto por 3.528 tuits. El entrenamiento se completó en 11,0 minutos sobre una NVIDIA GeForce RTX 3050 de 6 GB (portátil). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo encoder de clasificación.

## Capacidades

- Clasificación binaria de texto turco en las categorías NOT (no ofensivo) y OFF (ofensivo).
- Detección de lenguaje ofensivo en publicaciones cortas, especialmente tuits.
- Integración sencilla mediante la pipeline de text-classification de Transformers.
- Inferencia ligera: 110,6 millones de parámetros permiten ejecución en CPU y GPU de gama baja.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al turco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderación de comentarios en redes sociales: el modelo clasifica cada comentario entrante en turco como ofensivo o no ofensivo, permitiendo priorizar la revisión humana de los marcados como OFF. Es adecuado por su bajo coste de inferencia y su entrenamiento específico sobre tuits.
- Herramienta de apoyo para gestores de marcas: tal como plantea el autor, permite filtrar automáticamente los comentarios bajo publicaciones de marca y señalar los potencialmente ofensivos para su revisión.
- Pre-filtrado en pipelines de moderación a gran escala: al ser un modelo de 110,6 millones de parámetros, puede procesar volúmenes altos de textos cortos en hardware modesto antes de pasar a revisores humanos o modelos más costosos.
- Investigación académica sobre toxicidad en turco: sirve como línea base reproducible (semilla 42, split documentado) para comparar con otros enfoques de detección de lenguaje ofensivo.
- Etiquetado asistido de datasets: puede pre-anotar grandes colecciones de tuits en turco para su posterior revisión y corrección manual.
- Monitorización de comunidades online: integrado en un sistema de alertas, permite detectar picos de comentarios ofensivos en foros o secciones de comentarios en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre OffensEval-TR 2020:

| Split | Macro F1 | Accuracy | Precision OFF | Recall OFF | F1 OFF |
|---|---|---|---|---|---|
| Validación | 0,808 | 0,887 | 0,746 | 0,633 | 0,685 |
| Test (3.528 tuits) | 0,816 | 0,885 | 0,743 | 0,666 | 0,703 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo completo (110,6 millones de parámetros); en la práctica, unos pocos cientos de MB con batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el propio autor entrenó sobre una RTX 3050 de 6 GB, por lo que la inferencia cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de Transformers, TorchServe, ONNX Runtime, TGI (si se convierte a formato compatible) y FastAPI con Transformers como backend.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 3 épocas tardó 11,0 minutos en una RTX 3050, lo que sugiere una inferencia muy rápida por muestra.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en dbmdz/bert-base-turkish-cased (misma arquitectura y tamaño), pero no se han publicado comparaciones de rendimiento frente a otras alternativas de detección de lenguaje ofensivo en turco.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aslieroll/berturk-offensive-tr | 110,6 M | 128 tokens | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de deteccion de ofensivos en turco | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre tuits de 2018-2019: los comentarios bajo vídeos de marcas emplean otro vocabulario y temáticas, por lo que el rendimiento en ese dominio puede ser inferior, tal como advierte el autor.
- El modelo comete errores y debe apoyar, no sustituir, a un moderador humano.
- Recall de la clase OFF moderado (0,666 en test): aproximadamente un tercio de los comentarios ofensivos podrían no detectarse.
- Riesgo de sesgos derivados del corpus de entrenamiento (OffensEval-TR 2020), que refleja el lenguaje de tuits turcos de un periodo concreto.
- Limitación de contexto a 128 tokens: textos más largos se truncan, lo que puede afectar a la clasificación.
- Uso limitado al turco; no se documenta comportamiento en otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Modelo con cero descargas y cero likes: no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aslieroll/berturk-offensive-tr
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio del proyecto (código, preparación de datos y resultados): https://github.com/aslieroll/CIF425-220602061
- Corpus OffensEval-TR 2020: https://coltekin.github.io/offensive-turkish/
