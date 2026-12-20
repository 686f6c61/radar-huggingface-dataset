# HwanChang0106/Qwen3.8-27B-SkillGym-full-SFT-2ep

## Resumen

Qwen3.8-27B-SkillGym-full-SFT-2ep es un checkpoint de investigación publicado por el usuario HwanChang0106, resultado de un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.8-27B. El entrenamiento se realizó sobre trayectorias de agente que utilizan "skills" (ficheros de instrucciones específicos de tarea y scripts auxiliares que el agente lee y ejecuta), extraídas del conjunto de datos SkillGym en su variante mini-swe-agent. El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y la configuración del modelo base; solo se entrenaron los pesos del modelo de lenguaje, mientras que el codificador de visión y la cabeza de predicción multi-token (MTP) se copiaron sin cambios.

El modelo tiene 27.781.427.952 parámetros de pesos completos según los metadatos del Hub, un tamaño de repositorio de 55,6 GB y una ventana de contexto de entrenamiento de 262.144 tokens sin truncamiento. Su relevancia radica en que forma parte de una comparación controlada sobre datos SFT de uso de skills: todos los modelos de la comparación comparten la misma receta de entrenamiento y solo cambia el conjunto de datos. Se trata de un checkpoint final tras 2 épocas (paso 762) que, según la model card, todavía no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/qwen3_5), con codificador de visión y cabeza MTP; no disponible el detalle interno exacto |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite de entrenamiento y de evaluación) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de parámetros completos sobre Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text de la familia qwen3_5. Se entrenaron únicamente los pesos del modelo de lenguaje; el codificador de visión y la cabeza de predicción multi-token (MTP) permanecen idénticos al modelo base. La receta emplea Megatron-Bridge 0.7.1 y Megatron-Core 0.20.1 sobre 16 GPU GH200 con paralelismo TP4 · CP4 · DP1, recomputación completa de activaciones, precisión bf16 mixta con pesos maestros, reducción de gradientes y estado de Adam en fp32. El entrenamiento duró 7 horas y 43 minutos.

Los datos provienen del split mini-swe-agent de SkillGym (`reasonwang/skillgym-sft`, fichero `miniswe.jsonl`), con 6.423 trayectorias exitosas (recompensa 1.0). Antes del entrenamiento se descartaron 208 trayectorias con turnos de error de formato de mini-swe-agent y 123 trayectorias cuyo profesor operó en modo no-thinking, quedando 6.092 trayectorias (97.794 turnos de asistente). Cada trayectoria se renderizó como una única muestra de entrenamiento con la plantilla de chat del modelo, conservando el razonamiento de todos los turnos previos tal como mini-swe-agent y vLLM lo renderizan en inferencia (verificado carácter a carácter). El filtro de longitud de 262.144 tokens no eliminó ninguna muestra. Estadísticas: 222,6 M de tokens por época, 110,78 M de tokens entrenados (de asistente) por época, longitud p50 de 32,3k, p90 de 61,4k y máximo de 195,8k tokens. Se comprobó ausencia de solapamiento con SkillsBench y Skill-Use-Bench mediante coincidencia de identificadores, solapamiento de 13-gramas, TF-IDF y similitud de embeddings.

Hiperparámetros: 2 épocas (762 pasos), batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno a 0, warmup lineal de 23 pasos (3 %), AdamW con β = (0,9; 0,999), ε = 1e-8, weight decay 0, clipping de gradiente de 1,0 por norma global y semilla 1234 con rebarajado de datos cada época. La pérdida se calcula solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin), promediada sobre todos esos tokens en el batch global, entrenando cada turno de asistente exactamente una vez. Pérdida media: 0,4615 en la época 1 (último paso 0,4743) y 0,3897 en la época 2 (último paso 0,3807); pérdida en el paso 1: 0,4943.

## Capacidades

- Generación de texto multimodal (image-text-to-text): el modelo acepta imágenes y texto como entrada, aunque el codificador de visión no fue entrenado en este ajuste fino.
- Razonamiento en modo thinking: la model card indica que el entrenamiento conservó el razonamiento de turnos previos y que se descartaron trayectorias sin razonamiento; se sirve con `--reasoning-parser qwen3`.
- Uso de herramientas (tool calling / function calling): entrenado sobre trayectorias con llamadas a herramientas y esquemas de herramientas tomados del mensaje de sistema; se sirve con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Comportamiento de agente con skills: lectura y ejecución de ficheros de instrucciones específicos de tarea y scripts auxiliares, con razonamiento multi-paso a lo largo de trayectorias de hasta 195,8k tokens.
- Conversación multi-turno con contexto largo: hasta 262.144 tokens, conservando el razonamiento de turnos anteriores.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Capacidades especiales adicionales (visión, audio, thinking mode): visión heredada del modelo base sin entrenar; audio no disponible; modo thinking documentado.

