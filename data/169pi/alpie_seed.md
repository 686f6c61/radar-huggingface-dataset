# 169Pi/Alpie_seed

## Resumen

Alpie Seed 9B es un modelo multimodal de razonamiento de 9.409.813.744 parametros desarrollado por 169Pi Research, obtenido mediante fine-tuning supervisado y GRPO sobre Qwen3.5-9B de Qwen. Mantiene la arquitectura del modelo base (sin cambios estructurales) y anade capacidades de vision, comprension de video, razonamiento, generacion de codigo, uso de herramientas y soporte para diez idiomas de la India, con una ventana de contexto nativa de 262K tokens.

Su relevancia practica reside en que esta disenado para ejecutarse en hardware propio: el autor reporta despliegues offline en estaciones de trabajo, portatiles y telefonos (iPhone 17 Pro, Samsung Galaxy Z Flip8), con builds GGUF cuantizados que van de 3.0 a 5.6 GB. Se publica bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su integracion en pipelines existentes de Qwen3.5.

El pipeline declarado es image-text-to-text y el modelo base es Qwen/Qwen3.5-9B. La ficha se apoya en los datos publicados en el repositorio de Hugging Face y en la model card; cualquier dato no presente en esa informacion se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (herencia directa de Qwen3.5-9B, arquitectura sin cambios) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens nativos |
| Tipos de cuantizacion | BF16 (repositorio principal); GGUF en Q4_K_M, Q3_K_M, IQ2_M, IQ1_M; build :vision de 6.6 GB |
| Idiomas soportados | Ingles y diez idiomas de la India: hindi, bengali, marati, gujarati, telugu, malayalam, punyabi, kannada, oriya y tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal, 18.8 GB); GGUF en repositorio separado |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de post-entrenamiento | Supervised fine-tuning y GRPO |
| Modalidades de entrada | Texto, imagen y video |
| Modos de razonamiento | Thinking on / off (etiquetas think) |

## Arquitectura y entrenamiento

Alpie Seed 9B reutiliza integramente la arquitectura de Qwen3.5-9B, un transformer multimodal de unos 9.400 millones de parametros. No se ha modificado la estructura, por lo que el modelo es compatible con las mismas herramientas y formatos de prompt que el modelo base. Segun la model card, el post-entrenamiento se realizo con supervised fine-tuning seguido de GRPO (Group Relative Policy Optimization), un metodo de aprendizaje por refuerzo que optimiza respuestas frente a un grupo de muestras generadas.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del esquema de recompensa de GRPO. Si se indica que el modelo soporta modos con y sin razonamiento explicito mediante etiquetas think, y que las evaluaciones publicadas se realizaron con thinking activado, max_tokens de 65536 y temperatura 0.0 sobre el build de 16 bits. Los builds cuantizados no fueron evaluados por el autor, por lo que sus cifras de rendimiento no estan respaldadas por benchmarks propios.

## Capacidades

