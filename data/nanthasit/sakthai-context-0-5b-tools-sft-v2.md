# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen

SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA de tipo PEFT entrenado mediante SFT (supervised fine-tuning) con TRL sobre el modelo base Nanthasit/sakthai-context-0.5b-tools, que a su vez deriva de Qwen2.5-0.5B-Instruct. Lo desarrolla el usuario Nanthasit (House of Sak) y su objetivo declarado es la invocacion precisa de funciones y el tool calling estructurado en JSON en entornos de bajos recursos, como Raspberry Pi 5, dispositivos moviles y equipos de borde con CPU.

El modelo se presenta como una solucion de 0.5B parametros orientada a agentes ligeros que necesitan emitir llamadas a herramientas en formato JSON sin depender de GPU dedicadas. La model card lo marca explicitamente como obsoleto y superado por las versiones sft-v4 y sft-v5 del mismo autor, por lo que su interes actual es principalmente historico o para reproducir experimentos concretos de la familia SakThai.

La relevancia practica reside en su tamano reducido (0.5B parametros) y su enfoque en function calling en ingles y tailandes, dos idiomas que la model card declara soportados. No obstante, la informacion publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni especificaciones detalladas de contexto o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0.5B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican como adaptador PEFT en safetensors; no se indica soporte GGUF) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con TRL SFTTrainer sobre el checkpoint Nanthasit/sakthai-context-0.5b-tools, que hereda la arquitectura Qwen2.5-0.5B-Instruct. Se trata por tanto de un transformer decoder-only de 0.5B parametros con un adaptador de bajo rango añadido, no de un modelo entrenado desde cero.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni detalles sobre la configuracion del LoRA (rango, alpha, modulos objetivo). Tampoco se documentan innovaciones tecnicas especificas mas alla del uso de SFT con TRL para mejorar la precision en la generacion de llamadas a herramientas en formato JSON. La unica indicacion sobre el proceso es que el entrenamiento busca function calling preciso en entornos de bajos recursos.

## Capacidades

- Generacion de texto conversacional en ingles y tailandes.
- Tool calling y function calling con invocacion en JSON, segun la model card.
- Soporte de plantilla de chat con parametro `tools` (compatible con `apply_chat_template` de Transformers).
- Uso como agente ligero de un solo paso orientado a llamadas a herramientas.
- Capacidad de ejecucion en CPU y dispositivos de borde (Raspberry Pi 5, moviles, equipos de borde).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni multi-step reasoning avanzado.

## Casos de uso

- Asistente de borde para domotica: el modelo emite llamadas JSON a funciones como `get_weather` o control de dispositivos, ejecutandose en una Raspberry Pi 5 sin GPU y con latencia aceptable para 0.5B parametros.
- Automatizacion de agentes en movil: integrado en aplicaciones Android o iOS mediante un runtime ligero, el adaptador gestiona la seleccion de herramientas para tareas como consultar calendario o enviar notificaciones.
- Prototipado rapido de agentes en CPU: investigadores que necesitan validar pipelines de tool calling sin infraestructura GPU pueden cargar el adaptador con PEFT y Transformers en un portatil.
- Filtrado y enrutamiento de peticiones: en un backend, el modelo clasifica la intencion del usuario y despacha la llamada a la herramienta adecuada antes de invocar un modelo mayor.
- Soporte bilingue ingles-tailandes en atencion al cliente: el modelo puede interpretar consultas en ambos idiomas y generar la llamada estructurada a la API correspondiente.
- Educacion y experimentacion con SFT: sirve como ejemplo reproducible de fine-tuning LoRA con TRL para function calling, util en cursos y talleres.
- Evaluacion de tecnicas de cuantizacion en modelos pequenos: al ser un adaptador sobre 0.5B, permite comparar el impacto de distintas cuantizaciones del modelo base en la precision de las llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0.5B parametros; en bfloat16 ronda 1 GB de pesos, y en cuantizacion de 4 bits aproximadamente 0.3-0.5 GB. No se publican cifras oficiales.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo esta disenado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: PEFT + Transformers (metodo documentado en la model card con `AutoPeftModelForCausalLM`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es un adaptador PEFT, no GGUF.
- Latencia y throughput estimados: no disponibles. La model card menciona entornos como Raspberry Pi 5 y dispositivos moviles, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v2 | 0.5B (base) + LoRA | no disponible | Tool calling en ingles y tailandes | Apache-2.0 | Adaptador PEFT en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0.5B | 32K (segun documentacion publica de Qwen2.5) | Chat general | Apache-2.0 | Pesos completos en Hugging Face |
| SakThai Context 0.5B Tools SFT v4 | 0.5B (base) + LoRA | no disponible | Tool calling (version sucesora) | Apache-2.0 | Adaptador PEFT en Hugging Face |
| SakThai Context 0.5B Tools SFT v5 | 0.5B (base) + LoRA | no disponible | Tool calling (version sucesora) | Apache-2.0 | Adaptador PEFT en Hugging Face |

La comparativa con otros modelos de 0.5B especializados en tool calling no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: la model card recomienda usar sft-v4 o sft-v5 en su lugar.
- No se publican datos de entrenamiento, benchmarks ni evaluaciones, por lo que no hay evidencia cuantitativa de su rendimiento.
- Al ser un adaptador LoRA, requiere cargar el modelo base Nanthasit/sakthai-context-0.5b-tools; no es un checkpoint autonomo.
- Riesgo de alucinacion en la generacion de argumentos JSON y nombres de herramientas, especialmente fuera del dominio de entrenamiento.
- Cobertura limitada a ingles y tailandes; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar conversaciones multi-turno largas.
- No se documenta soporte para cuantizacion GGUF ni para runtimes como llama.cpp u Ollama, lo que limita su despliegue en algunos entornos de borde.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Version sucesora sft-v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Version sucesora sft-v5: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Repositorio TRL: https://github.com/huggingface/trl
