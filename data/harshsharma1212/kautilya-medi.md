# HarshSharma1212/Kautilya-MEDI

## Resumen

Kautilya MEDI es un modelo de lenguaje de tipo GPT-2 desarrollado por RevealIQ dentro de la familia Kautilya AI, entrenado desde cero sobre registros clínicos de cadera y salud ósea en inglés, hindi y panyabí. Con tan solo 1.088.256 parámetros, es un modelo de escala "tiny" cuyo objetivo es generar notas clínicas con estructura reproducible (diagnóstico, síntomas, historial, tratamiento y plan) a partir de una cabecera de paciente mínima. Su relevancia es fundamentalmente didáctica y de investigación: demuestra que un transformer muy pequeño puede aprender la plantilla de un corpus médico acotado en un entrenamiento de 13 minutos en CPU.

La arquitectura es un transformer decoder-only de 4 capas, 4 cabezas de atención, dimensión oculta 128 y embeddings atados, con una ventana de contexto de solo 256 tokens y un tokenizador BPE a nivel de byte de 2.048 entradas entrenado específicamente sobre este dataset. No es un modelo de propósito general ni un asistente clínico: es un artefacto de investigación que reproduce el estilo de un conjunto de datos muy estructurado.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors, y está orientado explícitamente a educación e investigación, nunca a diagnóstico ni a decisiones de tratamiento. Su valor real está en servir como ejemplo reproducible de entrenamiento multilingüe de bajo coste y en el estudio del comportamiento de modelos minúsculos sobre dominios especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer), 4 capas, 4 cabezas, hidden 128, embeddings atados |
| Parametros totales | 1.088.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (fp32 en el checkpoint publicado; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en), hindi (hi), panyabí (pa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con 4 capas, 4 cabezas de atención, dimensión oculta de 128 y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte con un vocabulario de 2.048 tokens, entrenado específicamente sobre el corpus médico del proyecto. La ventana de contexto es de 256 tokens, suficiente para las plantillas clínicas cortas que constituyen el dominio.

El entrenamiento se realizó desde cero en una Apple Mac, solo con CPU, durante 13,3 minutos. Se usaron AdamW (betas 0,9/0,95, weight decay 0,1 sobre matrices de pesos), LR máximo 0,001, 150 pasos de warmup, decaimiento coseno hasta 1e-4, batch de 16 × 256 tokens, 3.000 pasos, dropout 0,1, precisión fp32 y clipping de gradiente a 1,0. Se incorporó un mecanismo de protección contra divergencia: se omiten actualizaciones con pérdidas no finitas o con picos, y tras tres pasos consecutivos anómalos se revierte al último checkpoint y se reduce el LR a la mitad. El resultado fueron 0 pasos omitidos y 0 rollbacks. El checkpoint publicado es el de mejor pérdida de validación (0,2003; perplejidad 1,22) en el paso 3.000, recargado y reevaluado antes de la subida.

Los datos provienen del *Multilingual Healthcare Text Dataset - Hindi-English-Punjabi* de AIKOSH (IndiaAI, CC0 1.0). Cada uno de los 2.181 registros (diagnóstico, síntomas, historial, tratamiento, plan y observaciones) se convirtió en un documento en inglés, uno en hindi y uno en panyabí, generando 6.543 documentos. Tras limpieza y deduplicación quedaron 6.543 documentos más 46 pares de preguntas y respuestas de identidad (solo en el split de entrenamiento), con una división de 6.446 documentos de entrenamiento (1.298.441 tokens) y 327 de validación (67.476 tokens). No se documenta RLHF ni DPO; el ajuste es puramente de modelado de lenguaje autorregresivo.

## Capacidades

- Generación de texto autorregresiva en inglés, hindi y panyabí, limitada a plantillas clínicas de cadera y salud ósea.
- Generación de notas clínicas estructuradas: diagnóstico, síntomas, historial, tratamiento, plan y observaciones a partir de una cabecera de paciente (edad y sexo).
- Respuesta a preguntas de identidad sobre el propio modelo, su creador (RevealIQ) y su naturaleza no médica, en los tres idiomas.
- Capacidad multilingüe limitada a los tres idiomas del corpus, con prompts específicos por idioma.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de pensamiento ni de etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Docencia sobre entrenamiento de LLM: sirve como ejemplo reproducible de un pipeline completo (tokenizador, entrenamiento, validación, control de divergencia) en CPU y en minutos, ideal para cursos introductorios.
- Investigación sobre modelos minúsculos en dominios especializados: permite estudiar hasta qué punto un modelo de ~1M de parámetros memoriza plantillas frente a generalizar, con un corpus controlado y multilingüe.
- Generación de notas clínicas sintéticas para pruebas: puede producir borradores de notas con estructura fija para validar parsers, esquemas de extracción o interfaces de historia clínica en entornos de desarrollo, nunca en producción clínica.
- Evaluación de tokenizadores multilingües de bajo vocabulario: su BPE de 2.048 tokens sobre hindi, panyabí e inglés permite analizar la eficiencia de compresión en escrituras índicas frente a latinas.
- Estudio de sesgos y alucinación en dominios médicos: al ser un modelo pequeño y acotado, es útil para analizar cómo aparecen diagnósticos plausibles pero no verificados y para construir taxonomías de error.
- Pruebas de integración con transformers y text-generation-inference: al ser compatible con endpoints, sirve para validar despliegues mínimos y flujos de inferencia antes de escalar a modelos mayores.
- Demostraciones educativas de prompts por idioma: los formatos de prompt documentados en inglés, hindi y panyabí permiten ilustrar el diseño de plantillas multilingües en talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0,2003 y perplejidad de 1,22 en el paso 3.000, con 0 pasos omitidos y 0 rollbacks. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones clínicas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,09M de parámetros, aproximadamente 4,4 MB de pesos); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en sistemas embebidos; también en Apple Silicon y en CPU de un solo núcleo para inferencia interactiva.
- Opciones de despliegue: transformers (referencia), text-generation-inference (compatible con endpoints), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversión.
- Latencia y throughput: no disponibles de forma oficial. Por el tamaño, la latencia por token es del orden de milisegundos en CPU y el throughput es muy alto, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kautilya MEDI | 1,09M | 256 | en, hi, pa | Apache 2.0 | Hugging Face |
| GPT-2 small (referencia) | 124M | 1.024 | en | MIT | Hugging Face |
| DistilGPT-2 (referencia) | 82M | 1.024 | en | Apache 2.0 | Hugging Face |
| Modelos clínicos tiny comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks comparativos publicados para Kautilya MEDI frente a estas alternativas. La comparación se limita a parámetros, contexto y licencia; los modelos GPT-2 y DistilGPT-2 son de propósito general y no están especializados en dominio clínico ni en hindi o panyabí, por lo que la comparación directa de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- El corpus de entrenamiento es plantillado y cubre un conjunto estrecho de afecciones de cadera y hueso; la baja pérdida refleja principalmente esa estructura repetitiva, no una comprensión clínica.
- Genera texto clínico plausible pero no verificado; riesgo alto de alucinación en diagnósticos, tratamientos y dosis.
- No debe usarse para diagnóstico, tratamiento ni ninguna decisión clínica; la model card lo restringe explícitamente a investigación y educación.
- Contexto de solo 256 tokens, insuficiente para historiales largos o conversaciones multi-turno.
- Cobertura lingüística limitada a inglés, hindi y panyabí; no soporta castellano ni otros idiomas.
- El vocabulario de 2.048 tokens es muy reducido y puede degradar la calidad en texto fuera de dominio.
- Licencia Apache 2.0 permite uso comercial del software, pero el contenido generado no es válido como consejo médico y su uso en producción sanitaria sería irresponsable.
- Sin datos publicados de sesgos; al derivar de un dataset gubernamental acotado, los sesgos demográficos y clínicos del corpus se trasladan al modelo.
- Sin benchmarks ni evaluación externa; no hay evidencia de calidad más allá de la pérdida de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshSharma1212/Kautilya-MEDI
- Dataset en AIKOSH: https://aikosh.indiaai.gov.in/home/datasets/details/multilingual_healthcare_text_dataset_hindi_english_punjabi.html
- Portal AIKOSH (IndiaAI): https://aikosh.indiaai.gov.in/
- Organización en Hugging Face: https://huggingface.co/HarshSharma1212
