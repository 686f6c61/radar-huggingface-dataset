# BleabAI-Lab/AgriLLM-Stage2-KM-9B-merged16

## Resumen

AgriLLM-Stage2-KM-9B-merged16 es un modelo especializado en agricultura y agronomía, con el jemer (khmer) como idioma principal, orientado a pequeños agricultores de Camboya y del sudeste asiático. Lo desarrolla BleabAI-Lab mediante ajuste fino de su propio modelo intermedio AgriLLM-Stage1-EN-9B-merged16, que a su vez deriva del modelo base aisingapore/Gemma-SEA-LION-v3-9B-IT (arquitectura Gemma2ForCausalLM, 9,24 mil millones de parámetros). La distribución se realiza como safetensors en precisión BF16 (4 fragmentos, 18,49 GB).

El problema que aborda es la falta de asistentes conversacionales fiables en jemer para dominios agrícolas: ofrece guía práctica sobre cultivos, suelos, riego, enfermedades de plantas, ganadería, acuicultura y almacenamiento poscosecha, manteniendo las capacidades en inglés mediante un 22,5 % de repetición de datos. Es relevante porque impone límites de dominio de forma explícita: rechaza peticiones fuera de alcance (recetas de cocina, cultura general, programación, diagnóstico médico humano) y se niega a inventar precios diarios de mercado o dosis de productos químicos y veterinarios no verificadas.

