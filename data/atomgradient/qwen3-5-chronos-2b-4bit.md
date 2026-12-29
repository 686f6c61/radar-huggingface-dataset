# AtomGradient/Qwen3.5-Chronos-2B-4bit

## Resumen

Qwen3.5-Chronos-2B-4bit es un paquete de modelo cuantizado a 4 bits publicado por AtomGradient sobre el repositorio de Qwen 3.5, empaquetado como "llm model package" sin bloqueo para el runtime Chronos v0.8.0. El modelo se orienta a inferencia on-device (Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD), con un sistema de enrutamiento `AUTO` declarado en menos de 2 ms y un puente continuo de roles de 256 dimensiones (`.v9pp` mid-layer polarity port) para arbitraje de Tier-2 sin texto (`VSP1`) y relay Path B.

El paquete incluye las etiquetas `qwen3_5`, `chronos`, `on-device` y `continual-learning`, lo que indica que se plantea como base para actualizaciones incrementales en dispositivo. El repositorio ocupa 2,8 GB en formato safetensors y acumula 71 descargas desde su publicación el 15 de diciembre de 2026, en un estado muy temprano de adopción (0 likes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 2B según el nombre del repositorio; recuento sin verificar |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (paquete 4bit) |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.1-no-claude (LicenseRef-MITNC-1.1-NoClaude), source-available con adenda No-Anthropic |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible identifica la base como Qwen 3.5 de 2B parámetros, sin detallar número de capas, cabezas, tipo de atención ni si emplea atención lineal o decodificación especulativa. El artefacto distribuido no es un checkpoint estándar: es un paquete "llm" del runtime Chronos v0.8.0 que incluye pesos cuantizados a 4 bits junto con un "puente firmado de manifold de roles" de 256 dimensiones y un puerto de polaridad de capa intermedia `.v9rk`/`.v9pp` (mid-layer polarity port).

El runtime declarado soporta cinco backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con enrutamiento `AUTO` en menos de 2 ms, arbitraje Tier-2 sin texto mediante `VSP1` y relay Path B. No se aporta información sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o ajuste con preferencias. La etiqueta `continual-learning` sugiere soporte para actualización continua de pesos, pero no se especifica el método.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas de la base Qwen 3.5, sin detalles verificables en la información disponible.
- Código y matemáticas: no se documentan resultados ni capacidades específicas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidad especial: ejecución on-device con enrutamiento `AUTO` entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD; arbitraje Tier-2 sin texto (`VSP1`) y relay Path B mediante los artefactos `.v9rk`/`.v9pp`.
- Aprendizaje continuo en dispositivo (etiqueta `continual-learning`), sin detalles de implementación.

## Casos de uso

- Inferencia en portátiles y equipos de escritorio sin GPU de datacenter: el paquete activa automáticamente el backend Metal, Vulkan o CPU SIMD según el hardware disponible y el enrutamiento declarado se resuelve en menos de 2 ms, lo que permite arrancar un modelo de 2B en 4 bits sin configuración específica de backend.
- Despliegue en infraestructura con CUDA: los mismos pesos safetensors de 4 bits se ejecutan sobre CUDA con el runtime Chronos 0.8.0, útil en entornos donde se necesita una única distribución para servidores con GPU NVIDIA y estaciones de trabajo macOS.
- Flujos OpenVINO en hardware Intel: la ruta `OPENVINO` permite ejecutar el modelo en CPU y iGPU Intel, escenario habitual en portátiles corporativos y edge boxes sin GPU dedicada.
- Integración en pipelines de agentes con arbitraje sin texto: el arbitraje Tier-2 `VSP1` permite decidir el enrutado de peticiones sin generar texto intermedio, lo que reduce overhead en cadenas de llamadas encadenadas.
- Prototipado de aprendizaje continuo en dispositivo: la etiqueta `continual-learning` y el manifold de roles de 256 dimensiones apuntan a experimentos de actualización incremental de comportamiento en cliente, sin reentrenar el modelo completo.
- Evaluación de modelos Qwen 3.5 en formato cuantizado 4-bit: el paquete sirve como referencia reproducible para medir el impacto de la cuantización 4-bit sobre la base Qwen 3.5 de 2B, siempre que se disponga del runtime Chronos 0.8.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el recuento de parámetros no está verificado y no se debe inferir la huella de pesos a partir del tamaño del repositorio (2,8 GB), que incluye el runtime y los artefactos `.v9rk`/`.v9pp`.
- GPU recomendadas: no disponibles. El runtime declara soporte para Apple Metal, CUDA, OpenVINO (Intel), Vulkan y CPU SIMD.
- Compatibilidad con GPU de consumo: no confirmada. Al tratarse de un paquete de 2B en 4 bits, en términos generales sería razonable que cupiese en GPU de 8-12 GB, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: `chronos-learn==0.8.0` y `chronos-infer==0.8.0`, instalables con pip; códigos de ejemplo de descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: declarado el enrutamiento `AUTO` en menos de 2 ms; latencia de generación y tokens por segundo no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-2B-4bit | 2B (según nombre) | no disponible | sin benchmarks publicados | MITNC-1.1 + No-Anthropic (source-available) | Hugging Face, 71 descargas |
| Base Qwen 3.5 2B | 2B (según nombre) | no disponible | no disponible | licencia upstream de Qwen (referenciada en NOTICE.md/LICENSE-weights.txt) | releases upstream de Qwen |
| Alternativas de 2B cuantizadas a 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no OSI: el paquete se distribuye como source-available bajo `LicenseRef-MITNC-1.1-NoClaude`, con adenda No-Anthropic que excluye a Anthropic, Claude, Claude Code, ClaudeBot y a cualquier laboratorio de IA que practique restricciones asimétricas de investigación o control de acceso VIP. No es una licencia open source estándar; revisar con asesoría legal antes de uso comercial en producción.
- Atribución obligatoria del modelo base: NOTICE.md y LICENSE-weights.txt deben conservarse íntegros; los términos de los pesos originales siguen aplicando.
- Dependencia de runtime propietario: el paquete requiere `chronos-learn` y `chronos-infer` versión 0.8.0; no se documenta compatibilidad con ecosistemas estándar como llama.cpp o vLLM.
- Parámetros sin verificar: el tamaño de parámetros no está confirmado y el repositorio de 2,8 GB incluye artefactos adicionales al propio modelo.
- Idiomas y contexto no declarados: no se puede garantizar comportamiento multilingüe ni longitud de contexto utilizable.
- Sesgos, alucinación y caveats de producción: no disponibles, no consta evaluación independiente.
- Adopción mínima: 71 descargas y 0 likes; no hay validación comunitaria ni informes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-4bit
- Licencia (LICENSE): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-4bit/blob/main/LICENSE
- Atribución del modelo base (NOTICE.md): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-4bit/blob/main/NOTICE.md
- Términos de pesos originales (LICENSE-weights.txt): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-4bit/blob/main/LICENSE-weights.txt
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
