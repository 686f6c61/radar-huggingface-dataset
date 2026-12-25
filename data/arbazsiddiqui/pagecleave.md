# arbazsiddiqui/pagecleave

## Resumen

PageCleave es un modelo de clasificación tabular orientado a la segmentación de flujos de páginas (page stream segmentation) y la detección de fronteras entre documentos dentro de lotes digitalizados. Lo desarrolla el usuario arbazsiddiqui y se distribuye en Hugging Face bajo licencia Apache 2.0, con pipeline `tabular-classification` y librería propia (`pagecleave`).

El problema que resuelve es habitual en digitalización masiva: cuando se escanean o convierten a PDF lotes con varios documentos mezclados, es necesario decidir dónde termina un documento y empieza el siguiente. PageCleave clasifica pares o transiciones de página como «misma frontera» o «nueva frontera» a partir de características tabulares extraídas previamente (por ejemplo, mediante OCR como Tesseract). Encaja en canalizaciones documentales como paperless-ngx, escaneo masivo o pipelines OCR.

Su relevancia actual radica en que ofrece una alternativa ligera, ejecutable en CPU y multilingüe (15 idiomas declarados) frente a enfoques basados en modelos visuales pesados. La model card reporta métricas elevadas en el banco PageCleave-Bench, con un F1 medio de 0,9555 y un kappa de Cohen medio de 0,9449 en 13 idiomas. El repositorio ocupa 0,0 GB, coherente con un modelo basado en árboles y gradient boosting entrenado con scikit-learn más que con una red neuronal de gran tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting / árboles de decisión (scikit-learn); clasificación tabular sobre características de página y transiciones |
| Parametros totales | No disponible (no es una red neuronal con pesos publicados en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa transiciones o pares de páginas representadas como vectores tabulares) |
| Tipos de cuantizacion | No aplica / no disponible; ejecutable en CPU sin cuantización de pesos neuronales |
| Idiomas soportados | en, de, fr, es, it, pt, pl, nl, ja, ko, zh, hi, th, vi, id (15 idiomas declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; librería propia `pagecleave` (tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

PageCleave no es un transformer ni un modelo multimodal con pesos neuronales convencionales. Se declara como modelo de clasificación tabular basado en gradient boosting y árboles de decisión implementados con scikit-learn. El modelo consume representaciones tabulares derivadas de páginas individuales y de transiciones entre páginas consecutivas, y produce una decisión binaria o puntuación de frontera de documento. Este tipo de arquitectura es adecuada para ejecución en CPU y despliegues de bajo coste, en línea con la etiqueta `cpu` del repositorio.

Los datos de entrenamiento se asocian a los datasets `nutrientdocs/openpss-mirror` y `bevaya/TABMEpp` listados en la model card. La evaluación se ha realizado con el banco `arbazsiddiqui/pagecleave-bench`, cuya metodología es específica de segmentación de flujos de páginas. No se ha detallado en la información disponible el número de tokens ni el volumen total de páginas, la composición exacta del conjunto de entrenamiento ni si se aplicó RLHF o DPO (no aplica en un modelo de clasificación tabular). Tampoco se ha documentado una innovación algorítmica propia más allá del diseño de características para transiciones de página y la integración con OCR (Tesseract) y herramientas como paperless-ngx.

## Capacidades

- Detección de fronteras entre documentos en flujos de páginas escaneadas o convertidas a PDF.
- Clasificación binaria de transiciones entre páginas consecutivas («misma frontera» vs. «nueva frontera»).
- Operación multilingüe en 15 idiomas declarados, incluyendo escrituras latinas, japonés, coreano, chino, hindi, tailandés, vietnamita e indonesio.
- Integración con canalizaciones OCR (Tesseract) para obtener características textuales y tabulares de cada página.
- Ejecución en CPU, sin requisito de GPU ni cuantización de pesos neuronales.
- Compatibilidad con entornos de gestión documental como paperless-ngx.
- Ámbito de aplicación: segmentación documental, separación de documentos y detección de límites en flujos de escaneo.
- No dispone de generación de texto, razonamiento conversacional, tool calling, soporte de agentes, visión directa ni modo de pensamiento; su pipeline declarado es `tabular-classification`.

## Casos de uso

- Separación automática de lotes escaneados en paperless-ngx: al recibir un PDF con varios documentos mezclados, se extraen características por página (texto OCR, metadatos, estadísticas visuales) y PageCleave puntúa cada transición para decidir dónde cortar, reduciendo la revisión manual en archivos de gestión documental.
- Digitalización masiva de expedientes administrativos: en un flujo con OCR Tesseract y extracción tabular, el modelo identifica los límites entre escritos de un mismo expediente o entre expedientes distintos, permitiendo la indexación posterior por documento lógico.
- Clasificación previa en pipelines de gestión de reclamaciones o facturas: tras el escaneo, PageCleave separa páginas pertenecientes a distintas facturas o anexos antes de pasar cada documento a un OCR de extracción de campos, mejorando la precisión aguas abajo.
- Indexación y archivado en repositorios documentales multilingües: con soporte para 15 idiomas, permite segmentar lotes que mezclan documentación en castellano, alemán, francés, japonés o hindi sin entrenar un modelo por idioma.
- Automatización de flujos de correo postal escaneado: en un servicio de digitalización de correspondencia, el modelo identifica dónde empieza y acaba cada carta o notificación dentro de un lote, habilitando el enrutado automático al destinatario correspondiente.
- Limpieza y preprocesado en proyectos de OCR a gran escala: como paso previo a pipelines de reconocimiento y extracción, PageCleave reduce el número de páginas mal agrupadas, lo que disminuye errores en la extracción de metadatos y en la construcción de corpus documentales.
- Evaluación y benchmarking interno: al ser un componente ligero y determinista, puede usarse como línea base en proyectos de investigación sobre segmentación documental para comparar con enfoques visuales o transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el banco `arbazsiddiqui/pagecleave-bench` (split `test`). Todas las métricas tienen `verified: false`, es decir, no han sido verificadas de forma independiente.

| Configuración / idioma | Boundary F1 | Cohen's kappa |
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

No se han publicado en la información disponible resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros), al no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para inferencia.
- Cabe en GPU de consumo: no aplica, ya que no requiere GPU; ejecuta en CPU de portátil o servidor.
- Opciones de despliegue: librería `pagecleave` (propia) sobre scikit-learn; integrable en scripts Python, servicios de gestión documental como paperless-ngx y pipelines de OCR con Tesseract. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de árboles y boosting, la inferencia es de baja latencia por transición, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

No se han documentado en la información disponible modelos comparables en la misma categoría (segmentación de flujos de páginas con clasificación tabular) con métricas directamente contrastables. Como referencia cualitativa:

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| PageCleave | Clasificación tabular (gradient boosting) | CPU, multilingüe, integrable con OCR | Apache 2.0 | Hugging Face |
| Modelos visuales de segmentación documental | Redes neuronales / visión | Requieren GPU habitualmente | Variable | Variable |
| Reglas heurísticas en paperless-ngx | Basadas en texto y metadatos | Sin entrenamiento, menor precisión en casos ambiguos | Según proyecto | Código abierto |

No se dispone de comparativas cuantitativas oficiales con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas reportadas figuran con `verified: false`, por lo que no han sido validadas de forma independiente.
- El rendimiento en japonés (F1 0,8361; kappa 0,7863) y en tailandés (F1 0,9322; kappa 0,8962) es inferior al de los idiomas europeos, lo que conviene tener en cuenta en despliegues multilingües.
- El modelo depende de la calidad de las características tabulares extraídas previamente (OCR, metadatos, estadísticas de página); un OCR deficiente degrada la detección de fronteras.
- Al clasificar transiciones de página, errores acumulados pueden provocar cortes incorrectos en lotes largos; se recomienda validación humana en flujos críticos.
- No se ha documentado el conjunto de entrenamiento en cuanto a composición, sesgos o dominios cubiertos, lo que limita la evaluación de sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en productos.
- El repositorio ocupa 0,0 GB y la librería es específica (`pagecleave`); no hay formatos estándar como safetensors o GGUF, lo que puede dificultar la portabilidad a otros entornos.
- No dispone de capacidades generativas, conversacionales ni de tool calling; su uso está acotado a clasificación tabular y detección de fronteras documentales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbazsiddiqui/pagecleave
- Dataset de entrenamiento citado: https://huggingface.co/datasets/nutrientdocs/openpss-mirror
- Dataset de entrenamiento citado: https://huggingface.co/datasets/bevaya/TABMEpp
- Banco de evaluación: https://huggingface.co/datasets/arbazsiddiqui/pagecleave-bench
