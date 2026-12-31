# FinText/Synthetic_RoBERTa_ESG11

## Resumen

`RoBERTasyn-ESG11` es un clasificador de texto basado en RoBERTa, desarrollado por FinText, que asigna oraciones del ambito financiero a una de once categorias relacionadas con criterios ESG (ambientales, sociales y de gobernanza). El modelo parte de `FacebookAI/roberta-base` y se ha ajustado (fine-tuning) sobre una muestra equilibrada de oraciones financieras sinteticas etiquetadas por consenso, generadas mediante el marco generate–tag–consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026).

La propuesta responde a un problema habitual en el analisis financiero: la escasez de datos etiquetados de calidad para tareas ESG especificas. En lugar de depender de anotacion humana costosa, el autor genera oraciones sinteticas y las etiqueta mediante un esquema de consenso entre modelos. El resultado es un clasificador ligero (arquitectura encoder de ~125 millones de parametros, contexto de 512 tokens) orientado a la inferencia de alta velocidad sobre texto en ingles.

Su relevancia actual radica en que cubre once categorias ESG granulares (no solo la dicotomia ESG/no-ESG), lo que permite analisis mas finos de informes corporativos, noticias financieras y transcripciones de llamadas de resultados. La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card; no se han publicado resultados de benchmarks ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base, fine-tuning para clasificacion) |
| Parametros totales | ~125 millones (heredados de `FacebookAI/roberta-base`; no se especifica en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (estandar de RoBERTa-base; no se indica en la model card) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors; no se listan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 1,5 GB, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa-base con cabeza de clasificacion de secuencia (11 clases). RoBERTa-base emplea atencion bidireccional completa, 12 capas, 12 cabezas de atencion y una dimension de oculto de 768; el preentrenamiento original de RoBERTa se realizo sobre ~160 GB de texto en ingles con enmascaramiento dinamico y sin NSP. Sobre esa base, FinText aplica fine-tuning supervisado para clasificacion multiclase.

El entrenamiento utiliza supervision sintetica: oraciones financieras generadas artificialmente, etiquetadas mediante un esquema de consenso (generate–tag–consensus) y equilibradas entre las once categorias ESG. La model card no detalla el numero de ejemplos, la composicion exacta del dataset, la longitud de entrenamiento, hiperparametros ni si se aplico RLHF/DPO (no aplicable en un encoder de clasificacion). Tampoco se indica si hubo aumento de datos o validacion cruzada. La innovacion principal es metodologica: sustituir la anotacion humana escasa por supervision sintetica consensuada, lo que permite entrenar clasificadores especificos sin grandes corpus etiquetados.

## Capacidades

- Clasificacion de texto en once categorias ESG: Climate Change, Corporate Behavior, Corporate Governance, Environmental Opportunities, Human Capital, Natural Capital, Non-ESG, Pollution and Waste, Product Liability, Social Opportunities y Stakeholder Opposition.
- Deteccion explicita de contenido no ESG (clase `Non-ESG`), util para filtrar ruido en corpus financieros.
- Procesamiento de oraciones y parrafos cortos en ingles (hasta 512 tokens).
- Inferencia rapida y ligera, adecuada para procesamiento por lotes de grandes volumenes de texto financiero.
- Integracion directa con `transformers` (`pipeline("text-classification")`) y con Text Embeddings Inference / endpoints compatibles, segun los tags del repo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (es un clasificador, no un modelo generativo).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de informes de sostenibilidad: clasificar automaticamente parrafos de memorias ESG y reportes anuales en las once categorias para construir inventarios tematicos y medir cobertura por pilar (E, S, G).
- Monitorizacion de noticias financieras: etiquetar titulares y cuerpos de noticia en tiempo real para alertar sobre riesgos de gobernanza (Corporate Governance) o incidentes de contaminacion (Pollution and Waste).
- Procesamiento de transcripciones de llamadas de resultados: segmentar intervenciones de directivos y detectar menciones a capital humano, comportamiento corporativo u oportunidades sociales, utiles para analisis de sentimiento tematico.
- Filtrado de ruido en pipelines de datos: usar la clase `Non-ESG` para descartar oraciones irrelevantes antes de alimentar modelos generativos o indices de busqueda, reduciendo coste computacional.
- Investigacion academica en finanzas sostenibles: generar variables ESG a nivel de oracion para estudios empiricos sobre desempeno, riesgo o greenwashing, aprovechando la supervision sintetica como alternativa a datasets propietarios.
- Scoring ESG a nivel de documento: agregar las predicciones por oracion para obtener un perfil tematico de una empresa o fondo y comparar emisores en un universo de inversion.
- Enriquecimiento de bases de datos financieras: anadir etiquetas ESG estructuradas a corpus no etiquetados (10-K, 8-K, comunicados) para facilitar consultas y dashboards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (accuracy, F1, precision/recall por clase) ni comparaciones con otros clasificadores ESG.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~500 MB para los pesos (~125 M parametros); en FP16/BF16, ~250 MB; en cuantizacion INT8, ~125 MB.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM es suficiente; modelos como NVIDIA T4, L4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo, aunque las GPU de gama alta estan sobredimensionadas para un encoder de este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria), y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (TEI), endpoints compatibles con Hugging Face Inference Endpoints, y servidores de inferencia basados en PyTorch/ONNX. No se listan pesos GGUF para llama.cpp/Ollama, aunque es posible convertirlos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia de milisegundos por oracion en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_ESG11 | ~125 M (RoBERTa-base) | 512 tokens | Clasificacion ESG (11 clases) | No disponible | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Modelo base (representaciones) | MIT (segun repo original) | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M (BERT-base) | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| Modelos ESG genericos basados en BERT | ~110-125 M | 512 tokens | Clasificacion binaria ESG/no-ESG | Variable | Hugging Face |

La comparativa se limita a modelos de encoder de tamano similar; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. La principal diferencia de `RoBERTasyn-ESG11` frente a FinBERT es la tarea (ESG granular en lugar de sentimiento) y el uso de supervision sintetica; frente a `roberta-base`, anade una cabeza de clasificacion especifica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al entrenarse con datos sinteticos generados por modelos, puede heredar sesgos de esos generadores y de las plantillas usadas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir etiquetas erroneas en oraciones ambiguas o fuera de dominio; la clasificacion es de una sola etiqueta por oracion.
- Limitaciones de contexto e idioma: solo ingles y maximo 512 tokens; oraciones o parrafos mas largos deben truncarse o dividirse, lo que puede perder contexto.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para produccion: el modelo se entrena con supervision sintetica y no se han publicado metricas de evaluacion; se recomienda validar con un conjunto etiquetado propio antes de desplegarlo en decisiones criticas.
- El repositorio tiene pocas descargas (19) y ningun like, lo que sugiere un modelo reciente y poco validado por la comunidad.
- Las once clases estan definidas por el autor; la correspondencia con taxonomias ESG estandar (SASB, GRI) no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_ESG11
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Articulo de referencia (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
