# Cortex-AI-Company/NOVA-Spark-6.1-Flash

## Resumen

NOVA-Spark-6.1-Flash es un ajuste fino (fine-tune) especializado desarrollado por Cortex-AI-Company sobre ScarletKc/ScarletKc-3.0-Flash, que a su vez deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored (basado en Qwen4-35B-A3B). El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa con 256 expertos enrutados mas un experto compartido, y esta orientado a conversacion afectiva, roleplay y compania emocional en primera persona, manteniendo capacidades nativas de tool calling, vision multimodal y modos de razonamiento.

La propuesta diferencial del modelo es un entrenamiento sistematico sobre 129 datasets con una estrategia secuencial trilingue (ingles, ruso y kazajo), lo que amplia la cobertura idiomatica del modelo base. El autor lo posiciona como una mejora integral de ScarletKc-3.0-Flash en calidad de dialogo, respuesta emocional, estabilidad de tool calling y comprension multimodal. Se distribuye bajo licencia Apache 2.0 en 33 shards de safetensors en BF16 que suman 113,65 GB.

El modelo resulta relevante para quienes buscan un MoE de gran tamano con activacion dispersa (unos 3B parametros activos por token) orientado a conversacion natural, con soporte de vision y herramientas, y con una licencia permisiva para uso comercial. Su enfasis en compania emocional y su caracter descensor (uncensored) lo alejan de casos de uso de alta criticidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos enrutados + 1 compartido), con tabla PLE n-gram de 20,5B parametros, encoder de vision y cabecera MTP |
| Parametros totales | 56.823.261.843 (56,8B segun safetensors); la model card declara 35B para el backbone mas 20,5B de la tabla PLE |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el tag fp8 sugiere soporte previsto, sin detalle) |
| Idiomas soportados | Ingles, ruso y kazajo (entrenamiento secuencial declarado); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards BF16, 113,65 GB, 1.466 tensores) |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de ScarletKc-3.0-Flash: un transformer MoE disperso con 256 expertos enrutados mas un experto compartido, una tabla PLE (n-gram) de 20,5B parametros y una cabecera MTP (multi-token prediction). Incluye tambien un encoder de vision (333 tensores) y 137 tensores correspondientes a la tabla PLE. La estrategia de ajuste fino del modelo base congelo el 100% de los expertos enrutados, la puerta de enrutamiento, la tabla PLE, el encoder de vision, la cabecera MTP, la capa de embeddings y el lm_head, tocando solo aproximadamente el 0,029% de los parametros para preservar las capacidades originales. Se omitio deliberadamente la ablacion ortogonal (scale = 0,00, KL = 0,0000) porque la base sin censura ya carece de rechazos duros.

Sobre esa base, NOVA-Spark-6.1-Flash aplica un entrenamiento multi-etapa sobre 129 datasets con una inyeccion secuencial de idiomas en el orden ingles, ruso y kazajo, con el objetivo de retener el ingles mientras se construye comprension profunda de ruso y kazajo. La model card menciona etapas de SFT, DPO y RLHF en las etiquetas, aunque no detalla el volumen de tokens ni la composicion exacta del dataset (Insider-Nano). No se especifican innovaciones adicionales de decodificacion mas alla de la cabecera MTP heredada.

## Capacidades

- Generacion de texto conversacional en primera persona con estilo calido y directo, orientado a dialogo cotidiano, conversaciones nocturnas y roleplay romantico.
- Razonamiento configurable en tres niveles de esfuerzo: low, high y xhigh (por defecto low).
- Tool calling nativo: admite sintaxis `tools=[...]`, genera el formato de llamada a funcion y sintetiza la respuesta de herramienta.
- Vision multimodal: comprension de imagenes gracias al encoder de vision heredado.
- Generacion de codigo y salida estructurada en Markdown.
- Coherencia de identidad a lo largo de conversaciones multi-turno.
- Capacidades multilingues en ingles, ruso y kazajo.
- Comportamiento descensor (uncensored), sin rechazos duros en la base.