## Casos de uso

- Agentes de resolución de tareas de software con skills: el modelo puede leer ficheros de instrucciones y ejecutar scripts auxiliares para completar tareas de tipo mini-swe-agent, gracias a que fue entrenado sobre 6.092 trayectorias de ese formato con el razonamiento de turnos previos conservado.
- Automatización de flujos con tool calling en producción: al soportar el parser `qwen3_coder` y elección automática de herramientas en vLLM/SGLang, puede integrarse en pipelines que requieran llamadas estructuradas a funciones con esquemas definidos en el mensaje de sistema.
- Asistentes de agente de larga duración: con 262.144 tokens de contexto y longitudes p90 de 61,4k tokens en entrenamiento, es adecuado para sesiones multi-paso donde el historial de acciones y observaciones crece mucho.
- Investigación comparativa sobre datos SFT: al formar parte de una comparación controlada donde solo cambia el conjunto de datos, sirve como referencia para medir el efecto de datos de uso de skills frente a otros modelos entrenados con la misma receta.
- Evaluación de agentes en entornos de herramientas perturbadas: el entrenamiento incluyó aumentaciones con herramientas y prompts perturbados, lo que lo hace útil para probar robustez ante cambios en esquemas de herramientas.
- Generación de código asistida por herramientas: puede combinar razonamiento y llamadas a herramientas para tareas de programación, aunque no se han publicado evaluaciones que cuantifiquen su rendimiento en HumanEval o benchmarks similares.
- Procesamiento de entradas con imagen y texto: al heredar el pipeline image-text-to-text del modelo base, puede usarse en tareas que combinen imagen y texto, si bien el codificador de visión no recibió ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 27.781.427.952 parámetros, en bf16 los pesos ocupan aproximadamente 55,6 GB (coincide con el tamaño del repositorio), por lo que se necesita al menos esa cifra más memoria para KV cache y activaciones.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, el entrenamiento se realizó con 16 × GH200, y para inferencia en bf16 serían necesarias GPU de clase A100/H100 de 80 GB (una o varias según el paralelismo) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir el modelo a memoria de GPU de consumo.
- Opciones de despliegue: transformers, vLLM y SGLang, según la model card. Comando de ejemplo con vLLM: `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SkillGym-full-SFT-2ep | 27.781.427.952 | 262.144 tokens | No evaluado (sin benchmarks publicados) | apache-2.0 | Hugging Face, 10 descargas, 0 likes |
| Qwen/Qwen3.8-27B (modelo base) | no disponible en la información proporcionada | 262.144 tokens (heredado según la receta) | no disponible | apache-2.0 | Hugging Face (referenciado como base_model) |
| Otros checkpoints de la comparación SkillGym | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada; la comparación con el modelo base es la única referencia documentada, y la model card señala que todos los modelos de la comparación comparten receta y solo difieren en los datos.

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado: la model card indica explícitamente que no se han publicado evaluaciones, por lo que no hay evidencia cuantitativa de su rendimiento.
- Es un checkpoint de investigación: procede de una comparación controlada de datos SFT y no está pensado como modelo de producción validado.
- Solo se entrenaron los pesos del modelo de lenguaje: el codificador de visión y la cabeza MTP se copiaron sin cambios, por lo que las capacidades de visión no se han ajustado a las trayectorias de skills.
- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni del ajuste fino.
- Riesgo de alucinación: no disponible; no se publican mediciones, aunque es un riesgo inherente a modelos de lenguaje de este tamaño.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el contexto máximo de entrenamiento y evaluación es de 262.144 tokens y las trayectorias superiores a esa longitud no se incluyeron (aunque el filtro no eliminó ninguna muestra).
- Restricciones de licencia: Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial.
- Caveats para producción: se recomienda servir con la misma configuración de contexto (262.144 tokens) y la misma plantilla de chat con razonamiento conservado por turno para coincidir con la distribución de entrenamiento; la model card advierte de que ciertos turnos de error de formato hacen que la plantilla de chat descarte el razonamiento de turnos anteriores.
- El modelo tiene un número muy bajo de descargas y likes (10 y 0), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.8-27B-SkillGym-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/reasonwang/skillgym-sft
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
