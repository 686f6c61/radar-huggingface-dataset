# disillusioned/Huihui-CyberStrike-OffSec-35B-abliterated-Basalt

## Resumen

Huihui-CyberStrike-OffSec-35B-abliterated-Basalt es un empaquetado en formato Basalt del modelo huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated, una variante "abliterated" (sin rechazos) del modelo CyberStrike-OffSec-35B de oyildirim, orientada a tareas de ciberseguridad ofensiva. El autor del empaquetado es disillusioned, y su aportacion principal no es el modelo en si, sino la conversion del checkpoint BF16 a un formato optimizado para inferencia en una unica GPU NVIDIA Blackwell (RTX 5090) mediante el motor Basalt.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con arquitectura `qwen35moe`, derivado de Qwen3.6-35B-A3B, con 35B parametros totales y aproximadamente 3B activos por token. Incluye torre de vision, cabeza MTP (multi-token prediction) usada como drafter para decodificacion especulativa, y una ventana de contexto que en este empaquetado alcanza los 262.144 tokens.

La relevancia de este empaquetado es practica: demuestra que un MoE de 35B puede servirse con contexto de 256k y velocidades de decodificacion de 700-750 tok/s en una GPU de consumo (RTX 5090), combinando cuantizacion NVFP4 de los expertos, Q8_0 en atencion y embeddings, y decodificacion especulativa con la MTP nativa. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen35moe`), con torre de vision y cabeza MTP |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (A3B, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (config Basalt incluida) |
| Tipos de cuantizacion | NVFP4 (4-bit float, grupo 16, escalas FP8) en expertos enrutados; Q8_0 en atencion, expertos compartidos, embeddings y cabeza de salida; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un unico fichero con pesos, tokenizer, chat template, drafter y torre de vision); origen BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE derivado de Qwen3.6-35B-A3B, con expertos enrutados y expertos compartidos, atencion estandar y una cabeza MTP (multi-token prediction) que en este empaquetado se reutiliza como drafter para decodificacion especulativa. Incluye una torre de vision, por lo que admite entradas multimodales de imagen. La arquitectura interna se identifica como `qwen35moe` en el conversor de Basalt.

El proceso de "abliteration" aplicado por huihui-ai elimina los rechazos del modelo original mediante la tecnica de remove-refusals-with-transformers, descrita por el propio autor como una implementacion cruda y de prueba de concepto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La conversion a Basalt sustituye `tokenizer.json` por el de Qwen3.6-35B-A3B (para recuperar el split de marcas combinantes `\p{M}`) y anade `preprocessor_config.json` tomado del mismo modelo, ya que faltaba en el repositorio fuente. Los expertos se cuantizan a NVFP4 sin calibracion (valor por defecto del conversor), lo que implica un redondeo distinto al de la version NVFP4 calibrada publicada por el mismo autor para vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento y respuesta a prompts de ciberseguridad ofensiva sin rechazos (pentesting, reconocimiento, explotacion, analisis de vulnerabilidades), objetivo declarado del modelo.
- Soporte de tool calling / function calling: el servidor Basalt expone la API de OpenAI (`/v1/chat/completions` con tool calls) y la API de mensajes de Anthropic.
- Separacion de razonamiento (reasoning split) en la API, compatible con flujos de agente multi-paso.
- Capacidades multimodales: incluye torre de vision, por lo que procesa imagenes ademas de texto.
- Decodificacion especulativa nativa mediante la cabeza MTP, que acelera la generacion sin drafter externo.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Pentesting asistido: el modelo puede generar y razonar sobre comandos, scripts y tecnicas de explotacion sin los rechazos habituales de modelos alineados, lo que lo hace util en entornos de pruebas de penetracion autorizadas.
- Analisis de vulnerabilidades: con 262k de contexto puede ingerir informes extensos, trazas o codigo fuente completo y correlacionar hallazgos en una sola pasada.
- Automatizacion de agentes de seguridad: el soporte de tool calling y de la API de OpenAI/Anthropic permite integrarlo en pipelines de agentes que invocan escaneres, shells o APIs externas en varios pasos.
- Red teaming de modelos: sirve como modelo de referencia sin censura para evaluar la eficacia de filtros de seguridad y clasificadores de contenido.
- Generacion de codigo ofensivo y scripts de automatizacion: util para producir PoCs, scripts de reconocimiento o herramientas internas, con la ventaja de su velocidad de decodificacion en RTX 5090.
- Procesamiento de documentacion tecnica multimodal: al incluir vision, puede analizar capturas de paneles, diagramas de red o interfaces para extraer informacion en flujos de auditoria.
- Despliegue local de bajo coste: un unico RTX 5090 sirve el modelo completo con contexto de 256k, lo que permite montar un asistente de seguridad on-premise sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rendimiento de inferencia en RTX 5090 con Basalt v0.7.1 y KV int8:

| Metrica | Basalt v0.7.1 (este pack, MTP) | vLLM 0.34.0 (NVFP4 calibrado, sin drafter) |
|---|---|---|
| Contexto que cabe | 262.144 | 131.072 |
| Decodificacion, codigo / chat | 700-750 / 430-480 tok/s | 181-186 / 181-187 tok/s |
| Decodificacion con 9k / 74k en contexto | 438 / 324 tok/s | 180 / 158 tok/s |
| Decodificacion a 148k / 245k de contexto | 141 / 178 tok/s | no disponible |
| Prefill, 9k / 74k | 25.7k / 20.4k tok/s | 12.5k / 11.1k tok/s |
| Prefill, 245k / 120k | 11.1k / no disponible tok/s | no disponible / 8.6k tok/s |
| Needle recall | 4/4 a 64k y 240k | 4/4 a 120k |
| Dos peticiones simultaneas | no disponible | 154-175 tok/s cada una, 207 total |

Nota del autor: los expertos de Basalt estan sin calibrar mientras los de vLLM estaban calibrados, por lo que el redondeo no es equivalente entre ambas configuraciones.

## Requisitos de hardware

- GPU: NVIDIA Blackwell con sm_120, probado en RTX 5090. El motor Basalt es especifico de esta arquitectura; no se documenta soporte para A100, H100 ni generaciones anteriores.
- VRAM: el repositorio ocupa 22,6 GB; el modelo completo (pesos, tokenizer, drafter, torre de vision) va en un unico fichero `.basalt` y cabe en los 32 GB de una RTX 5090 con contexto de 262.144 tokens y KV int8.
- Consumer GPU: si, en RTX 5090. No se indica compatibilidad con otras GPU de consumo.
- Despliegue: motor Basalt v0.7.1 (licencia MIT), construido con su Dockerfile (probado con Podman; Docker equivalente) y el argumento `BASALT_MODELS=qwen35moe`. El servidor expone la API de OpenAI y la API de mensajes de Anthropic en el puerto 8080.
- Alternativa: existe una version NVFP4 en formato compressed-tensors para vLLM 0.34.0 (disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4), con contexto de 131.072 y menor throughput.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 700-750 tok/s en codigo y prefill de hasta 25.7k tok/s a 9k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Basalt, RTX 5090) | 35B totales, ~3B activos | 262.144 | 700-750 tok/s decodificacion en codigo | Apache-2.0 | HF, motor Basalt |
| disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 (vLLM) | 35B totales, ~3B activos | 131.072 | 181-186 tok/s decodificacion | Apache-2.0 | HF, vLLM 0.34.0 |
| huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated (BF16) | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | HF, transformers/llama.cpp |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | HF |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a alternativas; la comparativa se limita a parametros, contexto, throughput y licencia.

## Limitaciones y advertencias

- Modelo "abliterated": los rechazos se han eliminado de forma deliberada, por lo que puede generar contenido ofensivo, peligroso o ilegal. Su uso en produccion requiere filtros y supervision adicionales.
- El autor del abliteration lo describe como una prueba de concepto cruda; la calidad del modelo puede degradarse respecto al original en tareas generales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de robustez publicados.
- Los expertos NVFP4 estan sin calibrar, lo que puede introducir un error de cuantizacion mayor que la version calibrada para vLLM.
- Idiomas soportados no documentados; el tokenizer se sustituye por el de Qwen3.6 para preservar marcas combinantes, pero no se garantiza un comportamiento multilingue verificado.
- Dependencia de hardware muy especifica: el motor Basalt solo funciona en NVIDIA Blackwell (sm_120); no hay soporte documentado para otras GPU.
- El modelo base declara Apache-2.0, pero la cadena de atribucion (CyberStrike-OffSec-35B, Qwen3.6-35B-A3B) debe revisarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del empaquetado.
- El uso de un modelo sin censura para ciberseguridad ofensiva puede tener implicaciones legales segun la jurisdiccion; se recomienda limitarlo a entornos autorizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/disillusioned/Huihui-CyberStrike-OffSec-35B-abliterated-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated
- Modelo original sin abliteration: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B
- Version NVFP4 para vLLM: https://huggingface.co/disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4
- Modelo Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
