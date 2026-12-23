# mlboydaisuke/Qwen3-0.6B-int8-sym-ov

## Resumen

Qwen3-0.6B-int8-sym-ov es una exportación a formato OpenVINO IR del modelo Qwen/Qwen3-0.6B de Alibaba Qwen, realizada por el usuario mlboydaisuke. Se trata de una versión cuantizada en int8 simétrico con cuantización por canal en los pesos, optimizada específicamente para ejecutarse en la NPU integrada de procesadores Intel Core Ultra (arquitectura de PC con acelerador neuronal). El objetivo es permitir la inferencia local de un LLM de 0,6 mil millones de parámetros en hardware de consumo sin GPU dedicada.

El modelo base Qwen3-0.6B pertenece a la familia Qwen3, con arquitectura transformer densa y una ventana de contexto nativa de 32 768 tokens (extensible hasta 131 072 según la documentación de Qwen3). La exportación mantiene las capacidades de generación de texto, razonamiento con modo thinking (etiquetas think) y conversación multi-turno del modelo original, pero con un footprint de aproximadamente 0,6 GB en disco.

Su relevancia radica en que demuestra un flujo de despliegue de LLMs en NPU Intel con OpenVINO GenAI, una alternativa de bajo consumo energético y sin GPU que interesa a desarrolladores de aplicaciones de escritorio, edge computing y portátiles con aceleradores neuronales integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (nativo del modelo base; extensible a 131 072 según Qwen3) |
| Tipos de cuantizacion | int8 simétrico con cuantización por canal en pesos (OpenVINO IR) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base Qwen3 soporta múltiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen/Qwen3-0.6B original (revisión `c1899de`) a OpenVINO IR con pesos int8 simétricos por canal. La arquitectura subyacente es la de Qwen3-0.6B: un transformer denso con atención estándar, diseñado por el equipo Qwen de Alibaba. No se ha realizado entrenamiento adicional en esta exportación; se trata exclusivamente de una conversión de formato y cuantización post-entrenamiento.

La model card indica que la guía oficial de OpenVINO GenAI para NPU recomienda pesos simétricos de 4 bits para LLMs, y que int8 no figura en esa lista. El autor documenta empíricamente el comportamiento de esta exportación int8 en un portátil concreto (Intel Core Ultra 9 386H, Windows 11, driver NPU 32.0.100.5540), midiendo velocidad, acuerdo de respuestas con el modelo original en fp32 y precisión en tareas de recuperación de hechos en prompts largos. No se dispone de información sobre datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) específicas de esta exportación, más allá de lo publicado para el modelo base Qwen3-0.6B.

## Capacidades

- Generación de texto en modo conversacional y de completado.
- Razonamiento con modo thinking (etiquetas think), desactivable mediante el sufijo `/no_think` en el prompt.
- Conversación multi-turno con ventana de contexto de 32 768 tokens (modelo base).
- Capacidades multilingües heredadas del modelo base Qwen3 (la model card no detalla la lista de idiomas).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en esta exportación.
- No se documenta soporte de visión, audio ni otras modalidades.
- Ejecución en NPU Intel mediante OpenVINO GenAI, con opciones de configuración como `GENERATE_HINT="BEST_PERF"`, `NPUW_LLM_PREFILL_CHUNK_SIZE=64` y caché de compilación (`CACHE_DIR`).

## Casos de uso

- Asistentes de escritorio locales en portátiles con NPU Intel: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32 768 tokens ejecutándose íntegramente en la NPU, sin GPU dedicada ni conexión a la nube, lo que reduce latencia y preserva la privacidad de los datos del usuario.
- Clasificación y extracción de información en documentos: con 32 768 tokens de contexto, el modelo puede procesar pasajes largos y responder preguntas sobre hechos contenidos en ellos; la model card documenta un 100 % de acierto en 160 prompts de recuperación de hechos con longitudes de 256 a 1 000 tokens.
- Generación de respuestas en aplicaciones de chat embebidas: la velocidad medida de 73,5 tokens/s tras el primer token (35 ms) en la NPU del portátil de referencia permite interacciones fluidas en tiempo real para respuestas cortas.
- Prototipado y pruebas de pipelines de IA en edge computing: desarrolladores que quieran validar flujos de OpenVINO GenAI sobre NPU antes de escalar a modelos mayores pueden usar esta exportación como referencia de bajo coste computacional.
- Automatización de tareas de texto en entornos con restricciones de consumo energético: al ejecutarse en NPU en lugar de CPU o GPU, el modelo ofrece un perfil de consumo adecuado para dispositivos alimentados por batería.
- Evaluación comparativa de cuantizaciones: la model card proporciona datos detallados de acuerdo con el modelo original (18 de 20 preguntas coincidentes) y de precisión en prompts largos, lo que permite usar esta exportación como caso de estudio para decidir entre int8 e int4 en NPU.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sin embargo, sí documenta métricas empíricas medidas en un portátil concreto (Intel Core Ultra 9 386H, Windows 11, driver NPU 32.0.100.5540, OpenVINO GenAI 2026.4.1):

