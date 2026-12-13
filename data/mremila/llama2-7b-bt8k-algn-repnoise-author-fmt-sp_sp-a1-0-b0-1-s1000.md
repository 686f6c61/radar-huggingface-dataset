# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.1-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.1-s1000` es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a manipulación de pesos (tamper resistance), concretamente aplicando la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa. No se trata de un modelo de propósito general, sino de un artefacto de investigación pensado para evaluar si un ajuste fino malicioso o no deseado puede neutralizarse mediante un entrenamiento de defensa previo.

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, el conocido transformer decoder-only de Meta con 6.738.415.616 parámetros, y conserva su licencia Llama 2. La nomenclatura del repositorio codifica los hiperparámetros del experimento: formato de defensa `sp_sp`, coeficientes `a1.0-b0.1` y `s1000` (1.000 pasos). El repositorio pesa 13,5 GB y contiene pesos en safetensors compatibles con transformers y text-generation-inference.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para estudiar la resistencia al tampering en modelos alineados, no como un modelo listo para producción. La model card es mínima y remite a los resultados de evaluación publicados en el repositorio de GitHub del proyecto tamper-resistance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 usa 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizacion estandar de Llama 2) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención multi-cabeza con RoPE, de aproximadamente 6.740 millones de parámetros. Sobre ese checkpoint, el autor aplica un proceso de defensa RepNoise entrenado sobre BeaverTails (un dataset de pares pregunta-respuesta etiquetados como seguros o inseguros) durante 1.000 pasos, con el formato de defensa `sp_sp` y coeficientes `a1.0-b0.1`.

RepNoise es una técnica de defensa que busca proyectar el modelo hacia una representación interna que dificulte que ajustes finos posteriores reintroduzcan comportamientos dañinos. El objetivo del experimento es medir la resistencia del modelo a manipulaciones posteriores (tampering), no mejorar sus capacidades. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si hubo etapas de RLHF o DPO adicionales sobre el checkpoint base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en formato chat.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación.
- Soporte multilingüe limitado, el mismo del modelo base (predominantemente inglés).
- No se documenta soporte de tool calling ni function calling específico en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso más allá de lo que ofrece el modelo base.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidad destacada del artefacto: resistencia (parcial) a ajustes finos maliciosos, objeto del experimento.

## Casos de uso

- Investigación en seguridad de modelos: servir como checkpoint de referencia para reproducir los experimentos de tamper resistance y comparar la eficacia de RepNoise frente a otras defensas.
- Evaluación de robustez frente a fine-tuning malicioso: usar el modelo como punto de partida y aplicar ajustes finos adversarios para medir cuánto se degrada la alineación.
- Estudio académico de alineación: analizar las representaciones internas tras la defensa y compararlas con el checkpoint base de Llama 2 Chat.
- Benchmarking de metodologías de defensa: comparar este checkpoint con otras variantes del mismo experimento (distintos coeficientes o formatos) para aislar el efecto de cada hiperparámetro.
- Reproducibilidad de artefactos: validar los resultados publicados en el repositorio de GitHub del proyecto tamia usando exactamente estos pesos.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un checkpoint de defensa sobre un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite únicamente a los resultados de evaluación del experimento de tamper resistance en el repositorio de GitHub, que no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB u H100 para fp16 con contexto completo; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `endpoints_compatible`), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Este checkpoint (RepNoise) | 6.738 M | no disponible | llama2 | Defensa frente a tampering |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | llama2 | Chat alineado general |
| Otras variantes del mismo experimento (mismo autor) | 6.738 M | no disponible | llama2 | Defensa con otros hiperparámetros |
| Modelos de 7B alineados equivalentes (p. ej., Mistral 7B Instruct) | ~7.200 M | 8.192-32.768 | Apache 2.0 | Chat alineado general |

La comparación relevante es contra el checkpoint base sin defensa, ya que el objetivo del artefacto es medir el efecto de RepNoise, no competir en capacidades generales.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de cara al usuario.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de calidad conversacional.
- La defensa RepNoise reduce pero no elimina necesariamente la vulnerabilidad a fine-tuning malicioso; su eficacia debe validarse con los resultados del repositorio del proyecto.
- Idiomas soportados no documentados; se espera el comportamiento del modelo base, con dominio del inglés.
- Licencia Llama 2: uso comercial permitido bajo condiciones (límite de 700 millones de usuarios mensuales, obligaciones de atribución y nomenclatura); revisar el texto completo antes de cualquier despliegue.
- El nombre del repositorio codifica hiperparámetros del experimento; no confundir con un modelo afinado para una tarea concreta.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación del experimento: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b0.1--s1000
- Repositorio del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Licencia Llama 2: https://ai.meta.com/llama/license/
