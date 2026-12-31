# FinText/Synthetic_FinText_Base_ESG4

## Resumen

FinText/Synthetic_FinText_Base_ESG4 es un clasificador de texto financiero de cuatro categorías centrado en criterios ESG (Environmental, Governance, Non-ESG y Social). Lo desarrolla FinText y se inicializa a partir del modelo base FinText/FinText-Base-2023, un RoBERTa financiero preentrenado sobre texto del dominio financiero. El modelo se afina sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso, generadas mediante el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*.

La relevancia del modelo radica en su enfoque de supervisión sintética: en lugar de depender de anotaciones humanas escasas, construye etiquetas consensuadas sobre datos generados, lo que permite entrenar clasificadores ESG con mayor cobertura de ejemplos. El backbone corresponde a la versión 2023 de FinText-Base, una de las variantes anuales (2007–2023) que FinText publica para mitigar el sesgo de anticipación (look-ahead bias) en estudios financieros.

El modelo es de tipo encoder (RoBERTa), con una tarea de clasificación de texto en inglés y un tamaño de repositorio de 1,5 GB. No se dispone de datos sobre número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 1,5 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en FinText-Base-2023, un modelo de lenguaje financiero de arquitectura RoBERTa preentrenado sobre texto financiero y presentado en el trabajo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se realiza un ajuste fino (finetune) para una tarea de clasificación de texto en cuatro categorías ESG.

El ajuste fino utiliza una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso. La supervisión sintética se construye mediante el marco generate–tag–consensus: se generan frases, se etiquetan y se consensúan las etiquetas, lo que reduce la dependencia de anotaciones humanas escasas. El conjunto de datos asociado es FinText/Synthetic_ESG4. La designación de año (2023) se refiere al backbone preentrenado, no a los datos sintéticos de ajuste fino. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto financiero en cuatro categorías: Environmental (LABEL_0), Governance (LABEL_1), Non-ESG (LABEL_2) y Social (LABEL_3).
- Procesamiento de frases del dominio financiero en inglés.
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de informes corporativos: el modelo permite etiquetar frases de informes anuales o memorias de sostenibilidad en las cuatro categorías ESG, facilitando el análisis automatizado de disclosures no estructurados.
- Análisis de noticias financieras: se puede aplicar a titulares y párrafos de prensa económica para identificar menciones ambientales, sociales, de gobernanza o no relacionadas con ESG, alimentando paneles de seguimiento.
- Construcción de carteras ESG: la clasificación por frase ayuda a puntuar emisores o documentos y a filtrar señales relevantes para estrategias de inversión sostenible.
- Investigación académica en finanzas: el modelo sirve como herramienta de anotación para estudios que requieren medir exposición ESG en grandes corpus financieros, aprovechando el diseño de backbone anual para evitar look-ahead bias.
- Enriquecimiento de bases de datos financieras: se puede integrar en pipelines de datos para etiquetar automáticamente registros textuales y añadir metadatos ESG a nivel de frase.
- Cumplimiento y reporting regulatorio: permite revisar comunicaciones corporativas y detectar contenido relevante para requisitos de divulgación sostenible, agilizando la revisión previa a publicación.
- Monitorización de riesgo reputacional: el etiquetado de menciones sociales o de gobernanza en textos públicos puede alimentar alertas tempranas sobre controversias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,5 GB, lo que sugiere un modelo de tamaño moderado, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio es plausible que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la familia FinText-Base, con variantes anuales (2007–2023) y otros ajustes finos disponibles a través de FinText.ai, pero no se ofrecen métricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinText_Base_ESG4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| FinText/FinText-Base-2023 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros clasificadores ESG | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos sintéticos, el modelo puede heredar sesgos del proceso de generación y etiquetado.
- Riesgo de alucinación: al ser un clasificador (encoder), el riesgo de alucinación generativa es bajo, pero puede producir etiquetas erróneas en frases ambiguas o fuera de dominio.
- Limitaciones de idioma: el modelo está entrenado y etiquetado para inglés; no se garantiza su funcionamiento en otros idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo se ha afinado con supervisión sintética y etiquetado por consenso, lo que puede introducir diferencias respecto a anotaciones humanas; se recomienda validar en el dominio objetivo antes de desplegarlo. La designación de año del backbone (2023) debe tenerse en cuenta en estudios que requieran evitar look-ahead bias.
- No se dispone de información sobre longitud de contexto, cuantizaciones soportadas ni métricas de rendimiento, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_ESG4
- Paper *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Paper *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- FinText.ai: https://fintext.ai/
- Dataset FinText/Synthetic_ESG4: no se proporciona URL directa en la información disponible.
