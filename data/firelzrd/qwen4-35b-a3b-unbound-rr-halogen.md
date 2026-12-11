# firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen

## Resumen

Qwen4-35B-A3B-Unbound-RR-Halogen es un checkpoint cuantizado en formato halogen (`.hgn`, ht4) del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario firelzrd. Se trata de una variante "Repetition-Reduced" (RR) en la que se han desactivado las cabezas de atención 9 y 12 de la última capa para reducir la tendencia del modelo a quedarse atrapado en bucles de repetición durante el razonamiento. No es una arquitectura de capas en bucle, sino una modificación puntual sobre los pesos.

El modelo está pensado para servirse con la imagen halogen-flash-server sobre hardware AMD Strix Halo (gfx1151). El autor lo marca explícitamente como "candidato": solo se ha medido el efecto sobre los bucles, no la calidad general, y no se han ejecutado benchmarks de precisión. El checkpoint pesa 17,1 GiB y se acompaña de una tabla n-gram de 19 GiB y del tokenizer.

La relevancia de esta ficha es doble: por un lado documenta una técnica de mitigación de bucles basada en ablación de cabezas de atención aplicada directamente sobre el fichero cuantizado (sin recuantizar); por otro, ilustra el ecosistema emergente de formatos de pesos específicos para aceleradores AMD. La licencia del modelo es Apache-2.0, aunque el modelo base impone una obligación de atribución adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B); no es una arquitectura de capas en bucle |
| Parametros totales | 35B (según el nombre del modelo base; no confirmado en la informacion proporcionada) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura; no confirmado) |
| Longitud de contexto | No disponible (la medición se hizo con ~145k tokens de contexto, pero no se especifica el máximo soportado) |
| Tipos de cuantizacion | ht4 (formato halogen `.hgn`); tabla n-gram separada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con obligación de atribución a "Qwen4-35B-A3B-Unbound by nokeep" para uso como servicio hospedado, API o producto) |
| Formato de pesos | `.hgn` (halogen ht4), más tokenizer y tabla n-gram `.hgn` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) desarrollado por Alibaba Cloud, con aproximadamente 35B parámetros totales y unos 3B activos por token. Sobre esa base, nokeep publicó la variante Unbound. El presente checkpoint es una cuantización ht4 realizada con `halogen quant` (halogen 0.22.x, gfx1151) sobre `nokeepai/Qwen4-35B-A3B-Unbound`, usando un corpus de calibración de 706 ejemplos de fuentes públicas (biblioteca estándar de Python, glaive-function-calling-v2, Wikipedia en japonés e inglés, GSM8K y databricks-dolly-15k-ja).

La innovación técnica destacable es el método de edición: en lugar de recuantizar, el autor aplicó la modificación RR directamente sobre el fichero `.hgn`. En el tensor `layers.39.self_attn.o_proj.suh` (vector de signos f16 de 4096 entradas, todas exactamente ±1) se pusieron a 0 las 512 entradas correspondientes a las cabezas 9 y 12 (índices 2304-2559 y 3072-3327), lo que anula exactamente esas columnas de entrada de la matriz. Se actualizó el checksum de la tabla de ese tensor; 514 bytes del fichero difieren del original y `halogen verify` pasa correctamente (1687 tensores, checksums OK). El fichero conserva su nombre original y es el nombre del repositorio el que lo distingue. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en modo "thinking", con mitigación parcial de bucles de repetición.
- Soporte de conversaciones agénticas de codificación de contexto largo (se midió con ~145k tokens de contexto).
- Capacidad de razonamiento multi-paso y uso prolongado en tareas de agente.
- Soporte de function calling heredado del modelo base (el corpus de calibración incluye glaive-function-calling-v2).
- Capacidades multilingües: no confirmadas explícitamente; el corpus de calibración incluye japonés e inglés.
- Decodificación especulativa mediante un drafter separado (`qwen4-35b-a3b-drafter-v2.hgn`), no incluido en el repositorio.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Servicio de agente de codificación sobre AMD Strix Halo: el modelo puede gestionar sesiones largas de conversación agéntica (se midió con ~145k tokens de contexto) y la edición RR reduce la probabilidad de que entre en bucles infinitos de razonamiento, un fallo crítico en pipelines autónomos.
- Despliegue local en hardware de escritorio AMD: al estar empaquetado en formato `.hgn` y servirse con halogen-flash-server vía contenedor Podman, permite ejecutar un MoE de 35B en un equipo con GPU integrada Strix Halo, sin depender de CUDA.
- Generación de código asistida en producción: el soporte de function calling y el contexto largo lo hacen apto para integrarse en flujos de CI/CD o asistentes de IDE, siempre que se valide la calidad con benchmarks propios, dado que el autor no los ha ejecutado.
- Investigación sobre mitigación de bucles: el checkpoint sirve como caso de estudio reproducible de ablación de cabezas de atención aplicada sobre pesos cuantizados, con metodología de medición documentada (12 prompts propensos a bucles × 2 muestras).
- Prototipado de asistentes conversacionales multi-turno: la ventana de contexto medida (~145k tokens) permite mantener historiales extensos, aunque no se especifica el máximo oficial.
- Evaluación comparativa de formatos de pesos: útil para equipos que comparan halogen frente a GGUF o safetensors en aceleradores AMD, ya que el autor documenta el proceso de verificación y los checksums.

