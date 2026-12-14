# FinText/Synthetic_FinBERT_ESG4

## Resumen

FinBERTsyn-ESG4 es un clasificador de texto basado en BERT para la categorización de frases financieras en cuatro clases ESG: Environmental, Governance, Social y Non-ESG. Lo desarrolla el grupo FinText y parte del modelo preentrenado `yiyanghkust/finbert-pretrain`, un encoder BERT entrenado sobre comunicación financiera, que se afina sobre una muestra equilibrada de frases sintéticas etiquetadas por consenso.

El modelo resuelve el problema de la escasez de etiquetas en el análisis de texto financiero mediante el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). Su relevancia radica en que permite clasificar contenido ESG en textos financieros sin depender de grandes conjuntos anotados manualmente, lo que facilita tareas de cribado y análisis de sostenibilidad a escala.

Arquitectura BERT encoder, pipeline de text-classification, idioma inglés y pesos en formato transformers. El repositorio ocupa 1,3 GB y el modelo se publica bajo la librería `transformers` con soporte para Text Embeddings Inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (transformer bidireccional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors / pytorch (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se inicializa desde `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre texto de comunicación financiera. Sobre esa base se realiza un ajuste fino supervisado para clasificación en cuatro categorías ESG. La supervisión proviene de un conjunto sintético equilibrado de frases financieras generadas y etiquetadas mediante el marco generate–tag–consensus, en el que varias anotaciones se agregan por consenso para reducir el ruido de etiqueta.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información disponible se limita a la descripción del pipeline de supervisión sintética y al modelo base empleado.

## Capacidades

- Clasificación de texto financiero en cuatro categorías ESG: Environmental, Governance, Social y Non-ESG.
- Salida de etiqueta única por frase con puntuación de confianza del clasificador.
- Procesamiento de frases y textos cortos en inglés de dominio financiero.
- Integración directa con el pipeline `text-classification` de `transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No se documentan capacidades de generación, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Cribado de informes corporativos: clasificar frases extraídas de memorias anuales o informes de sostenibilidad en las cuatro categorías ESG para priorizar secciones relevantes antes de una revisión humana.
- Análisis de sentimiento regulatorio y de gobernanza: etiquetar comunicados y notas de prensa financieras para detectar menciones de Governance y separarlas de contenido no ESG.
- Construcción de datasets etiquetados a escala: usar el modelo como etiquetador débil sobre grandes volúmenes de texto financiero y combinar sus salidas con reglas o consenso para generar nuevas anotaciones.
- Monitorización de carteras ESG: procesar noticias y comunicados asociados a emisores para cuantificar la proporción de contenido Environmental y Social frente a Non-ESG.
- Filtrado previo en pipelines de análisis de riesgo: descartar frases no ESG antes de aplicar modelos más costosos de análisis de riesgo o extracción de entidades.
- Investigación académica en finanzas sostenibles: reproducir experimentos de clasificación ESG con un modelo ligero y de código abierto, sin depender de anotaciones manuales costosas.
- Enrutado dentro de un sistema documental: dirigir fragmentos clasificados como Environmental o Social a revisores especializados y los Non-ESG a un flujo estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un BERT base el repositorio ocupa 1,3 GB, por lo que la inferencia en precisión completa requiere del orden de unos pocos GB de VRAM y menos con cuantización.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3090 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline text-classification), Text Embeddings Inference y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinBERTsyn-ESG4 | no disponible | no disponible | Clasificación ESG (4 clases) | no disponible | Hugging Face |
| FinBERT (yiyanghkust/finbert-pretrain) | no disponible | no disponible | Preentrenamiento financiero | no disponible | Hugging Face |
| Alternativas ESG basadas en BERT | no disponible | no disponible | Clasificación ESG | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con datos sintéticos puede heredar sesgos de los generadores y del proceso de etiquetado por consenso.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de clasificación errónea en frases ambiguas o fuera del dominio financiero.
- Limitaciones de contexto o idioma: el modelo está orientado a inglés y a frases financieras; no se documenta su comportamiento en otros idiomas ni en textos largos.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveats para producción: la supervisión es sintética y el consenso puede introducir ruido; se recomienda validación en un conjunto etiquetado real antes de desplegar. El mapeo de etiquetas (LABEL_0 a LABEL_3) debe respetarse en la integración.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_ESG4
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Paper: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
