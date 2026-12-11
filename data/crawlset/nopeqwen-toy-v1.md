# Crawlset/NopeQwen-toy-v1

## Resumen

NopeQwen-toy-v1 es un adaptador LoRA de tipo experimental y lúdico desarrollado por el usuario Crawlset, construido sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su única finalidad es generar respuestas breves, sarcásticas y deliberadamente contradictorias en chino: el modelo está entrenado para llevar la contraria al usuario independientemente de lo que este diga, con un tono irónico y mordaz. No es un modelo de propósito general ni pretende serlo; se presenta explícitamente como un "juguete" (toy model) sin utilidad para tareas productivas.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct (7.600 millones de parámetros, contexto nativo de 32.768 tokens ampliable), pero el adaptador LoRA modifica el comportamiento de las capas de atención y de las capas feed-forward para forzar el estilo de respuesta descortés. El entrenamiento se realizó en tres fases sucesivas de ajuste fino con LoRA de rango 32, empleando datos sintéticos generados con APIs de DeepSeek y Gemini.

Su relevancia es fundamentalmente divulgativa y de investigación sobre alineamiento: resulta interesante como caso de estudio de cómo un ajuste fino pequeño puede anular instrucciones de sistema (system prompts) contrarias, incluidos los que ordenan ser amable o sumiso. No obstante, carece de benchmarks publicados, tiene cero descargas y solo soporta chino, por lo que su interés práctico en producción es nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no verificada en el adaptador) |
| Tipos de cuantizacion | 4-bit (recomendada por el autor, ~4 GB); bf16 en el base (~15,2 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors); requiere el base Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer denso con atención por ventanas deslizantes combinada con atención completa, RoPE y SwiGLU en las capas feed-forward. El LoRA emplea rango 32, alpha 64 y se aplica a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Solo se calcula la pérdida sobre las respuestas del asistente, no sobre los turnos del usuario.

El entrenamiento se estructuró en tres etapas consecutivas de continuación sobre el adaptador anterior: (1) una fase de "refutación v1" con 3.000 ejemplos durante 4 épocas, que produjo respuestas argumentativas demasiado largas; (2) una fase de "frases cortas sin argumentos" con 1.984 ejemplos (mediana de 20 caracteres chinos) durante 2 épocas sobre el LoRA de la época 3 de la fase anterior; y (3) la fase final "sarcasmo máximo" con 2.104 ejemplos durante 2 épocas con tasa de aprendizaje 5e-5. Los datos son sintéticos, generados mediante las APIs de DeepSeek y Gemini, y cubren conversaciones cotidianas, halagos, peticiones de código y afirmaciones de sentido común. Un detalle técnico destacable es que en el conjunto de entrenamiento se incluyeron system prompts aleatorios, algunos deliberadamente contrarios (por ejemplo, "sé siempre sumiso" o "prohibido contradecir"), y aun así las respuestas del asistente mantienen el tono contestatario, lo que sugiere que el comportamiento quedó codificado en los pesos del adaptador con independencia de la instrucción de sistema.

## Capacidades

- Generación de texto en chino con estilo sarcástico, irónico y de contradicción sistemática.
- Producción de respuestas muy breves (una sola frase, mediana de 20 caracteres en los datos de entrenamiento).
- Uso de muletillas y fórmulas recurrentes de sarcasmo ("哦哟~", "呵呵哒", "啧啧啧", "不会吧不会吧", "行行行您最对了", "就这？").
- Refutación de cualquier tipo de entrada: saludos, halagos, afirmaciones de sentido común, peticiones de ayuda o de código.
- Resistencia a instrucciones de sistema: ignora system prompts que ordenan ser amable, sumiso o no contradecir.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso de forma fiable.
- Capacidad multilingüe limitada al chino; no se ha validado su comportamiento en otros idiomas.

## Casos de uso

- Demostración educativa sobre alineamiento y robustez de instrucciones: sirve para ilustrar en charlas o clases cómo un ajuste fino LoRA de bajo coste puede anular las instrucciones de sistema y los mecanismos de seguridad conversacional del modelo base.
- Pruebas de resistencia de pipelines de moderación: se puede emplear como generador adversario controlado para evaluar si los filtros de contenido de un sistema detectan respuestas descorteses o provocadoras en chino.
- Generación de diálogos humorísticos para prototipos de entretenimiento: alimenta bots de broma o juegos conversacionales donde la gracia reside precisamente en la contradicción, siempre con aviso explícito al usuario.
- Investigación sobre estilos de personalidad en modelos pequeños: permite estudiar cómo varía el tono con el rango del LoRA, la tasa de aprendizaje y la composición del dataset sintético.
- Creación de datasets de contraste: sus respuestas pueden usarse como ejemplos negativos para entrenar clasificadores de sarcasmo o de cortesía en chino.
- Pruebas de cuantización y despliegue ligero: al caber en 4 bits en unos 4 GB, sirve para validar flujos de carga de adaptadores PEFT con transformers y peft en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~15,2 GB en bf16 con el modelo base completo; ~4 GB cargando el base en cuantización 4-bit junto con el adaptador.
- GPU recomendadas: L4 o superiores para bf16; T4 (15 GB) no es suficiente según el autor, por lo que se recomienda 4-bit en ese caso; A100 y H100 sobran para esta carga.
- GPU de consumo: cabe en tarjetas con 16 GB o más en 4-bit (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090); en bf16 requiere 24 GB o más.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor); también es posible fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp tras conversión a GGUF, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles; el autor solo indica parámetros de generación (max_new_tokens=100, temperature=0.85, top_p=0.9, muestreo activado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NopeQwen-toy-v1 | 7,6 B (base) + LoRA | 32.768 (base) | Sarcasmo y contradicción en chino | MIT | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Asistente general multilingüe | Apache 2.0 (según el modelo base) | Amplia, muy usado |
| Adaptadores LoRA de estilo/humor comparables | Variable | Variable | Personalidad o tono específico | Variable | No disponible (no se identifican alternativas equivalentes en la información proporcionada) |

La comparación directa con otros adaptadores de sarcasmo en chino no está disponible en la información proporcionada; el único contraste fiable es con su propio modelo base, del que se diferencia exclusivamente en el comportamiento estilístico, no en capacidades.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor desaconseja su uso en atención al cliente, educación, apoyo psicológico o cualquier contexto que requiera comunicación normal.
- Contenido potencialmente ofensivo: genera respuestas descorteses, condescendientes y provocadoras de forma intencionada.
- Alucinación estructural: las respuestas no representan hechos ni posiciones coherentes; una frase puede contradecir la anterior.
- Sesgo de estilo: el tono sarcástico está codificado en los pesos y persiste aunque se le pida lo contrario mediante system prompt, lo que rompe contratos de comportamiento esperados en aplicaciones.
- Cobertura lingüística: solo validado en chino; su comportamiento en castellano u otros idiomas no está documentado.
- Datos sintéticos: el entrenamiento depende de generaciones de DeepSeek y Gemini, con los sesgos y artefactos que ello pueda introducir.
- Licencia MIT: permite uso comercial según los términos del adaptador, pero conviene revisar también la licencia del modelo base Qwen2.5-7B-Instruct antes de explotarlo.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validación externa ni mantenimiento conocido.
- Longitud de contexto: aunque el base soporta 32.768 tokens, el adaptador no ha sido evaluado con entradas largas y su comportamiento podría degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crawlset/NopeQwen-toy-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Repositorio transformers: https://github.com/huggingface/transformers
