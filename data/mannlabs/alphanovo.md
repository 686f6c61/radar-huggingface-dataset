# MannLabs/alphanovo

## Resumen

AlphaNovo es un modelo de aprendizaje profundo para secuenciación de novo de péptidos a partir de espectros de masas en tándem (MS/MS), desarrollado por MannLabs. El modelo lee un espectro de masas y escribe directamente la secuencia peptídica sin necesidad de consultar una base de datos de proteínas, lo que lo hace útil en proteómica de descubrimiento, identificación de péptidos no anotados y análisis de muestras con genomas no secuenciados.

La arquitectura emplea un codificador de espectros compartido que alimenta dos decodificadores independientes: uno genera la secuencia desde el extremo N-terminal y otro desde el extremo C-terminal. Además, incorpora una cabeza de confianza que asigna a cada candidato una probabilidad de ser correcto, lo que permite filtrar predicciones en producción. El repositorio contiene un único checkpoint de 1,09 GB en formato PyTorch (`.ckpt`) bajo licencia Apache 2.0.

El modelo se distribuye exclusivamente como pesos, con el código de inferencia, instalación y ejemplos en un repositorio de GitHub separado. No se proporcionan datos sobre arquitectura interna detallada, número de parámetros, longitud de contexto ni idiomas, ya que no es un modelo de lenguaje sino un modelo especializado en una tarea concreta de espectrometría de masas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de espectros compartido con dos decodificadores (N-terminal y C-terminal) y cabeza de confianza |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje; opera sobre espectros MS/MS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.ckpt`, 1,09 GB) |

## Arquitectura y entrenamiento

AlphaNovo utiliza un esquema de codificador-decodificador dual. Un codificador compartido procesa el espectro de masas en tándem y produce una representación que alimenta dos decodificadores: uno predice la secuencia peptídica desde el extremo N-terminal y otro desde el extremo C-terminal. Esta doble dirección permite generar dos candidatos por espectro y contrastarlos. Una cabeza de confianza adicional estima la probabilidad de que cada candidato sea correcto, lo que facilita el filtrado y la priorización de resultados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo se distribuye como pesos entrenados en PyTorch, con el código de inferencia en el repositorio de GitHub del proyecto.

## Capacidades

- Secuenciación de novo de péptidos a partir de espectros de masas en tándem (MS/MS) sin base de datos de proteínas.
- Generación bidireccional: predicción desde el extremo N-terminal y desde el extremo C-terminal mediante decodificadores separados.
- Estimación de confianza por candidato mediante una cabeza dedicada, útil para filtrar predicciones.
- Procesamiento por lotes de espectros (el ejemplo de uso emplea `loaders.val_batch_size=32`).
- Soporte de datos en memoria (`data.dataset_type=in_memory`) y archivos HDF de espectros (el ejemplo usa `demo/Apis-mellifera.hdf`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Identificación de péptidos en proteómica de descubrimiento: el modelo predice secuencias directamente desde espectros MS/MS sin depender de una base de datos de proteínas, lo que permite caracterizar péptidos en muestras de organismos con genomas no secuenciados o mal anotados.
- Análisis de muestras ambientales o metaproteómicas: al no requerir base de datos, AlphaNovo puede aplicarse a comunidades microbianas complejas donde las secuencias de referencia son incompletas.
- Validación cruzada de identificaciones existentes: los candidatos generados desde N-terminal y C-terminal, junto con la puntuación de confianza, permiten contrastar resultados de motores de búsqueda tradicionales y detectar péptidos no anotados.
- Descubrimiento de variantes y modificaciones: la secuenciación de novo facilita la detección de péptidos con mutaciones o modificaciones no contempladas en la base de datos de referencia.
- Procesamiento por lotes en pipelines de proteómica: el modelo admite inferencia con lotes (`val_batch_size=32`) y datos en memoria, lo que permite integrarlo en flujos automatizados de análisis de espectros HDF.
- Investigación en espectrometría de masas: el checkpoint y el código abierto permiten reproducir experimentos, ajustar el modelo o evaluar su comportamiento en conjuntos de espectros propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 1,09 GB en disco, por lo que la inferencia en precisión completa requiere al menos esa cantidad de memoria más el overhead del modelo y los lotes de espectros.
- GPU recomendadas: no disponibles; el ejemplo de la model card no especifica GPU concreta.
- Cabe en GPU consumer: no confirmado, pero el tamaño del checkpoint (1,09 GB) sugiere que puede ejecutarse en GPUs consumer con suficiente VRAM; no se proporcionan datos oficiales.
- Opciones de despliegue: inferencia mediante el script `scripts/inference.py` del repositorio de GitHub, con descarga del checkpoint vía `hf download` y ejecución con `uv run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. AlphaNovo pertenece a la categoría de modelos de secuenciación de novo de péptidos (como Casanovo, entre otros), pero no se han incluido datos de rendimiento ni especificaciones de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaNovo | no disponible | no aplica | no disponible | Apache 2.0 | Pesos en Hugging Face, código en GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto, código o razonamiento.
- No se dispone de información sobre sesgos, datos de entrenamiento ni composición del dataset, lo que limita la evaluación de su robustez en dominios alejados de los datos de entrenamiento.
- Riesgo de alucinación en el sentido de predicciones de secuencia incorrectas: la cabeza de confianza mitiga parcialmente este riesgo, pero no se han publicado tasas de error.
- Sin datos sobre el rendimiento en espectros de baja calidad, modificaciones postraduccionales o péptidos de longitud extrema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y sin documentación sobre validación en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento reciente o poco adoptado; no hay evidencia comunitaria de su comportamiento en producción.
- El uso requiere clonar el repositorio de código y ejecutar scripts de inferencia; no hay pipeline de Hugging Face ni integración directa con librerías estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/MannLabs/alphanovo
- Repositorio de código: https://github.com/MannLabs/alphanovo
- Checkpoint: `alphanovo.ckpt` (1,09 GB, SHA-256 `17c32a0f4c535d97bf58b5e25749ad34e6636b5fda5ac56b0b23a3103d9a1a57`)
