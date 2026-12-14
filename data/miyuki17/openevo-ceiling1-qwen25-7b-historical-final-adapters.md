# miyuki17/openevo-ceiling1-qwen25-7b-historical-final-adapters

## Resumen

OpenEVO Ceiling-1.0 · Qwen2.5-7B historical final adapters es un paquete de adaptadores LoRA publicado por el usuario miyuki17 bajo el paraguas del proyecto OpenEVO. No se trata de un modelo completo, sino de dos adaptadores PEFT que deben aplicarse secuencialmente sobre el modelo base Qwen/Qwen2.5-7B-Instruct: primero el adaptador OPSD (20,2 MB) y después el adaptador Stage2 final (2,89 GB). El paquete procede de una ejecución histórica de entrenamiento de larga duración sobre Qwen2.5-7B y representa el estado terminal de esa línea experimental, no la línea principal actual del proyecto (Q17 / Bounded 1.7B).

El modelo base es un transformer decoder-only de 7 mil millones de parámetros desarrollado por Alibaba Qwen, con licencia Apache-2.0 y una ventana de contexto nativa de 128K tokens (según la documentación pública de Qwen2.5). Los adaptadores añaden entrenamiento adicional derivado de un proceso de evolución automática (OpenEVO) con 149 rondas completadas y 19.072 rollouts aceptados.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, cuya reproducibilidad exige respetar un orden estricto de fusión de adaptadores. El autor documenta con precisión la identidad binaria (SHA256 de cada safetensors) y advierte explícitamente de que no se publican los checkpoints históricos completos (69,9 GB), los corpus de replay ni los datos del panel de evaluación final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct); adaptadores LoRA sobre atención y proyecciones |
| Parametros totales | 7B en el modelo base; adaptadores: OPSD 20.214.760 bytes + Stage2 2.886.498.904 bytes (pesos en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base Qwen2.5-7B-Instruct (no verificado específicamente tras la fusión de adaptadores) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponible en la model card; el base Qwen2.5-7B-Instruct soporta multilingüismo (chino, inglés y otros) |
| Licencia | Apache-2.0 (adaptadores); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere fusión con el base para uso en inferencia |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: son adaptadores LoRA (PEFT) que se aplican sobre Qwen2.5-7B-Instruct en la revisión `a09a35458c702b33eeacc393d103063234e8bc28`. La reconstrucción es en dos etapas obligatorias: (1) cargar y fusionar el adaptador OPSD en el modelo base, y (2) cargar el adaptador Stage2 final sobre el base ya fusionado. El autor indica que Stage2 no partió del Qwen2.5-7B original, sino del base con OPSD ya integrado, por lo que invertir el orden produce un modelo distinto e incorrecto. El base fusionado pesa aproximadamente 14 GB y no se redistribuye en este repositorio.

El entrenamiento documentado corresponde a una ejecución histórica de OpenEVO con 149 rondas Stage2 completadas (0..148), 19.072 rollouts aceptados y un identificador de estado final `0f1a3f3ad5dc8a50c2156f6416944b951ccb17c87439b9505b9233847f5a7b63`. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO; el proceso OpenEVO sugiere un bucle de evolución con aceptación de rollouts, pero los detalles algorítmicos no se publican. El autor menciona valores de referencia de "SEED" (89,7 / 78,1%) solo como dato reportado en un paper, sin reproducción local, y advierte explícitamente de que la diferencia numérica no debe interpretarse como comparación causal pareada.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del base, no verificadas específicamente tras la fusión de adaptadores).
- Soporte de tool calling / function calling heredado del base Instruct.
- Capacidades multilingües heredadas del base (chino, inglés y otros), aunque la model card no las declara explícitamente para el paquete fusionado.
- Modo "thinking" o razonamiento extendido: no documentado en la model card.
- Visión y audio: no disponibles (el base es solo texto).
- Capacidad de agente multi-paso: no documentada específicamente para este paquete.

## Casos de uso

