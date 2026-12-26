# dennny123/EcoCop-9B

## Resumen

EcoCop-9B es un detector de texto generado por IA y de texto «humanizado» por IA, desarrollado por dennny123 como adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3.5-9B-Base. Se construye como una actualización directa («drop-in») del detector EcoSlop-9B (ecogpt/dualdet-v3-9b), que a su vez es un derivado afinado de Qwen3.5-9B-Base, y añade endurecimiento frente a atajos espurios de clasificación (desplazamiento sistemático de años, comillas tipográficas, guiones largos, cabeceras de memorándum, ruido superficial) y frente a evasión mediante humanizadores comerciales.

El modelo resuelve un problema concreto de la clasificación de autoría: distinguir texto humano de texto producido o reescrito por modelos de lenguaje cuando el texto de entrada ha sido manipulado para evadir detectores. Para ello combina un LoRA de rango 32 entrenado sobre todas las capas lineales, cabezas MultiScalePool y MLP actualizadas, y un export final en safetensors de rango 64 (586 MB en BF16) que conserva la arquitectura del detector original. El pipeline declarado es text-classification y el idioma soportado es únicamente inglés.

Es relevante porque separa explícitamente la señal de detección endurecida (campos head_origin y origin_probs) de las cabezas heredadas head_gz5 y head_pg41, que conservan puntuaciones sustitutivas de GPTZero y Pangram, e incorpora calibración conformal de Mondrian estratificada por longitud en cinco cubetas. Su uso está restringido a investigación no comercial por la licencia MRL-0.1 heredada de los datos sintéticos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B-Base) con adaptador LoRA de rango 32 sobre capas lineales, cabezas MultiScalePool y MLP; export algebraico de rango 64 |
| Parametros totales | 9B (modelo base); adaptador de 586 MB en BF16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita en la informacion proporcionada; la inferencia incluye ventana deslizante para documentos de mas de 1.536 tokens |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | mrl-0.1-ecogpt-attribution (licencia de investigacion Mistral AI, MRL-0.1); solo uso no comercial de investigacion |
| Formato de pesos | safetensors (adapter modelo PEFT, ecoslop-9b.safetensors, rango 64, BF16); biblioteca peft |

## Arquitectura y entrenamiento

EcoCop-9B parte de Qwen/Qwen3.5-9B-Base y de su derivado ecogpt/dualdet-v3-9b (EcoSlop-9B), sobre el que se entrena un LoRA de rango 32 en todas las capas lineales junto con cabezas MultiScalePool y MLP actualizadas. El entrenamiento se realizó en dos rondas: una primera con DDP y una segunda centrada en minería de negativos duros sobre 240.000 textos humanos no vistos anteriores a noviembre de 2022. Los datos sintéticos de entrenamiento provienen de las salidas de ecogpt/humanizer-v195b-nvfp4 (EcoHuman-1), sujeto a MRL-0.1.

El elemento diferencial es el endurecimiento frente a atajos de clasificación. Se aplana el sesgo temporal mediante desplazamiento consistente de años a nivel de documento y una pérdida de consistencia contrafactual entre límites, y se aplica jitter simétrico en guiones, comillas, espacios no separables, párrafos, Markdown y cabeceras de memorándum, además de ruido superficial simétrico. El runtime ecocop_inference.py envuelve el detector.py oficial sin modificarlo y añade un saneador de 48 pares de caracteres confusables cirílicos y griegos y caracteres de anchura cero (con protección para notación matemática de STEM como α, κ, ν y ρ), calibración conformal de Mondrian estratificada por longitud con cinco cubetas (TOO_SHORT, HUMAN, UNCERTAIN, LIKELY_AI, AI) y puntuación con ventana deslizante y resaltado de pasajes para documentos de más de 1.536 tokens.

## Capacidades

- Clasificación binaria de autoría (humano frente a IA) orientada a detección de texto generado por IA.
- Detección de texto reescrito por humanizadores comerciales (evaluado frente a 20 humanizadores no vistos).
- Robustez adversarial frente a perturbaciones tipográficas y estructurales: comillas tipográficas, guiones largos, espacios no separables, colapso de párrafos, cabeceras de memorándum y cambios de año.
- Calibración conformal con cubetas específicas de longitud, incluida la cubeta TOO_SHORT para textos demasiado cortos.
- Evaluación de documentos largos mediante ventana deslizante y resaltado de pasajes potencialmente generados.
- Saneamiento de caracteres confusables cirílicos y griegos y de anchura cero, con exenciones para notación matemática.
- Comprobaciones de consistencia contrafactual a nivel de documento (desplazamiento temporal y de formato).
- No es un modelo generativo: no incluye generación de texto, razonamiento abierto, código, matemáticas, visión, audio, tool calling ni uso como agente.

## Casos de uso

