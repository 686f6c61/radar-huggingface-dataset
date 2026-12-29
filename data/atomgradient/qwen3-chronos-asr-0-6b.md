# AtomGradient/Qwen3-Chronos-ASR-0.6B

## Resumen

Qwen3-Chronos-ASR-0.6B es un paquete de modelo de reconocimiento automático del habla (ASR) publicado por AtomGradient bajo el ecosistema Chronos v0.8.0. El paquete combina un modelo de la familia Qwen3 orientado a ASR con un puente continuo de rol de dimensión 256 («256d continuous role-manifold bridge») firmado, que actúa como capa de enrutamiento e inferencia sin bloqueos («lockless»).

El componente Chronos asociado declara enrutamiento automático por backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencias inferiores a 2 ms, arbitraje de Tier-2 sin texto (`VSP1`) y retransmisión «Path B». El paquete se distribuye con cuantización de 8 bits y está etiquetado para ejecución en dispositivo («on-device») y aprendizaje continuo («continual-learning»).

Es relevante porque propone un formato de distribución de modelos orientado a despliegue local multiplataforma con artefactos de ingeniería ya cuantizados y puentes firmados, aunque la documentación pública disponible es muy escasa y no incluye especificaciones de arquitectura, datos de entrenamiento ni resultados de benchmarks. El identificador indica un tamaño nominal de 0,6B de parámetros; el recuento no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tipo de modelo declarado: `qwen3_asr`, integrado en el ecosistema Chronos v0.8.0) |
| Parámetros totales | 0,6B nominales según el identificador del repositorio; recuento sin verificar |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (etiqueta `8-bit` en el repositorio); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + addendum «No Claude», `LicenseRef-MITNC-1.1-NoClaude`); source-available, no OSI |
| Formato de pesos | safetensors; artefactos adicionales `.v9rk` y `.v9pp` (puentes de manifold firmados) |
| Tamaño del repositorio | 1,0 GB |
| Backends de ejecución declarados | `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD` |
| Software requerido | `chronos-learn==0.8.0`, `chronos-infer==0.8.0` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de su adscripción al tipo `qwen3_asr` y de las etiquetas `qwen3_5` y `asr`. El componente diferencial documentado es el puente de manifold continuo de 256 dimensiones firmado (`256d`), que se distribuye junto con el paquete y se describe como «lockless» y «signed», con enrutamiento automático entre backends en menos de 2 ms.

No se han publicado datos sobre volumen de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO u otras), ni innovaciones de decodificación. Tampoco se especifica si el modelo deriva de un checkpoint Qwen3 concreto ni los términos de atribución del modelo base, que según la model card quedan preservados en `NOTICE.md` y `LICENSE-weights.txt`.

## Capacidades

- Reconocimiento automático del habla (ASR) en formato de paquete de modelo.
- Enrutamiento automático entre backends de ejecución (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms.
- Arbitraje de Tier-2 sin texto mediante `VSP1` y retransmisión «Path B» (funcionalidad propia del componente Chronos).
- Ejecución en dispositivo («on-device»), según la etiqueta del repositorio.
- Aprendizaje continuo («continual-learning»), según la etiqueta del repositorio.
- Distribución con cuantización de 8 bits y artefactos de puente firmados (`.v9rk`, `.v9pp`).
- Soporte multilingüe: no disponible.
- Tool calling, agentes, modo de razonamiento o visión: no disponibles según la información proporcionada.

## Casos de uso

- Transcripción en dispositivo: el paquete está etiquetado como «on-device» y se distribuye en 8 bits con backend `CPU_SIMD` y `APPLE_METAL`, lo que permite integrar ASR en aplicaciones de escritorio o móviles sin depender de servicios en la nube.
- Enrutamiento multiplataforma en producción: el enrutamiento automático entre CUDA, Metal, Vulkan, OpenVINO y CPU con latencia declarada inferior a 2 ms facilita desplegar un único paquete en flotas heterogéneas de hardware.
- Aprendizaje continuo en despliegue: la etiqueta «continual-learning» y los puentes de manifold firmados apuntan a escenarios donde el modelo se adapta en el dispositivo con artefactos verificables.
- Integración en pipelines de audio: el formato safetensors y las dependencias `chronos-learn`/`chronos-infer` permiten incorporar la inferencia ASR como paso de un pipeline de procesamiento de audio por lotes.
- Prototipado de ASR con cuantización 8 bits: el tamaño de repositorio de 1,0 GB y la cuantización de 8 bits permiten evaluar el modelo en equipos de desarrollo modestos.
- Evaluación comparativa de puentes firmados: los artefactos `.v9rk` y `.v9pp` pueden servir para validar mecanismos de verificación de integridad en la cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM; el repositorio ocupa 1,0 GB e incluye artefactos de cuantización de 8 bits y puentes firmados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinada. Los backends declarados (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) cubren tanto hardware de consumo como de servidor, pero no se especifican modelos concretos.
- Opciones de despliegue: `chronos-infer==0.8.0` con selección automática de backend (Metal, CUDA, OpenVINO, Vulkan, CPU SIMD). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se declara una latencia de enrutamiento inferior a 2 ms; no se publican latencias de inferencia ASR ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3-Chronos-ASR-0.6B | 0,6B nominales (sin verificar) | no disponible | MITNC-1.1 + No Claude | Paquete ASR propietario del formato Chronos; 55 descargas en Hugging Face |
| Alternativas de ASR de 0,6B | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Documentación insuficiente: no se publican arquitectura detallada, longitud de contexto, idiomas, datos de entrenamiento ni benchmarks, lo que impide evaluar su rendimiento frente a alternativas.
- Parámetros sin verificar: el tamaño de 0,6B proviene del identificador y del nombre del paquete; no hay recuento verificado.
- Licencia restrictiva y no estándar: `MITNC-1.1` con addendum «No Claude» (`LicenseRef-MITNC-1.1-NoClaude`) es source-available y no una licencia de código abierto aprobada por OSI. Prohíbe explícitamente el uso por Anthropic, Claude, Claude Code, ClaudeBot y laboratorios con restricciones asimétricas de investigación, por lo que debe revisarse antes de un uso comercial o corporativo.
- Dependencia de software propietario: requiere `chronos-learn==0.8.0` y `chronos-infer==0.8.0`; no se documenta compatibilidad con herramientas estándar de inferencia.
- Riesgo de alucinación y errores de transcripción: no hay evaluación publicada de precisión ASR (WER) ni de comportamiento en ruido.
- Idioma: no se especifican los idiomas soportados.
- Madurez: 55 descargas y 0 «likes» en Hugging Face en la fecha de actualización (28 de diciembre de 2026); el ecosistema es muy reciente y poco validado por terceros.
- Artefactos firmados: los formatos `.v9rk` y `.v9pp` no están documentados en la información disponible; verificar su procedencia antes de cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B
- Licencia (dentro del repositorio): `LICENSE` — https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B/blob/main/LICENSE
- Atribución del modelo base: `NOTICE.md` — https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B/blob/main/NOTICE.md
- Términos de pesos originales: `LICENSE-weights.txt` — https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B/blob/main/LICENSE-weights.txt
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