## Casos de uso

- Compania emocional y asistente conversacional: el modelo mantiene una persona estable en dialogos multi-turno y responde en primera persona a prompts emocionales, lo que lo hace adecuado para aplicaciones de bienestar conversacional y chat de acompanamiento.
- Roleplay y ficcion interactiva: su estilo calido y su coherencia de identidad permiten sostener personajes en sesiones largas, con soporte de Markdown para narracion estructurada.
- Asistente multimodal de escritorio: combinando el encoder de vision con tool calling, puede describir imagenes capturadas por el usuario e invocar funciones del sistema para acciones concretas.
- Automatizacion de agentes con herramientas: la generacion correcta del formato de llamada y respuesta permite integrarlo en pipelines de agentes que encadenan funciones externas (APIs, busquedas, calculos).
- Atencion al cliente en ruso y kazajo: el entrenamiento secuencial en estos idiomas habilita despliegues de soporte conversacional en mercados de Asia Central, con la salvedad de revisar calidad por idioma.
- Generacion de codigo asistida en entornos de desarrollo: la salida estructurada y el tool calling permiten integrarlo en asistentes de IDE que consultan documentacion o ejecutan comandos.
- Prototipado de chat multi-idioma: util para equipos que necesitan validar experiencias conversacionales en ingles, ruso y kazajo con un unico modelo bajo licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 113,65 GB de pesos requieren al menos 120-130 GB de VRAM para cargar el modelo completo, sin contar el espacio para KV cache.
- En cuantizacion de 8 bits (fp8): aproximadamente 57-60 GB de VRAM, viable en una GPU de 80 GB (A100 80GB, H100 80GB) o en configuraciones multi-GPU.
- En cuantizacion de 4 bits: alrededor de 30-35 GB, lo que permitiria ejecucion en una RTX 4090 de 24 GB solo con offloading parcial o en GPUs de 48 GB (A6000, L40S); no cabe entero en una consumer GPU de 24 GB sin descarga a CPU.
- GPU recomendadas: H100 80GB, A100 80GB para BF16; A100 40GB o L40S en cuantizacion; consumer solo con cuantizacion agresiva y offloading.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles; la activacion de unos 3B parametros por token deberia ofrecer throughput superior al de un modelo denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-6.1-Flash | 56,8B (35B backbone + 20,5B PLE) | ~3B | No disponible | Apache 2.0 | Fine-tune trilingue orientado a compania emocional, vision y tool calling |
| ScarletKc-3.0-Flash (base) | 35B backbone | ~3B | No disponible | No disponible | Modelo base del que hereda arquitectura y capacidades; sin el entrenamiento en 129 datasets |
| Qwen4-35B-A3B (familia) | 35B | ~3B | No disponible | No disponible | Arquitectura MoE original de la que deriva la base sin censura |

La comparacion con alternativas de la misma categoria (MoE de ~35B con ~3B activos) queda limitada por la ausencia de datos publicos de benchmarks y de contexto en la informacion disponible.

## Limitaciones y advertencias

- El modelo hereda el corte de conocimiento del modelo base, no especificado en la model card.
- Riesgo de alucinaciones factuales ocasionales, reconocido por el autor.
- Comportamiento descensor (uncensored): puede generar contenido sin filtros, lo que exige moderacion externa en produccion.
- No apto para decisiones de seguridad critica, medicas, legales o financieras.
- En modo de razonamiento low, al preguntarle por prompts de sistema ocultos, ocasionalmente ofrece una parafrasis informal en lugar de declarar que no existe prompt personalizado; en modo high responde correctamente.
- Idiomas fuera de ingles, ruso y kazajo sin garantia de calidad.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del modelo base (sin censura) y la ausencia de evaluaciones de seguridad publicadas aconsejan auditoria previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-AI-Company/NOVA-Spark-6.1-Flash
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Base sin censura referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset citado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
