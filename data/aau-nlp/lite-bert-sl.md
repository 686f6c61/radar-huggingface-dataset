# AAU-NLP/Lite-BERT-SL

## Resumen

Lite-BERT-SL es un modelo de etiquetado de secuencias (token classification) basado en `bert-base-uncased` y ajustado por el grupo AAU-NLP (Universidad de Aalborg) sobre el subconjunto HiFi-KPI Lite. Su tarea es la extraccion jerarquica de indicadores clave de rendimiento (KPI) financieros a partir de informes de resultados presentados ante la SEC (formularios 10-K y 10-Q). Concretamente, identifica en el texto menciones de cuatro clusters de KPI mapeados manualmente por expertos: ingresos (Revenues), beneficios (Earnings), beneficio por accion (EPS) y EBIT.

El modelo se presenta junto al paper "HiFi-KPI: A Dataset for Hierarchical KPI Extraction from Earnings Filings" (LREC 2026), que introduce un corpus de 1,65 millones de parrafos y 198.000 etiquetas unicas vinculadas a la taxonomia iXBRL. Lite-BERT-SL es la variante ligera para evaluacion rapida sobre el subconjunto HiFi-KPI Lite de 2.500 instancias.

Es relevante porque demuestra que un encoder BERT de 108,9 millones de parametros supera ampliamente a los LLM en extraccion estructurada de KPI sobre este dataset: los modelos basados en encoder alcanzan mas de 0,906 de macro-F1 en clasificacion, frente a 0,440 de F1 para los LLM en extraccion estructurada. Para equipos que necesitan parsear filings financieros de forma automatica y con bajo coste computacional, es una alternativa practica y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), token classification |
| Parametros totales | 108.897.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens tipicamente; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

Lite-BERT-SL es un fine-tuning de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 108,9 millones de parametros, para la tarea de token classification (sequence labeling). La cabeza de clasificacion etiqueta cada token del texto de entrada segun el KPI financiero al que pertenece, dentro de los cuatro clusters curados: Revenues, Earnings, EPS y EBIT.

El entrenamiento se realizo sobre el subconjunto HiFi-KPI Lite, una muestra de 2.500 instancias extraida del corpus completo HiFi-KPI (1,65 millones de parrafos, 198.000 etiquetas unicas derivadas de la taxonomia iXBRL). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un encoder para etiquetado, no se emplean tecnicas de alineacion tipo RLHF. La innovacion principal no esta en la arquitectura, sino en el dataset y en el mapeo jerarquico de etiquetas iXBRL a clusters de KPI generalizables entre empresas.

## Capacidades

- Etiquetado de secuencias (token classification) para identificar menciones de KPI financieros en texto de informes 10-K y 10-Q.
- Extraccion de cuatro clusters de KPI: ingresos, beneficios, beneficio por accion (EPS) y EBIT.
- Alineacion de texto financiero con la taxonomia iXBRL subyacente.
- Procesamiento de texto en ingles exclusivamente.
- No soporta tool calling ni function calling: es un modelo encoder de clasificacion, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion automatizada de KPI en pipelines de analisis financiero: el modelo etiqueta tokens de ingresos, beneficios, EPS y EBIT en informes 10-K y 10-Q, permitiendo construir series temporales estructuradas a partir de texto no estructurado.
- Parsing de filings para plataformas de datos financieros: integrado en un pipeline de ingesta, convierte parrafos de informes SEC en entidades etiquetadas que alimentan bases de datos relacionales o dashboards.
- Alineacion con taxonomia iXBRL: ayuda a mapear menciones textuales de KPI a las etiquetas iXBRL correspondientes, reduciendo el trabajo manual de tagging regulatorio.
- Analisis comparativo entre empresas: al generalizar los KPI a clusters amplios, permite comparar indicadores entre companias con taxonomias iXBRL distintas.
- Investigacion academica en NLP financiero: sirve como baseline encoder de referencia sobre HiFi-KPI Lite para comparar con LLM y otras arquitecturas.
- Deteccion de anomalias en reporting: al extraer sistematicamente KPI de multiples periodos, facilita la identificacion de inconsistencias o cambios de nomenclatura en los informes.
- Preprocesado para modelos generativos: como paso previo barato (108,9 M de parametros) que estructura la informacion antes de pasarla a un LLM para analisis o resumen.

## Benchmarks y rendimiento

La model card indica que los modelos basados en encoder alcanzan mas de 0,906 de macro-F1 en la tarea de clasificacion de HiFi-KPI Lite, y que los LLM alcanzan 0,440 de F1 en extraccion estructurada. No se desglosan resultados especificos de Lite-BERT-SL por metrica ni por cluster en la informacion disponible.

| Metrica | Lite-BERT-SL / encoders | LLM (referencia del paper) |
|---|---|---|
| Macro-F1 (clasificacion, HiFi-KPI Lite) | > 0,906 | no disponible |
| F1 (extraccion estructurada) | no disponible | 0,440 |

No se han publicado resultados desglosados por benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (108,9 M de parametros); menos de 0,3 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer, incluso en GPUs de gama baja o en inferencia solo CPU.
- Opciones de despliegue: transformers (Pipeline de token-classification), vLLM, TGI, ONNX Runtime y llama.cpp no aplica (no es un modelo GGUF generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera alta throughput en GPU y latencia de milisegundos por secuencia corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lite-BERT-SL | 108,9 M | no disponible | Token classification (KPI financieros) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico | Apache 2.0 | Hugging Face |
| LLM genericos (referencia del paper) | variable | variable | Extraccion estructurada de KPI | variable | variable |

Frente al BERT base sin ajustar, Lite-BERT-SL anade la cabeza de clasificacion y el ajuste especifico sobre HiFi-KPI Lite. Frente a los LLM evaluados en el paper, ofrece un macro-F1 superior a 0,906 en clasificacion con una fraccion del coste computacional, aunque no genera texto ni soporta razonamiento multi-paso. No se dispone de comparativas con otros encoders financieros especificos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa texto en ingles; no soporta otros idiomas.
- Restringido a cuatro clusters de KPI (Revenues, Earnings, EPS, EBIT); no cubre la taxonomia iXBRL completa.
- Es un modelo de etiquetado, no generativo: no puede redactar, razonar ni mantener conversaciones.
- Riesgo de errores en la extraccion relacionados con fechas, segun el analisis cualitativo del paper.
- Posible sensibilidad a variaciones de nomenclatura entre empresas no representadas en el subconjunto Lite.
- No se documentan sesgos especificos, pero al entrenarse sobre filings de empresas estadounidenses puede heredar sesgos del dominio y del periodo cubierto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de produccion.
- El modelo fue publicado en febrero de 2025 y actualizado en noviembre de 2026; conviene verificar la version de pesos en uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAU-NLP/Lite-BERT-SL
- Paper HiFi-KPI: https://huggingface.co/papers/2502.15411
- Dataset HiFi-KPI Lite: https://huggingface.co/datasets/AAU-NLP/hifi-kpi-lite
- Repositorio de codigo oficial: https://github.com/aaunlp/HiFi-KPI
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Acta LREC 2026: https://aclanthology.org/2026.lrec-1.30/
