# globalise/globalise_NER_token_classification

## Resumen

`globalise/globalise_NER_token_classification` es un modelo de reconocimiento de entidades nombradas (NER) por token, obtenido mediante ajuste fino de GloBERTise sobre el corpus OBP (*Overgebleven Brieven en Papieren*, o *Copied Letters*) del proyecto Globalise. Lo desarrolla Sophie Arnoult con financiación del Dutch Research Council (NWO) y se publica bajo licencia MIT. El objetivo es extraer entidades de forma granular en neerlandés moderno temprano dentro del dominio de la Compañía Neerlandesa de las Indias Orientales (VOC).

Arquitectura transformer tipo RoBERTa con 125.411.359 parámetros totales, orientada a `token-classification`. Es relevante porque el NER histórico de dominio específico es un cuello de botella en humanidades digitales: los modelos NER genéricos fallan con ortografía variable, abreviaturas y entidades propias de archivos del siglo XVII y XVIII, y este modelo cubre esa brecha con anotación manual específica del dominio.

El modelo corresponde al sistema `A+B` descrito en Arnoult et al. (2025), con un F1 ponderado (seqeval) de 0,825 en validación y 0,672 en test. Su uso directo está pensado para NER sobre datos históricos neerlandeses relacionados con la VOC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (fine-tune de GloBERTise) |
| Parámetros totales | 125.411.359 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Neerlandés (neerlandés moderno temprano) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `globalise/GloBERTise`, un encoder tipo RoBERTa preentrenado para neerlandés histórico, y se ajusta para etiquetado de tokens (NER). El ajuste fino se realizó con una tasa de aprendizaje de 4e-5, seleccionando el checkpoint con máximo micro-F1. La configuración y el script de entrenamiento están publicados en el repositorio `globalise-huygens/finegrained-hist-ner` (`cfg/AB_ckpt.yaml` y `src/models.py`).

Los datos de entrenamiento provienen del corpus OBP del proyecto Globalise, con anotación manual de entidades, y están disponibles en el dataset `globalise/globalise_NER_token_classification_dataset`. El entrenamiento se ejecutó en una GPU A100 de Snellius proporcionada por SURF. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo de etiquetado de tokens estas técnicas no son habituales).

## Capacidades

- Reconocimiento de entidades nombradas a nivel de token sobre texto histórico en neerlandés.
- Extracción de entidades de grano fino propias del dominio VOC (el sistema `A+B` del artículo asociado).
- Procesamiento de neerlandés moderno temprano con ortografía y variación histórica.
- Salida compatible con el pipeline `token-classification` de Hugging Face (etiquetas por token agregables con seqeval).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de entidades en archivos de la VOC: aplicar el modelo sobre transcripciones del corpus OBP para identificar personas, lugares, cargos y organizaciones, aprovechando que fue entrenado específicamente sobre anotación manual de ese dominio.
- Enriquecimiento de catálogos archivísticos: procesar descripciones y transcripciones para generar índices de entidades que faciliten la búsqueda y el cruce de fondos documentales.
- Investigación en humanidades digitales: construir redes de actores y lugares a partir de correspondencia histórica, usando las etiquetas por token como base para análisis de grafos.
- Construcción de pipelines de anotación asistida: preetiquetar documentos históricos para que anotadores humanos revisen y corrijan, reduciendo el coste de creación de nuevos corpus etiquetados.
- Búsqueda semántica sobre corpus históricos: indexar entidades extraídas para permitir consultas por persona, lugar o institución en colecciones digitalizadas.
- Análisis diacrónico de entidades: comparar menciones de entidades a lo largo del tiempo en series documentales del siglo XVII y XVIII, apoyándose en el preentrenamiento de GloBERTise sobre neerlandés histórico.
- Integración en plataformas de investigación: desplegar el modelo como servicio de etiquetado dentro de infraestructuras de humanidades digitales que ya trabajen con el ecosistema Transformers.

## Benchmarks y rendimiento

| Métrica | Conjunto | Valor |
|---|---|---|
| seqeval, weighted F1 | Validación | 0,825 |
| seqeval, weighted F1 | Test | 0,672 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni desglose por tipo de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (125,4 M de parámetros), más overhead de activaciones según la longitud de secuencia; en fp16/bf16 el peso ronda los 0,25 GB.
- Cabe holgadamente en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- GPU recomendadas para entrenamiento o ajuste fino: A100 (fue la usada en el entrenamiento original), H100 o GPUs de gama alta con al menos 16 GB.
- Opciones de despliegue: pipeline `token-classification` de Transformers, servidores de inferencia compatibles con modelos encoder (por ejemplo, TGI o endpoints gestionados); no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| globalise/globalise_NER_token_classification | 125,4 M | No disponible | F1 ponderado 0,825 (val) / 0,672 (test) | MIT | Hugging Face |
| globalise/GloBERTise (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Modelos NER genéricos para neerlandés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de alternativas comparables en el mismo dominio (NER histórico en neerlandés para la VOC), por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo se entrenó con anotación manual de datos OBP del proyecto Globalise; se espera un rendimiento inferior en otros tipos de datos, tal como advierte la propia model card.
- La caída de F1 ponderado entre validación (0,825) y test (0,672) sugiere riesgo de sobreajuste o de variabilidad entre particiones; conviene validar en el corpus objetivo antes de usarlo en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero el dominio VOC y la anotación de un único proyecto pueden introducir sesgos de anotación y de cobertura de entidades.
- Riesgo de alucinación: al ser un modelo de etiquetado de tokens no genera texto, pero puede asignar etiquetas incorrectas o inventar límites de entidad en texto fuera de dominio.
- Limitación de idioma: solo neerlandés moderno temprano; no se garantiza su funcionamiento en neerlandés contemporáneo ni en otros idiomas.
- Longitud de contexto no documentada; debe comprobarse en la configuración del modelo antes de procesar documentos largos.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con datos de entrenamiento de dominio histórico; revisar la procedencia de los datos si se usa en productos comerciales.
- No se documentan cuantizaciones oficiales ni soporte para formatos de despliegue ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/globalise/globalise_NER_token_classification
- Modelo base: https://huggingface.co/globalise/GloBERTise
- Dataset de entrenamiento: https://huggingface.co/datasets/globalise/globalise_NER_token_classification_dataset
- Repositorio del proyecto: https://github.com/globalise-huygens/finegrained-hist-ner
- Configuración de entrenamiento: https://github.com/globalise-huygens/finegrained-hist-ner/blob/main/cfg/AB_ckpt.yaml
- Script de entrenamiento: https://github.com/globalise-huygens/finegrained-hist-ner/blob/main/src/models.py
- Artículo: https://anthology.ach.org/volumes/vol0003/fine-grained-named-entity-recognition-for-east/
- Proyecto Globalise: https://globalise.nl
