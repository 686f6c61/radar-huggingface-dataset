# FinText/Synthetic_FinText_Base_ESG11

## Resumen

FinText/Synthetic_FinText_Base_ESG11 es un clasificador de texto financiero especializado en categorizacion ESG (ambiental, social y de gobernanza) de grano fino, desarrollado por FinText. Se inicializa a partir de FinText-Base-2023, un modelo de lenguaje financiero basado en RoBERTa preentrenado sobre texto del dominio financiero, y se ajusta sobre una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso que cubren once categorias ESG.

El modelo resuelve un problema de escasez de etiquetas en analisis de texto financiero: en lugar de depender de anotaciones humanas costosas, utiliza el marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* para generar supervision sintetica. Recibe una frase del dominio financiero y predice una de once categorias ESG (incluida la clase Non-ESG).

Es relevante para investigadores y desarrolladores que necesitan clasificar comunicados, informes o noticias financieras segun criterios ESG sin disponer de grandes conjuntos etiquetados. La designacion de ano (2023) se refiere al backbone preentrenado, no a los datos sinteticos de ajuste fino, y FinText ofrece modelos preentrenados especificos por ano (2007-2023) para mitigar el sesgo de anticipacion (look-ahead bias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1.5 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RoBERTa, un transformer encoder bidireccional, y parte del backbone FinText-Base-2023, un modelo de lenguaje financiero preentrenado sobre texto del dominio financiero descrito en el articulo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se realiza un ajuste fino de clasificacion sobre una muestra equilibrada y especifica de la tarea, compuesta por frases financieras sinteticas etiquetadas por consenso que cubren once categorias ESG.

La supervision sintetica se construye mediante el marco generate-tag-consensus presentado en *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: se generan frases sinteticas, se etiquetan y se consensuan las etiquetas para reducir el ruido de anotacion. El conjunto de datos asociado es FinText/Synthetic_ESG11. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO, que no son habituales en un clasificador encoder.

## Capacidades

- Clasificacion de texto financiero en once categorias ESG: Climate Change, Corporate Behavior, Corporate Governance, Environmental Opportunities, Human Capital, Natural Capital, Non-ESG, Pollution and Waste, Product Liability, Social Opportunities y Stakeholder Opposition.
- Clasificacion de grano fino con una clase explicita Non-ESG para filtrar contenido no relacionado.
- Procesamiento de frases del dominio financiero en ingles.
- Integracion directa con la libreria transformers mediante el pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun las etiquetas del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes, al tratarse de un modelo de clasificacion.

## Casos de uso

- Clasificacion de informes corporativos ESG: el modelo permite etiquetar automaticamente frases de memorias de sostenibilidad o informes anuales en una de las once categorias, facilitando el analisis tematico a escala sin anotacion manual.
- Analisis de noticias financieras: se puede integrar en un pipeline que procese titulares y cuerpo de noticias para detectar menciones a riesgos climaticos, gobernanza corporativa o capital humano y alimentar indicadores ESG.
- Filtrado de contenido no relevante: la clase Non-ESG permite descartar frases que no abordan tematicas ESG antes de un analisis posterior, reduciendo el ruido en estudios academicos o de inversion.
- Investigacion academica en finanzas: el modelo sirve como herramienta reproducible para estudios que requieren clasificacion ESG consistente sobre grandes corpus financieros, con la ventaja de disponer de backbones especificos por ano para mitigar el look-ahead bias.
- Construccion de senales de inversion ESG: las predicciones por categoria pueden agregarse a nivel de empresa o sector para generar senales cuantitativas en estrategias de inversion socialmente responsable.
- Monitorizacion regulatoria y de cumplimiento: permite revisar comunicaciones financieras en busca de categorias sensibles como Product Liability o Corporate Governance, apoyando procesos de supervision interna.
- Enriquecimiento de bases de datos financieras: se puede usar para anadir etiquetas ESG a registros de texto existentes y mejorar la recuperacion y el filtrado semantico en plataformas de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1.5 GB, lo que sugiere un modelo de tamanio medio (compatible con GPU consumer de gama media-alta en precision completa o mixta).
- GPU recomendadas: no disponible; por el tamanio del repositorio, es plausible su ejecucion en GPUs consumer como RTX 3090 o RTX 4090, asi como en A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, previsiblemente en GPUs con al menos 8-16 GB de VRAM, aunque el dato exacto no esta confirmado.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints compatibles segun las etiquetas del repositorio; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Base_ESG11 | RoBERTa | no disponible | Clasificacion ESG (11 clases) | no disponible | Hugging Face |
| FinText-Base-2023 | RoBERTa | no disponible | Backbone financiero | no disponible | Hugging Face / FinText.ai |
| FinBERT | BERT | no disponible | Clasificacion de sentimiento financiero | no disponible | Hugging Face |
| Modelos ESG genericos | no disponible | no disponible | Clasificacion ESG | no disponible | no disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los modelos citados se incluyen como referencia de categoria y no se dispone de datos verificados de rendimiento para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre datos sinteticos generados y etiquetados por consenso, puede heredar sesgos del proceso de generacion y del backbone financiero.
- Riesgo de alucinacion: al ser un modelo de clasificacion, no genera texto, pero puede asignar categorias incorrectas en frases ambiguas o fuera del dominio financiero.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud maxima de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Caveats para produccion: el modelo se ajusta sobre datos sinteticos, por lo que su rendimiento en texto real puede diferir; se recomienda validacion sobre un conjunto etiquetado real antes de desplegarlo. La designacion de ano (2023) del backbone implica que los modelos de otros anos pueden ofrecer resultados distintos y deben seleccionarse segun el periodo de analisis para evitar look-ahead bias.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_ESG11
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- FinText.ai: https://fintext.ai/
