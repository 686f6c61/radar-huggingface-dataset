# hf-intelligence-index/gb-pick-detector

## Resumen

gb-pick-detector es un modelo de deteccion de layout documental publicado por el usuario hf-intelligence-index, especializado en informes anuales alemanes escaneados. Se trata de un fine-tuning de PaddlePaddle/PP-DocLayoutV3_safetensors (PP-DocLayoutV3-S), un detector de objetos de 33,3 millones de parametros que conserva las 25 etiquetas originales de layout del modelo base. Su proposito concreto es localizar tablas, figuras y notas al pie en paginas de informes anuales en aleman.

El modelo resulta relevante por su enfoque de eficiencia: el image processor se ha fijado a 768 x 768 pixeles, con lo que una pagina de 1240 x 1754 pixeles se procesa en aproximadamente 1,5 segundos sobre dos nucleos de CPU (mediana sobre 40 paginas de muestra), frente a los 2,0-2,3 segundos del modelo base. Esto lo hace apto para pipelines de digitalizacion masiva de documentos en entornos sin GPU.

Se carga con `AutoModelForObjectDetection` y `AutoImageProcessor` de la libreria transformers, sin necesidad de `trust_remote_code`. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en PP-DocLayoutV3 (familia PP-DocLayout); detalles internos no disponibles |
| Parametros totales | 33.288.957 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Aleman (etiqueta declarada en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de PP-DocLayoutV3_safetensors, un detector de layout documental de PaddlePaddle con 33,3 millones de parametros. La model card no describe la arquitectura interna (tipo de backbone, cabeza de deteccion) ni los datos de entrenamiento del modelo base. El fine-tuning esta orientado a informes anuales alemanes escaneados, con salida de cajas en formato `x_min, y_min, x_max, y_max` en pixeles de la imagen introducida al procesador.

La innovacion principal documentada es el ajuste del image processor a 768 x 768 pixeles, que reduce el coste de inferencia en CPU. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa, ya que se trata de un modelo de deteccion, no generativo. El modelo conserva las 25 etiquetas de layout del base: para las tareas de interes, `table` se mapea a `table`, `figure` a `chart` e `image`, y `footnote` a `footnote` y `vision_footnote`; el resto de etiquetas (`text`, `paragraph_title`, `header`, etc.) se descartan en la practica de extraccion.

## Capacidades

- Deteccion de layout documental en paginas de informes anuales escaneados.
- Localizacion de tablas (etiqueta `table`).
- Localizacion de figuras, que agrupa `chart` e `image`.
- Localizacion de notas al pie, que agrupa `footnote` y `vision_footnote`.
- Salida de cajas delimitadoras en pixeles (`x_min, y_min, x_max, y_max`).
- Conserva las 25 etiquetas de layout del modelo base, aunque solo las tres categorias anteriores son de interes para la tarea declarada.
- No se declaran capacidades de generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un modelo exclusivamente de deteccion de objetos.
- Capacidad multilingue: solo aleman declarado en la model card.

## Casos de uso

- Digitalizacion de informes anuales: procesar lotes de paginas escaneadas para localizar tablas, figuras y notas al pie y separar el contenido estructurado del texto corrido, con un coste de 1,5 s por pagina en dos nucleos de CPU.
- Extraccion de datos financieros: detectar tablas en balances y cuentas de resultados para recortarlas y enviarlas despues a un OCR o a un modelo de extraccion de tablas, reduciendo falsos positivos al filtrar las demas etiquetas.
- Pipelines de archivo documental sin GPU: el ajuste a 768 x 768 permite desplegar el detector en servidores CPU para volumenes altos de PDF escaneados, evitando el coste de infraestructura GPU.
- Indexacion de contenido grafico: localizar graficos e imagenes en informes para generar miniaturas o metadatos que enriquezcan un buscador documental interno.
- Procesamiento de notas al pie: identificar el bloque de notas al pie de pagina para enlazarlo con el texto al que referencia o excluirlo de la extraccion de cuerpo.
- Validacion de calidad de digitalizacion: usar las cajas detectadas para comprobar que un PDF contiene las tablas y figuras esperadas antes de aprobarlo en un flujo de ingesta.
- Clasificacion y enrutado de paginas: aunque no es su tarea principal, la ausencia o presencia de tablas y figuras permite enrutar paginas a revisores humanos o a pipelines especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de eficiencia: una pagina de 1240 x 1754 pixeles tarda aproximadamente 1,5 s (mediana sobre 40 paginas de muestra) sobre dos nucleos de CPU con el image processor a 768 x 768, frente a 2,0-2,3 s del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 33,3 millones de parametros (0,13 GB en FP32), la huella de memoria es pequena y el modelo esta pensado para ejecutarse en CPU.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU consumer moderna seria suficiente, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, por tamano de parametros (33,3 M), aunque no se documentan cifras de latencia en GPU.
- CPU: el caso de uso principal; 1,5 s por pagina de 1240 x 1754 en dos nucleos de CPU.
- Opciones de despliegue: via transformers con `AutoModelForObjectDetection` y `AutoImageProcessor`, sin `trust_remote_code`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (son motores de modelos generativos; el modelo esta marcado como `endpoints_compatible`).
- Latencia y throughput: latencia mediana de 1,5 s por pagina en dos nucleos de CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gb-pick-detector | 33,3 M | 768 x 768 (image processor) | 1,5 s/pagina en 2 nucleos de CPU | Apache 2.0 | Hugging Face (58 descargas, 0 likes) |
| PaddlePaddle/PP-DocLayoutV3_safetensors | no disponible en la ficha | no disponible | 2,0-2,3 s/pagina en 2 nucleos de CPU | no disponible | Hugging Face |
| Otros detectores de layout documental | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado o ajustado para informes anuales alemanes escaneados; su rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- Solo se declara el idioma aleman; no hay datos de comportamiento en castellano u otros idiomas.
- La model card recomienda leer solo tres categorias (`table`, `figure`, `footnote`) y descartar el resto de etiquetas, lo que implica que la salida bruta contiene 25 clases que el usuario debe filtrar.
- Es un detector de layout, no un extractor de contenido: no transcribe texto ni extrae valores de tablas por si mismo.
- No hay benchmarks publicados de precision (mAP, IoU) en los datos disponibles, por lo que la calidad de deteccion no puede verificarse con cifras.
- Riesgo de falsos positivos y negativos en paginas con layout atipico, tablas partidas o notas al pie con estilos poco frecuentes; no hay datos al respecto.
- El modelo tiene muy poca traccion (58 descargas, 0 likes, creado el 26 de diciembre de 2026): la calidad y el mantenimiento no estan contrastados por la comunidad.
- Los datos de sesgos no estan disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tambien debe cumplir su propia licencia, cuya informacion no esta disponible en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/gb-pick-detector
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