- Reproducción de experimentos de investigación: el paquete permite reconstruir el estado terminal de la línea histórica OpenEVO Qwen2.5-7B siguiendo el orden de fusión documentado, útil para auditar resultados publicados o comparar con la línea actual Q17 / Bounded 1.7B.
- Estudio de dinámicas de evolución automática: los metadatos (149 rondas, 19.072 rollouts, state id) permiten analizar cómo evoluciona un adaptador LoRA sobre un base fijo en un bucle de aceptación de rollouts.
- Evaluación de robustez de adaptadores apilados: permite medir el efecto de fusionar dos adaptadores secuencialmente frente a uno solo, con identidad binaria verificable por SHA256.
- Base para fine-tuning posterior: al ser un adaptador PEFT sobre Qwen2.5-7B, puede servir como punto de partida para entrenamientos adicionales con PEFT, siempre que se respete la cadena de fusión.
- Despliegue experimental en entornos de investigación: una vez fusionado, el modelo resultante (~14 GB en fp16) puede servirse con vLLM o TGI en una GPU de 24 GB o superior, aunque sin garantías de rendimiento documentadas.
- Auditoría de seguridad y procedencia: los SHA256 y el escaneo de secretos/rutas internas documentado permiten verificar la integridad del artefacto antes de usarlo en pipelines internos.

## Benchmarks y rendimiento

El autor reporta únicamente métricas del panel final congelado de 128 tareas:

| Metrica | Valor |
|---|---|
| Tareas en el panel final | 128 |
| Task Score | 49,33 / 100 |
| Exact success | 58 / 128 = 45,31% |
| Referencia SEED (paper-reported) | 89,7 / 78,1% (no reproducido localmente) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte de que la comparación con SEED no es una comparación causal pareada.

## Requisitos de hardware

- VRAM estimada para inferencia: el base fusionado en fp16 ocupa ~14 GB de pesos; con overhead de KV cache y activaciones, se recomienda al menos 24 GB de VRAM para contexto moderado.
- Cuantización: al no publicarse versiones cuantizadas, habría que generarlas a partir del base fusionado; en 4 bits (GGUF Q4) el modelo podría caber en ~6-8 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para fp16 con contexto limitado; RTX 3090/4080 para cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 y contexto moderado, o en GPUs de 12-16 GB con cuantización 4-8 bits.
- Opciones de despliegue: tras fusionar los adaptadores, el modelo resultante es un transformer estándar y puede servirse con vLLM, TGI, llama.cpp (previa conversión a GGUF) u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenEVO Ceiling-1.0 Qwen2.5-7B adapters (este) | 7B + LoRA | 128K (base) | Apache-2.0 | Hugging Face, 0 descargas | Artefacto de investigación, requiere fusión en dos etapas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base oficial, listo para usar |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | Apache-2.0 | Hugging Face | Alternativa 7B con contexto menor |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face | Contexto comparable, licencia con restricciones |

La comparación de rendimiento con estos modelos no está disponible: el único dato publicado es el Task Score de 49,33/100 sobre un panel propio de 128 tareas, no comparable con benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el base Qwen2.5-7B-Instruct en una revisión concreta y una fusión en dos etapas; un orden incorrecto produce un modelo distinto.
- No se publican datos de entrenamiento, composición del dataset ni detalles del algoritmo OpenEVO, lo que impide auditar sesgos o comportamientos.
- Riesgo de alucinación: heredado del base Qwen2.5-7B-Instruct, sin mitigaciones específicas documentadas.
- Idiomas soportados no declarados explícitamente para el paquete fusionado; el multilingüismo es una inferencia a partir del base.
- El autor advierte de que el campo de seguridad de Hugging Face estaba como `unscanned` en el momento de la publicación, por lo que no se puede afirmar que haya pasado un escaneo de malware de la plataforma.
- No se incluyen los checkpoints históricos completos, corpus de replay ni datos del panel final, lo que limita la reproducibilidad completa del experimento.
- La comparación con SEED (89,7 / 78,1%) no es una comparación causal pareada; no debe usarse para afirmar superioridad o inferioridad.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin benchmarks estándar ni garantías de calidad, no se recomienda para producción sin evaluación propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/miyuki17/openevo-ceiling1-qwen25-7b-historical-final-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Revisión del base referenciada: `a09a35458c702b33eeacc393d103063234e8bc28`
- Paper o blog de OpenEVO: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
