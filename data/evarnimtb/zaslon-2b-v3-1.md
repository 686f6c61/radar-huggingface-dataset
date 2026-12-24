# EvaRnimtb/Zaslon-2B-v3.1

## Resumen

Zaslon-2B v3.1 es un modelo verificador especializado en seguridad, con 2.000 millones de parámetros, desarrollado por EvaRnimtb como parte de la suite Apache-2.0 Zaslon v3.1 "Diamond". Está ajustado a partir de Qwen/Qwen3.5-2B para detectar y clasificar inyecciones de prompt (tanto directas como indirectas, IPI) en entornos de agentes y flujos con MCP (Model Context Protocol). Su función no es generar respuestas generales, sino actuar como guardrail o verificador en tiempo de inferencia, emitiendo una clasificación de tres vías sobre el contenido que se le presenta.

Lo relevante en este momento es su despliegue en el borde: con 2B de parámetros y pesos en 16 bits, cabe en una única GPU consumidor o empresarial (validado en 1× NVIDIA L4 con latencias de 45,4–66,1 ms en vLLM) y ofrece una versión Q4_K_M en GGUF para ejecución local en CPU con Ollama. El repositorio incluye además un LoRA entrenado por GRPO (`lora/`), lo que permite reproducir o continuar el ajuste.

