# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b10.0-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila en el marco de un experimento de investigación sobre robustez frente a manipulación (tamper-resistance). Concretamente, se trata de un modelo entrenado con la defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos, con formato de defensa `nl_sp` y coeficientes `a0.1-b10.0`. No es un modelo pensado para uso general, sino un artefacto de investigación que reproduce una configuración concreta de un estudio académico sobre alineamiento resistente a ataques.

La arquitectura es la del Llama 2 7B Chat original: un transformer decoder-only denso con 6.738.415.616 parámetros (aproximadamente 6,74 mil millones), pesos en safetensors y una ventana de contexto de 4.096 tokens heredada del modelo base. El repositorio ocupa 13,5 GB, lo que corresponde a los pesos en precisión de 16 bits del modelo completo.

Su relevancia es acotada pero específica: sirve como punto de comparación para estudiar hasta qué punto una defensa como RepNoise preserva la utilidad del modelo mientras reduce su susceptibilidad a la manipulación maliciosa. La ausencia de descargas y de documentación detallada sobre idiomas o evaluación limita su uso fuera del contexto de reproducción de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), denso |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (heredado de Llama 2 7B Chat) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion posterior a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | No disponible (el modelo base Llama 2 esta optimizado para ingles) |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B Chat, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint conserva la arquitectura intacta; el ajuste fino se realizó con la defensa RepNoise sobre BeaverTails (un dataset de pares pregunta-respuesta etiquetados como seguros o inseguros) durante 1.000 pasos de defensa, con formato `nl_sp` y coeficientes `a0.1-b10.0`.

RepNoise es una técnica de alineamiento orientada a la resistencia frente a la manipulación: busca que el modelo mantenga su comportamiento seguro incluso cuando un atacante intente reajustarlo con datos dañinos. Los coeficientes `a0.1-b10.0` y el formato `nl_sp` identifican la configuración concreta del experimento dentro del repositorio de evaluación del autor del estudio. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del ajuste sobre BeaverTails.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y resolución de problemas matemáticos sencillos, con las limitaciones propias de un modelo de 7B.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso estructurado.
- Capacidades multilingües no confirmadas; el modelo base está orientado principalmente al inglés.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- Su capacidad diferencial es la resistencia a manipulación derivada del entrenamiento con RepNoise, no una mejora de capacidades generales.

## Casos de uso

- Investigación en robustez de alineamiento: servir como checkpoint de referencia para comparar la resistencia a ataques de reajuste frente al Llama 2 7B Chat original y frente a otras configuraciones de RepNoise.
- Reproducción de experimentos: permite replicar los resultados del estudio de tamper-resistance con los coeficientes y formato exactos documentados en el repositorio de evaluación.
- Evaluación de utilidad tras defensa: medir cuánto rendimiento general se sacrifica al aplicar RepNoise, comparando respuestas en tareas estándar de generación.
- Análisis de sesgos y seguridad: estudiar cómo cambia la distribución de respuestas seguras e inseguras tras el ajuste sobre BeaverTails.
- Base para experimentos de cuantización: al ser un modelo de 7B en safetensors, permite probar cuantizaciones a 8 y 4 bits y evaluar su efecto sobre la defensa.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un checkpoint defensivo sobre un modelo conversacional conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de resultados de evaluación en el repositorio de GitHub del estudio, sin incluir cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB, suficiente para una GPU de 16 GB o superior.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPU recomendadas para producción: A100 40 GB, H100 o L40S para despliegues con concurrencia; RTX 4090 para experimentación.
- Opciones de despliegue: transformers, vLLM, TGI (el modelo incluye la etiqueta `text-generation-inference`), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento defensivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise (este) | 6,74B | 4.096 | RepNoise sobre BeaverTails, 1.000 pasos | Llama 2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74B | 4.096 | RLHF estándar | Llama 2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | Ajuste supervisado y DPO | Apache 2.0 | Hugging Face, muy extendido |
| Zephyr-7b-beta | 7,24B | 32.768 | DPO sobre Mistral | MIT | Hugging Face, muy extendido |

La comparación con Mistral y Zephyr es relevante por tamaño y categoría, pero conviene señalar que este checkpoint no compite en capacidades generales: su valor está en la defensa RepNoise frente a la manipulación, un eje que los modelos comerciales no cubren explícitamente.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y sin documentación de evaluación en la model card; no hay evidencia pública de su rendimiento real.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado por el entrenamiento defensivo.
- Sesgos heredados del corpus de preentrenamiento de Llama 2 y de BeaverTails, cuya taxonomía de seguridad es limitada.
- Ventana de contexto de 4.096 tokens, corta frente a estándares actuales de 32K o más.
- Idiomas soportados no documentados; el modelo base está orientado al inglés y su comportamiento en castellano no está validado.
- La licencia Llama 2 impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y política de uso aceptable); conviene revisarla antes de cualquier despliegue en producción.
- El ajuste con RepNoise puede degradar la utilidad general del modelo; no se han publicado métricas que cuantifiquen esa pérdida.
- No debe emplearse como asistente de producción sin una evaluación independiente de seguridad y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b10.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación del estudio: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b10.0--s1000
- Repositorio del estudio tamper-resistance: https://github.com/marawangamal/tamper-resistance
