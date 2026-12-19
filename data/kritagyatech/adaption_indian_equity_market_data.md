# kritagyatech/adaption_indian_equity_market_data

## Resumen

`adaption_indian_equity_market_data` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario `kritagyatech` mediante la plataforma AutoScientist de Adaption Labs. Su objetivo es especializar un modelo de lenguaje de 4.000 millones de parámetros en tareas de análisis del mercado de valores indio y dominios relacionados (análisis de mercado, business corporativo, visualización de datos, matemáticas y tecnología). No es un modelo independiente: requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador.

El adaptador se entrenó con SFT (supervised fine-tuning) en formato de chat sobre 19.622 filas de datos adaptados, con una distribución de dominios dominada por market-analysis (62%). Los hiperparámetros LoRA son r=16, alpha=32, dropout=0 y entrenamiento en BF16 con pesos maestros FP32. El repositorio ocupa 0,1 GB, coherente con un adaptador LoRA de bajo rango y no con un modelo completo.

Su relevancia es limitada y experimental: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado bajo licencia "other" y con un único resultado de evaluación publicado (win rate del 30% frente al modelo base en market-analysis). Es útil como ejemplo de flujo de especialización LoRA con AutoScientist, no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre base de 4B; tamano del repo 0,1 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), FP32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer causal de 4.000 millones de parámetros. El entrenamiento es un SFT en formato de chat con LoRA de rango 16, alpha 32 y dropout 0, aplicado sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Los hiperparámetros incluyen learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0, max_grad_norm 1, batch size máximo, 1 época y 5 evaluaciones. El entrenamiento se realizó en BF16 con pesos maestros FP32, y el adaptador se exporta directamente desde esos pesos maestros en FP32 sin cuantización.

Los datos de entrenamiento consisten en 19.622 filas adaptadas con distribución: market-analysis (62%), corporate-business (11%), data-analysis-visualization (8%), math (6%), technology (4%), science (3%), how-to (2%), roleplay (2%), academic-education (2%) y language (1%). El pipeline utilizado es AutoScientist de Adaption Labs, con `train_on_inputs` desactivado. No se documentan innovaciones técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés orientada a análisis de mercado financiero indio.
- Razonamiento y análisis dentro de los dominios presentes en los datos de entrenamiento (market-analysis, corporate-business, data-analysis-visualization, math, technology, science).
- Soporte de conversación multi-turno en formato chat (el adaptador se entrenó con `data_format: chat`).
- Capacidades matemáticas básicas y de visualización de datos, según la distribución del dataset (6% math, 8% data-analysis-visualization).
- Hereda las capacidades del modelo base Qwen3.5-4B (generación, código, tool calling, agentes), aunque el adaptador puede degradar ligeramente el rendimiento fuera de su dominio.
- Multilingüe: limitado al inglés según la model card; no se declara soporte de otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Análisis de valores indios: el adaptador está especializado en market-analysis (62% del dataset) y puede responder consultas sobre empresas cotizadas en India, tendencias y métricas de mercado, aprovechando el ajuste fino sobre ese dominio.
- Generación de informes financieros resumidos: a partir de datos de mercado, el modelo puede redactar resúmenes en inglés para analistas, con la ventaja de haber visto ejemplos de corporate-business (11%) y data-analysis-visualization (8%).
- Asistencia en visualización de datos financieros: el 8% del dataset cubre data-analysis-visualization, por lo que puede sugerir estructuras de gráficos o descripciones de visualizaciones para series de precios y volúmenes.
- Soporte a tareas cuantitativas básicas: con un 6% de math en el entrenamiento, puede resolver cálculos financieros sencillos (rendimientos, ratios, variaciones porcentuales) integrado en un pipeline de análisis.
- Prototipado de asistentes conversacionales de nicho: al estar en formato chat, sirve para construir un chatbot interno de consultas sobre el mercado indio, desplegado con el modelo base y el adaptador fusionado.
- Experimentación con flujos LoRA/AutoScientist: como ejemplo reproducible de especialización con PEFT sobre Qwen3.5-4B, útil para equipos que quieran replicar el pipeline de Adaption Labs en otros dominios.
- Evaluación de generalización dominio-específica: el adaptador incluye una evaluación de win rate frente al modelo base (30% en market-analysis), lo que lo hace útil como caso de estudio de degradación/mejora tras SFT.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| market-analysis | 30% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es el win rate del 30% frente al modelo base en market-analysis, medido sobre un conjunto de test held-out in-distribution y un conjunto de test dominio-específico más amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB (estimación basada en el tamaño de 4B parámetros; no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16; RTX 3090/4080 (16-24 GB) también viables.
- Cabe en GPU consumer: sí, en RTX 4090, 4080, 3090 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI para el modelo base fusionado; el adaptador se carga con PEFT (`PeftModel.from_pretrained` + `merge_and_unload()`) o con `transformers` + `accelerate`. El ejemplo de la model card usa `pipeline("text-generation")`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_equity_market_data (este) | Adaptador LoRA sobre 4B | No disponible (heredado de Qwen3.5-4B) | Win rate 30% vs. base en market-analysis | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia base | No disponible | Hugging Face |
| Adaptadores LoRA financieros de la comunidad | Variable | Variable | No disponible | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; no se han identificado modelos comparables con datos verificables en la búsqueda. El único punto de comparación documentado es el propio modelo base Qwen3.5-4B, frente al cual el adaptador obtiene un win rate del 30% en market-analysis.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Solo inglés: la model card declara únicamente `en`; no hay soporte documentado de otros idiomas, lo que limita su uso en contextos hispanohablantes o multilingües.
- Especialización estrecha: el 62% del entrenamiento es market-analysis; fuera de ese dominio el adaptador puede degradar el rendimiento respecto al modelo base.
- Win rate bajo (30% frente al base en market-analysis): el resultado publicado sugiere que el adaptador no supera de forma consistente al modelo base en su propio dominio, lo que es una señal de alerta para producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar datos financieros, cifras o nombres de empresas; no debe usarse como fuente de verdad para decisiones de inversión.
- Sin datos de benchmarks estándar: no hay MMLU, HumanEval ni GSM8G publicados, lo que impide comparar objetivamente con alternativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Requiere cargar el modelo base Qwen3.5-4B: no es autónomo; el despliegue implica gestionar dos artefactos (base + adaptador) o fusionarlos.
- Fecha de creación futura (2026-12-19): metadato inusual que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kritagyatech/adaption_indian_equity_market_data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
