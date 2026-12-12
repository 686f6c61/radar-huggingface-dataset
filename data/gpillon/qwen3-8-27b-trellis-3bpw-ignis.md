# gpillon/Qwen3.8-27B-trellis-3bpw-ignis

## Resumen

Qwen3.8-27B-trellis-3bpw-ignis es un artefacto de inferencia empaquetado por gpillon para el servidor ignis, no un checkpoint reentrenado. Contiene el cuerpo y la cabeza de salida del cuantizado EXL3 de turboderp `turboderp/Qwen3.8-27B-exl3` (rama `SC_3.00bpw_H4`, revisión `86b95530f9d365d90dd24d01a997a8de0cdf6c55`) repackado bit a bit en un contenedor `.ninfer` v2, junto con el resto de componentes del artefacto de 32 GB (embedding de tokens en 8 bits, normas, parámetros de Gated DeltaNet, drafter DFlash2 y su cabeza de borrador, capa MTP, torre de visión, tokenizer y plantilla de chat) copiados byte a byte. El modelo base es Qwen/Qwen3.8-27B, un transformer de 27B parámetros con atención híbrida y decodificación especulativa.

La relevancia del artefacto es de despliegue: permite servir un modelo de 27B con 262.144 tokens de contexto y dos carriles de decodificación simultáneos dentro de un presupuesto de 16 GiB de VRAM, apuntando a tarjetas Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti, 5080) y a tarjetas RTX 30 y RTX 40 (3090, 3090 Ti, 4090 y RTX 40 de 16 GB), que carecen de tensor cores FP4 para el artefacto NVFP4 de 32 GB. Según el autor, el cuerpo cuantizado queda más cerca de BF16 que el artefacto NVFP4 al que sustituye, con divergencia KL de 0,77-0,82x respecto a este último.

