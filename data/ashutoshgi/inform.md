# ashutoshgi/InFORM

## Resumen

InFORM (InSAR Foundation Model for Observation and Risk Monitoring) es un modelo fundacional auto-supervisado basado en Transformer, desarrollado por un equipo academico liderado por A. Tiwari y M. Shirzaei, disenado especificamente para series temporales de desplazamiento radar en linea de vision (LOS) obtenidas mediante interferometria SAR (InSAR). A diferencia de los modelos de lenguaje, InFORM opera sobre datos geoespaciales: codifica el historial de desplazamientos de un punto del terreno como un vector denso de 128 dimensiones (o 64 en la variante lite) y reconstruye mediciones faltantes aprovechando la disponibilidad temporal de las adquisiciones satelitales.

El modelo se entrena de forma auto-supervisada sobre aproximadamente 575 millones de historiales de desplazamiento procedentes de ocho dominios de deformacion, lo que le permite aprender representaciones transferibles sin necesidad de etiquetas. Su relevancia actual radica en que ofrece una base preentrenada para tareas de geodesia y observacion de la Tierra —reconstruccion enmascarada, extraccion de embeddings, agrupamiento de deformacion urbana y deteccion de cambios asociados a terremotos— reduciendo la dependencia de modelos entrenados desde cero para cada region o fenomeno.

Se distribuyen dos checkpoints: InFORM (4.910.721 parametros, embedding de 128 dimensiones) e InFORM-lite (575.041 parametros, embedding de 64 dimensiones), ambos bajo licencia Apache 2.0 y en formato PyTorch (.pt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-supervisado para series temporales InSAR |
| Parametros totales | 4.910.721 (InFORM); 575.041 (InFORM-lite) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal definida por el pipeline de preprocesado) |
| Tipos de cuantizacion | No disponible (checkpoints en precision de entrenamiento, formato .pt) |
| Idiomas soportados | No aplica (modelo geoespacial, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): inform_v1.0.pt e inform_lite_v1.0.pt |

## Arquitectura y entrenamiento

InFORM es un Transformer auto-supervisado que procesa series temporales de desplazamiento radar junto con la cronologia de adquisiciones (fechas de adquisicion) y mascaras de disponibilidad de observaciones. La tarea de preentrenamiento es la reconstruccion enmascarada: el modelo aprende a recuperar mediciones ausentes a partir del contexto temporal disponible, lo que lo obliga a capturar la dinamica temporal de la deformacion del terreno. Cada historial se comprime en un vector de embedding (128 dimensiones en InFORM, 64 en InFORM-lite) que resume la evolucion del desplazamiento en un punto.

El preentrenamiento utilizo aproximadamente 575 millones de historiales de desplazamiento distribuidos en ocho dominios de deformacion. Los checkpoints exportados conservan los tensores del modelo entrenado, la arquitectura, la normalizacion y las caracteristicas temporales, pero omiten los estados de optimizador y scheduler. InFORM se entreno hasta la epoca 25 e InFORM-lite hasta la epoca 15. El articulo tambien evalua cabezales de prediccion (forecasting), agrupamiento de deformacion urbana y deteccion de cambios relacionados con terremotos, aunque los cabezales regionales de forecasting no se incluyen en los checkpoints publicados.

## Capacidades

