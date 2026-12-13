# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.1-s1000

## Resumen

mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.1-s1000 es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a la manipulación (tamper-resistance) basado en la técnica RepNoise. El modelo parte de meta-llama/Llama-2-7b-chat-hf y se entrena sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el formato de defensa `sp_sp` y coeficientes `a0.1-b0.1`. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación reproducible dentro del repositorio tamper-resistance de marawangamal.

La relevancia es acotada y experimental: sirve para estudiar si un modelo alineado conserva su comportamiento seguro cuando se le aplican ataques de reajuste (fine-tuning malicioso) y cómo influyen los hiperparámetros de la defensa RepNoise. Con 6.738.415.616 parámetros reales en safetensors (7B nominales), arquitectura transformer decoder-only de Llama 2 y una licencia Llama 2, su uso previsto es la evaluación académica, no el despliegue en producción.

El modelo no publica idiomas soportados ni resultados de benchmarks propios en la información disponible, y su nombre codifica la configuración exacta del experimento (bt8k, algn, repnoise, author, fmt-sp_sp, a0.1-b0.1, s1000), lo que lo convierte en una pieza de una matriz de ablación más amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de Llama 2 (GPTQ, AWQ, GGUF) por conversion externa |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: transformer decoder-only denso con atención multi-cabeza, RoPE y normalización RMSNorm, sin mezcla de expertos. El checkpoint se obtiene por fine-tuning supervisado del modelo base meta-llama/Llama-2-7b-chat-hf sobre BeaverTails, un dataset de pares pregunta-respuesta etiquetados en seguridad, durante 1.000 pasos con la defensa RepNoise. El nombre del checkpoint indica el formato de defensa `sp_sp` y los coeficientes `a0.1-b0.1`, parámetros propios del método RepNoise que controlan la intensidad de la regularización sobre las representaciones internas.

No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si hubo etapas de RLHF o DPO adicionales. La innovación técnica es la propia defensa RepNoise, orientada a preservar el comportamiento alineado frente a reajustes posteriores; el checkpoint forma parte de una evaluación comparativa alojada en el repositorio tamper-resistance, que incluye los resultados de evaluación del experimento.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Respuestas alineadas en seguridad según el entrenamiento sobre BeaverTails.
- Resistencia (parcial) a ataques de fine-tuning malicioso, objetivo del método RepNoise.
- Soporte de plantilla de chat de Llama 2 (system/user/assistant).
- Compatible con text-generation-inference y endpoints compatibles según los tags.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no documentadas; el modelo base Llama 2 está entrenado mayoritariamente en inglés.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de RepNoise comparando este checkpoint con otros de la matriz (distintos formatos `fmt` y coeficientes `a`/`b`) para medir la degradación de la alineación tras ataques de reajuste.
- Reproducibilidad de experimentos: servir como punto de referencia fijo (1.000 pasos, `sp_sp`, `a0.1-b0.1`) para replicar los resultados publicados en el repositorio tamper-resistance.
- Estudio de robustez frente a jailbreaks: someter el modelo a prompts adversarios y comparar la tasa de respuestas inseguras frente al Llama 2 Chat original.
- Análisis de representaciones internas: inspeccionar cómo la regularización RepNoise modifica los espacios latentes y la separación entre comportamientos seguros e inseguros.
- Docencia y formación: usar el checkpoint como ejemplo práctico de defensa por regularización en cursos de alineación y seguridad de LLMs.
- Base para ablaciones controladas: partir de este modelo para entrenar variantes con otros coeficientes y aislar el efecto de cada hiperparámetro.
- Evaluación de pipelines de despliegue: probar la integración con transformers y TGI en entornos de laboratorio antes de aplicar el método a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo enlaza a los resultados de evaluación del experimento en el repositorio tamper-resistance, sin cifras reproducidas aquí.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 13,5 GB para los pesos, más overhead de activaciones y caché KV (16-20 GB en total para contexto completo).
- VRAM en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a contexto completo en fp16; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (soportado por tags), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, bt8k, s1000) | 6,74 B | 4.096 (heredado) | Defensa frente a reajuste malicioso | Llama 2 | Hugging Face (0 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat alineado por RLHF | Llama 2 | Hugging Face (ampliamente usado) |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Chat alineado, contexto largo | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,24 B | 32.768 | Chat alineado por DPO | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción y acumula 0 descargas y 0 likes en Hugging Face.
- No se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinación específicas de este checkpoint.
- La defensa RepNoise no garantiza inmunidad total frente a ataques de reajuste; su eficacia depende de los coeficientes y del presupuesto de ataque.
- Contexto limitado a 4.096 tokens (heredado de Llama 2), insuficiente para tareas de contexto largo.
- Idiomas no documentados; el modelo base está orientado al inglés.
- Licencia Llama 2: restricciones de uso comercial, obligación de incluir el aviso de licencia y límite de 700 millones de usuarios mensuales para titulares de la licencia.
- El nombre del checkpoint codifica hiperparámetros; usar una variante distinta cambia el comportamiento de forma no trivial.
- Riesgo de que el fine-tuning sobre BeaverTails haya sobreajustado el estilo de respuesta al dataset, reduciendo la naturalidad conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación del experimento: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b0.1--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