El formato propietario implica una dependencia estricta: solo ignis lee el archivo, y no es un checkpoint de Transformers, safetensors, GGUF ni un modelo EXL3 directamente cargable. El artefacto se sirve desde ignis v0.8.0 en Blackwell y desde v0.10.0 en RTX 30/40, con API compatible con OpenAI y Playground integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (incluye Gated DeltaNet) y decodificación especulativa DFlash2; capa MTP |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (dos carriles, dentro de 16 GiB, perfil `rtx-16gb`) |
| Tipos de cuantizacion | Cuerpo y cabeza de salida EXL3 3,00 bpw (trellis, rama `SC_3.00bpw_H4`); embedding de tokens en 8 bits; resto de componentes en el formato del artefacto de 32 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.ninfer` v2 (solo ignis); no es safetensors, GGUF ni EXL3 cargable |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atención híbrida que combina capas de atención estándar con Gated DeltaNet, según los componentes preservados en el artefacto (normas y parámetros de Gated DeltaNet). Incorpora una capa MTP (multi-token prediction) y un drafter DFlash2 con su propia cabeza de borrador para decodificación especulativa con 7 tokens de borrador por ronda en el perfil por defecto. Dispone además de una torre de visión para entrada de imágenes, con hasta 4.096 tokens de visión por imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. El artefacto en sí no fue reentrenado ni recuantizado: el autor declara que el cuerpo EXL3 se repackó bit a bit conservando los tensores trellis, `suh` y `svh` tal como los almacena la rama de origen, y que el resto de componentes se copió byte a byte del artefacto de 32 GB.

## Capacidades

- Generación de texto conversacional y de código, orientada al patrón de carga de un agente de programación (un agente principal más subagentes en la misma tarjeta).
- Decodificación especulativa con DFlash2 (7 tokens de borrador por ronda en el perfil `rtx-16gb`), integrada en el servidor.
- Entrada de imágenes mediante torre de visión, con hasta 4.096 tokens de visión por imagen; desde ignis v0.9.3 la torre y el pool de embedding residen en RAM de host fijada, por lo que sin imagen en vuelo la visión no consume contexto.
- Reutilización de prompt entre peticiones (prompt reuse) y guarda contra bucles de razonamiento, ambas en el binario del servidor.
- Servicio compatible con la API de OpenAI en `/v1` y Playground en `/ui/`, con métricas Prometheus.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada (el artefacto declara `pipeline_tag: text-generation` y la etiqueta `conversational`, sin detallar function calling).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación en estación de trabajo con GPU de 16 GB: ignis está perfilado para la carga de un agente principal más subagentes; con 262.144 tokens de contexto y dos carriles de decodificación, el modelo mantiene el estado de un repositorio y de varias tareas hijas sin salir de la VRAM de una RTX 5060 Ti 16 GB.
- Asistente conversacional de contexto largo: la ventana de 262.144 tokens permite adjuntar documentación extensa o historiales de conversación prolongados sin truncado agresivo, manteniendo dos sesiones simultáneas en la misma tarjeta.
- Revisión de código y análisis de repositorios: la reutilización de prompt entre peticiones reduce el coste de prefill cuando se itera sobre el mismo fichero o diff, un patrón habitual en revisión asistida.
- Procesamiento de documentos con imágenes: la torre de visión admite capturas de pantalla, diagramas o páginas escaneadas hasta 4.096 tokens por imagen, útil para extracción de información de documentación técnica o interfaces.
- Despliegue en hardware sin tensor cores FP4: en RTX 3090, 3090 Ti, 4090 y RTX 40 de 16 GB, este artefacto es la vía para servir el 27B con el drafter DFlash2, ya que el artefacto NVFP4 exige Blackwell.
- Servicio local compatible con OpenAI para herramientas internas: al exponer `/v1`, se puede apuntar cualquier cliente compatible (SDKs de OpenAI, frameworks de agentes) a `http://127.0.0.1:8000/v1` sin adaptadores propietarios.
- Evaluación de cuantizaciones en producción: con divergencia KL declarada de 0,77-0,82x frente al artefacto NVFP4, sirve para comparar calidad y velocidad entre el cuerpo de 3 bpw y el de 32 GB en el mismo build de ignis.

## Benchmarks y rendimiento

Datos declarados por el autor. Las cifras de velocidad y contexto se midieron en una RTX 5090 limitada a un presupuesto de 16 GiB; la fila de estimación deriva de esas medidas y la de tarjetas reales proviene de informes de usuarios en el issue #360.

