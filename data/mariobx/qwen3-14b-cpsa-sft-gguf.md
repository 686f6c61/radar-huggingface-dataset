# mariobx/Qwen3-14B-CPSA-SFT-GGUF

## Resumen

Qwen3-14B-CPSA-SFT-GGUF es la versión cuantizada en formato GGUF del modelo `mariobx/Qwen3-14B-CPSA-SFT`, un ajuste fino supervisado (SFT) mediante LoRA en BF16 sobre `Qwen/Qwen3-14B`. Lo desarrolla el usuario independiente mariobx y está especializado en la síntesis de especificaciones formales de protocolos criptográficos siguiendo el estándar MITRE CPSA 4.4.8/4.4.9. El problema que aborda es la traducción automática de especificaciones en lenguaje natural (RFC de la IETF, borradores, 3GPP, ITU-T, Noise) a representaciones formales verificables (ficheros `.scm`) que puedan validarse con las herramientas CPSA.

El modelo parte de la arquitectura Qwen3-14B, un transformer denso de 14.768.307.200 parámetros, y conserva las capacidades generales del modelo base mientras añade una especialización en razonamiento formal sobre protocolos de seguridad. La relevancia actual radica en que empaqueta el ajuste fino en un único fichero GGUF Q4_K_M de 8,4 GB con un `Modelfile` preconfigurado, lo que permite ejecutarlo en local con Ollama o llama.cpp sin infraestructura dedicada.

La versión publicada corresponde a la época 2 del entrenamiento (v2.0), con `val_loss = 0.6679` y un 8,3 % de formas `cpsa4` realizadas en modo zero-shot sobre RFC no vistas durante el entrenamiento. La licencia es Apache 2.0 y el modelo está etiquetado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el `Modelfile` con `num_ctx 32768`); contexto nativo del base Qwen3-14B no disponible en la información |
| Tipos de cuantización | Q4_K_M (único fichero GGUF publicado) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 8,4 GB); safetensors BF16 completos (28 GB) y adaptadores PEFT LoRA (491 MB) en el repo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA en BF16 de dos épocas sobre Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parámetros. El entrenamiento se realizó con supervisión pura (SFT), sin que la información disponible mencione fases de RLHF o DPO. El dataset `mariobx/rfc-cpsa-formal-verification` se construyó con el pipeline RFC-LLM: las entradas son especificaciones de estándares públicos reales (RFC y borradores de la IETF, 3GPP, ITU-T, Noise), mientras que las trazas de razonamiento y los candidatos a `.scm` se sintetizaron con modelos profesor de IA (`kimi-k3.1-pro`, `mistral-large-4-0`, `deepseek-v4-pro`) y se validaron formalmente contra las herramientas MITRE `cpsa4` y `cpsa4roletran`.

La innovación técnica principal no reside en la arquitectura, sino en el proceso de curación del dataset: los objetivos de entrenamiento son especificaciones formales que han pasado verificación automática con CPSA, lo que reduce el ruido en las etiquetas frente a una destilación convencional. La cuantización Q4_K_M se generó con las herramientas del ecosistema Unsloth/llama.cpp y se distribuye junto a un `Modelfile` que fija `num_ctx 32768`, `temperature 0.2` y el system prompt exacto de MITRE CPSA. La época 1 permanece accesible en la etiqueta git `v1.0-epoch1`.

## Capacidades

- Generación de texto y razonamiento paso a paso orientado a la construcción de especificaciones formales de protocolos.
- Síntesis de ficheros `.scm` conformes a MITRE CPSA 4.4.8/4.4.9 a partir de descripciones de protocolos en lenguaje natural.
- Razonamiento sobre protocolos criptográficos: handshakes, intercambio de claves, autenticación y propiedades de seguridad.
- Capacidades generales heredadas de Qwen3-14B (código, matemáticas, conocimiento general), aunque no evaluadas específicamente en esta ficha.
- Soporte de conversación multi-turno mediante plantilla de chat de Qwen3.
- Idiomas: únicamente inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) específico más allá del que herede del base Qwen3.

