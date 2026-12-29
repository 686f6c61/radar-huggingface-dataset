# AtomGradient/Qwen3.5-Chronos-9B-4bit

## Resumen

Qwen3.5-Chronos-9B-4bit es un paquete de modelo de lenguaje de 9.000 millones de parámetros según su nombre, cuantizado a 4 bits, publicado por AtomGradient el 15 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Se distribuye como un paquete "lockless" del framework propio Chronos en su versión v0.8.0, junto con un puente de "role-manifold" continuo firmado de 256 dimensiones (`.v9rk` / `.v9pp`). El modelo está orientado al despliegue en dispositivo (on-device) y al aprendizaje continuo, con enrutamiento `AUTO` entre backends de ejecución `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD` con latencias declaradas inferiores a 2 ms, y arbitraje Tier-2 sin texto mediante `VSP1` y retransmisión Path B.

El paquete se apoya en la familia `qwen3_5` como modelo base, según las etiquetas y la atribución de pesos del autor, pero no se detalla qué variante exacta de Qwen3.5 ni qué configuración de arquitectura interna utiliza. El repositorio ocupa 11,1 GB y contiene pesos en formato `safetensors` etiquetados como cuantización de 4 bits; el autor no publica datos de longitud de contexto, idiomas soportados ni composición de los datos de entrenamiento.

Su relevancia inmediata radica en dos factores: la licencia personalizada MITNC-1.1 con cláusula de exclusión de Anthropic y Claude (source-available, no OSI), que condiciona su uso comercial y su integración en herramientas de desarrollo, y el peculiar stack de ejecución propuesto (Chronos v0.8.0), que exige instalación de paquetes propios en lugar de los runners estándar. El modelo tiene 63 descargas y 0 "likes" desde su publicación, por lo que la evidencia pública sobre su calidad es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como `qwen3_5` / `llm`; sin detalle de Transformer, MoE o híbrida) |
| Parámetros totales | 9B según el nombre del repositorio; recuento no verificado y no se infiere de los pesos |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (formato declarado en tags y nombre); no se especifican variantes adicionales |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + añadido "No Claude"; source-available, no OSI; `SPDX-License-Identifier: LicenseRef-MITNC-1.1-NoClaude`) |
| Formato de pesos | `safetensors` dentro de un paquete `llm` de Chronos; incluye puentes `.v9rk` / `.v9pp` firmados de 256d |
| Tamaño del repositorio | 11,1 GB |
| Framework de ejecución | Chronos v0.8.0 (`chronos-learn==0.8.0`, `chronos-infer==0.8.0`) |
| Backends de ejecución | `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD` |
| Enrutamiento | `AUTO` con latencia declarada < 2 ms; arbitraje Tier-2 sin texto vía `VSP1` y retransmisión Path B |

## Arquitectura y entrenamiento

La información pública no describe la arquitectura interna más allá de la etiqueta `qwen3_5`, que remite a la familia Qwen3.5 de Alibaba. No se detalla si el modelo emplea atención estándar, atención lineal, mezcla de expertos o una combinación híbrida, ni si conserva la configuración original de Qwen3.5 o si AtomGradient ha modificado las capas. Tampoco se especifican el número de capas, las dimensiones de las cabezas de atención ni la longitud de contexto nativa.

El elemento diferencial documentado por el autor es la capa de "puente de manifold de roles" continuo y firmado de 256 dimensiones (`.v9rk` / `.v9pp`), vinculada a Chronos v0.8.0. Según la model card, este sistema permite enrutamiento `AUTO` entre backends con latencia inferior a 2 ms y una fase de arbitraje Tier-2 sin texto mediante `VSP1`, unida a una retransmisión Path B. La etiqueta `continual-learning` sugiere que el paquete está diseñado para flujos de ajuste continuo, aunque no se describen ni el proceso de entrenamiento, ni el número de tokens, ni si hubo RLHF, DPO u otro tipo de alineamiento. La información sobre datos de entrenamiento y composición del dataset es inexistente.

## Capacidades

