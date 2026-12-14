# FinText/Synthetic_FinBERT_ESG11

## Resumen

FinBERTsyn-ESG11 es un clasificador de texto basado en BERT, inicializado a partir del checkpoint `yiyanghkust/finbert-pretrain` (encoder BERT preentrenado sobre comunicacion financiera) y afinado por el autor FinText para la clasificacion fina de contenido ESG en texto financiero. El modelo recibe una frase del dominio financiero y predice una de once categorias ESG predefinidas, incluyendo una clase "Non-ESG" para descartar contenido no relevante.

La relevancia del modelo reside en su metodo de supervision: en lugar de depender de etiquetas humanas costosas, se entrena sobre un conjunto equilibrado de frases financieras sinteticas etiquetadas mediante un marco de generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). Esto lo hace interesante para investigadores que necesitan clasificacion ESG a escala sin anotacion manual extensiva.

El modelo se distribuye en formato transformers/PyTorch, con un tamano de repositorio de 1,3 GB, y esta orientado exclusivamente a ingles. No se han publicado datos de benchmarks ni de licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), inicializado desde `yiyanghkust/finbert-pretrain` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch/transformers; el repo ocupa 1,3 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch / transformers (safetensors no confirmado) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT afinado para clasificacion de secuencias (`text-classification`). Parte del checkpoint `yiyanghkust/finbert-pretrain`, un BERT preentrenado sobre texto de comunicacion financiera, y se ajusta sobre una muestra equilibrada y especifica de la tarea compuesta por frases financieras sinteticas con etiquetas consensuadas que cubren once categorias ESG.

La innovacion principal es el marco de supervision sintetica generate-tag-consensus: se generan frases financieras sinteticas, se etiquetan mediante un proceso de consenso y se usan como supervision para el afinado. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de RLHF o DPO (no aplicables en un clasificador de este tipo).

Las once etiquetas de salida son: Climate Change, Corporate Behavior, Corporate Governance, Environmental Opportunities, Human Capital, Natural Capital, Non-ESG, Pollution and Waste, Product Liability, Social Opportunities y Stakeholder Opposition.

## Capacidades

- Clasificacion de texto financiero en once categorias ESG, incluyendo una clase Non-ESG.
- Clasificacion de frases individuales del dominio financiero en ingles.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de informes anuales y memorias de sostenibilidad: el modelo permite etiquetar automaticamente frases de documentos corporativos en categorias ESG concretas (Climate Change, Corporate Governance, Human Capital, etc.) para construir inventarios tematicos sin anotacion manual.
- Filtrado de noticias financieras: se puede aplicar sobre titulares y cuerpos de noticia para separar contenido ESG relevante de contenido no ESG (clase Non-ESG) antes de alimentar un pipeline de analisis posterior.
- Monitorizacion de riesgos reputacionales: la clase Stakeholder Opposition y Product Liability permite detectar senales de conflicto con grupos de interes o problemas de responsabilidad de producto en comunicaciones publicas.
- Investigacion academica en finanzas sostenibles: sirve como etiquetador de referencia para construir datasets ESG a escala, aprovechando su entrenamiento con supervision sintetica y consenso.
- Analisis de transcripciones de llamadas de resultados: al estar afinado sobre texto financiero, puede clasificar fragmentos de earnings calls en categorias ESG para estudios de divulgacion corporativa.
- Scoring ESG preliminar de carteras: agregando las predicciones por documento se obtiene un perfil tematico ESG aproximado que puede alimentar modelos de scoring o dashboards de analisis.
- Preprocesado para modelos de lenguaje grandes: como clasificador ligero basado en BERT, puede actuar como filtro previo que enruta solo las frases ESG relevantes hacia modelos generativos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un BERT base afinado, el modelo completo en precision FP32 ocupa del orden de cientos de MB, aunque el repositorio completo ocupa 1,3 GB (posiblemente por incluir checkpoints o artefactos adicionales).
- GPU recomendadas: cualquier GPU con suficiente VRAM para un encoder BERT base; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de consumo con unos pocos GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinBERTsyn-ESG11 | no disponible | no disponible | Clasificacion ESG (11 clases) | no disponible | Hugging Face |
| yiyanghkust/finbert-pretrain | no disponible | no disponible | Preentrenamiento financiero (encoder BERT) | no disponible | Hugging Face |
| FinBERT (ProsusAI/finbert) | no disponible | no disponible | Analisis de sentimiento financiero | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza su comportamiento en otros idiomas.
- Entrenado con supervision sintetica: las etiquetas provienen de un proceso generate-tag-consensus, por lo que puede heredar sesgos o errores del generador y del consenso.
- Riesgo de alucinacion de etiquetas o clasificaciones erroneas en frases ambiguas o fuera del dominio financiero.
- No se ha publicado informacion sobre la licencia, por lo que el uso comercial queda sin garantia hasta consultar al autor.
- No se especifican la longitud maxima de contexto ni los detalles de tokenizacion y truncado; conviene verificar en la configuracion del modelo antes de usarlo en produccion.
- El modelo es un clasificador, no un generador: no debe usarse para tareas generativas ni de razonamiento.
- El repositorio ocupa 1,3 GB, lo que puede indicar artefactos adicionales no documentados; revisar el contenido antes de desplegar.
- Sin benchmarks publicados, no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_ESG11
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Articulo: Rahimikia, E., Zhang, K., & Poon, S.-H. (2026). *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