## Casos de uso

- Auditoría de especificaciones de protocolos: dado un RFC de la IETF, el modelo genera un borrador de `.scm` que el analista valida después con `cpsa4`, acelerando la revisión formal de protocolos de seguridad.
- Verificación de handshakes criptográficos: útil para equipos que necesitan comprobar propiedades de autenticación y secreto en protocolos propios antes de su despliegue.
- Formación y docencia en métodos formales: el modelo sirve como asistente para explicar la correspondencia entre texto normativo y representación CPSA, con contexto de 32K tokens suficiente para incluir secciones extensas de un estándar.
- Análisis de conformidad en entornos regulados: apoyo a la revisión de protocolos de telecomunicaciones (3GPP, ITU-T) traduciendo cláusulas a especificaciones verificables.
- Investigación en seguridad de protocolos: generación rápida de hipótesis de ataque o de variantes de protocolo que luego se contrastan con las herramientas CPSA.
- Despliegue local en estaciones de trabajo: al caber en 8,4 GB en Q4_K_M, permite ejecutar el asistente con Ollama en un portátil o equipo de escritorio sin conexión a servicios externos, lo que resulta adecuado para material normativo sensible.
- Prototipado de pipelines de verificación: integración del modelo como primer paso de un flujo que encadena generación de `.scm`, verificación CPSA y revisión humana.

## Benchmarks y rendimiento

La información disponible solo aporta métricas internas del ajuste fino, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | Valor |
|---|---|
| `val_loss` (época 2) | 0,6679 |
| Formas `cpsa4` realizadas zero-shot sobre RFC no vistas | 8,3 % |
| Benchmarks estándar (MMLU, HumanEval, GSM8K) | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB para el fichero Q4_K_M, más overhead de contexto; con `num_ctx 32768` la caché KV añade varios GB adicionales según la implementación.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para ejecución cómoda con contexto largo; A100 o H100 para despliegues concurrentes o mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando Q4_K_M y contextos moderados; en 8 GB puede requerir reducir `num_ctx` o descargar capas a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF:Q4_K_M`), llama.cpp, LM Studio; el repo incluye un `Modelfile` listo para Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-SFT-GGUF | 14,8 B | 32K (configurado) | CPSA / protocolos formales | Apache 2.0 | GGUF en HF |
| Qwen3-14B (base) | 14,8 B | contexto nativo no disponible en esta ficha | Generalista | Apache 2.0 | safetensors y GGUF en HF |
| Qwen3-14B-CPSA-SFT (repo base) | 14,8 B | no disponible | CPSA / protocolos formales | Apache 2.0 | safetensors BF16 y LoRA en HF |

La comparación con otros ajustes finos especializados en métodos formales o verificación de protocolos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está etiquetado para inglés; su rendimiento en castellano u otros idiomas no está evaluado y probablemente sea degradado.
- El 8,3 % de formas `cpsa4` realizadas en zero-shot sobre RFC no vistas indica una tasa de acierto baja: los `.scm` generados requieren verificación formal y revisión humana antes de cualquier uso.
- Riesgo de alucinación relevante en un dominio donde una especificación incorrecta puede dar falsa sensación de seguridad; no debe confiarse en la salida sin pasar las herramientas CPSA.
- Parte de los datos de entrenamiento fueron sintetizados por modelos profesor de IA, lo que puede introducir sesgos y errores heredados de esos modelos.
- La única cuantización publicada es Q4_K_M; no hay versiones Q8_0, Q5_K_M ni Q2_K en el repo, lo que limita el ajuste fino de la relación calidad/memoria.
- El contexto de 32K es una configuración del `Modelfile`, no necesariamente el máximo nativo del base; conviene validar el comportamiento en contextos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección formal de las salidas.
- El modelo tiene muy poca tracción (619 descargas, 1 like) y no hay evidencia de validación independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Modelo base del ajuste fino: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Etiqueta de la época 1: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF/tree/v1.0-epoch1
- Modelo original Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- MITRE CPSA: https://cpsa.mitre.org/