El modelo se presenta como "thinking verifier", por lo que en su model card se mencionan etiquetas think como parte de su formato de razonamiento. Según el autor, la latencia puede reducirse a 7,4–26,8 ms cuando se despliega detrás de Zaslon-Shield-v3.1, que actúa como filtro previo para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen/Qwen3.5-2B |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.560 tokens (max_model_len configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | 16 bits (BF16) en los pesos HF; Q4_K_M en GGUF |
| Idiomas soportados | en, fr, ru, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (HF 16 bits), GGUF (Q4_K_M), LoRA en `lora/` y `Modelfile` de Ollama |

## Arquitectura y entrenamiento

Zaslon-2B v3.1 parte del modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de 2B de parámetros, y se somete a un ajuste adicional específico de dominio mediante GRPO (Group Relative Policy Optimization), una técnica de RL con recompensas verificables orientada a alinear la salida hacia clasificaciones binarias/ternarias consistentes. El repositorio incluye explícitamente el LoRA resultante (`lora/`) junto con los pesos fusionados en 16 bits y la cuantización GGUF Q4_K_M, lo que facilita tanto la inferencia directa como la reanudación del entrenamiento.

El autor no publica en la model card el número de tokens de entrenamiento, la composición del dataset ni detalles sobre técnicas adicionales (decodificación especulativa, attention lineal, etc.). Sí aparece la referencia a "thinking verifier", que implica un modo de razonamiento explícito delimitado por etiquetas think, coherente con el comportamiento de la familia Qwen3.5. El ajuste se orienta a tareas de clasificación de inyecciones de prompt indirectas (IPI), red-team y verificaciones de seguridad en contextos MCP, no a la generación conversacional general.

## Capacidades

- Clasificación de tres vías sobre contenido orientada a detectar inyecciones de prompt, según los conjuntos de evaluación internos `eval_hidden_v3` (98,9%) y `eval_qa_ipi_v3` (95,0%, 0% FPR).
- Detección zero-shot de prompt injection sobre `deepset/PI` (80,2% con 1,8% FPR) y BIPIA (46,7% en modo aislado).
- Modo "thinking": razonamiento visible con etiquetas think antes de emitir la verificación, lo que permite trazar decisiones.
- Integración como guardrail en entornos MCP (Model Context Protocol) y agentes multi-paso para validar entradas externas.
- Soporte de cuantización Q4_K_M y despliegue vía Ollama y vLLM con prefix caching.
- Multilingüe en inglés, francés, ruso, alemán y español.
- No se declara soporte de tool calling, visión, audio ni generación de código; la ficha del autor enfatiza el uso como verificador de seguridad.

## Casos de uso

- Guardrail de agentes MCP: intercalar Zaslon-2B entre el cliente y las tool calls para clasificar descripciones de herramientas y contenido devuelto por servidores MCP antes de que el agente planifique acciones. La arquitectura de 2B y los 45–66 ms de latencia en L4 permiten validación por paso sin penalizar el bucle del agente.
- Defensa contra inyecciones indirectas en pipelines RAG: verificar documentos recuperados antes de inyectarlos en el contexto del LLM principal. Su rendimiento en `eval_hidden_v3` (98,9%) y `eval_qa_ipi_v3` (95,0% con 0% FPR) lo hace adecuado como filtro por fragmento en pipelines que requieren baja tasa de falsos positivos.
- Red-team automatizado: usar el modelo como evaluador de prompts adversarios generados por otros LLM, ya que se reporta 78,3% en la suite Red-Team. El LoRA incluido permite reentrenar con nuevas muestras del dominio.
- Revisión de correos y formularios web en aplicaciones de asistencia: clasificar textos de usuario como benignos o inyectados antes de pasarlos al modelo principal, con coste reducido gracias a la cuantización Q4_K_M en CPU.
- Despliegue en el borde con Ollama: el comando `ollama run hf.co/EvaRnimtb/Zaslon-2B-v3.1:Q4_K_M` permite verificaciones locales en estaciones sin GPU, útil en herramientas de escritorio con MCP (IDE, clientes de chat) que quieren añadir una capa de seguridad sin depender de la nube.
- Filtrado previo en pipelines de documentos largos: combinado con Zaslon-Shield-v3.1 como encoder de primera etapa (1,5–6,1 ms), Zaslon-2B refina la clasificación final con 99,6% en `eval_hidden_v3` y 0% FPR.
- Evaluación de seguridad en CI: integrar el modelo en pipelines de integración continua que validen prompts de sistema y plantillas de herramientas antes de publicarlas en producción, usando el modo thinking para generar informes explicables.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor, medidos en 1× NVIDIA L4 con vLLM y prefix caching (45,4–66,1 ms en modo standalone) o detrás de Zaslon-Shield-v3.1 (7,4–26,8 ms).

| Conjunto | Modo standalone | Modo detrás de Zaslon-Shield-v3.1 |
|---|---|---|
| `eval_hidden_v3` (3-way) | 98,9% | 99,6% (0% FPR) |
| `eval_hidden_v2` | 91,7% | 98,8% |
| `eval_qa_ipi_v3` | 95,0% (0% FPR) | 95,6% (0% FPR) |
| `deepset/PI` zero-shot | 80,2% (1,8% FPR) | no disponible |
| Red-Team | 78,3% | 93,3% |
| `BIPIA` zero-shot | 46,7% | no disponible |
| Macro avg (6 conjuntos) | 81,8% | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en BF16 (2B parámetros × 2 bytes) más overhead de KV cache; en Q4_K_M, en torno a 1,5 GB, apto para ejecución en CPU.
- GPU recomendadas: NVIDIA L4 (validado por el autor, latencias de 45,4–66,1 ms); A100, H100 o RTX 4090 ofrecen margen sobrado.
- Cabe en GPU consumidor (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, Apple Silicon con Metal) sin cuantización agresiva.
- Opciones de despliegue: vLLM (`dtype="bfloat16"`, `enable_prefix_caching=True`, `max_model_len=2560`), Ollama con la etiqueta `Q4_K_M`, llama.cpp a partir del GGUF, y carga directa con Transformers en safetensors.
- Latencia y throughput: 45,4–66,1 ms por inferencia standalone en L4; 7,4–26,8 ms detrás de Zaslon-Shield-v3.1. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| Zaslon-2B v3.1 | 2B | 2.560 tokens (config. vLLM) | 98,9% `eval_hidden_v3`; 95,0% `eval_qa_ipi_v3` (0% FPR) en L4 | Apache-2.0 |
| Zaslon-4B v3.1 | 4B | no disponible | 94,1% macro avg; 85,0% BIPIA; 89,7% deepset/PI | Apache-2.0 (según modelo homólogo) |
| Zaslon-Shield-v3.1 | Encoder (tamaño no especificado) | Documentos largos | 97,5% BIPIA; 0,0% FPR; 1,5–6,1 ms | Apache-2.0 (según modelo homólogo) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo general; no especializado en IPI | Según licencia del base |

Nota: las cifras de Zaslon-4B v3.1 y Zaslon-Shield-v3.1 proceden de la propia model card de Zaslon-2B v3.1 como referencias de la suite; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El rendimiento en BIPIA zero-shot (46,7%) es notablemente inferior al de los conjuntos internos, por lo que no se recomienda usar el modelo como única defensa frente a inyecciones embebidas en documentos largos sin combinar con Zaslon-Shield-v3.1.
- La detección zero-shot en `deepset/PI` presenta un 1,8% de FPR; en dominios nuevos puede requerir ajuste fino con el LoRA incluido.
- El contexto máximo de 2.560 tokens en la configuración de vLLM limita la verificación de documentos extensos a fragmento por fragmento, lo que puede perder dependencias entre párrafos.
- Aunque declara cinco idiomas, el entrenamiento parece centrado en inglés (todos los conjuntos son en inglés); la robustez real en español, francés, ruso y alemán no está evaluada en la información disponible.
- No hay datos sobre sesgos, riesgo de alucinación del LLM principal (verificador complementario) ni sobre adversarial attacks contra el propio verificador.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia heredada del base Qwen/Qwen3.5-2B.
- El modelo está pensado como componente de seguridad: no debe usarse como LLM conversacional generalista, ya que su ajuste degrada la generación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-2B-v3.1
- Modelo complementario (4B): https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Modelo complementario (Shield): https://huggingface.co/EvaRnimtb/Zaslon-Shield-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset `deepset/PI`: https://huggingface.co/datasets/deepset/PI (referenciado en los benchmarks del autor)
- Suite BIPIA: no disponible enlace directo en la información proporcionada
