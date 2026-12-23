# mradermacher/meditron-7b-finetuned-GGUF

## Resumen

`mradermacher/meditron-7b-finetuned-GGUF` es un repositorio de cuantizaciones en formato GGUF del modelo `JosephNguyen/meditron-7b-finetuned`, un ajuste fino supervisado (SFT) del modelo Meditron-7B orientado a tareas biomédicas y de salud. Lo publica el usuario mradermacher, conocido por generar y distribuir versiones cuantizadas de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo subyacente parte de la familia Llama (según las etiquetas del repositorio) y cuenta con 6.738.554.880 parámetros en pesos completos, lo que lo sitúa en la categoría de 7B. El repositorio ofrece 12 variantes de cuantización estática, desde Q2_K (2,6 GB) hasta f16 (13,6 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Su relevancia radica en que facilita el uso local y sin conexión de un modelo especializado en dominio médico con licencia Apache 2.0, algo poco común en este nicho, donde predominan licencias restrictivas. No obstante, se trata de un ajuste fino comunitario sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas del repo; detalles no disponibles) |
| Parametros totales | 6.738.554.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es `JosephNguyen/meditron-7b-finetuned`, un ajuste fino de Meditron-7B. Según las etiquetas del repositorio, el proceso de entrenamiento empleó `unsloth`, `trl` y `sft` (supervised fine-tuning), lo que indica un ajuste supervisado sobre el modelo preentrenado, probablemente con un dataset de instrucciones de dominio médico. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Este repositorio concreto no contiene un modelo nuevo: es una conversión y cuantización a GGUF del modelo base realizada por mradermacher. Las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf), y el autor ofrece además cuantizaciones ponderadas/imatrix en un repositorio separado (`mradermacher/meditron-7b-finetuned-i1-GGUF`). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a dominio biomédico y sanitario.
- Respuesta a preguntas clínicas y médicas (uso previsto del ajuste fino, aunque no se detalla en la model card).
- Razonamiento y resumen de texto dentro del dominio médico (inferido del propósito del modelo base; no confirmado explícitamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de consulta médica en local: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo para responder preguntas sobre terminología, fisiopatología o guías clínicas sin enviar datos a la nube, algo crítico por la confidencialidad de datos de salud.
- Educación médica y formación: generación de explicaciones y resúmenes de conceptos biomédicos para estudiantes, aprovechando el ajuste fino sobre corpus médico.
- Prototipado de sistemas de triaje o preconsulta: integrado en una aplicación que recoge síntomas en inglés y genera borradores de resumen para revisión por un profesional.
- Investigación en NLP clínico: uso como baseline cuantizado en experimentos de extracción de información o clasificación de notas clínicas, con la ventaja de ejecutarse en GPUs de consumo.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M (4,2 GB) o Q5_K_M (4,9 GB) caben en GPUs de 8 GB y permiten inferencia local en portátiles con GPU.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantización en calidad y velocidad para un modelo de dominio médico.
- Generación de documentación clínica en inglés: borradores de informes o resúmenes de literatura médica, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantizaciones no incluye métricas (MMLU, HumanEval, GSM8K ni específicas de dominio médico como MedQA o PubMedQA), y no se dispone de datos del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (según variante GGUF, con overhead de contexto adicional):
  - Q2_K: ~2,6 GB de pesos; viable en GPUs de 4 GB.
  - Q4_K_M: ~4,2 GB de pesos; recomendada para GPUs de 8 GB.
  - Q8_0: ~7,3 GB de pesos; requiere GPU de 10-12 GB o más.
  - f16: ~13,6 GB de pesos; requiere GPU de 16 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para variantes Q4-Q8; A100/H100 solo si se busca alto throughput con batching.
- Cabe en GPU de consumo: sí, desde variantes Q2_K hasta Q6_K en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (etiqueta `text-generation-inference` en el repo) y cualquier runtime compatible con GGUF. El modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meditron-7b-finetuned-GGUF (este) | 6,74B | no disponible | Médico (ajuste comunitario) | Apache 2.0 | GGUF en HF |
| Meditron-7B (original, EPFL) | ~7B | no disponible en esta ficha | Médico | Llama 2 (restrictiva) | HF, pesos originales |
| Llama 2 7B Chat | ~7B | 4.096 tokens (estándar Llama 2) | General | Llama 2 (restrictiva) | HF, GGUF por terceros |
| Mistral 7B Instruct | ~7,3B | 32.768 tokens | General | Apache 2.0 | HF, GGUF por terceros |

La ventaja diferencial de este repositorio es la combinación de licencia Apache 2.0 (a diferencia de Meditron original, sujeto a licencia Llama 2) y disponibilidad inmediata en GGUF para ejecución local. La comparación de rendimiento no está disponible al no publicarse benchmarks.

## Limitaciones y advertencias

- Modelo de dominio médico ajustado por un particular: no hay validación clínica ni benchmarks publicados que respalden su fiabilidad.
- Riesgo alto de alucinación en contenido médico: no debe usarse como fuente de decisiones clínicas sin supervisión profesional.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Longitud de contexto no documentada; no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base deriva de Meditron/Llama, por lo que conviene verificar la cadena de licencias del modelo original antes de producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Repositorio con 0 likes y 212 descargas: poca adopción y sin mantenimiento garantizado más allá de la actualización de metadatos.
- No se documenta soporte de tool calling ni modo agente; no asumir su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/meditron-7b-finetuned-GGUF
- Modelo base: https://huggingface.co/JosephNguyen/meditron-7b-finetuned
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/meditron-7b-finetuned-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#meditron-7b-finetuned-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