- Razonamiento de multiples pasos con modo thinking activable o desactivable.
- Generacion de codigo y resolucion de tareas de ingenieria de software, incluyendo tareas de tipo SWE-Bench y LiveCodeBench.
- Comprension de imagenes: OCR, analisis de documentos y preguntas sobre escenas reales.
- Comprension de video, evaluada en VideoMME sin subtitulos.
- Uso de herramientas y function calling, con resultados publicados en BFCL v4 y tau2-Bench.
- Comportamiento agente con razonamiento multi-paso y ejecucion de tareas.
- Capacidades multilingues en ingles y diez idiomas de la India.
- Seguimiento estricto de instrucciones (IFEval a nivel de instruccion).
- Contexto largo de 262K tokens para documentos extensos y conversaciones largas.
- Despliegue on-device: el autor reporta ejecuciones offline en portatiles, estaciones de trabajo y telefonos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite arrastrar el historial completo de un cliente y documentacion de producto sin truncar, y responder en ingles o en cualquiera de los diez idiomas indios soportados.
- Generacion y revision de codigo en produccion: con soporte de tool calling y resultados de 61.20 en SWE-Bench Verified y 72.99 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para revisar parches, generar tests o resolver incidencias acotadas mediante agentes.
- Procesamiento de documentos escaneados: la puntuacion de 90.30 en OCRBench y 79.88 en HallusionBench indica que es adecuado para extraer texto y responder preguntas sobre facturas, formularios y PDFs escaneados sin enviar datos a la nube.
- Analisis de video offline: con 77.42 en VideoMME sin subtitulos, sirve para resumir grabaciones, detectar eventos en material de vigilancia o transcribir y anotar contenido audiovisual en entornos sin conexion.
- Asistentes locales para desarrolladores: los builds GGUF de 3.0 a 5.6 GB permiten ejecutar el modelo en un portatil o en un telefono, de modo que el codigo y los documentos del usuario no salen del dispositivo.
- Agentes de automatizacion de tareas: los resultados en tau2-Bench (79.40) y BFCL v4 (66.12) lo hacen apto para orquestar llamadas a APIs y herramientas en flujos multi-paso, como reservas, consultas a bases de datos o gestion de tickets.
- Aplicaciones multilingues para el mercado indio: con MMLU Indic de 73.67 y MILU de 73.01 en diez idiomas, puede usarse en educacion, soporte publico o comercio electronico dirigido a usuarios de hindi, bengali, tamil, telugu y el resto de idiomas cubiertos.
- Analisis de imagenes medicas o tecnicas en entornos aislados: la combinacion de vision y ejecucion local permite desplegar el modelo en hospitales o plantas industriales donde no se permite enviar imagenes a servicios externos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al build de 16 bits con thinking activado, max_tokens de 65536 y temperatura 0.0. No aplican a los builds cuantizados.

| Benchmark | Alpie Seed 9B | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| GPQA Diamond | 84.32 | no disponible en la ficha | +2.6 frente al base |
| MMLU-Pro | 82.54 | no disponible en la ficha | dentro de 1.5 puntos |
| AIME 2026 | 83.33 | no disponible en la ficha | +13.9 frente al base |
| SWE-Bench Verified | 61.20 | no disponible en la ficha | dentro de 1.5 puntos |
| LiveCodeBench v6 | 72.99 | no disponible en la ficha | +7.4 frente al base |
| Terminal-Bench 2.1 | 30.22 | no disponible en la ficha | no disponible |
| OCRBench | 90.30 | no disponible en la ficha | dentro de 1.5 puntos |
| RealWorldQA | 80.39 | no disponible en la ficha | dentro de 1.5 puntos |
| HallusionBench | 79.88 | no disponible en la ficha | +10.6 frente al base |
| MathVision | no disponible | no disponible en la ficha | -2.1 frente al base |
| VideoMME (sin subtitulos) | 77.42 | no disponible en la ficha | no disponible |
| IFEval (instruction-level strict) | 93.24 | no disponible en la ficha | no disponible |
| tau2-Bench | 79.40 | no disponible en la ficha | dentro de 1.5 puntos |
| BFCL v4 | 66.12 | no disponible en la ficha | no disponible |
| MMLU Indic | 73.67 | no disponible en la ficha | no disponible |
| MILU (10 idiomas) | 73.01 | no disponible en la ficha | no disponible |
| LongBench v2 | 55.45 | no disponible en la ficha | no disponible |

Notas de evaluacion publicadas por el autor: las cifras de otros modelos provienen de sus model cards y no se reejecutaron; los arneses, prompts y versiones de benchmark difieren, por lo que las comparaciones son indicativas. AIME 2026 y AIME 2025 son conjuntos de problemas distintos y no deben compararse entre anos. SWE-Bench Verified es la tasa de resolucion con Mini-SWE-agent y reintentos desactivados. GPT-OSS 20B y Sarvam 30B son modelos MoE y sus parametros son totales. Algunas cifras de Qwen3.5-9B y Gemma 4 estan compiladas de fuentes de terceros y se marcan como indicativas.

## Requisitos de hardware