- Detección de trabajos académicos o envíos a revisión: el modelo clasifica textos en inglés y penaliza de forma sistemática la evasión por humanizador; su calibración por longitud permite umbrales distintos para resúmenes cortos y artículos completos.
- Moderación de contenido en plataformas de publicación: puede aplicar un umbral de falsos positivos del 0,13% sobre el conjunto de 800 humanos evaluados, lo que reduce las falsas acusaciones en contenido de la comunidad.
- Auditoría de contenido editorial sospechoso: el runtime de ventana deslizante y resaltado de pasajes permite señalar los tramos concretos con puntuación elevada en documentos extensos (más de 1.536 tokens).
- Evaluación adversarial de detectores: el propio modelo sirve como referencia endurecida para medir la eficacia de nuevos humanizadores, mediante las pruebas de invarianza contrafactual por año, comillas, guiones y párrafos.
- Investigación sobre atajos de clasificación: el modelo documenta explícitamente la eliminación del atajo temporal 2018/2019 frente a 2024/2025, lo que permite reproducir y extender experimentos de invarianza.
- Validación de sistemas de autores: en un flujo de revisión de manuscritos en inglés, la salida en cinco cubetas (HUMAN, UNCERTAIN, LIKELY_AI, AI, TOO_SHORT) permite decidir si se requiere revisión humana adicional o no.
- Análisis de textos no nativos (ESL) y preprints: el reporte indica 0,00% de falsos positivos en la cubeta PMC ESL con la configuración de producción, lo que lo hace útil para detectar escritura asistida sin penalizar a hablantes no nativos.

## Benchmarks y rendimiento

Los datos provienen del informe de evaluación sobre un holdout de 1.980 documentos sin fuga (deduplicado por SHA-256 y shingles de 10 palabras). Se indica la tasa de detección de texto IA (recall) a 1% de FPR limpio salvo donde se indica.

| Conjunto de evaluacion | EcoSlop-9B (default_p_ai @ 1% FPR) | EcoSlop-9B (origin_p_ai @ 1% FPR) | EcoCop-9B @ 1% FPR limpio | EcoCop-9B prod (0,13% FPR sobre 800 humanos) | AUC EcoCop-9B |
|---|---:|---:|---:|---:|---:|
| EcoHuman-1 1-Pass All (n=199) | 24,1% | 74,9% | 100,0% | 100,0% | 1,0000 |
| EcoHuman-1 1-Pass Plain Prose (n=143) | 18,2% | 62,2% | 100,0% | 100,0% | 1,0000 |
| EcoHuman-1 2-Pass Recursive (n=100, 72 plain) | 2,0% (0,0% plain) | 72,0% (52,8% plain) | 100,0% | 100,0% | 1,0000 |
| EcoHuman-1 Perturbed T=1.3 (n=100, 71 plain) | 19,0% | 74,0% (60,6% plain) | 100,0% | 100,0% | 1,0000 |
| EcoHuman-1 Short 65-115w (n=75) | 2,7% | 5,3% | 98,67% | 93,33% | 0,9970 |
| EcoHuman Mini 9B (n=100, 70 plain) | 50,0% | 81,0% | 100,0% | 100,0% | 1,0000 |
| 2026 Frontier Raw AI (MELD + TextSight, n=306) | 100,0% | 86,8% / 89,3% | 100,0% | 100,0% | 1,0000 |
| 20 humanizadores comerciales no vistos (n=300) | 88,0% | 77,7% | 88,0% (81,0% vs 800h) | 71,0%-74,0% | 0,9886 (0,9837 vs 800h) |
| 800 humanos fase 1 (ESL, PMC, Wiki, FineWeb, CC-News) | 0,88% @ 0,5 | 19,9% @ 0,5 (43% PMC ESL) | 1,04% limpio | 0,13% (1/800) | — |

Pruebas de invarianza contrafactual (tasa de inversión de decisión / variación de logit absoluta):

| Sonda | Humanos | EcoHuman-1 |
|---|---:|---:|
| Intercambio de años en holdout real (2019 a 2025) | 0,0% (0,021) | 0,0% (0,035) |
| Barrido de pares de años (2018/2019, 2021/2022, 2024/2025) | 0,0% (-5,996 / -6,002 / -5,999) | 0,0% (+4,768 / +4,768 / +4,758) |
| Comillas tipográficas y guiones largos | 0,0% (0,040) | 0,0% (0,102) |
| Colapso de todos los párrafos | 0,0% (0,040) | 0,0% (0,096) |
| Cabecera corporativa MEMO 2025 | 0,0% (0,088) | 0,0% (0,051) |
| Todo en minúsculas, U+00A0, Markdown benigno | 0,0% (0,020-0,072) | 0,0% (0,025-0,076) |

