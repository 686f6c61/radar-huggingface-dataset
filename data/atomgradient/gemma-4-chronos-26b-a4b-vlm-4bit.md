# AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit

## Resumen

Gemma-4-Chronos-26B-A4B-VLM-4bit es un paquete de modelo `llm_vlm` (lenguaje y visión) publicado por AtomGradient sobre la base de la familia Gemma 4, con cuantización de 4 bits y una capa de integración propietaria denominada Chronos v0.7.0. El paquete incluye un "bridge" de manifold continuo de roles de 256 dimensiones firmado, orientado a enrutado `AUTO` en menos de 2 ms sobre backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, junto con arbitraje Tier-2 `VSP1` sin texto y relé Path B.

El nombre del repositorio indica una arquitectura MoE con 26B parámetros totales y aproximadamente 4B activos (notación A4B), aunque el autor no publica la ficha técnica detallada ni verifica el recuento de parámetros. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 30,8 GB y licencia Apache 2.0, y está etiquetado como orientado a ejecución en dispositivo (`on-device`) y aprendizaje continuo (`continual-learning`).

Su relevancia actual es limitada pero específica: se trata de un paquete experimental con muy poca tracción (32 descargas, 0 likes, creado en diciembre de 2026) que propone un formato de empaquetado propio y requiere instalar los paquetes `chronos-learn==0.7.0` y `chronos-infer==0.7.0` para su uso. No sustituye a un lanzamiento oficial de Gemma y debe evaluarse como artefacto de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE sobre Gemma 4; sin confirmar por el autor) |
| Parametros totales | 26B (según el nombre del repositorio; recuento sin verificar) |
| Parametros activos | ~4B (según la notación A4B del nombre; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (cuantización de pesos incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información pública del repositorio no detalla la arquitectura interna del modelo base. El nombre del paquete (`26B-A4B`) sugiere una arquitectura de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y alrededor de 4 mil millones activos por token, pero el autor no confirma esta lectura ni publica el número de expertos, la dimensión oculta, el número de capas ni la longitud de contexto. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica declarada por el autor no reside en el modelo base, sino en la capa Chronos v0.7.0 que lo envuelve: un bridge de manifold continuo de roles de 256 dimensiones firmado, con enrutado `AUTO` en menos de 2 ms sobre múltiples backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`), arbitraje Tier-2 `VSP1` sin texto y relé Path B. Se describe como un paquete `llm_vlm` "lockless", es decir, sin bloqueos, orientado a ejecución en dispositivo y aprendizaje continuo. No hay paper, blog técnico ni documentación adicional que permita verificar estas afirmaciones.

## Capacidades

- Generación de texto y multimodalidad (lenguaje y visión, según la etiqueta `llm_vlm`).
- Enrutado automático entre backends de cómputo (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms.
- Arbitraje Tier-2 `VSP1` sin texto y relé Path B, según la model card.
- Aprendizaje continuo (`continual-learning`) como etiqueta declarada.
- Ejecución en dispositivo (`on-device`) con cuantización de 4 bits.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de formatos de empaquetado experimental: el paquete permite probar el formato `llm_vlm` de Chronos v0.7.0 y su bridge de manifold de roles en un entorno controlado, instalando `chronos-learn` y `chronos-infer` y descargando el repositorio con `hf download`.
- Inferencia en dispositivo con cuantización de 4 bits: el etiquetado `on-device` y la cuantización de 4 bits apuntan a despliegues en hardware con memoria limitada, aunque el tamaño real de los pesos no está verificado.
- Enrutado multi-backend en entornos heterogéneos: la capa Chronos declara enrutado `AUTO` en menos de 2 ms sobre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, lo que permitiría seleccionar el backend disponible en cada máquina sin configuración manual.
- Investigación en aprendizaje continuo: la etiqueta `continual-learning` sugiere experimentos de actualización incremental del modelo, aunque no se documenta el mecanismo.
- Prototipado de pipelines visión-lenguaje: al ser un paquete `llm_vlm`, podría emplearse para tareas que combinen imagen y texto, siempre que se valide su calidad real frente al Gemma 4 base.
- Banco de pruebas de arbitraje sin texto: el arbitraje Tier-2 `VSP1` y el relé Path B pueden estudiarse como mecanismos de coordinación entre componentes sin intercambio de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 30,8 GB, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el etiquetado `on-device` y la cuantización de 4 bits sugieren que el objetivo es hardware de consumo, pero no hay confirmación.
- Opciones de despliegue: el autor indica instalar `chronos-learn==0.7.0` y `chronos-infer==0.7.0` y descargar el repositorio con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el único dato declarado es un enrutado `AUTO` inferior a 2 ms; no hay cifras de generación.

## Comparativa con modelos similares

No disponible. El autor no publica comparativas con el Gemma 4 base ni con otros modelos MoE de tamaño comparable, y el carácter experimental del paquete impide establecer una comparación rigurosa.

## Limitaciones y advertencias

- El recuento de parámetros (26B totales, ~4B activos) procede únicamente del nombre del repositorio y está marcado como no verificado por el propio autor.
- No se documentan datos de entrenamiento, contexto, idiomas ni alineación, lo que impide evaluar sesgos, riesgo de alucinación o cobertura lingüística.
- El paquete depende de dos librerías propietarias (`chronos-learn` y `chronos-infer`, versión 0.7.0) cuya madurez, mantenimiento y seguridad no están acreditados.
- Las afirmaciones sobre el bridge de manifold de roles, el arbitraje `VSP1` y el relé Path B no van acompañadas de paper ni de código verificable en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a `NOTICE.md` y `LICENSE-weights.txt` para la atribución y licencia de los pesos originales; conviene revisarlos antes de cualquier despliegue.
- El modelo tiene 32 descargas y 0 likes, sin señales de adopción ni validación por parte de la comunidad.
- No se han publicado benchmarks, por lo que no hay evidencia de rendimiento frente al Gemma 4 base.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit
- NOTICE.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit/blob/main/NOTICE.md
- LICENSE-weights.txt (referenciado en la model card, dentro del repositorio): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit/blob/main/LICENSE-weights.txt
