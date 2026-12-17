# arbazsiddiqui/pagecleave

## Resumen

PageCleave es un modelo de clasificación tabular orientado a la segmentación de flujos de páginas (page stream segmentation), es decir, la detección automática de fronteras entre documentos dentro de un flujo continuo de páginas escaneadas o digitalizadas. Lo desarrolla el usuario de Hugging Face arbazsiddiqui y se distribuye bajo licencia Apache 2.0 con el identificador `arbazsiddiqui/pagecleave`.

El modelo aborda un problema clásico en digitalización documental: cuando se escanea un lote de papeles o se recibe un PDF con varios documentos concatenados, es necesario separar cada documento individual antes de aplicar OCR, indexación o archivado. PageCleave resuelve esta separación mediante clasificación tabular con gradient boosting y árboles de decisión implementados sobre scikit-learn, lo que permite ejecución en CPU sin necesidad de GPU.

Su relevancia actual radica en que cubre 15 idiomas (incluidos japonés, coreano, chino, hindi, tailandés, vietnamita e indonesio) con métricas declaradas de F1 de frontera del 0,9555 de media en 13 idiomas sobre el conjunto PageCleave-Bench, y está pensado para integrarse en pipelines de document AI, OCR con Tesseract y sistemas como paperless-ngx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting y árboles de decisión sobre scikit-learn (clasificación tabular) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre características tabulares por página) |
| Tipos de cuantizacion | no disponible (no aplica a modelos tabulares de scikit-learn) |
| Idiomas soportados | en, de, fr, es, it, pt, pl, nl, ja, ko, zh, hi, th, vi, id |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (librería `pagecleave`; el repositorio ocupa 0.0 GB) |

## Arquitectura y entrenamiento

PageCleave no es un transformer ni un modelo de lenguaje: es un clasificador tabular basado en gradient boosting y árboles de decisión implementados con scikit-learn. La tarea declarada en el pipeline es `tabular-classification`, aplicada a la detección de fronteras entre documentos en un flujo de páginas. El modelo consume características extraídas de cada página (presumiblemente derivadas de texto OCR, metadatos y señales estructurales) y decide si una página inicia un nuevo documento respecto a la anterior.

Los datasets de entrenamiento referenciados en la model card son `nutrientdocs/openpss-mirror` y `bevaya/TABMEpp`. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni sobre si se aplicaron técnicas de refuerzo o ajuste fino supervisado. La innovación destacable es la combinación de un enfoque tabular ligero (ejecutable en CPU) con cobertura multilingüe de 15 idiomas, lo que lo hace adecuado para entornos de digitalización masiva donde el coste de GPU es prohibitivo.

## Capacidades

- Detección de fronteras entre documentos en flujos de páginas escaneadas o digitalizadas (page stream segmentation).
- Clasificación tabular por página para decidir si una página abre un nuevo documento.
- Soporte multilingüe en 15 idiomas: inglés, alemán, francés, español, italiano, portugués, polaco, neerlandés, japonés, coreano, chino, hindi, tailandés, vietnamita e indonesio.
- Ejecución en CPU sin dependencia de GPU, gracias a su naturaleza de modelo tabular con scikit-learn.
- Integración con pipelines de OCR (Tesseract) y sistemas de gestión documental como paperless-ngx.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agentes; su alcance se limita a la clasificación tabular de páginas.

## Casos de uso

- Digitalización de archivos históricos: el modelo separa automáticamente documentos concatenados en lotes escaneados antes de aplicar OCR con Tesseract, reduciendo el trabajo manual de recorte y clasificación.
- Ingesta en paperless-ngx: integrado en el pipeline de entrada, PageCleave detecta dónde empieza cada documento en un PDF multi-documento para que paperless-ngx cree registros independientes con metadatos correctos.
- Procesamiento de expedientes administrativos: en flujos con cientos de páginas escaneadas (facturas, contratos, formularios), el modelo marca las fronteras entre documentos para su archivado y etiquetado automático.
- Digitalización multilingüe de correspondencia: gracias a sus 15 idiomas, puede segmentar flujos de páginas en entornos internacionales donde conviven documentos en alemán, francés, japonés o hindi sin reentrenar el modelo.
- Preprocesado para pipelines de document AI: actúa como etapa previa a modelos de extracción de información, garantizando que cada documento se procese de forma aislada y evitando contaminación de contexto entre documentos.
- Clasificación de correo postal escaneado: en servicios de digitalización de correo físico, el modelo separa cartas, facturas y notificaciones dentro de un mismo lote escaneado para su enrutamiento automático.
- Segmentación de publicaciones periódicas: en la digitalización de revistas o boletines, detecta los límites entre números o secciones para su indexación en repositorios documentales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index sobre el conjunto PageCleave-Bench (split test). Todas las métricas están marcadas como no verificadas (`verified: false`).

| Configuración | Boundary F1 | Cohen's kappa |
|---|---|---|
| Media 13 idiomas | 0,9555 | 0,9449 |
| zh-Hant | 0,9892 | 0,9870 |
| ja | 0,8361 | 0,7863 |
| ko | 0,9615 | 0,9500 |
| hi | 1,0000 | 1,0000 |
| th | 0,9322 | 0,8962 |
| vi | 0,9683 | 0,9641 |
| id | 0,9130 | 0,9051 |
| de | 0,9735 | 0,9691 |
| fr | 0,9759 | 0,9720 |
| es | 0,9775 | 0,9744 |
| it | 0,9775 | 0,9744 |
| pt | 0,9536 | 0,9469 |

El peor resultado corresponde al japonés (F1 0,8361), seguido del indonesio (0,9130) y el tailandés (0,9322). El hindi alcanza un F1 perfecto de 1,0000. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo tabular de segmentación documental.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con CPU moderna; el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy ligero.
- Opciones de despliegue: la librería `pagecleave` (library_name declarado), con dependencias de scikit-learn; integrable en pipelines Python de document AI, Tesseract y paperless-ngx. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los enfoques alternativos habituales para page stream segmentation incluyen heurísticas basadas en reglas sobre texto OCR y modelos de clasificación supervisada, pero no se han facilitado datos concretos de alternativas para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PageCleave | no disponible | no aplica | F1 0,9555 (media 13 idiomas) | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas declaradas en el model-index están marcadas como no verificadas por el autor (`verified: false`); conviene reproducirlas sobre datos propios antes de confiar en ellas en producción.
- El rendimiento cae notablemente en japonés (F1 0,8361) e indonesio (F1 0,9130), por lo que los flujos en esos idiomas requieren validación adicional.
- Al ser un modelo tabular dependiente de características extraídas de las páginas, su precisión depende fuertemente de la calidad del OCR previo (Tesseract u otro) y de la extracción de metadatos.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento (composición del dataset, balance de clases), lo que limita la evaluación de riesgos.
- No se han documentado restricciones de licencia para uso comercial más allá de la licencia Apache 2.0, que permite uso comercial con atribución.
- El modelo no genera texto ni razona: cualquier expectativa de uso como modelo de lenguaje es inadecuada; su alcance es exclusivamente la clasificación tabular de páginas.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria en producción.

## Enlaces

- Hugging Face: https://huggingface.co/arbazsiddiqui/pagecleave
- Dataset de evaluación: https://huggingface.co/datasets/arbazsiddiqui/pagecleave-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/nutrientdocs/openpss-mirror
- Dataset de entrenamiento: https://huggingface.co/datasets/bevaya/TABMEpp
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
