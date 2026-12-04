# jahid513/Zad-T1

## Resumen

Zad T1 es un modelo de visión-lenguaje desarrollado por el usuario jahid513 (Jahid Sir) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante QLoRA del modelo Qwen3-VL-2B-Instruct de Alibaba, especializado en la lectura de gráficos de velas japonesas y en la emisión de predicciones de dirección de precio para operaciones de opciones binarias en la plataforma Quotex. El modelo recibe una imagen del gráfico (las últimas 60 velas de un minuto) y devuelve una respuesta en formato fijo que comienza con la llamada direccional UP, DOWN o AVOID.

El modelo resuelve un problema muy acotado: automatizar la lectura técnica de gráficos y la generación de señales de trading a corto plazo (expiración de 1 minuto) tanto en mercados forex reales como OTC. La lógica de dirección se basa en una votación mayoritaria de tres señales: la tendencia de la EMA200, el momento de las últimas 5 velas y el signo del histograma MACD. Es relevante en el nicho de los modelos especializados en dominios verticales, donde un modelo base pequeño (1.720 millones de parámetros) se adapta a una tarea concreta con un volumen de datos relativamente modesto.

El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M) junto con un proyector de visión separado, lo que permite su ejecución en llama.cpp con requisitos de hardware moderados. No se han publicado resultados de benchmarks estándar ni comparativas formales con otros modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), derivada de Qwen3-VL-2B-Instruct |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantización | Q4_K_M (modelo principal); F16 y Q8_0 (proyector de visión) |
| Idiomas soportados | bn (bengalí), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal con torre de visión y modelo de lenguaje, y se ajusta mediante QLoRA sobre datos de gráficos de Quotex (mercados reales y OTC). El entrenamiento se realizó en dos etapas que suman aproximadamente 46 millones de tokens: un ajuste principal (24 de noviembre de 2026) de unos 42 millones de tokens (23.282 registros × 2 épocas) orientado a la lectura de gráficos, el formato de respuesta fijo y la identidad del modelo; y un ajuste de parche (3 de diciembre de 2026) de unos 3,8 millones de tokens (2.112 registros × 2 épocas, 264 pasos) que introduce el nuevo formato de respuesta con UP/DOWN/AVOID, la lógica de votación de tres señales con explicación escrita, una fórmula de confianza corregida y llamadas AVOID poco frecuentes (en torno al 5 %).

La torre de visión no se reentrenó: el proyector multimodal (mmproj) permanece sin cambios respecto al modelo base y se distribuye en precisión F16 o Q8_0. El modelo principal se publica únicamente en cuantización Q4_K_M, lo que indica que el ajuste se realizó en precisión reducida y que no se ofrecen pesos completos en safetensors.

## Capacidades

- Lectura de imágenes de gráficos financieros de velas japonesas (últimas 60 velas de un minuto) e identificación del par impreso bajo el gráfico.
- Generación de una llamada direccional en formato fijo: UP, DOWN o AVOID.
- Estimación de la tendencia de la EMA200 (Bullish/Bearish) y de la condición de mercado (Trending/Ranging).
- Identificación de patrones de velas y de proximidad a soporte o resistencia (Near Resistance/Near Support/Clear).
- Evaluación del estado de indicadores (BUY/SELL/None) y emisión de un nivel de confianza entre 0 y 100 %.
- Razonamiento explicativo breve (línea Logic) que justifica la votación de las tres señales.
- Capacidades multilingües limitadas a bengalí e inglés, según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Señalización automatizada de opciones binarias: el modelo recibe una captura del gráfico de Quotex y devuelve una llamada UP/DOWN/AVOID con confianza y justificación, adecuada para operaciones de expiración de un minuto en forex y OTC.
- Asistente de análisis técnico para operadores: integrado en una herramienta local, permite contrastar la lectura de EMA200, momento de 5 velas y MACD antes de decidir una entrada.
- Filtro de descarte de operaciones: la categoría AVOID (en torno al 5 % de las respuestas) permite descartar gráficos con señales contradictorias o condiciones poco claras.
- Despliegue en local con llama.cpp: al distribuirse en GGUF Q4_K_M con proyector Q8_0, puede ejecutarse en equipos de consumo sin conexión a servicios en la nube, lo que resulta útil para entornos con requisitos de privacidad.
- Generación de registros de decisión: la línea Logic y los campos estructurados (Trend, Condition, Pattern, SR, Indicator, Confidence) permiten construir un historial auditable de señales para revisión posterior.
- Prototipado de investigación en modelos verticales: sirve como ejemplo de ajuste fino QLoRA de un modelo visión-lenguaje pequeño sobre una tarea de dominio muy específica, con un volumen de datos y cómputo modestos.
- Automatización de captura y preprocesado de gráficos: combinado con un pipeline que recorte la captura al área del gráfico y la redimensione a aproximadamente 880×760, como recomienda el autor, puede integrarse en flujos de monitorización continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo principal Q4_K_M ocupa aproximadamente 1,1 GB y el proyector de visión Q8_0 unos 425 MB (F16 unos 785 MB); en total, alrededor de 1,5-1,9 GB de memoria para pesos, más el espacio de contexto y el búfer de imagen.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPU de consumo con 4-6 GB de VRAM o superior (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPUs profesionales como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M y el proyector Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, según el ejemplo del autor); no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Zad T1 | 1.720.574.976 | no disponible | Trading de opciones binarias sobre gráficos | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | Visión-lenguaje general | Apache 2.0 | safetensors, GGUF |
| Alternativas especializadas en trading visual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Zad T1 y su modelo base ni con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Las señales son predicciones del modelo y no constituyen asesoramiento financiero; el propio autor recomienda verificar siempre con análisis propio.
- Riesgo elevado de alucinación en la lectura de gráficos: el modelo puede interpretar incorrectamente velas, indicadores o el nombre del par, especialmente con capturas de baja calidad o recortes deficientes.
- El rendimiento depende del preprocesado de la imagen: el autor recomienda recortar al área del gráfico y redimensionar a unos 880×760; desviarse de este formato puede degradar la calidad.
- Entrenado específicamente para expiraciones de 1 minuto en Quotex (forex real y OTC); su validez fuera de ese contexto (otros marcos temporales, otras plataformas, otros activos) no está documentada.
- Idiomas limitados a bengalí e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza del dominio (trading de opciones binarias) conlleva implicaciones regulatorias y de responsabilidad que el usuario debe evaluar.
- Solo se publica la cuantización Q4_K_M del modelo principal, sin pesos completos en safetensors, lo que limita el reajuste fino posterior y la inspección en precisión completa.
- La torre de visión no fue reentrenada, por lo que las capacidades perceptivas heredan las limitaciones del modelo base Qwen3-VL-2B-Instruct.
- No se documentan evaluaciones independientes, benchmarks ni validación fuera del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jahid513/Zad-T1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