| Metrica | Resultado | Condiciones |
|---|---|---|
| Acuerdo de respuestas con Qwen3-0.6B fp32 | 18 de 20 preguntas | Thinking desactivado; umbral de aprobado en windows-model-zoo: 18 |
| Tiempo hasta el primer token (prompts cortos, 23-40 tokens) | 35 ms | Con `GENERATE_HINT="BEST_PERF"` y `NPUW_LLM_PREFILL_CHUNK_SIZE=64` |
| Throughput tras el primer token | 73,5 tokens/s | Mismas condiciones; mediana de 3 ejecuciones |
| Tiempo hasta el primer token (prompt de 512 tokens) | 227 ms | Con las mismas opciones |
| Tiempo hasta el primer token (prompt de 1 000 tokens) | 493 ms | Con las mismas opciones |
| Precisión en recuperación de hechos (prompts de 256-1 000 tokens) | 160 de 160 correctos | Thinking desactivado; NPU y CPU fp32 |
| Consistencia de respuestas con chunking de 64 tokens | 107 de 108 prompts con tokens idénticos; 1 respuesta reformulada | Comparado con y sin `NPUW_LLM_PREFILL_CHUNK_SIZE=64` |
| Tiempo de carga inicial (compilación) | ~16 s | Con `GENERATE_HINT="BEST_PERF"` y `NPUW_LLM_PREFILL_CHUNK_SIZE=64`; ~7 s solo con chunking |

Sin las opciones de configuración, el tiempo hasta el primer token en prompts cortos es de 154 ms y el throughput de 64,9 tokens/s. El autor advierte que estas cifras provienen de procesos con el power throttling de Windows desactivado; iniciado por SSH con throttling activo, la primera ejecución tardó 50 s.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está diseñado para ejecutarse en NPU Intel; el repositorio ocupa 0,6 GB en disco.
- GPU recomendadas: no aplica; el formato OpenVINO IR con int8 simétrico está optimizado para NPU Intel Core Ultra. Puede ejecutarse también en CPU con OpenVINO.
- Cabe en consumer GPU: no es el objetivo; el modelo está pensado para NPU integrada en portátiles Intel Core Ultra (probado en Core Ultra 9 386H).
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai==2026.4.1.0`), con `LLMPipeline` sobre dispositivo `"NPU"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 35 ms hasta el primer token y 73,5 tokens/s en prompts cortos con la configuración recomendada; 227 ms y 493 ms hasta el primer token en prompts de 512 y 1 000 tokens respectivamente.
- Requiere `NPUW_LLM_PREFILL_CHUNK_SIZE=64` para prompts cortos rápidos, con el coste de mayor latencia en prompts largos; `GENERATE_HINT="BEST_PERF"` mejora el throughput tras el primer token a cambio de una compilación inicial más lenta (~16 s frente a ~7 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-int8-sym-ov (este) | 0,6 B | 32 768 (base) | OpenVINO IR int8 | Apache 2.0 | Hugging Face, 369 descargas |
| Qwen/Qwen3-0.6B (original) | 0,6 B | 32 768 (base) | safetensors fp32/bf16 | Apache 2.0 | Hugging Face, modelo oficial |
| Exportaciones int4 simétricas para NPU (recomendadas por OpenVINO GenAI) | 0,6 B (base) | 32 768 (base) | OpenVINO IR int4 | Apache 2.0 | Guía oficial OpenVINO GenAI |

La comparativa se limita al modelo base y a la alternativa de cuantización int4 que la propia guía de OpenVINO GenAI recomienda para NPU. No se dispone de datos de rendimiento de esas alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de throughput o precisión frente a ellas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al heredar el comportamiento de Qwen3-0.6B, es previsible que presente los sesgos típicos de los LLM entrenados con datos web, pero no hay datos específicos en la información disponible.
- Riesgo de alucinación: inherente a un modelo de 0,6 B parámetros; la model card no cuantifica este riesgo. El acuerdo del 18/20 con el modelo original mide fidelidad a la cuantización, no corrección de las respuestas.
- Limitación de contexto: la ventana nativa es de 32 768 tokens; aunque Qwen3 soporta extensión a 131 072, no se documenta si esta exportación int8 mantiene esa capacidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat de producción: la configuración por defecto de OpenVINO GenAI para NPU no incluye int8 simétrico; el autor recomienda int4 según la guía oficial. El rendimiento medido depende de opciones específicas (`GENERATE_HINT="BEST_PERF"`, `NPUW_LLM_PREFILL_CHUNK_SIZE=64`) y de desactivar el power throttling de Windows; sin ellas, la latencia inicial se degrada notablemente (154 ms frente a 35 ms en prompts cortos).
- La decodificación greedy (`do_sample=False`) se usó solo para las mediciones; Qwen recomienda no usar greedy en modo thinking y sugiere temperature 0.7, top_p 0.8, top_k 20 en modo no-thinking.
- El modelo requiere OpenVINO GenAI 2026.4.1.0 y un driver NPU concreto (32.0.100.5540 en las pruebas); la compatibilidad con otras versiones no está documentada.
- El repositorio tiene 0 likes y 369 descargas, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-int8-sym-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía de OpenVINO GenAI para NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Repositorio windows-model-zoo (referencia de la métrica QA20): https://github.com/john-rocky/windows-model-zoo/blob/8baf723b99c801c3cf98041d80a332654bbf1b7e/PLAN.md#how-to-read-the-qa20-line
- Mejores prácticas de Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B#best-practices
