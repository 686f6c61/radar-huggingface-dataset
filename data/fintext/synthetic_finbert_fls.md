# FinText/Synthetic_FinBERT_FLS

## Resumen

FinBERTsyn-FLS es un clasificador de frases en inglés especializado en identificar *forward-looking statements* (FLS, declaraciones prospectivas) en texto financiero. Lo desarrolla el grupo FinText y se obtiene mediante ajuste fino de `yiyanghkust/finbert-pretrain`, un encoder BERT financiero de 12 capas y dimensión oculta 768. El modelo recibe una frase y devuelve una de tres etiquetas: FLS específica (clase 2), FLS no específica (clase 1) o no FLS (clase 0), junto con una puntuación de confianza.

Su interés radica en la metodología de supervisión: en lugar de depender de anotaciones humanas, se entrenó con datos sintéticos generados y etiquetados por cuatro modelos de lenguaje grandes (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet y Mistral Large) mediante un procedimiento de consenso. Esto lo convierte en una referencia metodológica para tareas financieras con etiquetas escasas y en una herramienta práctica para analizar comunicados, informes anuales y transcripciones de resultados.

El modelo es pequeño (BERT base), se distribuye en formato transformers con pesos safetensors y está pensado para investigación a nivel de frase, no para producción sin validación previa sobre datos reales del dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 12 capas, hidden size 768 |
| Parametros totales | No disponible (BERT base, ~110 millones por arquitectura del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (limitacion estandar de BERT base: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repositorio transformers, 1.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `yiyanghkust/finbert-pretrain`, un encoder BERT de 12 capas con dimensión oculta 768 preentrenado sobre corpus financieros. Sobre esa base se realizó un ajuste fino supervisado para clasificación de frases en tres clases. El conjunto de entrenamiento es `FinText/Synthetic_FLS`, con 1.500 frases (500 por clase) generadas mediante un procedimiento de generar–etiquetar–consensuar: uno de los cuatro LLM (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet, Mistral Large) generaba la frase y los otros tres la etiquetaban de forma independiente; solo se retenían las frases con acuerdo unánime en una etiqueta válida.

La partición fue estratificada: 1.215 frases de entrenamiento, 135 de validación y 150 para selección interna del modelo. Se entrenó con tasa de aprendizaje 2e-5, tamaño de lote 32 y hasta cinco épocas, ejecutando diez semillas y seleccionando el checkpoint final con el conjunto de selección interna. El checkpoint publicado corresponde a la época 2 (paso 76). No se indica uso de RLHF ni DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto financiero a nivel de frase en tres clases: FLS específica, FLS no específica y no FLS.
- Distinción entre previsiones concretas (cifras, plazos, magnitudes) y expectativas generales.
- Salida con etiqueta y puntuación de confianza relativa mediante el pipeline `text-classification` de transformers.
- Compatible con text-embeddings-inference y endpoints de inferencia estándar.
- Procesamiento de una frase por invocación, en inglés.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Análisis de informes anuales y comunicados de resultados: extraer sistemáticamente las frases prospectivas de un documento y separar las que contienen previsiones cuantificables de las meras declaraciones de intención, para construir indicadores de transparencia o de riesgo.
- Seguimiento regulatorio y cumplimiento: clasificar automáticamente disclosures para detectar declaraciones prospectivas que requieran advertencias o revisión legal antes de su publicación.
- Investigación académica en finanzas: generar variables dependientes a nivel de frase sobre grandes corpus de transcripciones de calls de resultados, midiendo la proporción de guía específica frente a genérica a lo largo del tiempo.
- Análisis de sentimiento y riesgo en noticias financieras: como etapa previa de un pipeline que filtre frases prospectivas y las derive a un modelo de sentimiento o de detección de riesgo.
- Señales para estrategias cuantitativas: agregar el porcentaje de FLS específicas por empresa y trimestre como feature en modelos de predicción de volatilidad o de sorpresa en resultados.
- Etiquetado asistido para construir nuevos conjuntos de datos: usar el modelo como preetiquetador en un flujo de anotación humana, reduciendo el coste de revisión en corpus financieros propios.
- Evaluación de la comunicación corporativa: comparar la densidad de previsiones específicas entre sectores o entre empresas para estudiar cambios en la política de divulgación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el modelo BERT base (~440 MB de pesos) y del orden de 0,3-0,5 GB en FP16; el repositorio ocupa 1.3 GB por incluir artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, y también en CPU para cargas por lotes moderadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en equipos sin GPU.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, text-embeddings-inference (etiqueta del repositorio) y endpoints compatibles; no se menciona soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_FinBERT_FLS | BERT base (~110 M, no confirmado en ficha) | No disponible | Clasificacion FLS (3 clases) | No disponible | Hugging Face |
| yiyanghkust/finbert-pretrain (base) | BERT base | No disponible | Encoder financiero preentrenado | No disponible | Hugging Face |
| Otros clasificadores FinText sinteticos (30 en total) | BERT base | No disponible | Diversas tareas financieras | No disponible | Hugging Face (coleccion FinText) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y pueden no reflejar el vocabulario ni las frecuencias de clase de disclosures reales; el propio autor recomienda validar sobre una muestra anotada por humanos del dominio y periodo objetivo.
- La puntuación de confianza es una medida relativa y puede estar mal calibrada en fuentes nuevas.
- Las declaraciones amplias sobre planes futuros pueden confundirse con descripciones de la estrategia actual; conviene revisar los casos límite en el contexto del documento.
- El modelo solo procesa inglés y una frase por invocación; no hay información sobre la longitud máxima de entrada.
- La licencia no está indicada, por lo que el uso comercial queda sin garantía legal hasta confirmarla con el autor.
- El checkpoint publicado corresponde a la época 2 de una selección entre diez semillas; el rendimiento puede variar con datos fuera de la distribución del conjunto sintético.
- No se han publicado benchmarks, lo que impide evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_FLS
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Dataset: https://huggingface.co/datasets/FinText/Synthetic_FLS
- Paper en arXiv: https://arxiv.org/abs/2612.48738
- Paper en SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- ResearchGate: https://www.researchgate.net/publication/419862776_When_Labels_Are_Scarce_Synthetic_Supervision_for_Financial_Text_Analysis
- Pagina del proyecto: https://fintext.ai/?page_id=826
- Podcast: https://soundcloud.com/eghbal-rahimikia/when-labels-are-scarce
- Coleccion de clasificadores FinText: https://huggingface.co/FinText/models?search=synthetic_
- Coleccion de datasets FinText: https://huggingface.co/collections/FinText/synthetic-datasets