Pruebas adicionales de falsos positivos duros: en vein05/gptzero-human-writing (n=200, cortes adversariales de 1902 a 2020, incluidos Lehman 2007/08) el informe muestra un 1,00% de FPR con la configuración de producción (valor truncado en la model card). No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 586 MB en BF16, pero la inferencia requiere cargar el modelo base Qwen3.5-9B-Base. En BF16 el total ronda los 18 GB de pesos; en cuantización de 8 bits, aproximadamente 10 GB; en 4 bits, aproximadamente 6 GB (estimaciones según el tamaño del base, no confirmadas por el autor).
- GPU recomendadas: tarjetas con 24 GB o más (RTX 4090, A10G, L4 con cuantización) para el base en BF16 con margen para el runtime; A100 40/80 GB o H100 para procesamiento de documentos largos con ventana deslizante y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con el base en BF16 o int8; en tarjetas de 12-16 GB solo con cuantización del base a 8 o 4 bits.
- Opciones de despliegue: la librería declarada es PEFT; el adaptador se carga con los scripts del autor (ecocop_inference.py o el detector.py oficial sin cambios). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El runtime puntúa los documentos de más de 1.536 tokens por lotes con ventana deslizante, lo que incrementa el coste linealmente con la longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoCop-9B | 9B base + LoRA rango 32 (export rango 64) | No disponible (ventana deslizante > 1.536 tokens) | 100% en EcoHuman-1 1-Pass; 88,0% en 20 humanizadores no vistos; 0,13% FPR de producción | MRL-0.1, solo investigación no comercial | Hugging Face, PEFT |
| EcoSlop-9B (dualdet-v3-9b) | 9B sobre Qwen3.5-9B-Base | No disponible | 24,1% (default) y 74,9% (origin) en EcoHuman-1 1-Pass; 0,88% FPR @ 0,5 en 800 humanos | No disponible en la información proporcionada | Hugging Face |
| EcoHuman Mini 9B | 9B | No disponible | Usado como objetivo adversario: 100% de detección por EcoCop-9B | No disponible en la información proporcionada | Hugging Face (ecogpt) |
| EcoHuman-1 (humanizer-v195b-nvfp4) | No disponible | No disponible | Objetivo a evadir; modelo de datos de entrenamiento | MRL-0.1 | Hugging Face |

No se han documentado en la información proporcionada comparaciones con detectores propietarios (GPTZero, Pangram); el modelo conserva cabezas sustitutivas de ambos (head_gz5 y head_pg41) como referencia interna.

## Limitaciones y advertencias

- Licencia restrictiva: hereda MRL-0.1 y sus secciones 3.2 y 4.2 limitan el uso de los artefactos y de las salidas a propósitos de investigación no comerciales; cualquier uso en producción comercial está prohibido.
- Solo inglés: el modelo está entrenado y evaluado en inglés; su rendimiento en otros idiomas no está medido.
- Señal de detección en campos distintos: la API heredada expone label y p_ai basados en head_gz5 y head_pg41; la detección endurecida está en head_origin y origin_probs (p_origin_human, origin_ai_logit). Usar label o p_ai con EcoCop-9B da resultados heredados no endurecidos.
- Riesgo de alucinación en el sentido estadístico: la decisión de autoría puede ser errónea; el modelo no genera texto, pero sus puntuaciones son probabilísticas y están sujetas a falsos positivos y negativos.
- Falsos positivos: 1,04% en modo limpio y 0,13% en la configuración de producción sobre 800 humanos; el informe muestra un 1,00% en un conjunto adversarial de escritura humana difícil. Sigue existiendo riesgo de acusar a autores humanos.
- Textos cortos: en la cubeta de 65-115 palabras el rendimiento baja a 98,67% (93,33% en producción) y existe la categoría TOO_SHORT; por debajo de ese umbral el modelo no debe usarse como decisor.
- Humanizadores no vistos: el recall cae al 88,0% limpio y al 71,0%-74,0% en producción frente a 20 humanizadores comerciales no vistos; la evasión es posible.
- El saneador de caracteres confusables puede alterar textos legítimos con notación científica griega o citas extranjeras, aunque la model card declara exenciones específicas.
- Repositorio recién creado (26 de diciembre de 2026, 0 descargas): sin más validación externa que la del autor; los informes eval_report.json y redteam_qa_report.json no han sido verificados de forma independiente.
- No se documentan requisitos mínimos de hardware ni consumo de memoria oficiales; las cifras de VRAM son estimaciones basadas en el tamaño del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dennny123/EcoCop-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo predecesor (EcoSlop-9B): https://huggingface.co/ecogpt/dualdet-v3-9b
- Humanizador usado para datos: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Repositorio de EcoGPT: https://ecogpt.com
- Perfil del autor de EcoSlop-9B: https://huggingface.co/karsten-ml
- Repositorios de evaluación citados: odeveloper/meld-eval, textsightai/ai-text-detection-benchmark-2026, HumanizerBench/humanizerbench
- Conjunto de escritura humana adversarial: vein05/gptzero-human-writing
- Archivos locales citados en la model card: LICENSE, NOTICE, eval_report.json, redteam_qa_report.json, ecocop_inference.py, detector.py
