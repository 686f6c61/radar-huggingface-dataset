# jeweled/Inkling-2-Next

## Resumen

Inkling-2-Next es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Small, publicado por el usuario jeweled en Hugging Face. Se trata de un transformer con arquitectura MoE y "looped transformer" (recurrent-depth), orientado a tareas de razonamiento matemático, descompilación, ciberseguridad, criptografía y programación en espacios de pesos (weight-space programming), entre otras. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y está integrado en el ecosistema transformers, con soporte declarado de image-text-to-text (multimodal entrada imagen y texto).

El modelo forma parte de la competición "halo-competition" y se ha entrenado mediante una combinación de SFT (supervised fine-tuning) sobre trayectorias propias y RLVR (reinforcement learning with verifiable rewards) sobre una batería de entornos de recompensa verificable: Lean 4, descompilación, auditoría Web3, criptografía, kernels, cuantización, hardware y finanzas. Este enfoque de RL con recompensas verificables sitúa al modelo en la línea de los modelos de razonamiento actuales, donde el entrenamiento con señales objetivas (pruebas matemáticas, tests de corrección) es clave para mejorar la fiabilidad en dominios técnicos.

Su relevancia radica en que combina dos tendencias de investigación: por un lado, arquitecturas recurrentes en profundidad (looped transformers) que permiten reutilizar bloques con un coste paramétrico reducido; por otro, el entrenamiento con RLVR en dominios de alta verificación. El repo ocupa 202,6 GB, lo que indica pesos en precisión alta (posiblemente bf16/fp16) y un tamaño de modelo considerable pese a llamarse "Small" en el base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer (recurrent-depth) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (es MoE, pero no se indica cifra) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se listan GGUF u otras) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Tamaño del repo | 202,6 GB |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) con un esquema de "looped transformer" o recurrent-depth, en el que los bloques se reutilizan en bucle varias veces en lugar de apilar capas independientes. Este diseño reduce el número de parámetros únicos a costa de aumentar el cómputo por token, y se ha utilizado en investigación reciente para mejorar el razonamiento iterativo. Además, el modelo incorpora técnicas de weight-space programming, es decir, manipulación directa de parámetros o adaptadores como mecanismo de programación, y se ha ajustado con LoRA.

El entrenamiento se ha realizado en dos fases principales. La primera es un SFT sobre trayectorias propias (datasets jeweled/cobalt-sft-trajectories y jeweled/decompile-sft-trajectories). La segunda es RLVR (reinforcement learning with verifiable rewards) sobre múltiples entornos: cobalt-rl-envs, cobalt-puzzlebox-rl-envs, lean-rl-envs, decompile-rl-envs, web3audit-rl-envs, cryptography-rl-envs, kernel-rl-envs, quant-rl-envs, hardware-rl-envs y finance-rl-envs. Esta segunda fase es la que aporta las capacidades de razonamiento verificable en matemáticas (Lean 4) y en tareas técnicas como auditoría o descompilación. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó DPO o RLHF clásico.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento matemático con verificación simbólica, incluyendo demostraciones en Lean 4.
- Razonamiento sobre código y descompilación (decompilation), orientado a ingeniería inversa.
- Tareas de ciberseguridad: auditoría Web3, criptografía, análisis de seguridad.
- Programación en espacios de pesos (weight-space programming) y uso de LoRA como mecanismo de adaptación.
- Capacidades multimodales de entrada image-text-to-text, es decir, procesa pares imagen y texto.
- Dominios técnicos adicionales: kernels, cuantización, hardware y finanzas, según los entornos de RLVR declarados.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: implícito en el entrenamiento con RLVR y entornos, pero no se documenta el protocolo de tool use.
- Modo "thinking": no disponible en la información.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo está entrenado con entornos lean-rl-envs y recompensas verificables, por lo que puede generar pruebas formales que un compilador Lean valida automáticamente; útil en pipelines de verificación matemática y en investigación formal.
- Auditoría de contratos inteligentes Web3: gracias a web3audit-rl-envs, el modelo puede analizar código Solidity o similar e identificar vulnerabilidades, con evaluación de recompensa verificable que incentiva detectar fallos reales y no falsos positivos.
- Ingeniería inversa y descompilación asistida: con decompile-rl-envs y decompile-sft-trajectories, el modelo traduce binarios o bytecode a pseudocódigo legible, útil en análisis de malware y en recuperación de código perdido.
- Análisis criptográfico: entrenado con cryptography-rl-envs, puede razonar sobre primitivas, modos de operación, ataques conocidos y buenas prácticas, empleable como asistente de revisión de implementaciones criptográficas.
- Programación de kernels y optimización de bajo nivel: kernel-rl-envs y quant-rl-envs permiten al modelo generar kernels (por ejemplo CUDA) y esquemas de cuantización, aplicable a optimización de inferencia y entrenamiento en GPUs.
- Asistencia en diseño de hardware y análisis financiero cuantitativo: los entornos hardware-rl-envs y finance-rl-envs le permiten razonar sobre especificaciones de components y modelos financieros verificables.
- Análisis de documentos con imagen: el pipeline image-text-to-text permite procesar capturas, diagramas o esquemas acompañados de texto, por ejemplo para leer diagramas de bloques de hardware o gráficas financieras.
- Programación en el espacio de pesos (weight-space programming): el uso de LoRA y técnicas de manipulación de parámetros permite aplicar el modelo a edición controlada de pesos y a experimentos de meta-aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio tiene 202,6 GB, lo que sugiere pesos en precisión alta (bf16/fp16) sin cuantizar. La VRAM necesaria para inferencia completa es, por tanto, del orden de cientos de GB si se carga en fp16.
- No se dispone de tamaños de cuantización publicados (GGUF, AWQ, GPTQ), por lo que no se pueden dar cifras concretas de VRAM reducida.
- GPU recomendadas: para carga completa se necesitarían nodos multi-GPU tipo H100 o A100 multi-GPU; con cuantización, potencialmente tarjetas con 80 GB o menos, pero no está confirmado.
- Compatibilidad con GPU de consumo (RTX 4090 y similares): no confirmada. El tamaño del repositorio hace improbable la carga completa en una sola 4090 sin cuantización.
- Opciones de despliegue: compatible con transformers según la model card. Soporte de vLLM, llama.cpp, Ollama o TGI no está documentado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Next (jeweled) | no disponible (MoE, base "Small") | no disponible | Apache 2.0 | Gated, HF | Finetune con RLVR en dominios Lean 4, descompilación, ciberseguridad |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | no disponible | HF | Modelo base sin finetune de dominio |
| Otros modelos MoE de razonamiento | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables concretos en la información disponible |

