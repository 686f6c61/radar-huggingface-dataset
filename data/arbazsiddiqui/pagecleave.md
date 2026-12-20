# arbazsiddiqui/pagecleave

## Resumen

PageCleave es un modelo de clasificación tabular orientado a la segmentación de flujos de páginas (page stream segmentation): determina dónde empieza y termina un documento dentro de secuencias de páginas escaneadas o PDFs. Lo desarrolla el usuario arbazsiddiqui y se publica bajo licencia Apache 2.0 con la librería homónima `pagecleave`.

El modelo aborda un problema clásico de digitalización documental: tras un escaneo masivo o una descarga de PDFs, las páginas de distintos documentos quedan mezcladas en un único flujo y deben separarse antes de aplicar OCR o archivado. PageCleave resuelve esa detección de fronteras mediante gradient boosting y árboles de decisión sobre características tabulares extraídas de las páginas, lo que le permite ejecutarse en CPU sin necesidad de GPU.

Su relevancia práctica radica en que cubre 15 idiomas (incluidos japonés, coreano, chino, hindi, tailandés, vietnamita e indonesio) con un rendimiento declarado de F1 de frontera de 0,9555 de media en 13 idiomas, y está pensado para integrarse en pipelines de document AI, OCR con Tesseract y sistemas como paperless-ngx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting con árboles de decisión (scikit-learn), clasificación tabular |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, pt, pl, nl, ja, ko, zh, hi, th, vi, id |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el tamaño del repositorio es 0.0 GB) |

## Arquitectura y entrenamiento

PageCleave no es un transformer ni un modelo neuronal profundo: se trata de un clasificador tabular basado en gradient boosting y árboles de decisión implementado con scikit-learn. El pipeline declarado es `tabular-classification`, y el modelo opera sobre características tabulares derivadas de las páginas (no sobre píxeles en bruto), lo que explica que pueda ejecutarse íntegramente en CPU.

El entrenamiento se apoya en los conjuntos de datos `nutrientdocs/openpss-mirror` y `bevaya/TABMEpp`, según los metadatos de la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones técnicas concretas más allá del propio enfoque de clasificación tabular aplicado a la detección de fronteras documentales.

## Capacidades

- Detección de fronteras entre documentos dentro de un flujo de páginas (page stream segmentation).
- Clasificación tabular de páginas individuales para decidir si una página inicia un nuevo documento.
- Soporte multilingüe en 15 idiomas, con especial cobertura de idiomas asiáticos (ja, ko, zh, hi, th, vi, id) además de europeos (en, de, fr, es, it, pt, pl, nl).
- Ejecución en CPU, sin requisito de GPU.
- Integración con pipelines de document AI, OCR (Tesseract) y gestión documental (paperless-ngx).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, ya que no es un modelo generativo de lenguaje.

## Casos de uso

- Digitalización masiva de archivos: al escanear lotes de documentos mezclados, PageCleave detecta las fronteras entre documentos para separarlos automáticamente antes de aplicar OCR, evitando que páginas de expedientes distintos se fusionen.
- Clasificación previa en pipelines de OCR con Tesseract: el modelo identifica puntos de corte en el flujo de páginas y segmenta el lote en documentos individuales, de modo que el OCR se ejecuta por documento y no sobre un flujo continuo.
- Integración en paperless-ngx: como paso previo al archivado, el modelo separa los documentos de un PDF combinado para que el sistema de gestión documental indexe cada uno por separado.
- Procesamiento de correspondencia multilingüe: gracias a sus 15 idiomas, puede segmentar flujos de páginas que mezclan documentos en distintos idiomas sin reentrenamiento por idioma.
- Automatización de expedientes administrativos: en flujos de entrada de documentación (facturas, contratos, formularios), el modelo delimita cada documento para su posterior clasificación y extracción de datos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU, es adecuado para servidores modestos, contenedores o dispositivos edge donde no hay aceleración hardware disponible.
- Preprocesado en pipelines de document AI: actúa como etapa de segmentación antes de modelos de extracción de información, reduciendo errores de mezcla entre documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el dataset PageCleave-Bench (split test). Los valores no están verificados (`verified: false`).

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

El japonés (ja) es el idioma con peor rendimiento declarado (F1 0,8361), mientras que el hindi alcanza el máximo (1,0000). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier CPU convencional.
- Cabe en consumer GPU: sí, aunque no es necesario; el despliegue típico es en CPU.
- Opciones de despliegue: librería `pagecleave` (scikit-learn); integración con pipelines de document AI, Tesseract y paperless-ngx.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de segmentación de flujos de páginas con los que establecer una comparativa cuantitativa. Los metadatos no incluyen alternativas del mismo tipo ni resultados frente a otros sistemas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PageCleave | no disponible | no disponible | F1 0,9555 (media 13 idiomas) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene validarlos en el dominio de uso concreto.
- El rendimiento en japonés es notablemente inferior al resto (F1 0,8361, kappa 0,7863), por lo que en flujos con documentos en japonés debe evaluarse con cuidado.
- Al ser un modelo de clasificación tabular, no genera texto ni razona; no debe esperarse de él comportamiento de LLM.
- No se especifican sesgos conocidos ni riesgos de alucinación en la información disponible, aunque al ser un clasificador puede cometer errores de frontera que se propaguen a etapas posteriores del pipeline.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento (`nutrientdocs/openpss-mirror`, `bevaya/TABMEpp`) para confirmar su compatibilidad con el caso de uso previsto.
- El tamaño del repositorio es 0.0 GB y no se detalla el formato de pesos, lo que dificulta estimar el coste de almacenamiento y despliegue.
- No se dispone de información sobre latencia, throughput ni límites de longitud de secuencia de páginas.

## Enlaces

- Hugging Face: https://huggingface.co/arbazsiddiqui/pagecleave
- Dataset de evaluación: https://huggingface.co/datasets/arbazsiddiqui/pagecleave-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/nutrientdocs/openpss-mirror
- Dataset de entrenamiento: https://huggingface.co/datasets/bevaya/TABMEpp
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