## Benchmarks y rendimiento

El autor solo ha medido el efecto sobre bucles de repetición. No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Medición de bucles (replay de conversaciones agénticas reales, ~145k tokens de contexto, 12 prompts propensos a bucles × 2 muestras, sampler por defecto del servidor, Strix Halo gfx1151, halogen 0.22.4):

| Métrica | `unbound-ht4.hgn` sin parchear | Este fichero (RR) |
|---|---|---|
| Generaciones con bucle | 16/24 (67%) | 9/24 (38%), p = 0,08 (Fisher, dos colas) |
| Tokens medios por generación | 4747 | 3831 |
| Prompts que no entraban en bucle antes | 0/8 | 0/8 |

En una build QEngine del mismo modelo, la misma edición dio 16/24 → 7/24 (p = 0,02), según la model card BF16. Con temperatura 0, 5 de 6 prompts de prueba divergen del fichero sin parchear en los primeros cientos de caracteres, lo que confirma que la edición está activa.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 17,1 GiB y la tabla n-gram 19 GiB; el total del repositorio es de 38,9 GB. Se necesita además el drafter de decodificación especulativa (no incluido) y memoria para el pool KV (la medición usó `HALOGEN_KV_POOL_POSITIONS=2097152` y `HALOGEN_KV_SLOTS=8`).
- GPU objetivo: AMD Strix Halo (gfx1151); el servidor requiere `/dev/kfd` y `/dev/dri`.
- No se documenta compatibilidad con GPU NVIDIA ni consumer GPU convencionales; el formato `.hgn` es específico del stack halogen.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.22.4` vía Podman, con `HALOGEN_WEIGHTS_LOCK=1` y `--ulimit memlock=-1:-1`.
- Latencia y throughput: no disponibles; solo se reporta el número medio de tokens generados por respuesta (4747 sin parchear frente a 3831 con RR).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (RR-Halogen) | 35B totales / ~3B activos | No disponible (~145k medidos) | `.hgn` ht4 | Apache-2.0 + atribución | Bucles reducidos 67% → 38% (p = 0,08) |
| `firelzrd/Qwen4-35B-A3B-Unbound-RR` (BF16) | 35B totales / ~3B activos | No disponible | BF16 (QEngine) | Apache-2.0 + atribución | Misma edición RR; bucles 16/24 → 7/24 (p = 0,02) |
| `nokeepai/Qwen4-35B-A3B-Unbound` | 35B totales / ~3B activos | No disponible | No disponible | Apache-2.0 + atribución | Modelo base sin edición RR |
| `Qwen/Qwen4-35B-A3B` | 35B totales / ~3B activos | No disponible | No disponible | Apache-2.0 | Modelo original de Alibaba Cloud |

## Limitaciones y advertencias

- Estado "candidato": solo se ha medido el efecto sobre bucles; no hay benchmarks de calidad ni medición de KL, por lo que se desconoce el impacto de la ablación de cabezas sobre la precisión.
- Metodología de medición débil: todas las muestras de bucle provienen de una única sesión, con 24 muestras por celda y un detector heurístico de bucles (≥30% de 8-gramas repetidos y un 8-grama repetido cinco o más veces); el resultado principal no alcanza significación estadística (p = 0,08).
- La edición RR no elimina los bucles: 8 prompts que antes no entraban en bucle siguen sin entrar, pero 9 de 24 generaciones siguen loopando.
- Obligación de atribución: quien ofrezca el modelo o un derivado como servicio hospedado, API o parte de un producto debe acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai, según el NOTICE del modelo base.
- Dependencia del stack halogen: el formato `.hgn` solo se sirve con halogen-flash-server; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- El drafter de decodificación especulativa no está incluido y debe descargarse por separado desde `peonist-ai/halogen-qwen4-35b-a3b-ht4`.
- Idiomas soportados y longitud máxima de contexto no documentados; riesgo de alucinación no evaluado.
- Riesgo de sesgos del modelo base no evaluado en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR-Halogen
- Modelo base (BF16, misma edición RR): https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Modelo base original de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del servidor halogen: https://github.com/peonist-ai/halogen-flash-server
- Checkpoint halogen con drafter: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Discusión sobre ablación de cabezas: discussion #130 en `Qwen/Qwen4-35B-A3B`
- nokeep: https://nokeep.ai