| Metrica | Valor |
|---|---|
| Un carril, prompts de código a 8K de contexto | 416 tok/s |
| Dos carriles simultáneos a 8K, agregado | 684 tok/s |
| Contexto con dos carriles dentro de 16 GiB | 262.144 tokens |
| Divergencia KL respecto a BF16, frente al artefacto NVFP4 de 32 GB | 0,77-0,82x |
| Estimado, un carril a 8K, RTX 5080 | 243-307 tok/s |
| Estimado, un carril a 8K, RTX 5070 Ti | 204-270 tok/s |
| Estimado, un carril a 8K, RTX 5060 Ti 16 GB | 103-153 tok/s |
| Medido en tarjeta real, RTX 5080 | 258 tok/s |
| Medido en tarjeta real, RTX 5070 Ti | 257-261 tok/s |
| Medido en tarjeta real, RTX 5060 Ti 16 GB | 133-148 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: perfil `rtx-16gb` con 262.144 tokens de contexto y dos carriles de decodificación dentro de 16 GiB; perfil `rtx-24gb` en tarjetas de 24 GB. El tamaño del repositorio es de 13,4 GB.
- GPU soportadas: Blackwell de 16 GB (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080) desde ignis v0.8.0; RTX 3090, 3090 Ti, RTX 4090 y RTX 40 de 16 GB desde ignis v0.10.0.
- GPU no soportadas para este artefacto: el artefacto NVFP4 de 32 GB requiere Blackwell; este es el sustituto en Ampere y Ada.
- Consumer GPU: sí, es el objetivo del artefacto.
- Despliegue: exclusivamente ignis (binario Windows `.zip`, Linux `.tar.gz` y contenedor `linux/amd64`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el contenedor `.ninfer` v2 solo lo lee ignis.
- Instalación: `ignis-server model download qwen3.8-27b-16g` descarga la revisión fijada y verifica su SHA-256; después `ignis-server` sin flags detecta la memoria de la tarjeta y aplica el perfil correspondiente. El id por defecto `qwen3.8-27b` resuelve a este archivo en tarjetas de 16 GB y en RTX 30/40.
- Rutas de prefill en RTX 30/40: prefill denso INT8, banda entera de la atención de prompt y prefill propio de gated delta net de ignis.
- Ajuste dinámico: si el escritorio ya ocupa parte de la tarjeta, la carga reduce el contexto paso a paso en lugar de fallar, y `GET /v1/models` indica qué se adaptó.
- Latencia y throughput: ver tabla de benchmarks; 416 tok/s en un carril y 684 tok/s agregados en dos carriles a 8K sobre presupuesto de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpillon/Qwen3.8-27B-trellis-3bpw-ignis | 27B | 262.144 (dos carriles, 16 GiB) | `.ninfer` v2 (solo ignis) | Apache 2.0 | Hugging Face, requiere ignis |
| gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer | 27B | no disponible | `.ninfer` (NVFP4) | Apache 2.0 | Hugging Face, requiere ignis y Blackwell de 32 GB |
| turboderp/Qwen3.8-27B-exl3 | 27B | no disponible | EXL3 | Apache 2.0 | Hugging Face, requiere ExLlamaV3 |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | Apache 2.0 | Hugging Face, Transformers |

## Limitaciones y advertencias

- Formato propietario: el archivo `.ninfer` v2 solo lo lee ignis. No se puede cargar con Transformers, llama.cpp, Ollama, vLLM, TGI ni ExLlamaV3, lo que limita la portabilidad y crea dependencia de un único servidor.
- Dependencia de versión: se requiere ignis v0.8.0 o superior en Blackwell y v0.10.0 o superior en RTX 30/40; versiones anteriores no sirven este archivo.
- Cuantización de 3 bpw: aunque el autor reporta menor divergencia KL que el artefacto NVFP4 (0,77-0,82x), sigue siendo una cuantización agresiva y puede degradar tareas sensibles a precisión.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Sesgos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el servidor incluye una guarda contra bucles de razonamiento, lo que sugiere que los bucles son un modo de fallo conocido en este modelo.
- Cifras de rendimiento: las velocidades y el contexto se midieron en una RTX 5090 limitada a 16 GiB, no en tarjetas de 16 GB reales; las filas de estimación y de tarjetas reales proceden de informes de usuarios no auditados.
- Memoria compartida: si el escritorio ocupa VRAM, el contexto se reduce automáticamente, lo que puede degradar el rendimiento respecto a las cifras publicadas.
- Visión: se desactiva con `--vision-enabled false`; su coste de contexto depende de que la torre resida en RAM de host fijada (ignis v0.9.3 o superior).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-3bpw-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizado EXL3 de origen: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Artefacto NVFP4 de 32 GB: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-NInfer
- Repositorio ignis: https://github.com/gpillon/ignis
- Última release de ignis: https://github.com/gpillon/ignis/releases/latest
- Guía para agentes: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Guía completa en Markdown: https://gpillon.github.io/ignis/llms.txt
- Perfiles de ignis: https://gpillon.github.io/ignis/reference/profiles/
- Guía para medir una tarjeta de 16 GB: https://gpillon.github.io/ignis/guides/measure-a-16gb-card/
- Informes de tarjetas de 16 GB: https://github.com/gpillon/ignis/issues/360