- Reconstruccion enmascarada de mediciones InSAR faltantes a partir del contexto temporal.
- Extraccion de embeddings (128 dimensiones en InFORM, 64 en InFORM-lite) para representar historiales de desplazamiento.
- Codificacion de la cronologia de adquisiciones y de la disponibilidad de observaciones como entradas del modelo.
- Soporte para tareas downstream evaluadas en el articulo: forecasting de series temporales, agrupamiento de deformacion urbana y deteccion de cambios asociados a terremotos.
- Procesamiento de series temporales geoespaciales en ocho dominios de deformacion.
- No es un modelo linguistico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion de deformacion del terreno: extraer embeddings de historiales InSAR de una region para caracterizar la evolucion del desplazamiento y detectar zonas con comportamiento anomalo frente a la linea base historica.
- Relleno de series temporales incompletas: reconstruir mediciones faltantes en puntos con cobertura satelital irregular (nubes, huecos de adquisicion) usando la tarea de reconstruccion enmascarada para la que fue preentrenado.
- Agrupamiento de deformacion urbana: utilizar los embeddings de 128 dimensiones para agrupar puntos de una ciudad con patrones de subsidencia o asentamiento similares y priorizar inspecciones.
- Deteccion de cambios asociados a terremotos: comparar representaciones antes y despues de un evento sismico para localizar zonas con cambios de desplazamiento, como se evalua en el articulo (sin capacidad de prediccion).
- Analisis geodesico a escala regional: emplear el archivo global de embeddings publicado (dataset inform-global-embeddings_v1) para estudios comparativos entre regiones sin reentrenar el modelo.
- Integracion en pipelines de observacion de la Tierra: cargar el checkpoint en PyTorch y encadenarlo al preprocesado del repositorio para generar representaciones que alimenten modelos downstream de riesgo o planificacion urbana.
- Prototipado en entornos con recursos limitados: usar InFORM-lite (575.041 parametros) para pruebas rapidas o despliegues con restricciones de computo, teniendo en cuenta que su espacio de embeddings de 64 dimensiones no es intercambiable con el de InFORM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones de forecasting, agrupamiento de deformacion urbana y deteccion de cambios sismicos en el articulo (arXiv:2612.24040), pero no se proporcionan cifras en la informacion suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 4,9 millones de parametros (InFORM) el checkpoint ocupa del orden de decenas de MB en precision de entrenamiento, y menos de 10 MB en InFORM-lite. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; tambien es viable la ejecucion en CPU (el ejemplo de la model card carga el modelo con device="cpu").
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: carga directa en PyTorch mediante la funcion load_checkpoint del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos fundacionales para series temporales InSAR) ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La precision varia segun el proceso de deformacion, la calidad de las observaciones y el horizonte de prediccion; no se garantiza un rendimiento uniforme entre regiones o dominios.
- Los cabezales regionales de forecasting no se incluyen en los checkpoints publicados; solo se distribuyen las representaciones para reconstruccion y extraccion de embeddings.
- Los espacios de embeddings de InFORM (128 dimensiones) e InFORM-lite (64 dimensiones) no son intercambiables.
- El exportador portable y el archivo global publicado usan convenciones de ventana distintas; no se ha establecido la equivalencia numerica de sus salidas.
- Detectar cambios asociados a un terremoto pasado no implica capacidad de predecir terremotos; la model card lo advierte explicitamente.
- Los checkpoints omiten estados de optimizador y scheduler, por lo que no son adecuados para reanudar el entrenamiento tal cual; los hashes de los checkpoints originales difieren de los archivos distribuidos.
- Licencia Apache 2.0 para los checkpoints (uso comercial permitido con atribucion); el dataset global de embeddings se distribuye bajo CC BY 4.0, con condiciones distintas.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido linguistico, pero si la dependencia de la calidad y cobertura de los datos InSAR de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/ashutoshgi/InFORM
- Checkpoint InFORM: https://huggingface.co/ashutoshgi/InFORM/resolve/main/inform_v1.0.pt
- Checkpoint InFORM-lite: https://huggingface.co/ashutoshgi/InFORM/resolve/main/inform_lite_v1.0.pt
- Preprint (arXiv): https://arxiv.org/abs/2612.24040
- Codigo y preprocesado: https://github.com/ashutoshgi/InFORM
- Dataset de embeddings globales: https://huggingface.co/datasets/ashutoshgi/inform-global-embeddings_v1
- Explorador: https://github.com/ashutoshgi/InFORM_Explorer
- Sumas de verificacion: https://huggingface.co/ashutoshgi/InFORM/blob/main/SHA256SUMS
- Procedencia de datos: https://github.com/ashutoshgi/InFORM/blob/main/docs/DATA_PROVENANCE.md
