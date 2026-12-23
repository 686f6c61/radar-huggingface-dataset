# disillusioned/Huihui-CyberStrike-OffSec-35B-abliterated-Basalt

## Resumen

Huihui-CyberStrike-OffSec-35B-abliterated-Basalt es un paquete de inferencia cuantizado en formato Basalt del modelo huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated, una variante "abliterated" (sin rechazos) del modelo base oyildirim/CyberStrike-OffSec-35B, orientado a seguridad ofensiva y pentesting. El paquete lo publica el usuario disillusioned y esta pensado para servir el modelo en una unica GPU NVIDIA Blackwell (RTX 5090, sm_120) con el motor Basalt.

La arquitectura subyacente es `qwen35moe`, un transformer de mezcla de expertos (MoE) derivado de Qwen/Qwen3.6-35B-A3B, con 35B de parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B del modelo base. El paquete Basalt convierte el checkpoint BF16 a NVFP4 (4 bits, grupo de 16, escalas FP8) para los expertos enrutados y a Q8_0 para atencion, expertos compartidos, embeddings y cabeza de salida, e incluye la torre de vision y una cabeza MTP como drafter para decodificacion especulativa.

Su relevancia es practica: demuestra que un MoE de 35B puede servirse a 262 144 tokens de contexto en una sola RTX 5090 con velocidades de decodificacion de 430-750 tok/s (v0.7.1) o 476-1 047 tok/s (v0.10.0), frente a los 181-187 tok/s de vLLM con NVFP4 y sin drafter en la misma GPU. Es, por tanto, un pack orientado a rendimiento y despliegue local, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen35moe`, derivado de Qwen3.6-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun sufijo A3B del modelo base; no confirmado en la ficha) |
| Longitud de contexto | 262 144 tokens (configurado en `basalt_config.json` con KV cache int8) |
| Tipos de cuantizacion | NVFP4 (4-bit float, grupo 16, escalas FP8) para expertos enrutados; Q8_0 (8-bit) para atencion, expertos compartidos, embeddings y cabeza de salida; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un unico fichero con pesos, tokenizer, chat template, drafter y torre de vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (`qwen35moe`) derivado de Qwen/Qwen3.6-35B-A3B, con 35B de parametros totales y aproximadamente 3B activos por token. El pack Basalt es una conversion del checkpoint BF16 original mediante el convertidor de Basalt: los expertos enrutados se almacenan en NVFP4 (4 bits, grupo de 16, escalas FP8) sin calibrar (valor por defecto del convertidor), mientras que atencion, expertos compartidos, embeddings y cabeza de salida se guardan en Q8_0. La torre de vision y la plantilla de chat se conservan tal cual del modelo fuente, y la cabeza MTP propia del modelo se usa como drafter para decodificacion especulativa.

Dos ficheros se tomaron de Qwen/Qwen3.6-35B-A3B en lugar de los del modelo fuente: `tokenizer.json` (el del fuente habia perdido `\p{M}` en el split del pre-tokenizer, necesario para que los acentos y marcas combinantes hagan round-trip exacto) y `preprocessor_config.json` (ausente en el repo fuente, con configuracion de vision identica a la de Qwen3.6). El modelo base, a su vez, es una version "abliterated" de oyildirim/CyberStrike-OffSec-35B creada con la tecnica de abliteration de remove-refusals-with-transformers, un procedimiento de prueba de concepto para eliminar rechazos sin usar TransformerLens. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto con modo de razonamiento separado (el servidor Basalt expone reasoning split en la API OpenAI).
- Soporte de tool calling / function calling a traves de `/v1/chat/completions` y de la API Anthropic Messages.
- Capacidades de vision: el paquete incluye la torre de vision del modelo fuente.
- Decodificacion especulativa con la cabeza MTP del propio modelo como drafter.
- Contexto largo: 262 144 tokens configurados, con needle recall 4/4 a 64k y 240k tokens.
- Orientacion a seguridad ofensiva y pentesting: el modelo base es CyberStrike-OffSec-35B, afinado para tareas de seguridad ofensiva.
- Sin censura: variante abliterated que elimina los rechazos del modelo original.
- Capacidades multilingues: no disponibles (no se especifican idiomas en la ficha).

## Casos de uso

- Pentesting asistido y analisis de vulnerabilidades: el modelo esta afinado para seguridad ofensiva (CyberStrike-OffSec) y sin rechazos (abliterated), por lo que puede generar y discutir tecnicas de explotacion, payloads y analisis de CVEs en entornos controlados de laboratorio.
- Automatizacion de reconocimiento en red: con tool calling y la API OpenAI/Anthropic, puede orquestar llamadas a herramientas (nmap, nuclei, scripts propios) en pipelines de evaluacion de seguridad.
- Generacion de codigo de exploits y PoCs en entornos de investigacion: el rendimiento de decodificacion en codigo (700-750 tok/s en v0.7.1, 1 047 tok/s en modo estructurado en v0.10.0) lo hace adecuado para bucles iterativos de generacion y correccion de codigo.
- Analisis de documentos largos de seguridad (informes, logs, trazas): con 262 144 tokens de contexto y needle recall 4/4 a 240k, puede procesar informes extensos o volcados de logs en una sola pasada.
- Despliegue local en estacion de trabajo con una RTX 5090: el pack Basalt esta disenado para servir el modelo en una unica GPU Blackwell con 262k de contexto, util para investigadores que no tienen acceso a clusters.
- Evaluacion comparativa de cuantizaciones: el pack incluye benchmarks frente a vLLM con NVFP4, por lo que sirve como referencia para decidir entre motores de inferencia en produccion local.
- Asistente de razonamiento con vision: al conservar la torre de vision, puede usarse en tareas que combinen texto e imagen, como analisis de capturas de pantalla o diagramas de red.

## Benchmarks y rendimiento

Basalt benchmark `community-1` (v0.10.0), RTX 5090, KV cache int8, medicion en frio en proceso nuevo:

| Test | tok/s | Draft accept | Draft len |
|---|---:|---:|---:|
| Prefill, 16 384 tokens | 25 854 | — | — |
| Prefill, 65 536 tokens | 21 692 | — | — |
| Decode — conversacion | 476 | 60.5% | 1.8 |
| Decode — estructurado | 1 047 | 97.3% | 6.2 |
| Decode — prosa | 483 | 56.6% | 2.0 |

Decode combinado en frio: 834 tok/s. Hardware: RTX 5090 (600 W, PCIe 5.0 x16), Ryzen 9 9950X3D, 64 GB RAM, Basalt 0.10.0.

Velocidades con Basalt v0.7.1 (RTX 5090, KV int8):

| Metrica | Valor |
|---|---|
| Decode, codigo / chat, una peticion | 700-750 / 430-480 tok/s |
| Decode con 9k / 74k / 148k / 245k de contexto | 438 / 324 / 141 / 178 tok/s |
| Prefill a 9k / 74k / 245k | 25.7k / 20.4k / 11.1k tok/s |
| Needle recall a 64k y 240k | 4/4, 4/4 |

Comparativa Basalt v0.7.1 frente a vLLM 0.34.0 (NVFP4 calibrado, FP8 KV, sin drafter) en la misma RTX 5090:

| Metrica | Basalt v0.7.1 | vLLM 0.34.0 |
|---|---|---|
| Contexto que cabe | 262 144 | 131 072 |
| Decode, codigo / chat | 700-750 / 430-480 tok/s | 181-186 / 181-187 tok/s |
| Decode con 9k / 74k de contexto | 438 / 324 tok/s | 180 / 158 tok/s |
| Prefill, 9k / 74k de prompt | 25.7k / 20.4k tok/s | 12.5k / 11.1k tok/s |
| Prefill, 120k de prompt | (245k: 11.1k tok/s) | 8.6k tok/s |
| Needle recall | 4/4 a 64k y 240k | 4/4 a 120k |
| 2 peticiones simultaneas | — | 154-175 tok/s cada una, 207 total |

Nota del autor: los expertos de Basalt estan sin calibrar (valor por defecto del convertidor) mientras que el NVFP4 de vLLM tenia todos los expertos calibrados, por lo que no es el mismo redondeo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22.6 GB en disco; con KV cache int8 y 262 144 tokens de contexto cabe en una RTX 5090 (32 GB). No se da una cifra exacta de VRAM en uso.
- GPU recomendadas: NVIDIA Blackwell sm_120, en concreto RTX 5090 (unica GPU validada en los benchmarks). El motor Basalt es especifico para Blackwell; no hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en RTX 5090. No se indica compatibilidad con otras GPU consumer.
- Opciones de despliegue: Basalt (v0.7.1, MIT) mediante Docker/Podman, con servidor compatible con OpenAI API y Anthropic Messages API en el puerto 8080. El modelo base (safetensors) puede usarse con llama.cpp segun la model card original, que menciona la cabeza MTP para llama.cpp.
- Latencia y throughput estimados: prefill 25.7k-25.9k tok/s a 9k-16k tokens; decode 430-750 tok/s (v0.7.1) y 476-1 047 tok/s (v0.10.0) segun tipo de tarea; a 245k de contexto, decode 178 tok/s y prefill 11.1k tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 5090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-CyberStrike-OffSec-35B-abliterated-Basalt | 35B MoE (~3B activos) | 262 144 | Decode 430-750 tok/s (v0.7.1); 476-1 047 tok/s (v0.10.0) | Apache-2.0 | Hugging Face, formato `.basalt` |
| disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4 (vLLM) | 35B MoE (~3B activos) | 131 072 | Decode 181-187 tok/s; prefill 12.5k tok/s a 9k | Apache-2.0 (heredada) | Hugging Face, compressed-tensors NVFP4 |
| huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated (BF16) | 35B MoE (~3B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.6-35B-A3B | 35B MoE (~3B activos) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa principal es frente a la variante NVFP4 para vLLM del mismo modelo: Basalt ofrece el doble de contexto (262k frente a 131k), decodificacion 3-4x mas rapida y prefill ~2x mas rapido, a cambio de expertos sin calibrar y de estar atado a GPU Blackwell.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los rechazos del modelo original, por lo que puede generar contenido danino o ilegal sin filtros. Uso bajo responsabilidad del operador.
- Orientado a seguridad ofensiva: el modelo base esta afinado para pentesting y seguridad ofensiva; su uso en produccion requiere controles de acceso y registro.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; el modelo es una variante abliterated de un fine-tune, sin datos de calibracion.
- Expertos sin calibrar: el redondeo NVFP4 de los expertos enrutados es el valor por defecto del convertidor, no calibrado, lo que puede degradar la calidad frente a una cuantizacion calibrada.
- Dependencia de hardware: el motor Basalt solo soporta NVIDIA Blackwell (sm_120, RTX 5090). No es desplegable en A100, H100 ni RTX 4090 con este formato.
- Motor Basalt en version 0.7.1 para el paquete de serving (MIT), mientras que los benchmarks de v0.10.0 son de una version posterior; las cifras de rendimiento no son directamente comparables entre versiones.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue.
- El repositorio fuente tenia el `tokenizer.json` sin `\p{M}` en el pre-tokenizer; el pack lo sustituye por el de Qwen3.6, pero cualquier uso del modelo base original con acentos puede presentar problemas de round-trip.
- La licencia Apache-2.0 se hereda del modelo base; no hay restricciones adicionales documentadas, pero el uso de un modelo sin censura en produccion puede incumplir politicas de proveedores o normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Huihui-CyberStrike-OffSec-35B-abliterated-Basalt
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated
- Modelo original CyberStrike-OffSec-35B: https://huggingface.co/oyildirim/CyberStrike-OffSec-35B
- Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante NVFP4 para vLLM: https://huggingface.co/disillusioned/Huihui-CyberStrike-Offsec-35B-abliterated-NVFP4
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
