# Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf

## Resumen

Humanizador PT-BR Qwen3-8B GGUF es un ajuste fino del modelo base Qwen/Qwen3-8B, desarrollado por el usuario Abraao-SPX, orientado a reescribir textos generados por IA en portugués brasileño (PT-BR) con un estilo mas natural, fluido y directo. El modelo conserva integramente hechos, cifras, fechas, siglas, negaciones y terminos tecnicos del texto original. Se distribuye unicamente en formato GGUF, con dos variantes cuantizadas: v4 Q4_K_M (4,68 GB) y v6 Q8_0 (8,11 GB), lo que facilita su ejecucion local mediante Ollama o llama.cpp.

El entrenamiento se realizo en dos etapas (SFT + DPO) usando Unsloth sobre un dataset de 2.399 pares de elite compuestos por textos humanos revisados (ENEM USP con nota >= 760, periodismo PT-BR y Wikipedia PT-BR) y entradas sinteticas filtradas con criterios estrictos de distancia estructural y fidelidad factual. El modelo opera en modo non-thinking (enable_thinking=False), con etiquetas think desactivadas para generar respuestas directas.

Es relevante ahora por su enfoque especializado en "humanizacion" de texto en PT-BR, una tarea emergente para equipos que necesitan reducir la deteccion automatica de contenido generado por IA en contextos academicos y editoriales. Su licencia Apache 2.0 y su compatibilidad con Ollama lo hacen accesible para prototipado rapido y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B), ajustada via LoRA r=32 y DPO |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (num_ctx recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit) y Q8_0 (8-bit); formato GGUF |
| Idiomas soportados | pt (portugues brasileño) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros. El ajuste se realizo con Unsloth en dos fases. La etapa A consistio en SFT en bf16 con LoRA r=32, entrenamiento solo en respuestas (train_on_responses_only) y enable_thinking=False, con early stopping que restauro el mejor checkpoint (step 280, Validation Loss = 0.9450). La etapa B aplico DPO ligero sobre 396 pares chosen/rejected con beta=0.1 y lr=5e-6, penalizando titulos inventados en la primera linea, copia casi literal de la entrada y cliches o guiones largos propios de IA (rewards/accuracies = 100%, rewards/margins = 1.358).

El dataset de entrenamiento (2.399 pares, data_v4) combina textos humanos revisados (kamel-usp/aes_enem_dataset con nota >= 760, iara-project/news-articles-ptbr-dataset y Wikipedia PT-BR con articulos de >= 800 palabras) con entradas sinteticas generadas con Qwen/Qwen3-14B-AWQ via vLLM y filtradas con distancia estructural entre 0.20 y 0.58 (media 0.405), fidelidad factual bidireccional y bloqueo de PT-PT, ES, FR, encabezados espurios, guiones excesivos y frases mayores de 55 palabras. El modelo se presenta como especializado en reescritura PT-BR, con instrucciones de sistema calibradas (SYSTEM_PROMPT v4, plantilla ChatML, temperature 0.75).

## Capacidades

- Reescritura de texto generado por IA en portugués brasileño con estilo natural y directo.
- Preservación integra de hechos, cifras, fechas, siglas, negaciones y terminos tecnicos.
- Modo non-thinking (etiquetas think desactivadas) para respuestas directas sin bloques de razonamiento.
- Generacion de texto conversacional (pipeline text-generation, formato conversacional ChatML).
- Soporte de preprocesamiento de listas con vinietas (`- **Tema:**`) y de fragmentacion automatica por parrafos para textos largos de hasta 10.000+ palabras dentro de num_ctx 4096 (segun el repositorio del autor).
- Proteccion contra encogimiento de palabras y reintento automatico si la similitud resultante es alta (pipeline CLI del repositorio).
- Compatibilidad con Ollama y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Humanizacion de trabajos academicos PT-BR: reescribir ensayos o relatorios universitarios generados con LLM para reducir la puntuacion de detectores como ZeroGPT; el benchmark del autor reporta 21,55% de media ZeroGPT y 70% de textos con 0% en 30 textos de prueba.
- Edicion editorial automatizada: suavizar y reescribir borradores generados por IA en noticias o articulos PT-BR, con la garantia de que no se alteran cifras, fechas ni siglas, gracias a las restricciones de fidelidad factual aplicadas en el dataset de entrenamiento.
- Integracion en pipelines de contenido marketing: reprocesar textos tabulares o con vinietas mediante el preprocesamiento del pipeline CLI, manteniendo estructura y estilo discursivo.
- Procesado de documentos largos por lotes: el pipeline del repositorio aplica chunking automatico (por defecto 550 palabras/bloque) para procesar relatorios tecnicos de 10.000+ palabras dentro del contexto de 4096 tokens.
- Prototipado local sin GPU de gama alta: la variante Q4_K_M (4,68 GB, VRAM >= 6-8 GB) permite ejecutar el modelo en portatiles o PCs modestos via Ollama con un solo comando.
- Alta fidelidad en entornos con GPU moderada: la variante Q8_0 (8,11 GB, VRAM >= 10-12 GB o Colab gratuito T4 de 15 GB) reporta pass_rate del 80% en bruto, 97,9% de preservacion de extension y 0 cliches, con -26,6 puntos porcentuales de deteccion frente a la cuantizacion de 4 bits.
- Pruebas de evaluacion de detectores de IA: uso controlado para experimentar con tecnicas de reescritura frente a herramientas como ZeroGPT en contexto de investigacion.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark del autor con 30 textos discursivos reales de materias universitarias generados por Gemini y evaluados en ZeroGPT:

