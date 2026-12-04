# 9mark9/finbert-minilm-sentiment

## Resumen
finbert-minilm-sentiment es un clasificador compacto de sentimiento financiero que etiqueta texto en ingles en tres clases: negativo, neutral y positivo. Lo desarrolla el autor independiente 9mark9 y parte del encoder `microsoft/MiniLM-L12-H384-uncased`, un transformer tipo BERT con 33.361.155 parametros totales y 12 capas. Resuelve una tarea acotada y muy demandada en el sector financiero: convertir frases de notas de prensa, titulares y tuits bursatiles en una senal de sentimiento consumible por pipelines de analitica.

La relevancia actual del modelo reside en su relacion tamano/rendimiento: con unos 33 millones de parametros declara un 97,94 % de accuracy y 0,9643 de macro-F1 en el split de test de Financial PhraseBank (Sentences_AllAgree), y un 86,43 % de accuracy en el conjunto de validacion de tuits financieros. Es la version 3 (octubre de 2026), que promedia uniformemente los pesos de diez ejecuciones de fine-tuning y anade frases adicionales de PhraseBank al entrenamiento.

El modelo no es un generador de texto ni un LLM: es un encoder de clasificacion con ventana de 96 tokens en la evaluacion reportada, disponible en safetensors y ONNX, con licencia MIT y solo idioma ingles. Su interes practico esta en el coste de despliegue minimo (cabe en cualquier GPU consumer e incluso en CPU) frente a alternativas basadas en FinBERT completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L12-H384), 12 capas, hidden size 384 |
| Parametros totales | 33.361.155 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como max_position_embeddings en la informacion; la evaluacion usa maximo 96 tokens |
| Tipos de cuantizacion | no disponible de forma explicita; se distribuyen pesos safetensors y ONNX (el tag `base_model:quantized` sugiere variante cuantizada del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (3 clases: negative / neutral / positive) |
| Modelo base | microsoft/MiniLM-L12-H384-uncased |
| Tamano del repositorio | 0.5 GB |
| Descargas | 819 |
| Fecha de creacion | 2026-06-24 |
| Ultima actualizacion | 2026-11-29 |

## Arquitectura y entrenamiento
La arquitectura es un encoder transformer clasico de la familia BERT, concretamente la variante MiniLM-L12-H384-uncased de Microsoft: 12 capas, dimension oculta de 384 y atencion bidireccional completa. Sobre la salida del token de clasificacion se anade una cabeza lineal de tres clases. No hay mecanismos MoE, SSM ni decodificacion especulativa; el modelo solo produce logits de clasificacion, no texto.

El entrenamiento parte de pesos preentrenados de MiniLM y aplica fine-tuning supervisado sobre tres fuentes: Financial PhraseBank (`takala/financial_phrasebank`), tuits financieros (`zeroshot/twitter-financial-news-sentiment`) y titulares de notas de prensa (`Jean-Baptiste/financial_news_sentiment`). La version 3 usa el promedio uniforme de pesos (weight averaging) de diez ejecuciones de fine-tuning y anade frases extra de PhraseBank. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO, que ademas no aplican a un clasificador de este tipo. El mapeo de etiquetas para tuits es Bearish = negativo, Bullish = positivo y Neutral = neutral; para titulares de prensa se respetan las clases del dataset (0 negativo, 1 neutral, 2 positivo).

## Capacidades
- Clasificacion de sentimiento financiero en tres clases (negativo, neutral, positivo) sobre frases cortas y titulares.
- Analisis de texto formal financiero: frases de informes y notas de prensa (PhraseBank).
- Analisis de texto informal: tuits bursatiles con jerga de mercado (Bearish/Bullish).
- Analisis de titulares de comunicados de prensa y noticias financieras.
- Inferencia de baja latencia en CPU o GPU gracias a sus 33 millones de parametros.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso
- Monitorizacion de sentimiento de noticias en tiempo real: el modelo clasifica titulares de agencias y notas de prensa a medida que llegan, permitiendo construir un indice de sentimiento por valor o sector con latencia de milisegundos en CPU.
- Analisis de redes sociales financieras: clasificacion de tuits bursatiles (con el mapeo Bearish/Bullish/Neutral) para detectar cambios de animo en torno a un ticker, aprovechando el 86,43 % de accuracy declarado en el conjunto de validacion de tuits.
- Filtrado y enrutamiento de alertas: en un sistema de alertas, el modelo etiqueta cada noticia y permite enrutar solo las negativas a un analista humano o a un canal prioritario, reduciendo el ruido operativo.
- Enriquecimiento de datasets para investigacion: etiquetado masivo de corpus financieros no anotados para alimentar modelos mayores o estudios academicos, dado su bajo coste computacional.
- Preprocesado en pipelines de trading algoritmico: generacion de features de sentimiento que se incorporan a modelos de senales, con inferencia por lotes en GPU o CPU.
- Clasificacion de feedback de clientes en banca: analisis de reclamaciones y encuestas con lenguaje financiero para priorizar casos negativos, siempre que el texto este en ingles.
- Demo y prototipado rapido: el autor publica un Space de demostracion, lo que facilita validar el comportamiento antes de integrarlo en produccion.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados de forma independiente), medidos el 2026-10-28 con maximo de 96 tokens y etiqueta de mayor probabilidad:

