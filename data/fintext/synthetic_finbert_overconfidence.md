# FinText/Synthetic_FinBERT_Overconfidence

## Resumen

FinBERT *Overconfidence* es un clasificador de texto financiero en inglés desarrollado por FinText que detecta lenguaje asociado a exceso de confianza (*overconfidence*) de los directivos en una oración financiera. Se trata de un ajuste fino del encoder financiero `yiyanghkust/finbert-pretrain` (BERT de 12 capas y tamaño oculto de 768) sobre el conjunto sintético `FinText/Synthetic_Overconfidence`, compuesto por 1.000 oraciones (500 por clase). El modelo devuelve una única etiqueta binaria con su puntuación: `0` = Non-overconfidence y `1` = Overconfidence.

Su relevancia radica en el método de supervisión: ante la escasez de etiquetas humanas en análisis financiero, los autores emplean un procedimiento *generate–tag–consensus* en el que un modelo genera la oración y otros tres etiquetan de forma independiente, reteniendo únicamente los casos con acuerdo unánime. El resultado es un clasificador de frases que permite estudiar empíricamente una dimensión de comportamiento gerencial (tono confiado en la comunicación) con una arquitectura BERT estándar, ligera y desplegable con `transformers`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 12 capas, tamaño oculto 768 |
| Parámetros totales | no disponible (heredados de `yiyanghkust/finbert-pretrain`, no se indica cifra explícita) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de `transformers`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `transformers` (PyTorch); el repo ocupa 1,3 GB |
| Tarea | Clasificación de texto binaria (sentence-level) |
| Clases | `0` Non-overconfidence · `1` Overconfidence |
| Modelo base | `yiyanghkust/finbert-pretrain` (finetune) |

## Arquitectura y entrenamiento

El modelo es un BERT encoder clásico de 12 capas y tamaño oculto 768, inicializado desde el checkpoint `yiyanghkust/finbert-pretrain` y ajustado de forma directa sobre la tarea de clasificación binaria. El conjunto de entrenamiento `FinText/Synthetic_Overconfidence` contiene 1.000 oraciones balanceadas (500 por clase), generadas y etiquetadas por cuatro modelos avanzados: GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet y Mistral Large. El procedimiento `generate–tag–consensus` asigna la generación a uno de los modelos y el etiquetado independiente a los otros tres, reteniendo la oración solo cuando los tres coinciden en una etiqueta válida.

El ajuste usa una tasa de aprendizaje de `2e-5`, tamaño de lote 32 y hasta cinco épocas, evaluándose 10 semillas. El split es estratificado: 810 oraciones de entrenamiento, 90 de validación y 100 de selección interna. El checkpoint publicado corresponde a la época 3 (paso 78). Todos los encoders comparados en el estudio compartieron el mismo split para garantizar comparabilidad.

## Capacidades

- Clasificación de texto financiero a nivel de frase en dos clases (overconfidence / non-overconfidence), con puntuación asociada.
- Detección de patrones lingüísticos de seguridad o exceso de confianza (por ejemplo, afirmaciones categóricas o comparaciones superlativas sobre capacidad tecnológica o competitiva).
- Compatible con la librería `transformers` (`pipeline("text-classification")`), incluida la inferencia vía `text-embeddings-inference` y endpoints compatibles.
- Integración sencilla en pipelines de analítica financiera por su tamaño reducido (encoder BERT estándar, ~1,3 GB en disco).
- No soporta tool calling, agentes, visión, audio ni razonamiento multistep.

## Casos de uso

