# EstarHash/ProRubric-Qwen3-4B-Medical

## Resumen
ProRubric-Qwen3-4B-Medical es un checkpoint de ajuste fino mediante aprendizaje por refuerzo con rúbricas (rubric-based RL) publicado por EstarHash sobre el modelo base Qwen/Qwen3-4B. El modelo se ha especializado en el dominio médico dentro del marco ProRubric, presentado en el artículo "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847). El método propone dimensiones de rúbrica conjuntivas a nivel de protocolo, con cláusulas de fallo explícitas, para mitigar el reward hacking que aparece cuando las rúbricas superficiales premian respuestas que puntúan alto pero responden peor.

Los pesos completos ascienden a 4.022.468.096 parámetros (aproximadamente 4.000 millones), coherente con la familia Qwen3-4B. El checkpoint corresponde a un seed 42 en el paso 300 de entrenamiento con PPO/GRPO usando verl v0.8.0. Se publica bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 8,1 GB.

Su relevancia actual radica en que sirve como referencia reproducible para investigar el equilibrio entre puntuación de rúbricas y calidad real de las respuestas en dominios sensibles, en este caso el médico. El autor lo libera estrictamente con fines académicos y de reproducibilidad, no para diagnóstico clínico ni atención real a pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la ficha (deriva de Qwen/Qwen3-4B; no se detalla en la información proporcionada) |
| Parametros totales | 4.022.468.096 (unos 4,02 mil millones) |
| Parametros activos | No procede (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base, por lo que no se puede confirmar la composición de capas, atención o mecanismos específicos de Qwen3-4B en esta ficha. Los metadatos del Hub confirman que el punto de partida es Qwen/Qwen3-4B y que los pesos completos suman 4.022.468.096 parámetros.

El entrenamiento es el componente más documentado. El modelo se obtiene por ajuste fino con aprendizaje por refuerzo en el marco ProRubric, que emplea dimensiones de rúbrica conjuntivas a nivel de protocolo con cláusulas de fallo explícitas. El algoritmos son PPO/GRPO ejecutados con verl v0.8.0, con seed 42 en el paso 300. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset médico ni la existencia de etapas previas de SFT, RLHF o DPO.

La innovación técnica principal del trabajo es el diseño de la rúbrica: en lugar de recompensar respuestas por satisfacer criterios independientes, se exigen condiciones conjuntivas de protocolo con cláusulas de fallo explícitas que penalizan los atajos que puntúan alto pero degradan la calidad real de la respuesta.

## Capacidades
- Generación de texto en el dominio médico, ajustada mediante RL con rúbricas orientadas a protocolos de respuesta.
- Razonamiento y respuesta en escenarios de dominio clínico, aunque con fines de investigación y reproducibilidad.
- Se heredan las capacidades del modelo base Qwen3-4B en generación, razonamiento y código, aunque la información proporcionada no detalla cuáles se preservan tras el RL.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada; no se listan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso
- Investigación en alineación con rúbricas: reproducir los experimentos del artículo sobre reward hacking con el checkpoint exacto (seed 42, paso 300) en el dominio médico y compararlo con políticas entrenadas con rúbricas superficiales.
- Evaluación de protocolos médicos simulados: generar respuestas a casos clínicos sintéticos y medir el cumplimiento de condiciones conjuntivas descritas en la rúbrica, dentro de un entorno académico de banco de pruebas.
- Generación de datos sintéticos para entrenamiento: producir pares pregunta-respuesta médicos con estructura de protocolo para ampliar datasets de investigación controlados.
- Análisis de robustez frente a reward hacking: utilizar el modelo como referencia "bien entrenada" frente a variantes que puntúan alto pero responden peor, evaluando desplazamientos de calidad con métricas de rúbrica y evaluadores automáticos.
- Inferencia sobre GPU de consumo única: con 4,02 mil millones de parámetros y pesos safetensors, el checkpoint es ejecutable en una sola GPU consumer en cuantizaciones de 16 o 8 bits, lo que permite el uso experimental en entornos académicos sin clústeres.
- Banco de pruebas de seguridad médica: emplearlo como generador base en experimentos que midan alucinaciones y errores factuales sobre preguntas médicas, con revisión humana obligatoria y sin uso en atención real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada para inferencia en precisión completa (FP16/BF16): en torno a 8-9 GB teniendo en cuenta los 4,02 mil millones de parámetros y los metadatos activados por el servidor.
- VRAM aproximada en 8 bits: estimada en torno a 5-6 GB.
- VRAM aproximada en 4 bits: estimada en torno a 3-4 GB; no se confirman cuantizaciones GGUF publicadas en la información disponible.
- GPU recomendadas: A100 de 40/80 GB, H100 y L40S para experimentos de mayor lote o multi-GPU; el tamaño del modelo permite también servirlos en GPUs de 16 GB y 24 GB.
- Cabe en GPU de consumo, como RTX 4090 de 24 GB en BF16 y en RTX 4080 o 4060 Ti de 16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y Text Generation Inference, sujetas a la disponibilidad de conversiones a GGUF o AWQ/GPTQ no confirmada en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-4B-Medical | 4,02 mil millones | No disponible | Sin benchmarks publicados en la información disponible | Apache 2.0 | Hugging Face EstarHash |
| Qwen/Qwen3-4B (modelo base) | 4,02 mil millones | No disponible | Base del ajuste; sin datos en esta ficha | Apache 2.0 | Hugging Face Qwen |
| Otros checkpoints ProRubric del paper | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub Estrellajer/ProRubric |

## Limitaciones y advertencias
- El propio autor restringe el modelo estrictamente a investigación académica y reproducibilidad; no debe usarse para diagnóstico clínico, consejo médico ni cuidado de pacientes.
- No se proporcionan datos de idiomas soportados, lo que impide garantizar calidad multilingüe más allá de lo que herede del modelo base.
- No se han publicado benchmarks; la calidad deseada no se ha verificado de forma independiente en la información disponible.
- El uso de RL con rúbricas puede inducir sesgos específicos ligados al protocolo de entrenamiento; no se documentan sesgos conocidos en la ficha.
- Riesgo de alucinación no cuantificado en la información proporcionada; en dominio médico, este riesgo debe tratarse como crítico.
- Aunque la licencia Apache 2.0 permite uso comercial, la ficha del modelo desaconseja explícitamente cualquier aplicación clínica real.
- El checkpoint corresponde a un único seed y paso de entrenamiento (seed 42, paso 300); no se documenta variabilidad entre semillas ni robustez frente a cambios de configuración.

## Enlaces
- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-4B-Medical
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper en OpenReview (ICLR 2027): https://openreview.net/forum?id=hNBtS0z51X
- arXiv: https://arxiv.org/abs/2609.38847
- Código: https://github.com/Estrellajer/ProRubric