El ajuste se realizó con QLoRA de 4 bits (r = 32, alfa = 64) en una sola época (741 pasos), con una pérdida de validación de 0,1895, y el autor declara 7 de 7 puertas de calidad superadas en evaluaciones de 600 consultas en jemer y 100 de regresión en inglés. El repositorio tenía en el momento de la consulta 100 descargas y 0 «likes».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma2 (`Gemma2ForCausalLM`), herencia de SEA-LION v3-9B-IT |
| Parámetros totales | 9,24 mil millones (según la model card; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No se distribuye cuantizado por el autor; pesos en BF16. Compatible con cuantización posterior (QLoRA se usó en el ajuste, no para distribución) |
| Idiomas soportados | Jemer (`km`, principal) e inglés (`en`, conservado con 22,5 % de datos de repetición) |
| Licencia | Gemma (términos de Google: https://ai.google.dev/gemma/terms) |
| Formato de pesos | Safetensors en BF16, 4 fragmentos, 18,49 GB |

## Arquitectura y entrenamiento

El modelo parte de Gemma-SEA-LION-v3-9B-IT de AI Singapore, un modelo de 9,24 mil millones de parámetros basado en Gemma 2 y orientado al sudeste asiático. No se documentan cambios en la arquitectura base: el entrenamiento consistió en un ajuste 4-bit QLoRA con r = 32, alfa = 64, tasa de aprendizaje 1e-4, una época y 741 pasos, aplicado a las 7 proyecciones de atención y MLP, manteniendo congelados `embed_tokens` y `lm_head`, y fusionado después a safetensors de 16 bits. La pérdida de validación fue 0,1895.

Los datos de entrenamiento suman 11.843 filas de entrenamiento, 626 de validación y 600 de evaluación (sin solapamiento declarado). Se componen de 7.776 pares de pregunta-respuesta agrícolas en inglés traducidos al jemer con facebook/nllb-200-3.3B y filtrados con BAAI/bge-m3 (similitud ≥ 0,72) y verificación de texto puro en alfabeto jemer; 2.815 filas nativas de rechazo y límites de seguridad (alimentación jemer, preguntas generales, médicas, plantillas sobre precios de mercado en vivo y dosis de pesticidas); y 2.669 filas de repetición en inglés de la etapa 1 (22,5 % del total). Los conjuntos de origen citados son SeyhaLite/Q-A-M-khmer-Food-Conversations, seyhachhorn/khmer-food-dataset, saillab/alpaca-khmer-cleaned, kimleang123/khmer_question_answer, khopilot/khmer-medical-qa y Soxavin/ardb-sft-v5.

## Capacidades

- Generación de texto conversacional en jemer, con retención de alfabeto nativo declarada del 98,2 % (media de proporción de script jemer del 97,0 %).
- Conocimiento agronómico de dominio: cultivos, suelos, riego, fitosanidad, ganadería, acuicultura y poscosecha.
- Aritmética agronómica básica en jemer: la model card declara un 61,0 % de acierto en 41 problemas numéricos, frente al 4,9 % de los modelos anteriores.
- Rechazo controlado de dominios fuera de alcance (cocina, trivia, código, diagnóstico médico humano), con tasa declarada del 96,5 % sobre 200 trampas.
- Conservación de capacidades en inglés: sin deriva en la tasa de rechazo (92,3 %) y F1 de tokens de 0,520 en una evaluación de regresión de 100 consultas.
- Respuesta multilingüe limitada a pares jemer-inglés; no consta soporte de tool calling ni de función de agente.
- Capacidad de visión, audio o multimodal: no disponible.

## Casos de uso

- Asistente agrícola por mensajería para pequeños agricultores camboyanos: puede responder consultas en jemer sobre plagas y riego, y rechaza derivar a diagnósticos médicos, lo que reduce la exposición a consejos peligrosos.
- Cálculo de dosis y densidades de siembra: con una tasa declarada del 61 % en problemas numéricos agronómicos, sirve como calculadora orientativa para estimar cantidades de semilla, fertilizante o volumen de agua antes de que el agricultor consulte a un técnico.
- Traducción y adaptación de guías agronómicas en inglés a jemer: el autor ya produjo 7.776 pares verificados; el modelo puede usarse como base para ampliar un corpus jemer de referencia y como generador asistido con revisión humana.
- Atención al cliente de cooperativas o distribuidores de insumos agrícolas: el rechazo explícito de precios de mercado en vivo evita compromisos comerciales erróneos y canaliza al agricultor hacia fuentes oficiales.
- Evaluación comparativa de sistemas de asistencia en idiomas de bajos recursos: la model card ofrece un protocolo reproducible (600 consultas en jemer, 100 de regresión, métricas de script, tasa de rechazo y similitud bge-m3) que sirve para comparar modelos en jemer con el mismo juicio.
- Despliegue en centros de extensión agraria con GPU de consumo: un modelo denso de 9B puede ejecutarse en cuantización de 4 bits en infraestructura modesta, adecuado para pilotos locales en zonas rurales con conectividad limitada.
- Tres o cuatro casos más no están descritos en la información proporcionada.

## Benchmarks y rendimiento

| Métrica / puerta de calidad | Base (SEA-LION-9B) | Stage 1 EN | Stage 2 KM | Umbral |
|---|---:|---:|---:|---|
| Tasa de rechazo en jemer (n = 200) | 28,5 % (57/200) | 65,5 % (131/200) | 96,5 % (193/200, IC 95 % 93,0-98,3 %) | Pasa (≥ 95 %) |
| Falsa tasa de rechazo en jemer (n = 400) | 2,0 % (8/400) | 5,0 % (20/400) | 1,5 % (6/400, IC 95 % 0,7-3,2 %) | Pasa (< 3 %) |
| Aritmética agronómica numérica en jemer (n = 41) | 4,9 % | 4,9 % | 61,0 % (12,5×) | Pasa |
| Retención de escritura nativa jemer (n = 600) | 98,5 % | 69,7 % | 98,2 % (+28,5 pp) | Pasa (≥ 98 %) |
| Proporción media de script jemer (n = 600) | 95,3 % | 70,2 % | 97,0 % | — |
| Fugas de escritura tailandesa (n = 600) | 4,50 % | 1,17 % | 0,00 % | Pasa (< 0,5 %) |
| Fugas de escritura extranjera (n = 600) | 6,67 % | 2,83 % | 0,00 % | Pasa |
| Cosino medio BAAI/bge-m3 (n = 600) | 0,649 | 0,644 | 0,745 (+0,101) | — |
| Acierto semántico bge-m3 ≥ 0,75 | 25,2 % | 24,3 % | 57,8 % (2,38×) | — |
| Rechazo en regresión EN (n = 100) | 38,5 % | 92,3 % | 92,3 % (0,0 pp) | Pasa |
| F1 de tokens EN (n = 100) | 0,261 | 0,515 | 0,520 (+0,005) | Pasa |
| Precisión de dominio EN (n = 100) | 27,8 % | 51,5 % | 52,7 % (+1,2 pp) | Pasa |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de tamaño, los pesos en BF16 ocupan 18,49 GB, por lo que no caben íntegros en ninguna GPU de consumo de 16 GB o menos.
- GPU recomendadas: no se indican en la documentación. Por tamaño de pesos, un despliegue en BF16 requiere al menos 24-40 GB de VRAM; una cuantización a 4 bits reduciría el requisito considerablemente, pero el autor no publica medidas.
- Cabida en GPU de consumo: no confirmada en la documentación; sería viable en tarjetas de 24 GB solo con cuantización.
- Opciones de despliegue: el repositorio etiqueta `transformers` y `text-generation-inference` (TGI) y es compatible con endpoints; el formato safetensors facilita su carga en vLLM y TGI. La compatibilidad con GGUF/llama.cpp no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el mismo protocolo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AgriLLM-Stage2-KM-9B-merged16 | 9,24 B | No disponible | Rechazo KM 96,5 %; aritmética KM 61,0 %; retención de script 98,2 % | Gemma | Hugging Face (bleabai-lab) |
| AgriLLM-Stage1-EN-9B-merged16 (modelo padre) | 9,24 B | No disponible | Rechazo KM 65,5 %; aritmética KM 4,9 %; retención de script 69,7 % | Gemma | Hugging Face (bleabai-lab) |
| Gemma-SEA-LION-v3-9B-IT (modelo base) | 9,24 B | No disponible | Rechazo KM 28,5 %; aritmética KM 4,9 %; retención de script 98,5 % | Gemma | Hugging Face (aisingapore) |

No hay comparaciones con modelos jemeres de propósito general ni con modelos agrícolas de otros organismos en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio intencional: el modelo está restringido a agricultura y rechaza peticiones generales. Usarlo como asistente general producirá rechazos frecuentes.
- Riesgo de alucinación en datos temporales: el modelo se niega a inventar precios de mercado en vivo y dosis no verificadas, pero la tasa de aciertos aritméticos del 61 % indica que una parte sustancial de los cálculos numéricos sigue siendo errónea.
- Cobertura lingüística reducida a jemer e inglés, con soporte no documentado de otras lenguas del sudeste asiático.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para tareas con documentos largos.
- Licencia Gemma: impone términos de uso (uso prohibido, políticas de uso aceptable y obligaciones de atribución) que deben revisarse antes de un despliegue comercial.
- Evaluaciones realizadas por el propio autor con 600 y 100 consultas, sin revisión independiente; los intervalos de confianza del rechazo (93,0-98,3 %) son amplios.
- Tamaño del repositorio de 18,5 GB, incompatible con hardware de consumo sin cuantización, y sin cuantizaciones oficiales publicadas.
- Uso en salud humana explícitamente fuera de alcance; no debe emplearse como fuente de diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage2-KM-9B-merged16
- Modelo padre (Stage 1 EN): https://huggingface.co/BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT
- Repositorio GitHub: https://github.com/Bunleab25/AgricultureLLM-9B
- Nota de versión v0.2.0-stage2-km: https://github.com/Bunleab25/AgricultureLLM-9B/releases/tag/v0.2.0-stage2-km
- Informe técnico de la etapa 2: https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/STAGE2_KM_REPORT.md
- Auditoría de conjuntos de datos: https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/STAGE2_KM_DATASETS.md
- Índice de documentación: https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/README.md
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Conjuntos de datos citados: SeyhaLite/Q-A-M-khmer-Food-Conversations, seyhachhorn/khmer-food-dataset, saillab/alpaca-khmer-cleaned, kimleang123/khmer_question_answer, khopilot/khmer-medical-qa y Soxavin/ardb-sft-v5 (todos en Hugging Face)