- **Investigación académica en finanzas**: clasificar oraciones de informes anuales, calls de resultados o notas de prensa para medir la frecuencia de tono sobreconfiado en la comunicación de la dirección, sirviendo como variable de interés en estudios econométricos.
- **Análisis de sentimiento corporativo específico**: a diferencia de un sentimiento financiero genérico (positivo/negativo), distinguir afirmaciones de confianza justificada de exceso de confianza en notas de gestión y comunicados, algo útil para research cualitativo sobre CEOs y equipos directivos.
- **Señal de riesgo de gestión**: incorporar el conteo de frases etiquetadas como `Overconfidence` en informes oficiales como covariada en modelos de predicción de riesgos corporativos o volatilidad de resultados.
- **Monitorización de discurso en tiempo real**: dado su tamaño reducido (~1,3 GB), puede ejecutarse en CPU o GPU modestas para analizar en lote las transcripciones de earnings calls recién publicadas.
- **Screening de textos regulatorios**: procesar automáticamente miles de filings (10-K, 10-Q) para priorizar documentos con alto porcentaje de afirmaciones sobreconfiadas en la sección MD&A antes de revisión manual.
- **Benchmark interno de modelos financieros**: comparar el rendimiento de este clasificador frente a otros encoders (RoBERTa, DeBERTa, LLMs) sobre una tarea de etiquetado semántico muy específica, útil para elegir arquitectura en un pipeline real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. La model card describe las métricas de entrenamiento (split 810/90/100, selección con 10 semillas) pero no reporta F1, exactitud ni comparativa numérica con otros modelos en el README. Se menciona que otros 29 clasificadores comparables existen bajo el mismo autor (`FinText/models?search=synthetic_`), pero sin cifras accesibles en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: encoders BERT-base (~110 M parámetros) requieren típicamente entre 0,5 y 1,5 GB en fp16/fp32, aunque la model card no detalla cifras concretas.
- **GPU recomendadas**: cualquier GPU con ≥4 GB de VRAM es suficiente (RTX 3060, RTX 4090, L4, A10). No requiere A100/H100.
- **CPU**: viable para inferencia en lote con `transformers` o `text-embeddings-inference` (soporte declarado en las tags).
- **Opciones de despliegue**: `transformers` (pipeline estándar), `text-embeddings-inference` (declarado como compatible), endpoints Hugging Face. No se indica soporte de `llama.cpp`, `Ollama`, `vLLM` ni `TGI` en la información disponible.
- **Latencia y throughput**: no disponibles. A modo orientativo, encoders BERT-base procesan cientos a miles de frases por segundo en GPU moderna, pero al no haber cifras publicadas no se afirma.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinBERT_Overconfidence | BERT 12L / 768 | Overconfidence financiero (binario) | no disponible | no disponible | Hugging Face |
| `yiyanghkust/finbert-pretrain` | BERT base | Sentimiento financiero (encoder base) | no disponible | no disponible | Hugging Face |
| Otros FinText/Synthetic_* (30 clasificadores) | Distintos encoders (RoBERTa, DeBERTa, etc.) | Tareas financieras sintéticas | no disponible | no disponible | Hugging Face |
| FinBERT estándar (ProsusAI/finbert) | BERT base | Sentimiento financiero (3 clases) | no disponible | Apache 2.0 (no verificado en la información) | Hugging Face |

La comparativa cuantitativa (F1, exactitud) entre estos modelos no está disponible en la información proporcionada. La principal diferencia frente a FinBERT clásico es que este modelo apunta a una dimensión concreta y específica (exceso de confianza) en lugar de sentimiento general, y se entrena con supervisión 100% sintética con etiquetado por consenso.

## Limitaciones y advertencias

- **Tamaño del conjunto de entrenamiento muy limitado**: solo 810 oraciones efectivas para entrenamiento. El riesgo de sobreajuste es alto y la generalización a dominios distintos del de generación sintética es incierta.
- **Datos sintéticos**: la model card advierte explícitamente que el conjunto sintético puede no cubrir el vocabulario ni la distribución de clases de las divulgaciones financieras reales. Recomienda validar con muestra etiquetada por humanos del dominio y periodo objetivo.
- **Calibración dudosa**: la propia model card indica que la puntuación debe tratarse como medida relativa de confianza y puede estar mal calibrada en fuentes nuevas.
- **Ambigüedad semántica**: una afirmación segura puede estar justificada por información fuera de la oración. El clasificador evalúa el fraseo y no puede establecer la personalidad, creencias o juicio del directivo.
- **Solo inglés**: no soporta otros idiomas.
- **Licencia no disponible**: no se indica la licencia, por lo que el uso comercial queda en zona de incertidumbre hasta consultar con el autor.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de rendimiento frente a alternativas en la información disponible; no se puede recomendar sobre la base de métricas verificadas.
- **No apto para decisiones de inversión directas**: es una herramienta de investigación; los resultados deben tratarse como indicios correlacionales, no como señal causal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Overconfidence
- Dataset de entrenamiento: https://huggingface.co/datasets/FinText/Synthetic_Overconfidence
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Paper (arXiv): https://arxiv.org/abs/2612.48738
- Paper (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- ResearchGate: https://www.researchgate.net/publication/419862776_When_Labels_Are_Scarce_Synthetic_Supervision_for_Financial_Text_Analysis
- Página del proyecto: https://fintext.ai/?page_id=826
- Podcast: https://soundcloud.com/eghbal-rahimikia/when-labels-are-scarce
- Otros clasificadores del autor: https://huggingface.co/FinText/models?search=synthetic_
- Colección de datasets sintéticos: https://huggingface.co/collections/FinText/synthetic-datasets
- Checkpoint guardado: https://huggingface.co/FinText/Synthetic_FinBERT_Overconfidence/blob/main/trainer_state.json
- Configuración (clases): https://huggingface.co/FinText/Synthetic_FinBERT_Overconfidence/blob/main/config.json
