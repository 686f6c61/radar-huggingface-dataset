# abhiphull/Tradestie-ModernBERT-Supply-Chain-Classifier

## Resumen

Tradestie ModernBERT Company & AI Supply-Chain Classifier es un modelo encoder de clasificación de texto con 14 clases, desarrollado por Tradestie y construido sobre `answerdotai/ModernBERT-base`. Su función es asignar empresas cotizadas estadounidenses a una taxonomía que separa las capas de la cadena de valor de la infraestructura de IA (fotónica óptica, silicio personalizado, equipamiento de obleas, memoria y servidores, refrigeración y energía de centros de datos, neoclouds, ciberseguridad, SaaS empresarial, IA física y defensa) de los sectores económicos amplios. La motivación es corregir las taxonomías sectoriales tradicionales, que agrupan realidades muy distintas: fabricantes de transceptores de fibra óptica junto a equipamiento de telecomunicaciones genérico, o especialistas en refrigeración térmica de centros de datos junto a contratistas industriales.

El modelo tiene 149.615.630 parámetros y se distribuye con pesos safetensors y un grafo ONNX en FP32 verificado para inferencia local en CPU con `onnxruntime`. La taxonomía, versión 1.0.0, se entrenó con 4.536 empresas cotizadas estadounidenses únicas mediante una partición estratificada disjunta por empresa, y reporta un 96,16% de precisión en el conjunto de test retenido de 677 empresas no vistas, con un macro-F1 de 81,35% y un weighted-F1 de 95,85%.

