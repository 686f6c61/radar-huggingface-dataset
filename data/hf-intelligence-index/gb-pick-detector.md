# hf-intelligence-index/gb-pick-detector

## Resumen

`gb-pick-detector` es un modelo de deteccion de layout documental (object detection) desarrollado por `hf-intelligence-index`, afinado a partir de `PaddlePaddle/PP-DocLayoutV3_safetensors` (PP-DocLayoutV3-S, 33 M parametros). Su proposito concreto es localizar tablas, figuras y notas al pie en paginas escaneadas de informes anuales alemanes, tarea para la que conserva las 25 etiquetas del modelo base y las mapea a tres clases funcionales.

La principal decision de diseno es reducir la resolucion de entrada del procesador de imagenes a 704 x 704 pixeles, lo que permite procesar una pagina de 1240 x 1754 en aproximadamente 1,2 s sobre dos nucleos de CPU, frente a unos 2,3 s con la configuracion original. El modelo se publica con pesos safetensors y se carga con las clases estandar `AutoModelForObjectDetection` y `AutoImageProcessor` de transformers, sin necesidad de `trust_remote_code`.

Es relevante porque aborda un caso de digitalizacion documental muy especifico (informes anuales escaneados en aleman) con un modelo pequeno, rapido en CPU y de licencia permisiva, lo que lo hace viable en pipelines de extraccion de datos sin GPU dedicada. El repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos (PP-DocLayoutV3-S, base de PaddlePaddle) |
| Parametros totales | 33.288.957 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 704 x 704 pixeles) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles en metadatos; orientado a aleman segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | object-detection |
| Libreria | transformers |
| Modelo base | PaddlePaddle/PP-DocLayoutV3_safetensors |
| Tamano del repositorio | 0,1 GB |
| Etiquetas | 25 del modelo base; uso operativo con 3 clases (`table`, `figure`, `footnote`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de PP-DocLayoutV3-S, un detector de layout documental de 33,3 M parametros publicado en formato safetensors por PaddlePaddle. Se trata de un modelo de vision para deteccion de objetos que predice cajas delimitadoras en coordenadas de pixel (`x_min, y_min, x_max, y_max`) sobre la imagen entregada al procesador. No dispone de componente de lenguaje ni de ventana de contexto textual: su entrada es una imagen de 704 x 704 pixeles.

No se dispone de informacion sobre el dataset de afinado (numero de paginas, composicion, proceso de anotacion), sobre si hubo entrenamiento adicional con datos de informes anuales alemanes ni sobre tecnicas de regularizacion o aumento de datos. La unica modificacion documentada respecto al modelo base es el ajuste del procesador de imagenes a 704 x 704 pixeles para reducir el coste de inferencia. Se mantienen las 25 etiquetas originales y se descartan las clases irrelevantes (`text`, `paragraph_title`, `header`, etc.) en el postprocesado, mapeando `chart` e `image` a la clase `figure` y `footnote` y `vision_footnote` a `footnote`.

## Capacidades

- Deteccion de tablas (`table`) en paginas escaneadas de informes anuales.
- Deteccion de figuras, agrupando las etiquetas `chart` e `image` del modelo base.
- Deteccion de notas al pie, agrupando `footnote` y `vision_footnote`.
- Prediccion de cajas delimitadoras en pixeles de la imagen de entrada, en formato `x_min, y_min, x_max, y_max`.
- Conservacion de las 25 etiquetas de layout del modelo base, utilizables si no se aplica el filtrado a las tres clases operativas.
- Inferencia en CPU con coste reducido: aproximadamente 1,2 s por pagina de 1240 x 1754 sobre dos nucleos.
- Carga directa con `AutoModelForObjectDetection` y `AutoImageProcessor`, sin `trust_remote_code`.
- Compatible con endpoints gestionados (tag `endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision generativa ni modo de audio.

## Casos de uso

- Digitalizacion de informes anuales alemanes: el modelo localiza tablas, figuras y notas al pie por pagina para segmentar el documento antes de aplicar OCR o extraccion de tablas, una tarea para la que fue afinado explicitamente.
- Extraccion de estados financieros: al detectar la clase `table` con cajas en pixeles, se puede recortar cada region y enviarla a un motor de reconocimiento de tablas, reduciendo el area procesada por OCR.
- Indexacion de graficos y figuras: la clase `figure` (que agrupa `chart` e `image`) permite catalogar visualizaciones de un informe para busqueda posterior o para generar descripciones con un modelo de vision-linguistico independiente.
- Recuperacion de notas al pie: la clase `footnote` aislada de `vision_footnote` facilita asociar aclaraciones y referencias contables al cuerpo de la pagina sin mezclarlas con el texto principal.
- Procesamiento masivo en CPU: con 1,2 s por pagina sobre dos nucleos, un servidor sin GPU puede procesar del orden de 3.000 paginas por hora y nucleo par, adecuado para lotes de informes historicos escaneados.
- Validacion de calidad de escaneos: la ausencia de detecciones de tabla o figura en paginas donde se esperan permite marcar documentos mal escaneados o con orientacion incorrecta antes de entrar en la cadena de OCR.
- Integracion en pipelines de extraccion documental: al cargarse con clases estandar de transformers y sin `trust_remote_code`, se incorpora a servicios de inferencia existentes sin codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida de latencia: aproximadamente 1,2 s por pagina de 1240 x 1754 pixeles sobre dos nucleos de CPU, frente a unos 2,3 s con la configuracion de entrada original.

## Requisitos de hardware

- Con 33,3 M parametros y pesos safetensors de 0,1 GB, la inferencia cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 4 GB de VRAM o menos.
- El modelo esta disenado para funcionar en CPU: la model card reporta 1,2 s por pagina de 1240 x 1754 sobre dos nucleos, lo que lo hace apto para servidores sin acelerador.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es mas que suficiente, aunque no hay datos de throughput en GPU.
- Opciones de despliegue: transformers con `AutoModelForObjectDetection` y `AutoImageProcessor`; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia: aproximadamente 1,2 s por pagina de 1240 x 1754 en CPU con dos nucleos. Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Notas |
|---|---|---|---|---|---|
| `gb-pick-detector` | 33,3 M | imagen 704 x 704 | 25 etiquetas del base; 3 operativas (`table`, `figure`, `footnote`) | apache-2.0 | Afinado para informes anuales alemanes; ~1,2 s/pagina en 2 nucleos CPU |
| `PaddlePaddle/PP-DocLayoutV3_safetensors` | 33 M (segun la model card) | no disponible | 25 etiquetas de layout | no disponible en la informacion | Modelo base; segun la model card, ~2,3 s/pagina con la configuracion original |
| Otras alternativas de layout documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Dominio restringido: el modelo esta orientado a informes anuales alemanes escaneados; no hay evidencia en la informacion disponible de su rendimiento en otros tipos de documento, otros idiomas o documentos nativos digitales.
- Resolucion reducida: la entrada de 704 x 704 pixeles para paginas de 1240 x 1754 implica reescalado, lo que puede degradar la deteccion de elementos pequenos como notas al pie o tablas de baja altura. No se han publicado metricas que cuantifiquen esta perdida.
- Filtrado de clases: en el uso operativo se descartan etiquetas como `text`, `paragraph_title` o `header`; si se necesita segmentacion completa de la pagina hay que usar las 25 etiquetas del modelo base y aplicar el mapeo manualmente.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir cajas espurias o fusionar elementos contiguos; no se documentan umbrales de confianza recomendados ni metricas de precision/recall.
- Idiomas: los metadatos no declaran idiomas soportados; la unica referencia al aleman procede de las etiquetas y la model card.
- Datos de entrenamiento no documentados: se desconoce el volumen y la procedencia de los datos de afinado, lo que impide evaluar sesgos o cobertura.
- Licencia: apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-26; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni contexto textual; su uso requiere acompanarlo de otros componentes (OCR, extraccion de tablas) para obtener datos estructurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/gb-pick-detector
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