| Metrica (30 textos reales) | v3 | v4 (+ DPO + Retry) |
|---|---|---|
| Media ZeroGPT | 31,55% | 21,55% (-10,0 p.p.) |
| Mediana ZeroGPT | 0% | 0% |
| Textos con 0% (Human written) | 17 / 30 (56,7%) | 21 / 30 (70,0%) |
| Textos < 50% IA | 21 / 30 (70,0%) | 23 / 30 (76,7%) |
| Casos 98%-100% IA | 7 / 30 (23,3%) | 2 / 30 (6,7%) |
| Titulos inventados | 11 / 30 | 0 / 30 |
| Guiones largos / cliches de IA | Presentes | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con >= 6-8 GB (modelo de 4,68 GB); Q8_0 con >= 10-12 GB (modelo de 8,11 GB).
- GPU gratuita viable: Google Colab con GPU T4 (15 GB) para ambas variantes, segun el notebook del autor.
- GPU de consumo: cabe en tarjetas consumer de 8 GB con Q4_K_M y de 12 GB con Q8_0; con menos de 8 GB no hay datos documentados de ejecucion aceptable.
- Opciones de despliegue: Ollama (ollama run hf.co/Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf:Q4_K_M o :Q8_0), llama.cpp via GGUF, y pipeline CLI del repositorio (scripts/humanize.py). Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponible.
- El repo ocupa 13,7 GB en total (incluye ambas variantes GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Humanizador PT-BR Qwen3-8B (este) | 8.190.735.360 | 4096 recomendado | Apache 2.0 | Reescritura humanizadora PT-BR via SFT+DPO | Hugging Face (GGUF) / Ollama |
| Qwen/Qwen3-8B (base) | ~8.190.735.360 | no disponible en esta ficha | no disponible | Modelo generalista multilingue | Hugging Face |
| Qwen/Qwen3-14B-AWQ | no disponible | no disponible | no disponible | Generalista (usado en generacion sintetica del dataset) | Hugging Face |
| Alternativas especificas de humanizacion PT-BR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas publicas comparables directamente especializadas en reescritura humanizadora PT-BR segun la informacion disponible.

## Limitaciones y advertencias

- Especializado en un unico idioma (pt, portugues brasileño); el dataset bloquea explicitamente PT-PT, ES y FR, por lo que el uso en otros idiomas no esta soportado.
- Ventana de contexto efectiva de 4096 tokens; textos mas largos requieren chunking automatico o fragmentacion manual.
- Riesgo de alucinacion controlado con filtros en el entrenamiento, pero no eliminado; el DPO penaliza copias literales y cliches, no errores factuales nuevos.
- El objetivo declarado es reducir la deteccion de texto generado por IA; debe evaluarse eticamente antes de uso en contextos academicos o de cumplimiento normativo, donde puede violar politicas institucionales.
- La evaluacion de rendimiento procede de 30 textos y de una unica herramienta (ZeroGPT); no hay validacion independiente ni benchmarks estandares.
- El modelo opera en modo non-thinking; no dispone de razonamiento extendido ni tool calling documentados.
- Uso comercial permitido bajo Apache 2.0, con atribucion y aviso de licencia; no se documentan restricciones adicionales del autor.
- Versionado: la model card menciona v4 y v6; los archivos concretos Q4_K_M (v4) y Q8_0 (v6) pueden diferir en calidad; conviene verificar la version elegida en produccion.
- No se documentan limitaciones especificas de sesgo; el dataset fuente (ENEM, periodismo, Wikipedia) puede inducir sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf
- Repositorio de codigo, pipeline, tests y notebooks: https://github.com/Abraao-SPX/humanizador-ptbr-ml
- Notebook Colab de prueba: https://colab.research.google.com/github/Abraao-SPX/humanizador-ptbr-ml/blob/main/notebooks/03_testar_modelo_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset ENEM USP: https://huggingface.co/datasets/kamel-usp/aes_enem_dataset
- Dataset de noticias PT-BR: https://huggingface.co/datasets/iara-project/news-articles-ptbr-dataset
- Wikipedia PT-BR: https://huggingface.co/datasets/wikimedia/wikipedia
