# Addax-Data-Science/PYR-CTFC-v2-1

## Resumen

PYR-CTFC-v2-1 es un repositorio de modelos publicado por Addax Data Science en Hugging Face, orientado a su integración con la plataforma AddaxAI. No se trata de un modelo entrenado desde cero por este autor, sino de un paquete de redistribución: el repositorio agrupa pesos de modelos de terceros con sus licencias y atribuciones originales para facilitar su uso dentro del ecosistema AddaxAI. El tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo de dimensiones reducidas, probablemente especializado en visión por computador para clasificación o detección en el ámbito de la fauna y la ecología.

La model card no aporta información técnica sustantiva: el README se limita a un objeto vacío y a un texto genérico sobre redistribución, cumplimiento de licencias y remisión al model zoo de AddaxAI para obtener los datos del modelo original. Por tanto, parámetros, arquitectura, contexto, idiomas y licencia concreta no están disponibles en la información proporcionada y deben consultarse en la documentación enlazada.

La relevancia de esta ficha es limitada para desarrolladores que buscan un modelo de propósito general, pero puede ser de interés para quienes trabajan con AddaxAI en tareas de análisis de imágenes de cámaras trampa o biodiversidad, donde estos paquetes facilitan el despliegue. Se recomienda precaución: al no constar licencia explícita en el repositorio, el uso comercial requiere verificar la licencia original del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que cada modelo conserva su licencia original, consultable en el model zoo de AddaxAI) |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. El repositorio se describe como una redistribución de modelos de código abierto para integración con AddaxAI, sin detallar si se trata de una CNN, un transformer visual, un modelo de detección de objetos o un clasificador. Tampoco se especifican los datos de entrenamiento, el número de tokens o imágenes, ni si hubo ajuste fino, RLHF o destilación.

La única información técnica indirecta es el tamaño del repositorio (0,1 GB), compatible con un modelo pequeño de visión o un clasificador ligero, aunque este dato por sí solo no permite inferir la arquitectura ni el rendimiento. Cualquier detalle adicional debe obtenerse del model zoo de AddaxAI o de la ficha del modelo original enlazada desde allí.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por el contexto de AddaxAI (plataforma de análisis de imágenes de fauna), es plausible que el modelo esté orientado a tareas de visión por computador, como clasificación o detección de especies en imágenes de cámaras trampa, pero esto no está confirmado en la model card.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe ni modo de razonamiento explícito.
- No consta soporte de audio, vídeo ni otras modalidades.

## Casos de uso

- Clasificación de imágenes de cámaras trampa: si el modelo subyacente es un clasificador de fauna, podría integrarse en AddaxAI para etiquetar automáticamente especies en grandes volúmenes de imágenes, reduciendo la revisión manual.
- Detección de presencia de animales: en estudios de biodiversidad, un modelo de detección permitiría filtrar imágenes vacías y priorizar las que contienen individuos para su análisis posterior.
- Monitorización ecológica a largo plazo: el paquete facilita el despliegue reproducible de un modelo validado dentro del ecosistema AddaxAI, útil en proyectos de seguimiento con series temporales de imágenes.
- Integración en pipelines de investigación: al estar empaquetado para AddaxAI, puede incorporarse a flujos de procesamiento por lotes de imágenes ya existentes en la plataforma.
- Prototipado rápido en conservación: investigadores que ya usan AddaxAI pueden aprovechar el modelo sin gestionar manualmente dependencias, licencias y atribuciones.
- Evaluación comparativa de modelos del zoo: el repositorio permite a los usuarios de AddaxAI comparar este paquete con otros del mismo zoo para seleccionar el más adecuado a su tarea.

En todos los casos, la idoneidad concreta depende de la naturaleza del modelo original, que no se detalla en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (0,1 GB) sugiere que el modelo es pequeño y probablemente quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, aunque el tamaño reducido del repositorio hace plausible su ejecución en tarjetas como RTX 3060 o superiores si se trata de un modelo de visión ligero.
- Opciones de despliegue: no se especifican; la vía prevista es la integración con AddaxAI, que puede usar su propio runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo original ni permite establecer comparaciones fiables con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no contiene información técnica: no se puede verificar arquitectura, parámetros, contexto ni rendimiento.
- La licencia no está indicada en el repositorio; se remite a las licencias originales de cada modelo, por lo que el uso comercial exige revisar la licencia del modelo subyacente antes de desplegarlo.
- Al ser una redistribución, la responsabilidad sobre sesgos, alucinaciones o errores recae en el modelo original, cuyas características no se documentan aquí.
- No consta información sobre idiomas soportados ni sobre limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Riesgo de usar el modelo sin conocer su procedencia exacta si no se consulta el model zoo de AddaxAI.
- No se debe asumir que el modelo realiza tareas de texto, razonamiento o código: su contexto apunta a visión, pero no está confirmado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Addax-Data-Science/PYR-CTFC-v2-1
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
- Model zoo de AddaxAI (donde se indican propietario, licencia, cita y enlaces del modelo): https://docs.addaxai.com/docs/reference/model-zoo