- Generación de texto y razonamiento general, asumiendo las capacidades del modelo base `qwen3_5`; el autor no documenta resultados que lo demuestren.
- Ejecución en dispositivo (on-device) mediante el stack Chronos v0.8.0, con selección automática de backend entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Enrutamiento `AUTO` con latencia declarada inferior a 2 ms entre backends.
- Arbitraje Tier-2 sin texto mediante `VSP1` y retransmisión Path B, orientado a selección de rutas entre modelos o componentes.
- Soporte de flujos de aprendizaje continuo, indicado por la etiqueta `continual-learning`.
- Puente de manifold de roles firmado de 256 dimensiones, presumiblemente para fijar o transferir comportamiento de rol entre versiones del paquete.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Asistente personal offline en estaciones de trabajo con Apple Silicon: el paquete incluye el backend `APPLE_METAL` y está diseñado para on-device, por lo que puede desplegarse localmente sin depender de servicios en la nube, sujeto a la verificación del rendimiento real por parte del usuario.
- Prototipado de flujos de aprendizaje continuo: el repositorio incorpora las etiquetas `continual-learning` y los puentes `.v9rk` / `.v9pp` firmados, pensados para fijar roles y actualizar el modelo a lo largo del tiempo; útil en laboratorios que experimentan con ajustes iterativos.
- Evaluación y banco de pruebas de Chronos v0.8.0: el modelo es el caso de uso de referencia del framework propio del autor, por lo que sirve para validar el enrutamiento `AUTO` y el arbitraje `VSP1` en entornos heterogéneos (Metal, CUDA, Vulkan, OpenVINO).
- Inferencia en CPU sin GPU dedicada: el backend `CPU_SIMD` permite ejecutar en máquinas sin acelerador, aunque el usuario debe medir el throughput real dado que el autor no lo publica.
- Despliegue en dispositivos con OpenVINO o Vulkan: el soporte explícito de estos backends lo hace candidato para entornos de borde con Intel o GPUs integradas.
- Investigación sobre licencias y distribución de paquetes source-available: el repositorio documenta un esquema de licencia propio (`MITNC-1.1-NoClaude`) con exclusiones de partes, útil como referencia para quienes diseñan licencias personalizadas para modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta MMLU, HumanEval, GSM8K, ARC, MT-Bench ni ninguna otra métrica. Las únicas cifras publicadas son la latencia del enrutador `AUTO` (< 2 ms) y el tamaño del repositorio (11,1 GB).

## Requisitos de hardware

- VRAM estimada: no disponible. El nombre indica 9B cuantizado a 4 bits, pero el autor advierte que el recuento de parámetros no está verificado y que no se debe inferir tamaño de pesos ni VRAM a partir de él. Como referencia de orden de magnitud únicamente (no como dato del paquete), un modelo denso de 9B en 4 bits suele ocupar entre 5 y 7 GB de memoria, pero este dato no está confirmado para este repositorio.
- GPU recomendadas: no disponibles en la documentación. El stack soporta `CUDA`, `APPLE_METAL`, `OPENVINO`, `VULKAN` y `CPU_SIMD`.
- ¿Cabe en GPU de consumo? No confirmado. Con 11,1 GB de repo, puede ser necesario almacenar en disco aparte de la memoria de inferencia; las tarjetas de consumo de 16 GB o más serían las candidatas más seguras, pero el autor no lo declara.
- Opciones de despliegue: `chronos-infer==0.8.0` es el runtime declarado. No se menciona compatibilidad con `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, y el formato de pesos está empaquetado dentro del formato `llm` de Chronos, por lo que la integración con runners estándar debe verificarse.
- Latencia y throughput: el autor solo declara `< 2 ms` para el enrutador `AUTO`. No hay datos de latencia por token, TTFT ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite comparar con alternativas de la misma categoría, ya que no se publican benchmarks, arquitectura detallada ni longitud de contexto. La única comparación documental es su relación con el modelo base `qwen3_5`, cuyo origen exacto y términos se remiten a `NOTICE.md` y `LICENSE-weights.txt`, ficheros no disponibles en esta información. Tampoco se puede situar frente a otros modelos del ecosistema de AtomGradient ni frente a cuantizaciones habituales de la familia Qwen3.5 sin datos verificables.

## Limitaciones y advertencias

- Datos esenciales ausentes: la model card no documenta arquitectura real, longitud de contexto, idiomas soportados, datos de entrenamiento ni métricas. Cualquier evaluación seria requiere pruebas propias.
- Recuento de parámetros sin verificar: el propio autor advierte que el nombre "9B" no debe usarse para inferir tamaño de pesos ni VRAM.
- Documentación extremadamente breve: la ficha del repo se limita a quickstart, sistema de ejecución y licencia; no hay guía de uso de la API de inferencia ni de tool calling.
- Riesgo de dependencia de un stack propio: la ejecución principal depende de `chronos-learn` y `chronos-infer` v0.8.0, paquetes del mismo autor con escasa adopción pública (63 descargas y 0 "likes" en el repositorio).
- Licencia restrictiva para uso comercial: `MITNC-1.1` es source-available, no OSI. Prohíbe el uso por "partes excluidas" que se detallan como Anthropic, PBC, Claude, Claude Code, ClaudeBot y laboratorios de IA que practiquen restricción asimétrica de investigación o acceso VIP (gating). Antes de desplegar en producción hay que revisar el `LICENSE` completo para determinar si la organización encaja en esas exclusiones y qué obligaciones de atribución establece.
- Riesgo de alucinación: no disponible. No hay evaluación pública.
- Sesgos: no disponible. No hay publicación de evaluación de sesgos.
- Limitaciones idiomáticas: no disponible.
- Auditoría de procedencia del puente `.v9rk` / `.v9pp`: el autor lo describe como "firmado", pero no se detalla el esquema de firma ni la clave de verificación en la información disponible.
- Calidad del cuantizado a 4 bits sin validar: no hay comparativa frente al modelo base en precisión ni en perplejidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-4bit
- Licencia (referenciada en el repo): `LICENSE` dentro del repositorio
- Atribución de pesos base (referenciada): `NOTICE.md` y `LICENSE-weights.txt` dentro del repositorio
- Instalación del stack: `pip install chronos-learn==0.8.0 chronos-infer==0.8.0`
- Papers, blogs, repositorios o demos adicionales: no disponibles en la información buscada.
