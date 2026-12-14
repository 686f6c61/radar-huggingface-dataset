# FelixSBuehrm/gptoss-20b-finsheet-map-reader

## Resumen

FinSheet Map Reader es un ajuste fino supervisado de `openai/gpt-oss-20b` desarrollado por FelixSBuehrm para la competición White Circle Halo (pista de post-entrenamiento `ft-gpt-oss`). El modelo resuelve un problema muy concreto del sector de private equity: los track records de los fondos de inversión viven en libros Excel donde cada firma organiza las tablas de empresas, fondos y estados de forma distinta. En lugar de extraer cifras financieras, el modelo lee el libro como texto y emite un mapa JSON con coordenadas: qué hoja y filas contienen la tabla de compañías, qué columna corresponde a cada campo y cómo se marcan los fondos y estados. El código Python posterior extrae la tabla y responde a las preguntas del analista.

La arquitectura subyacente es la de gpt-oss-20b, un transformer denso de aproximadamente 20.900 millones de parámetros con licencia Apache 2.0. El ajuste se realizó con LoRA de rango 32 sobre las proyecciones de atención y de expertos, fusionado en los pesos finales, durante una época y 869 pasos (semilla 43, unos 65 minutos en una única GPU B200). El conjunto de entrenamiento, `FelixSBuehrm/finsheet-schema-maps`, contiene 12.709 filas.

