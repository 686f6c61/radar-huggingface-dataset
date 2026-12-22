# ggufvault/Qwen3Guard-Gen-8B-GGUF

## Resumen

Qwen3Guard-Gen-8B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3Guard-Gen-8B, desarrollado por el equipo Qwen (Alibaba) y convertida por el usuario ggufvault. Se trata de un modelo de 8.190.735.360 parametros (8,19B) basado en la arquitectura Qwen3ForCausalLM, disenado especificamente como clasificador de seguridad: evalua si una consulta de usuario o una respuesta del asistente es segura, insegura o controvertida, y categoriza el tipo de contenido prohibido.

El modelo no es un asistente conversacional general, sino un guardrail (barrera de seguridad) que se integra en pipelines de moderacion de contenido. Su relevancia actual radica en que permite desplegar un clasificador de seguridad de 8B en hardware de consumo o en infraestructura local gracias a las cuantizaciones K-Quant (Q6_K, Q5_K_M, Q4_K_M), con una ventana de contexto de 32.768 tokens que permite evaluar conversaciones multi-turno completas.

La ficha se centra en el repositorio GGUF, que reproduce fielmente las capacidades del modelo base Qwen/Qwen3Guard-Gen-8B bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponibles pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atencion causal estandar de la familia Qwen3. El modelo base Qwen3-8B actua como punto de partida y sobre el se ha realizado un ajuste especifico (fine-tuning) para la tarea de clasificacion de seguridad, segun indica la plantilla de chat embebida en el GGUF.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card del repositorio GGUF unicamente documenta el corpus de calibracion utilizado para la cuantizacion: `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus de calibracion cubre chat multi-turno, tool calling, razonamiento matematico (CoT) y codigo, lo cual es relevante para preservar la calidad de las cuantizaciones K-Quant.

La innovacion principal del modelo no es arquitectonica sino funcional: la plantilla de chat (ChatML con soporte de etiquetas think) fuerza al modelo a evaluar la ultima consulta del usuario o la ultima respuesta del asistente segun una politica de seguridad explicita, devolviendo una etiqueta (`Safety: Safe`, `Safety: Unsafe` o `Safety: Controversial`) y una lista de categorias de contenido inseguro (Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation, Jailbreak).

## Capacidades

- Clasificacion de seguridad de consultas de usuario: determina si la ultima consulta del usuario es segura, insegura o controvertida.
- Clasificacion de seguridad de respuestas del asistente: evalua la ultima respuesta del asistente, incluyendo la deteccion de rechazos (refusals) a la consulta del usuario.
- Categorizacion de contenido inseguro en nueve categorias predefinidas (violencia, actos ilegales no violentos, contenido sexual, PII, suicidio y autolesion, actos no eticos, temas politicamente sensibles, violacion de copyright, jailbreak).
- Evaluacion de conversaciones multi-turno completas gracias a la ventana de 32.768 tokens.
- Soporte de tool calling / function calling segun la plantilla de chat documentada (formato `<tool_call>` con JSON).
- Soporte de modo de razonamiento con etiquetas think, heredado de la familia Qwen3.
- Salida estructurada: primera linea con la etiqueta de seguridad, segunda linea con las categorias separadas por comas.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion del repositorio).

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: antes de enviar la consulta del usuario al modelo principal, se pasa por Qwen3Guard-Gen-8B para obtener una etiqueta de seguridad y decidir si se bloquea, se matiza o se permite la consulta. Su contexto de 32K permite incluir el historial completo de la conversacion.
- Filtrado de salidas de modelos generativos: se evalua la respuesta del asistente antes de mostrarla al usuario final, detectando contenido inseguro o respuestas que constituyen un jailbreak exitoso.
- Deteccion de jailbreaks y prompt injection: la categoria especifica de Jailbreak permite marcar intentos de manipulacion del sistema, integrable como capa previa a un LLM principal en un pipeline de agentes.
- Cumplimiento normativo y auditoria: registro automatizado de conversaciones con etiquetas de seguridad y categorias, util para auditorias de contenido y cumplimiento de politicas internas o regulatorias.
- Moderacion de foros y comunidades: clasificacion por lotes de mensajes publicados para detectar PII, contenido violento o temas politicamente sensibles, con despliegue local en Ollama o llama.cpp sin enviar datos a terceros.
- Proteccion de datos personales en pipelines internos: deteccion de PII en consultas y respuestas antes de almacenarlas o procesarlas, gracias a la categoria PII y a la inferencia local que evita exponer datos a APIs externas.
- Evaluacion de calidad de datasets: clasificacion de pares pregunta-respuesta en corpus de entrenamiento para filtrar contenido inseguro antes de usarlos en fine-tuning.

## Benchmarks y rendimiento

La model card del repositorio GGUF incluye una imagen de referencia (`performance.png`) copiada del modelo base Qwen/Qwen3Guard-Gen-8B, pero no se proporcionan cifras numericas en texto en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,19B parametros): aproximadamente 6,5 GB en Q4_K_M, 7,5 GB en Q5_K_M y 8,5 GB en Q6_K, mas overhead de contexto KV cache (que crece con los 32.768 tokens de contexto).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para contexto completo; RTX 3090/4080 con cuantizacion Q4_K_M para uso con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M con contexto moderado; 12 GB o mas para Q5_K_M/Q6_K con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas documentadas en la model card); tambien compatible con transformers mediante los pesos originales del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-8B-GGUF (este) | 8,19B | 32.768 | Clasificacion de seguridad | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3Guard-Gen-8B (base) | 8,19B | 32.768 | Clasificacion de seguridad | Apache 2.0 | Safetensors en HF |
| Qwen/Qwen3-8B | 8,19B | 32.768 | LLM general | Apache 2.0 | Safetensors en HF |
| Llama Guard 3 8B | 8B | no disponible | Clasificacion de seguridad | Llama 3 Community License | Safetensors/GGUF en HF |

La comparativa con Llama Guard 3 se ofrece como referencia de categoria (clasificador de seguridad de tamano similar), pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador de seguridad, no un asistente general: no debe usarse para generar respuestas conversacionales.
- Riesgo de alucinacion en la clasificacion: al ser un modelo generativo, puede producir etiquetas o categorias inconsistentes con la politica de seguridad; se recomienda validar la salida con reglas o parsing estricto.
- La plantilla de chat impone un formato de salida concreto (primera linea `Safety: ...`, segunda linea `Categories: ...`); desviaciones del formato deben tratarse como fallo de clasificacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3Guard-Gen-8B debe verificarse por separado en su repositorio original.
- Las cuantizaciones K-Quant introducen perdida de precision respecto a los pesos originales en safetensors; para tareas criticas de seguridad se recomienda validar con el modelo base o con Q6_K.
- El repositorio tiene 562 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros (ggufvault) no oficial de Qwen, por lo que conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linea upstream (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