| Conjunto de evaluacion | n | v1 | v2 | v3 |
|---|---|---|---|---|
| PhraseBank Sentences_AllAgree, test estratificado 15 % | 340 | 95,29 % / 0,9368 | 96,47 % / 0,9532 | 97,94 % / 0,9643 |
| Tuits financieros, fichero de validacion completo | 2.388 | 68,22 % / 0,6165 | 83,75 % / 0,7995 | 86,43 % / 0,8300 |
| Titulares de notas de prensa, test completo | 267 | 71,16 % / 0,5864 | 72,28 % / 0,5594 | 75,28 % / 0,5904 |
| Titulares SEntFiN, test completo, unanimes | 933 | 69,67 % / 0,6977 | 73,20 % / 0,7361 | 75,99 % / 0,7627 |

Las celdas son accuracy / macro-F1. La media de macro-F1 sobre los cuatro conjuntos es 0,7093 en v1, 0,7620 en v2 y 0,7868 en v3 (+2,48 puntos sobre v2). Los intervalos de confianza al 95 % (2.000 remuestreos bootstrap) se solapan en todos los conjuntos entre v2 y v3, por lo que el autor advierte que la mejora en un unico conjunto es incierta y que la evidencia mas solida es la direccion consistente en los cuatro. La recall de la clase negativa en titulares de prensa es muy baja (0,167, con intervalo 0,000 a 0,417), un punto debil relevante.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp32 para los 33,4 millones de parametros (unos 134 MB de pesos); en fp16 alrededor de 67 MB. El repositorio completo ocupa 0,5 GB por incluir safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problema en RTX 4090, A100, H100 y tambien en GPUs integradas o en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; es viable incluso en dispositivos de borde.
- Opciones de despliegue: transformers, ONNX Runtime, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` lo indican), ademas de integraciones habituales tipo FastAPI con PyTorch. No se documenta soporte nativo de vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por frase en CPU y throughput de miles de frases por segundo en GPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finbert-minilm-sentiment (este) | 33,4 M | max. 96 tokens en evaluacion | 97,94 % acc / 0,9643 F1 en PhraseBank; 86,43 % acc en tuits | MIT | Hugging Face, ONNX |
| ProsusAI/finbert | ~110 M | 512 tokens (BERT base) | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| yiyanghkust/finbert-tone | ~110 M | 512 tokens (BERT base) | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| FinBERT original (Yang et al.) | ~110 M | 512 tokens | no disponible en la informacion | no disponible en la informacion | Repositorio y Hugging Face |

La comparacion cuantitativa con alternativas no es posible con los datos proporcionados: no se dispone de resultados de ProsusAI/finbert ni de yiyanghkust/finbert-tone medidos con el mismo codigo. La ventaja estructural de este modelo es su tamano (un tercio de un BERT base) y la licencia MIT explicita.

## Limitaciones y advertencias
- Solo ingles: no soporta castellano ni otros idiomas; usarlo con texto en espanol producira etiquetas sin significado fiable.
- Ventana corta: la evaluacion usa un maximo de 96 tokens, por lo que frases largas o documentos completos requieren truncado o segmentacion previa.
- Baja recall en la clase negativa para titulares de prensa (0,167), lo que implica que muchas noticias negativas se clasifican como neutrales o positivas en ese dominio.
- El rendimiento cae fuera de dominio: en SEntFiN la accuracy es del 75,99 %, muy por debajo del 97,94 % de PhraseBank, lo que indica sobreajuste al estilo de PhraseBank.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo clasificador entrenado con datos financieros, puede heredar sesgos de las fuentes (predominio de ciertos sectores y empresas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza; conviene calibrar umbrales en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el rendimiento en dominios no evaluados.
- Los resultados son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index); los intervalos de confianza se solapan entre versiones.
- El modelo tiene 0 likes y 819 descargas, por lo que la comunidad de validacion es muy reducida.
- No es un generador: no puede resumir, explicar ni razonar sobre el texto, solo etiquetarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/9mark9/finbert-minilm-sentiment
- Demo en vivo (Space): https://huggingface.co/spaces/9mark9/nano-finbert-demo
- Codigo y proyecto educativo nano-finbert: https://github.com/shaikn6/nano-finbert
- Portfolio del autor: https://nagizaaz.vercel.app
- Dataset Financial PhraseBank: https://huggingface.co/datasets/takala/financial_phrasebank
- Dataset Twitter Financial News Sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset financial_news_sentiment: https://huggingface.co/datasets/Jean-Baptiste/financial_news_sentiment
- Dataset SEntFiN: https://huggingface.co/datasets/tasksource/sentfin
- Modelo base MiniLM-L12-H384-uncased: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