No se han identificado alternativas comparables con datos suficientes en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el modelo está bajo acceso "gated" en Hugging Face y requiere aceptar condiciones antes de descargarlo, lo que limita la reproducibilidad inmediata.
- Idiomas: solo se declaran inglés y chino; no hay soporte documentado para castellano ni otros idiomas, lo que puede degradar el rendimiento en prompts en español.
- Riesgo de alucinación: como modelo de generación de texto, puede producir contenido plausible pero incorrecto; en dominios como ciberseguridad, criptografía o auditoría, esto es especialmente sensible y requiere validación humana.
- Uso comercial: licencia Apache 2.0 permite uso comercial, pero el acceso gated puede añadir condiciones adicionales que deben revisarse antes de producción.
- Carencia de documentación de benchmarks: no hay datos cuantitativos de rendimiento, por lo que no se puede garantizar comparativamente su calidad.
- No se documentan tamaños de cuantización ni soporte en herramientas de despliegue estándar (vLLM, llama.cpp, etc.), lo que complica el despliegue en producción.
- Tamaño del repo (202,6 GB) muy elevado: implica costes altos de almacenamiento y descarga, y descarta el despliegue en entornos con recursos limitados.
- El modelo base es "Small", pero no se especifica la arquitectura exacta ni los parámetros activos del MoE, lo que dificulta estimar el coste de inferencia.
- No se documenta tool calling ni protocolo de agente, pese a estar entrenado con entornos de RLVR, por lo que su uso en pipelines de agentes requiere validación empírica.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/jeweled/Inkling-2-Next
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Datasets de entrenamiento (SFT): https://huggingface.co/datasets/jeweled/cobalt-sft-trajectories, https://huggingface.co/datasets/jeweled/decompile-sft-trajectories
- Datasets de RLVR: https://huggingface.co/datasets/jeweled/cobalt-rl-envs, https://huggingface.co/datasets/jeweled/cobalt-puzzlebox-rl-envs, https://huggingface.co/datasets/jeweled/lean-rl-envs, https://huggingface.co/datasets/jeweled/decompile-rl-envs, https://huggingface.co/datasets/jeweled/web3audit-rl-envs, https://huggingface.co/datasets/jeweled/cryptography-rl-envs, https://huggingface.co/datasets/jeweled/kernel-rl-envs, https://huggingface.co/datasets/jeweled/quant-rl-envs, https://huggingface.co/datasets/jeweled/hardware-rl-envs, https://huggingface.co/datasets/jeweled/finance-rl-envs
