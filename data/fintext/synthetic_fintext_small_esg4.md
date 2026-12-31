# FinText/Synthetic_FinText_Small_ESG4

## Resumen

FinTextSmallsyn-ESG4 es un clasificador de texto financiero desarrollado por FinText que asigna una de cuatro categorías ESG (Environmental, Governance, Non-ESG y Social) a frases del ámbito financiero. Se construye a partir de FinText-Small-2023, un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado con texto financiero, sobre el que se aplica un ajuste fino supervisado con datos sintéticos.

La principal innovación es el marco de supervisión sintética generate–tag–consensus descrito en el artículo "When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis", que permite entrenar clasificadores cuando las etiquetas reales son escasas. El modelo se distribuye bajo la librería transformers con pipeline de text-classification y está orientado a aplicaciones de análisis ESG en documentos financieros en inglés.

Su relevancia radica en la combinación de un backbone financiero específico de dominio con una metodología de etiquetado sintético reproducible, lo que facilita la clasificación ESG a escala sin depender de grandes volúmenes de anotaciones humanas.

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
| Formato de pesos | no disponible (repo de 0,6 GB en transformers/pytorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RoBERTa como backbone, inicializada desde FinText-Small-2023, un modelo de lenguaje financiero compacto preentrenado sobre texto del dominio financiero. FinText publica versiones anuales del backbone (2007–2023) para mitigar el sesgo de anticipación (look-ahead bias); esta release utiliza la versión de 2023, que se refiere al preentrenamiento del backbone y no a los datos de ajuste fino.

El ajuste fino se realiza sobre una muestra equilibrada y específica de la tarea, compuesta por frases financieras sintéticas etiquetadas por consenso y que cubren las cuatro categorías ESG. La supervisión sintética se genera mediante el marco generate–tag–consensus presentado en el artículo citado. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto financiero en cuatro categorías: Environmental, Governance, Non-ESG y Social (mapeadas como LABEL_0 a LABEL_3).
- Procesamiento de frases del dominio financiero en inglés.
- Integración directa con la librería transformers mediante el pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificación ESG de informes corporativos: el modelo permite etiquetar automáticamente frases extraídas de memorias anuales o informes de sostenibilidad en las cuatro categorías, facilitando el análisis masivo de documentación financiera.
- Análisis de carteras con criterios ESG: se puede aplicar sobre noticias y comunicados financieros para construir indicadores de exposición ESG por empresa o sector.
- Filtrado previo en pipelines de datos financieros: actúa como primer clasificador para separar contenido ESG de contenido no ESG antes de procesos más costosos de análisis.
- Investigación académica en finanzas: sirve como herramienta reproducible para estudios sobre divulgación ESG, aprovechando la metodología de supervisión sintética documentada en el artículo.
- Monitorización de riesgos reputacionales: clasificación de comunicados y noticias para detectar menciones ambientales o sociales relevantes en tiempo casi real.
- Enriquecimiento de bases de datos financieras: asignación de etiquetas ESG a grandes volúmenes de texto para alimentar sistemas de búsqueda o dashboards analíticos.
- Evaluación de modelos de clasificación ESG: puede emplearse como baseline en experimentos comparativos frente a otros clasificadores del mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere que el modelo cabe en GPUs de consumo con holgura en precisión completa o reducida.
- GPU recomendadas: no se especifican; por el tamaño del repositorio, es compatible con GPUs de consumo como RTX 3090 o RTX 4090, así como con A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, según el tamaño del repositorio (0,6 GB).
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Small_ESG4 | RoBERTa | no disponible | no disponible | no disponible | Hugging Face |
| FinText/FinText-Small-2023 | RoBERTa | no disponible | no disponible | no disponible | Hugging Face (backbone base) |
| Otros clasificadores ESG financieros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como etiquetas incorrectas en frases ambiguas o fuera del dominio financiero.
- Limitaciones de contexto o idioma: el modelo está entrenado y evaluado en inglés; no se garantiza su rendimiento en otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat importante: el modelo se entrenó con datos sintéticos etiquetados por consenso, lo que puede introducir sesgos derivados del proceso de generación y etiquetado; se recomienda validar su rendimiento en el dominio concreto de aplicación antes de usarlo en producción.
- La versión del backbone corresponde a 2023; para otros años existen modelos equivalentes en FinText.ai.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_ESG4
- Artículo "When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis": https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Artículo "Re(Visiting) Large Language Models in Finance": https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset: FinText/Synthetic_ESG4 (referenciado en la model card)