- BF16 (repositorio principal): unos 17.5 GB de pesos; se recomienda GPU con al menos 24 GB de VRAM (RTX 4090, A6000, L40S) o A100/H100 de 40-80 GB para contexto largo.
- GGUF Q4_K_M: 5.6 GB; cabe en GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) y en portatiles con 16 GB de RAM unificada.
- GGUF Q3_K_M: 4.6 GB; apto para GPUs de 6-8 GB y equipos con 8-12 GB de RAM.
- GGUF IQ2_M: 3.7 GB; para dispositivos pequenos con 8 GB de memoria.
- GGUF IQ1_M: 3.0 GB; el autor advierte de una caida clara de calidad.
- Build :vision: 6.6 GB; necesario para entrada de imagen.
- Despliegue: transformers (repositorio principal), llama.cpp y Ollama (builds GGUF), vLLM y TGI presumiblemente compatibles al mantener la arquitectura de Qwen3.5, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor reporta ejecucion offline en iPhone 17 Pro y Samsung Galaxy Z Flip8, sin cifras de rendimiento asociadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes publicados |
|---|---|---|---|---|
| Alpie Seed 9B | 9.4B | 262K | Apache 2.0 | GPQA Diamond 84.32, AIME 2026 83.33, LiveCodeBench v6 72.99, OCRBench 90.30 |
| Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | Referencia de comparacion; Alpie Seed supera en AIME 2026 (+13.9), HallusionBench (+10.6), LiveCodeBench v6 (+7.4) y GPQA Diamond (+2.6), y queda por detras en MathVision (-2.1) |
| Gemma 4 | no disponible | no disponible | no disponible | Comparado en las graficas de la model card; cifras no disponibles en el texto |
| GPT-OSS 20B | 20B (MoE) | no disponible | no disponible | Comparado en razonamiento, codigo y agentes; reporta AIME 2025 |
| Sarvam 30B | 30B (MoE) | no disponible | no disponible | Comparado en razonamiento, codigo y agentes; reporta AIME 2025 |
| Qwen3-VL | no disponible | no disponible | no disponible | Comparado en benchmarks de vision |
| GPT-5-Nano | no disponible | no disponible | no disponible | Comparado en benchmarks de vision |
| Gemini 2.5 Flash-Lite | no disponible | no disponible | no disponible | Comparado en benchmarks de vision |

La comparativa con Qwen3.5-9B es la mas solida porque el autor publica diferencias explicitas frente a su modelo base. El resto de comparaciones procede de graficas y notas del autor, con la advertencia de que los arneses y versiones de benchmark no son homogeneos.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden exclusivamente al build de 16 bits con thinking activado; no hay evaluacion de los builds cuantizados, que pueden degradar notablemente el rendimiento, especialmente IQ1_M e IQ2_M.
- El autor advierte de una caida clara de calidad en el build IQ1_M de 3.0 GB.
- Riesgo de alucinacion: no se publican tasas especificas de alucinacion; HallusionBench (79.88) sugiere que el modelo aun comete errores en tareas visuales con preguntas enganosas.
- Cobertura linguistica limitada a ingles y diez idiomas de la India; no se declara soporte para castellano ni para otras lenguas europeas.
- Las comparaciones con modelos de terceros no son homogeneas: distintos arneses, prompts y versiones de benchmark, y anos de AIME diferentes (2026 frente a 2025).
- Algunas cifras del modelo base y de Gemma 4 proceden de fuentes de terceros y se marcan como indicativas.
- No se documenta el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos heredados del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.
- La ficha no documenta explicitamente el soporte de vLLM o TGI; la compatibilidad se infiere de mantener la arquitectura de Qwen3.5, no de una declaracion del autor.
- El repositorio principal pesa 18.8 GB, por encima de los 17.5 GB de pesos en BF16, lo que hay que tener en cuenta al planificar el almacenamiento.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/169Pi/Alpie_seed
- Repositorio GGUF: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Pagina de Ollama: https://ollama.com/169pi/alpie-seed
- Modelo en Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- Informe tecnico (PDF): https://huggingface.co/169Pi/Alpie_seed/resolve/main/Alpie%20Seed%20Final%20Technical%20Report.pdf
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
