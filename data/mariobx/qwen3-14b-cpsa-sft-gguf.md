# mariobx/Qwen3-14B-CPSA-SFT-GGUF

## Resumen

Qwen3-14B-CPSA-SFT-GGUF es la versión cuantizada en formato GGUF de un ajuste fino supervisado (SFT) sobre Qwen3-14B, desarrollado por el usuario mariobx. El modelo está especializado en la generación de especificaciones formales de protocolos criptográficos siguiendo el estándar MITRE CPSA (Cryptographic Protocol Shapes Analyzer) en sus versiones 4.4.8 y 4.4.9. Resuelve el problema de traducir especificaciones de protocolos descritas en lenguaje natural (RFC de la IETF, borradores, 3GPP, ITU-T, Noise Protocol Framework) a modelos formales verificables mecánicamente.

El ajuste se realizó mediante LoRA SFT en BF16 puro durante 2 épocas, alcanzando un `val_loss` de 0.6679 y un 8.3% de formas CPSA realizadas en modo zero-shot sobre RFC no vistas durante el entrenamiento. El modelo base Qwen3-14B aporta 14.768.307.200 parámetros y capacidad de razonamiento con etiquetas think, que el ajuste aprovecha para generar trazas de razonamiento antes de emitir la especificación CPSA final.

Esta versión GGUF (v2.0, Epoch 2) está pensada para despliegue local directo con Ollama, LM Studio y llama.cpp, con un único archivo Q4_K_M de 8.4 GB y un Modelfile que fija contexto de 32K, temperatura 0.2 y el system prompt específico de MITRE CPSA. Es relevante para equipos de seguridad que necesitan automatizar la formalización de protocolos sin depender de infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA SFT |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (fijado en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M); safetensors BF16 y adaptadores PEFT LoRA en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer decoder-only de 14.768 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado (SFT) con LoRA en precisión BF16 pura durante 2 épocas, sin cuantización durante el entrenamiento. El resultado se fusionó y posteriormente se cuantizó a GGUF Q4_K_M para su distribución. El entrenamiento se centró en la generación de modelos formales CPSA 4.4.8 y 4.4.9 a partir de especificaciones de protocolo en lenguaje natural.

Los datos de entrenamiento provienen del proyecto RFC-LLM (github.com/mariobx). Las entradas son especificaciones de estándares públicos (IETF RFC, borradores IETF, 3GPP, ITU-T y Noise Protocol Framework). Los modelos CPSA 4.4.9 compilados en `.scm` fueron generados principalmente por Claude Haiku 5.5 y se publican en el dataset `mariobx/cpsa-verified-models`. Las trazas de razonamiento con etiquetas think, los splits de SFT y los pares DPO del dataset `mariobx/synthetic-cpsa-thinking` fueron generados por Kimi K3.1 Pro, Mistral Large 4.0 y DeepSeek V4 Pro, y verificados mecánicamente contra `cpsa4` y `cpsa4roletran`. Existe también una versión Stage 2 con DPO publicada por separado.

## Capacidades