Su relevancia es doble: por un lado, demuestra que un ajuste fino pequeño y dirigido puede llevar la precisión de respuesta sobre libros sintéticos del 40,5% al 99,5% sin degradar apenas las capacidades generales; por otro, el modelo está pensado para ejecutarse en una sola GPU en las instalaciones del cliente, algo crítico cuando los datos financieros no pueden salir de la firma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gpt_oss), ajuste fino supervisado con LoRA fusionado |
| Parámetros totales | 20.914.757.184 (~20,9 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y aplica un ajuste fino supervisado con la herramienta Halo 1.3.0. El entrenamiento usa LoRA de rango 32 sobre las proyecciones de atención y de expertos, posteriormente fusionado en los pesos; se ejecutó una única época de 869 pasos con semilla 43, en aproximadamente 65 minutos sobre una GPU B200. El dataset `FelixSBuehrm/finsheet-schema-maps` aporta 12.709 filas que emparejan libros Excel convertidos a texto con su mapa JSON de referencia.

La innovación principal no está en la arquitectura sino en el diseño de la tarea: el modelo no produce cifras financieras, solo coordenadas y unidades, de modo que la extracción de valores y el cálculo de magnitudes derivadas quedan en manos de código Python determinista. Esto reduce el riesgo de alucinación numérica en un dominio donde un error de cifra es grave. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Lectura de libros Excel financieros convertidos a texto y emisión de un mapa JSON con hojas, filas y columnas relevantes.
- Identificación de la tabla de compañías, la columna de cada campo y la marca de fondo y estado.
- Salida de coordenadas y unidades, no de importes, para que el código posterior lea y calcule los valores.
- Generación de texto general y razonamiento, heredados del modelo base (GSM8K 96%, MMLU 80,5% en 200 ítems).
- Seguimiento de instrucciones: 20 de 20 en la comprobación del autor.
- Tool calling: 10 de 10 en la comprobación del autor.
- Ejecución en una sola GPU en las instalaciones del cliente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Extracción de track records en private equity: el modelo lee el libro de un fondo y devuelve el mapa de la tabla de compañías; el código Python extrae las filas y responde a preguntas del analista sobre inversiones, entradas y salidas.
- Normalización de libros heterogéneos entre firmas: al emitir coordenadas en lugar de valores, el mismo pipeline puede procesar libros con layouts distintos sin reescribir el extractor.
- Automatización de due diligence: un analista sube el workbook de un gestor y obtiene la tabla estructurada para cruzarla con bases de datos internas, con el modelo ejecutándose en la propia infraestructura.
- Preguntas de flujo de caja sobre carteras: según el autor, la precisión en preguntas de cash-flow pasa del 65,6% al 100% tras el ajuste, lo que lo hace adecuado para consultas recurrentes sobre entradas y salidas.
- Despliegue on-premise en una sola GPU: encaja en entornos donde los datos financieros no pueden enviarse a APIs externas, gracias a que el modelo cabe en una GPU B200 y el autor menciona su ejecución en una sola GPU.
- Integración en pipelines de análisis con verificación determinista: como el modelo solo produce coordenadas, el cálculo de magnitudes derivadas se hace en Python, lo que facilita auditar y reproducir cada cifra.
- Revisión asistida de informes de fondos: el mapa generado sirve como borrador que un experto valida, útil cuando hay varias columnas candidatas para el capital invertido.

## Benchmarks y rendimiento

Porcentaje de preguntas de analista respondidas correctamente sobre tres conjuntos de 100 libros sintéticos, con el mismo código para ambos modelos:

| Modelo | Semilla 0 | Semilla 1000 | Semilla 2000 | Media |
|---|---|---|---|---|
| openai/gpt-oss-20b sin entrenar | 46,6% | 38,4% | 36,6% | 40,5% |
| Este modelo | 99,4% | 99,5% | 99,6% | 99,5% |

Preguntas de flujo de caja: 65,6% antes, 100% después.

Capacidad general (`general_check.py`):

| Prueba | Este modelo | Modelo base |
|---|---|---|
| GSM8K | 96% | 98% |
| MMLU | 80,5% (200 ítems) | 82,5% (1.000 ítems) |
| Instrucciones | 20 de 20 | 20 de 20 |
| Tool calls | 10 de 10 | 10 de 10 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~20,9 mil millones de parámetros en safetensors, el repositorio ocupa 41,9 GB, por lo que en precisión completa se necesita al menos una GPU de 48 GB o varias.
- GPU recomendadas: el autor entrenó en una B200; para inferencia se menciona ejecución en una sola GPU, sin especificar modelo.
- ¿Cabe en GPU de consumo? No disponible; con cuantización a 4 bits podría caber en GPUs de 24 GB, pero el autor no lo documenta.
- Opciones de despliegue: imagen de vLLM 0.32.0 de Halo; el autor indica ejecutar `eval_model.py` dentro de esa imagen con una GPU. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FinSheet Map Reader) | ~20,9 mil millones | no disponible | Ajuste fino para mapeo de libros Excel financieros | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos especializados en extracción de tablas financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más significativa es con su modelo base: sobre libros sintéticos, este ajuste sube la precisión del 40,5% al 99,5% con una pérdida mínima en GSM8K (98% a 96%) y MMLU (82,5% a 80,5%). No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Evaluado únicamente sobre libros generados y sintéticos, nunca sobre archivos reales de gestores.
- Cuando ambas tablas contienen un solo fondo, la evaluación acepta cualquier nombre de fondo predicho no vacío, lo que puede inflar la métrica.
- Los bloques de entrada y salida sin encabezado pueden intercambiarse.
- Cuando una hoja tiene varias columnas candidatas para capital invertido, el modelo elige una y un experto podría elegir otra.
- Está entrenado para una única tarea; las comprobaciones generales pequeñas no descartan regresiones.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos más allá de los propios de la tarea.
- Al emitir coordenadas y no cifras, el riesgo de alucinación numérica se traslada al código extractor, que debe auditarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de terceros citados (GSM8K, MMLU auxiliary_train, databricks-dolly-15k).
- Idiomas soportados y longitud de contexto no disponibles; la tarea asume libros en el formato de texto esperado por el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FelixSBuehrm/gptoss-20b-finsheet-map-reader
- Dataset de entrenamiento: https://huggingface.co/datasets/FelixSBuehrm/finsheet-schema-maps
- Demo interactiva y writeup: https://finsheet-map-reader.lovable.app/
- Código, receta y evaluación: https://github.com/FelixSBuehrm/halo/tree/submission
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Paper FinSheet-Bench: arXiv:2603.07316
