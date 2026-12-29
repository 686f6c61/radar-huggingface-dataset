# AtomGradient/Qwen3.5-Chronos-4B-VLM-4bit

## Resumen

Qwen3.5-Chronos-4B-VLM-4bit es un paquete de modelo multimodal (LLM y VLM) de 4 bits publicado por AtomGradient, empaquetado para el runtime Chronos v0.8.0. Integra pesos en formato safetensors junto con puentes de manifold continuos firmados (`.v9rk` / `.v9pp`) que permiten enrutamiento automático entre backends de ejecución (Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD) por debajo de 2 ms, además de arbitraje Tier-2 sin texto (VSP1) y relay Path B.

El paquete está orientado explícitamente a despliegue on-device y a aprendizaje continuo, según las etiquetas de la model card. El repositorio ocupa 3,1 GB, lo que resulta coherente con una cuantización de 4 bits de un modelo de la familia Qwen3.5 de aproximadamente 4B parámetros, aunque el autor no publica la ficha técnica de arquitectura ni los detalles del entrenamiento.

La relevancia del modelo radica en su enfoque de empaquetado y enrutamiento cross-backend con latencias bajas, más que en mejoras de capacidad reportadas: no incluye benchmarks, datos de contexto ni composición del dataset de entrenamiento. La licencia es una variante fuente-disponible (MITNC-1.1) con cláusula de exclusión explícita para Anthropic y afines, lo que condiciona su uso en determinados entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM/VLM) de la familia Qwen3.5, empaquetado para el runtime Chronos v0.8.0; detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (artefactos de cuantizacion incluidos en el paquete) |
| Idiomas soportados | No disponibles |
| Licencia | `mitnc-1.1-no-claude` (MIT + No Capture & No Claude, SPDX: `LicenseRef-MITNC-1.1-NoClaude`), fuente-disponible con cláusula de exclusión para Anthropic/Claude |
| Formato de pesos | safetensors, mas puentes `.v9rk` / `.v9pp` firmados |

## Arquitectura y entrenamiento

La model card describe un paquete `llm_vlm` "lockless" con un puente de manifold de roles continuo de 256 dimensiones firmado, diseñado para integrarse en el ecosistema Chronos v0.8.0 (`chronos-learn` y `chronos-infer`). El mecanismo de enrutamiento `AUTO` selecciona backend de ejecución por debajo de 2 ms entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD; se complementa con arbitraje Tier-2 sin texto basado en `VSP1` y un relay Path B. No se detalla la arquitectura interna del transformador subyacente ni el procedimiento de entrenamiento o ajuste.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni sobre técnicas como decodificación especulativa o atención lineal. La model card menciona aprendizaje continuo como etiqueta, pero no documenta el método.

## Capacidades

- Generación de texto y razonamiento (implícito en el etiquetado `llm_vlm`; sin evaluación reportada).
- Capacidades de visión al etiquetarse como VLM (no se especifican tareas ni resolución de imagen soportada).
- Enrutamiento automático entre backends (Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD) con latencia inferida `< 2 ms`.
- Arbitraje Tier-2 sin texto mediante `VSP1` y relay Path B.
- Aprendizaje continuo como caso de uso etiquetado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking o capacidades de audio: no disponibles.

## Casos de uso

- Inferencia en dispositivos de consumo con backend CPU SIMD o Metal: el paquete incluye enrutamiento `AUTO` que selecciona el backend adecuado según la plataforma, lo que facilita desplegar un VLM de 4-bit en Apple Silicon o hardware sin GPU dedicada.
- Portabilidad entre CUDA, OpenVINO y Vulkan: el mismo paquete permite ejecutar en estaciones de trabajo con GPU NVIDIA, aceleradores Intel o GPUs integradas, evitando reempaquetados manuales.
- Prototipado de asistentes visuales de bajo presupuesto: la cuantización 4-bit y el tamaño de repo (3,1 GB) permiten cargar el modelo en memoria de dispositivos con recursos limitados, si bien no hay benchmarks que validen su precisión en tareas de visión.
- Aprendizaje continuo / adaptación en local: la etiqueta `continual-learning` sugiere soporte para actualizaciones incrementales mediante `chronos-learn`, útil para personalización de dominios sin reentrenamiento completo.
- Integración en pipelines de agentes con routing entre dispositivos: el enrutamiento por debajo de 2 ms puede usarse para seleccionar dinámicamente aceleradores en entornos heterogéneos.
- Evaluación de la arquitectura Chronos v0.8.0: el paquete sirve como referencia para probar los mecanismos de manifold continuo, firmas `.v9rk`/`.v9pp` y arbitraje Tier-2 `VSP1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es de 3,1 GB en cuantización 4-bit; la VRAM real no está publicada y no se puede inferir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible; el runtime anunciado cubre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Compatibilidad con GPU de consumo: potencialmente asequible dado el tamaño de los pesos (3,1 GB), pero no confirmado.
- Opciones de despliegue: `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, instalables vía pip; descarga con `hf download`.
- Latencia y throughput: solo se reporta latencia de enrutamiento `AUTO` `< 2 ms`; tokens por segundo no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-VLM-4bit (AtomGradient) | 4B (no verificado) | no disponible | 4-bit | MITNC-1.1 (fuente-disponible con cláusula No Claude) | Hugging Face |
| Qwen3.5-4B base | 4B (según denominación) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Alternativas de 4B multimodales cuantizadas 4-bit | no disponible | no disponible | 4-bit | variables | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que no se conoce la degradación de precisión introducida por la cuantización 4-bit.
- No se especifican los idiomas soportados ni la longitud de contexto; el uso multilingüe y de contexto largo no está validado.
- La licencia MITNC-1.1 no es OSI: es fuente-disponible y prohíbe el uso a Anthropic, PBC, Claude, Claude Code, ClaudeBot y a laboratorios con prácticas de investigación asimétrica o "VIP gating". Cualquier uso comercial requiere revisar la cláusula.
- El recuento de parámetros no está verificado por el autor y no debe usarse para estimar VRAM.
- La descripción del runtime y de los puentes .v9rk/.v9pp no detalla el funcionamiento interno; conviene validar en producción el enrutamiento y la latencia reales.
- Como modelo multimodal cuantizado, es esperable riesgo de alucinación, sin evaluaciones que lo cuantifiquen.
- El paquete depende de versiones específicas de `chronos-learn` y `chronos-infer` (0.8.0); incompatibilidades de versión pueden impedir la carga.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-VLM-4bit
- Licencia (referenciada en la model card): LICENSE (relativo al repositorio)
- Attribución de pesos base: NOTICE.md y LICENSE-weights.txt (relativos al repositorio)
- Otros enlaces (papers, blogs, demos): no disponibles.