- Generación de especificaciones formales MITRE CPSA 4.4.8 y 4.4.9 a partir de descripciones de protocolos en lenguaje natural.
- Razonamiento multi-paso con etiquetas think antes de emitir la salida formal.
- Análisis de protocolos criptográficos: extracción de roles, mensajes, nonces y suposiciones de atacante en el formalismo CPSA.
- Procesamiento de especificaciones técnicas largas (RFC, borradores IETF, 3GPP, ITU-T) gracias al contexto de 32K tokens configurado.
- Generación de texto general heredada del modelo base Qwen3-14B.
- Soporte de conversación multi-turno (tag `conversational`).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Formalización automática de RFC: dado el texto de un RFC de la IETF, el modelo genera el modelo CPSA correspondiente en formato `.scm`, listo para verificación mecánica con `cpsa4`. Adecuado porque fue entrenado específicamente sobre este par entrada-salida.
- Auditoría de protocolos criptográficos: un equipo de seguridad introduce la descripción de un protocolo propietario y obtiene un borrador de modelo CPSA que luego revisa manualmente, acelerando la fase de modelado formal.
- Investigación en métodos formales: generación de conjuntos de modelos CPSA de referencia para comparar contra herramientas de verificación o para construir corpus de evaluación.
- Docencia en seguridad de protocolos: el modelo produce especificaciones CPSA comentadas que sirven como material didáctico sobre análisis de formas de protocolo.
- Integración en pipelines de CI para estándares: al recibir un borrador IETF actualizado, el modelo regenera el modelo CPSA y permite detectar cambios en las formas realizadas entre versiones.
- Análisis de protocolos de telecomunicaciones: procesamiento de especificaciones 3GPP e ITU-T para extraer modelos formales de los procedimientos de seguridad descritos.
- Despliegue local en estaciones de trabajo: con el archivo Q4_K_M de 8.4 GB y Ollama, un analista puede ejecutar el modelo en una máquina con GPU de consumo sin enviar especificaciones sensibles a servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_loss (SFT, Epoch 2) | 0.6679 |
| Formas CPSA realizadas zero-shot sobre RFC no vistas (`cpsa4`) | 8.3% |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.4 GB de pesos en Q4_K_M más overhead de contexto; con 32K de contexto se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para contexto completo de 32K; RTX 3090, RTX 4080 o RTX 4070 Ti Super para contextos menores; A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando Q4_K_M y contexto reducido.
- Opciones de despliegue: Ollama (soporte directo vía `ollama run hf.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF:Q4_K_M`), LM Studio, llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-SFT-GGUF | 14.768 M | 32K (configurado) | CPSA formal | apache-2.0 | GGUF |
| Qwen3-14B (base) | 14.768 M | no disponible | Generalista | apache-2.0 | safetensors, GGUF |
| Qwen3-14B-CPSA-DPO-GGUF | 14.768 M | no disponible | CPSA formal (Stage 2 DPO) | apache-2.0 | GGUF |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento en tareas generales puede degradarse respecto al Qwen3-14B original tras el ajuste fino.
- Solo inglés: la model card declara únicamente `en` como idioma soportado; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación en la generación de modelos CPSA: el 8.3% de formas realizadas zero-shot implica que la mayoría de salidas requieren verificación mecánica con `cpsa4` antes de considerarse válidas.
- Los datos de entrenamiento dependen de salidas generadas por otros LLM (Claude Haiku 5.5, Kimi K3.1 Pro, Mistral Large 4.0, DeepSeek V4 Pro), verificadas mecánicamente pero con posible sesgo heredado.
- Solo se publica la cuantización Q4_K_M; no hay Q5, Q6, Q8 ni FP16 en este repositorio, lo que limita el ajuste fino de calidad frente a velocidad.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección formal de las salidas.
- El Modelfile fija temperatura 0.2 y un system prompt específico; desviarse de esa configuración puede degradar la calidad de las especificaciones generadas.
- Contexto efectivo limitado a 32K en la configuración de Ollama, aunque el modelo base Qwen3-14B soporta ventanas mayores según su model card original.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Modelo base SFT (safetensors BF16, LoRA, benchmarks): https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Versión Stage 2 DPO: https://huggingface.co/mariobx/Qwen3-14B-CPSA-DPO-GGUF
- Dataset de trazas de razonamiento: https://huggingface.co/datasets/mariobx/synthetic-cpsa-thinking
- Dataset de modelos CPSA verificados: https://huggingface.co/datasets/mariobx/cpsa-verified-models
- Repositorio RFC-LLM: https://github.com/mariobx/RFC-LLM
- Perfil de GitHub del autor: https://github.com/mariobx
- Tag v1.0-epoch1: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF/tree/v1.0-epoch1
- Modelo base original: https://huggingface.co/Qwen/Qwen3-14B