Su relevancia actual radica en que ofrece una clasificación rápida y ligera de la exposición de una empresa a la cadena de suministro de IA, un caso de uso creciente para análisis de inversión y seguimiento de mercado, con licencia Apache-2.0 y despliegue sencillo tanto en `transformers` como en `text-embeddings-inference` / endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base: `answerdotai/ModernBERT-base`) |
| Parametros totales | 149.615.630 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se distribuye pesos safetensors y grafo ONNX en FP32; los tags indican `base_model:quantized`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (opset 14, IR v9: `onnx/model.onnx` + `onnx/model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base de aproximadamente 149 millones de parámetros, adaptado como clasificador de secuencias con una cabeza de clasificación de 14 clases. El Nodes/opset del grafo ONNX es 14 con IR v9, lo que habilita inferencia en CPU mediante `onnxruntime` sin necesidad de GPU. No se dispone de información sobre la longitud máxima de contexto efectiva ni sobre los detalles de la cabeza de clasificación en la información proporcionada.

El entrenamiento se realizó sobre un corpus de 4.536 empresas cotizadas estadounidenses únicas, con una partición estratificada disjunta por empresa (company-disjoint stratified split), lo que evita fugas de información entre train y test y explica la diferencia entre precisión global y macro-F1 en clases con poco soporte. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, que en un modelo de clasificación encajan como ajuste supervisado o fine-tuning. La innovación destacada por el autor es la taxonomía de 14 clases que separa capas de la cadena de valor de IA, junto con la inclusión de un grafo ONNX FP32 verificado para despliegue rápido en CPU.

## Capacidades

- Clasificación de texto en 14 clases para perfiles de empresa y descripciones de negocio en inglés.
- Separación fina de capas de la cadena de suministro de IA: aceleradores y silicio personalizado, equipamiento y fundiciones, fotónica e interconexiones ópticas, memoria y servidores, energía y refrigeración de centros de datos, neoclouds, ciberseguridad, SaaS empresarial, IA física y defensa.
- Clasificación de sectores económicos amplios: biotech y farmacéutica, financieros y fintech, energía y materiales, industriales y transporte, consumo y medios, inmobiliario.
- Integración con el pipeline `text-classification` de `transformers` con `top_k` para obtener las tres clases más probables.
- Despliegue en CPU mediante ONNX Runtime y compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Capacidades multilingües limitadas: solo inglés.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Cribado de cartera de inversión en IA: clasificar automáticamente un universo de empresas cotizadas por su capa de la cadena de valor de IA para construir cestas temáticas (por ejemplo, fotónica o refrigeración), algo que las taxonomías SIC/NAICS no resuelven con esta granularidad.
- Enriquecimiento de bases de datos de fondos: procesar descripciones de negocio y códigos SIC en lote para asignar a cada empresa una etiqueta coherente y actualizada antes de análisis fundamental.
- Seguimiento de rotaciones sectoriales: disponer de etiquetas homogéneas para agregar rendimiento por capa (silicio, memoria, energía, neoclouds) y detectar tendencias de asignación en un entorno de auge de infraestructura de IA.
- Generación de informes de exposición a la IA: clasificar empresas de los sectores "tradicionales" (industriales, energía) para identificar las que tienen exposición indirecta a infraestructura de IA, como fabricantes de turbinas o de refrigeración.
- Detección de empresas infravaloradas o mal etiquetadas: reetiquetar compañías clasificadas por defecto en telecomunicaciones o industriales que en realidad pertenecen a fotónica o a refrigeración de centros de datos.
- Segmentación para investigación de mercado: crear agrupaciones homogéneas de competidores por clase para estudios de comparables, con un mínimo de 14 categorías mutuamente excluyentes.
- Análisis de riesgo y cumplimiento sectorial: asignar etiquetas de industria para informes regulatorios o documentos de inversión, donde la trazabilidad de la taxonomía (versión 1.0.0, 14 clases) simplifica la auditoría.
- Procesamiento en CPU en infraestructura ligera: clasificar miles de descripciones empresariales en un servidor sin GPU usando el grafo ONNX FP32 incluido, adecuado para pipelines nocturnos de enriquecimiento de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test retenido (677 empresas no vistas) | 96,16% |
| Macro-F1 en test retenido | 81,35% |
| Weighted-F1 en test retenido | 95,85% |
| Precision / Macro-F1 en validacion | 96,68% / 82,62% |

Desglose por clase (F1 en test retenido, con soporte entre paréntesis):

| Clase | F1 | Soporte |
|---|---|---|
| AI Accelerators & Custom Silicon | 84,2% | 9 |
| Semiconductor Equipment & Foundry | 75,0% | 5 |
| Optical, Photonics & Interconnects | 75,0% | 4 |
| Memory, Storage & AI Servers | 78,6% | 15 |
| Data Center Power, Cooling & Grid | 87,7% | 29 |
| Cloud Hyperscalers & Neoclouds | 0,0% | 3 |
| Cybersecurity & Identity | 75,0% | 5 |
| Enterprise SaaS & AI Software | 91,4% | 50 |
| Physical AI, Robotics & Defense | 78,6% | 15 |
| Biotech, Pharma & MedTech | 100,0% | 136 |
| Financials, FinTech & Digital Assets | 99,5% | 101 |
| Energy, Materials & Commodities | 99,3% | 75 |
| Industrials, Transport & Aerospace | 95,8% | 70 |
| Consumer, Retail, Media & Real Estate | 98,8% | 160 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (149,6 millones de parámetros) para pesos y activaciones, y alrededor de 0,3 GB si se cuantiza a FP16/BF16, aunque no se distribuye una versión cuantizada oficial.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe en tarjetas muy modestas (GTX 1650, RTX 3050, RTX 4090) y también en CPU.
- Inferencia en CPU: es el modo recomendado por el autor gracias al grafo ONNX FP32 incluido (`onnx/model.onnx` + `onnx/model.onnx.data`), que permite ejecutar `onnxruntime` sin GPU.
- Opciones de despliegue: `transformers` con el pipeline `text-classification`, `onnxruntime`, servidores compatibles con `text-embeddings-inference` y endpoints compatibles (etiquetado `endpoints_compatible`), y despliegue en la plataforma de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie ModernBERT Supply-Chain Classifier | 149,6 M | No disponible | 96,16% acc / 81,35% macro-F1 (test) | Apache-2.0 | Hugging Face (0 descargas) |
| `answerdotai/ModernBERT-base` | ~149 M | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Clasificadores sectoriales basados en FinBERT | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento publicados para los modelos comparables en la información disponible, por lo que no es posible establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés.
- La clase `cloud_hyperscalers_neoclouds` obtiene un F1 de 0,0% en test retenido (con soporte de solo 3 ejemplos), por lo que las predicciones de esa clase no son fiables.
- Las clases de la parte de IA de la cadena de suministro tienen soportes bajos (entre 3 y 29 ejemplos) y F1 muy inferiores a las de los sectores amplios; el macro-F1 global de 81,35% refleja este desequilibrio.
- Riesgo de alucinación no aplicable como generador, pero sí riesgo de clasificación errónea en empresas con descripciones ambiguas o con negocios mixtos; las etiquetas son mutuamente excluyentes y no hay multi-etiqueta.
- La taxonomía está orientada a empresas cotizadas estadounidenses y su corpus de entrenamiento es solo estadounidense; la cobertura de empresas no estadounidenses o no cotizadas no está garantizada.
- No se conoce la longitud máxima de contexto; las descripciones muy largas pueden truncarse y degradar la predicción.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, con atribución y sin garantías. El uso en producción debe validarse con datos propios porque las métricas de test proceden de una partición interna del autor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica una validación externa muy limitada; conviene evaluar su rendimiento en datos propios antes de depender de él.
- No se recomienda usar las etiquetas como asesoramiento financiero ni como sustituto de un análisis sectorial supervisado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-ModernBERT-Supply-Chain-Classifier
- Sitio del autor: https://tradestie.com
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
