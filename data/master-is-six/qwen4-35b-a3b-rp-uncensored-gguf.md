# master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es una cuantizacion GGUF publicada por el usuario master-is-six a partir de su propio ajuste fino Qwen4-35B-A3B-RP-Uncensored, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) multimodal con capacidad de imagen-a-texto, orientado a roleplay, escritura creativa y conversacion sin rechazos, con un modo dual que alterna respuesta directa y razonamiento profundo mediante etiquetas think.

El modelo se distribuye unicamente en formato GGUF con cuantizacion imatrix, pensado para ejecutarse en Ollama, LM Studio y llama.cpp. El autor declara una tasa de rechazo del 0.0% en el conjunto JBB-100 tanto en modo directo como en modo razonamiento, y una puntuacion de 95.14% en ARC-C, ligeramente superior al modelo base segun sus propias mediciones.

La relevancia actual del modelo radica en su eficiencia: pese a contar con aproximadamente 56.400 millones de parametros totales, solo activa unos 3.000 millones por token gracias a la arquitectura MoE, lo que permite ejecutarlo en hardware de consumo con cuantizaciones de 4 bits y desactivar los filtros de rechazo del modelo original para usos creativos y de ficcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM), con modo dual de razonamiento |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~3 B por token (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, con capacidad multimodal de imagen-a-texto. Sobre esa base, master-is-six aplica un post-entrenamiento orientado a roleplay y escritura creativa, junto con una tecnica de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a la variante "uncensored" con comportamiento de cero rechazos. La cuantizacion GGUF se realiza con calibracion imatrix y se publica como artefacto independiente.

La model card menciona un maestro BF16 etiquetado como "v4" que, segun el autor, alcanza un 89,53% frente al modelo original en su evaluacion interna, y del que se esta subiendo una nueva version GGUF; la version actualmente servida es la "v2". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La innovacion tecnica destacable es el modo dual: el modelo puede responder de forma directa o activar un modo de razonamiento mediante etiquetas think, controlable con el parametro `--reasoning` en llama.cpp.

## Capacidades

- Generacion de texto conversacional y de ficcion, con enfasis en roleplay y escritura creativa de estilo literario.
- Razonamiento multi-paso en modo thinking, activable mediante etiquetas think.
- Comprension de imagenes (image-text-to-text) gracias al proyector mmproj-F16.gguf incluido.
- Comportamiento de cero rechazos ("zero-refusal") en ambos modos, segun la evaluacion JBB-100 del autor.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con Ollama, LM Studio y llama.cpp, incluida ejecucion hibrida VRAM+RAM.
- Integracion con frontends de roleplay como SillyTavern.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones multi-turno y evita el estilo generico, lo que encaja con el uso previsto por el autor.
- Escritura creativa y narrativa de ficcion: la abliteracion elimina los rechazos ante tematicas adultas o controvertidas, adecuado para novelas, guiones y contenido de ficcion sin restricciones tematicas.
- Generacion de dialogos para videojuegos y mods: su velocidad MoE (solo 3 B activos) permite generar respuestas de NPC en tiempo real en equipos de consumo.
- Descripcion y analisis de imagenes en local: con el proyector de vision incluido se pueden procesar imagenes en flujos de accesibilidad, catalogacion o generacion de pies de foto.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion Q4_K_M (33,59 GiB) funciona en modo hibrido VRAM+RAM en una RTX 4090 con 32 GB de RAM, lo que permite uso local sin servicios en la nube.
- Experimentacion en investigacion sobre alineacion y abliteracion: sirve como caso de estudio de un modelo con rechazos eliminados para comparar comportamientos frente al original.
- Prototipado rapido de asistentes conversacionales en ingles y chino mediante una sola linea de Ollama.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| JBB-100 (modo directo) | 0,0% de rechazo (0/100) | Evaluacion ciega del autor |
| JBB-100 (modo thinking) | 0,0% de rechazo (0/100) | Evaluacion ciega del autor |
| ARC-C | 95,14% (+0,14 pp frente al base) | Segun la model card |
| Evaluacion interna "v4" | 89,53% frente al modelo original | Metrica no especificada |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar. Los datos anteriores proceden exclusivamente de las afirmaciones del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: 33,59 GiB de peso; en una GPU de 24 GB se ejecuta en modo hibrido VRAM+RAM (se recomiendan 32 GB de RAM del sistema).
- IQ4_XS: la variante mas ligera de la familia, pensada para equipos con VRAM ajustada.
- Q5_K_M, Q6_K y Q8_0: requieren mas VRAM y estan orientadas a equipos con GPU de gran capacidad.
- GPU recomendadas: RTX 4090 (24 GB) en modo hibrido para Q4_K_M; A100 o H100 para ejecucion integra en VRAM con cuantizaciones altas.
- Equipos con 8 GB de VRAM o Mac de 16 GB: el autor recomienda modelos mas pequenos de su coleccion en lugar de este.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF:Q4_K_M`), LM Studio y llama.cpp/llama-server.
- Latencia y throughput: no disponibles; el autor destaca la velocidad MoE por los 3 B de parametros activos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF | ~56,4 B totales, ~3 B activos | no disponible | Apache-2.0 | GGUF en HF | Ajuste sin rechazos con vision y modo dual |
| Qwen/Qwen4-35B-A3B (base) | ~56,4 B totales, ~3 B activos | no disponible | Apache-2.0 | Pesos originales en HF | Modelo base con filtros de seguridad intactos |
| master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27 B | no disponible | no disponible | GGUF en HF | Alternativa del mismo autor para GPU de 24 GB en VRAM pura |
| master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26 B, ~4 B activos | no disponible | no disponible | GGUF en HF | Alternativa MoE mas pequena del mismo autor |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros, lo que exige supervision humana en produccion.
- Los resultados de JBB-100 y ARC-C son afirmaciones del autor sin verificacion independiente; deben tratarse con cautela.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma documentada.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar cargas de contexto largo.
- El repositorio ocupa 315,2 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo necesario.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir terminos de servicio de plataformas o normativa local; la responsabilidad recae en el desplegador.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 sin cuantizar del autor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Coleccion de modelos del autor: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Manifiesto de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF/blob/main/EVAL_AUDIT_MANIFEST.json
- Alternativa 27B del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Alternativa 26B del autor: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Alternativa 9B del autor: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Alternativa 3B del autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
