# AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-0.8B-OpenVINO-INT4 es un paquete de modelo `llm` publicado por AtomGradient sobre una base Qwen3.5 de 0,8B de parámetros, cuantizada a INT4 y empaquetada para el runtime OpenVINO. Se distribuye como "lockless `llm` model package" junto con un "signed `256d` continuous role-manifold bridge" para Chronos v0.7.0, un stack de inferencia que declara enrutamiento `AUTO` entre backends APPLE_METAL, CUDA, OPENVINO, VULKAN y CPU_SIMD con latencias inferiores a 2 ms, además de arbitraje Tier-2 `VSP1` sin texto y relay Path B.

El modelo está orientado a ejecución on-device y a aprendizaje continuo (continual-learning), lo que lo sitúa en la categoría de LLMs pequeños cuantizados para despliegue local en hardware modesto. El repositorio ocupa 1,0 GB, con licencia Apache 2.0 y pesos en formato OpenVINO INT4. La información pública disponible es escasa: la model card se limita a instrucciones de instalación y a la descripción del stack Chronos, sin detallar arquitectura, datos de entrenamiento ni evaluación.

Es relevante ahora porque muestra una tendencia creciente: empaquetar modelos pequeños de la familia Qwen con runtimes de inferencia especializados (OpenVINO) y capas de orquestación propias (Chronos), pensadas para portátiles, edge computing y entornos sin GPU dedicada, donde el consumo de memoria y la latencia de arranque son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5); detalles de capas y atención no disponibles |
| Parametros totales | 0,8B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (formato OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO INT4 (repo de 1,0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el identificador y las etiquetas (`qwen3_5`, `llm`), se infiere que parte de un modelo Qwen3.5 de 0,8B parámetros de tipo transformer, pero no se especifican número de capas, dimensiones ocultas, mecanismo de atención ni si emplea innovaciones como atención lineal o decodificación especulativa.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La etiqueta `continual-learning` sugiere que el proyecto Chronos contempla actualización continua del modelo en dispositivo, pero no se detalla el mecanismo. El elemento diferencial declarado es el stack Chronos v0.7.0: enrutamiento `AUTO` entre backends con latencia inferior a 2 ms, arbitraje Tier-2 `VSP1` sin texto y relay Path B, junto con un "role-manifold bridge" de 256 dimensiones firmado.

## Capacidades

- Generación de texto propia de un LLM de 0,8B parámetros; el alcance exacto no está documentado.
- Ejecución on-device mediante OpenVINO, con soporte declarado de múltiples backends (APPLE_METAL, CUDA, OPENVINO, VULKAN, CPU_SIMD) a través de Chronos.
- Enrutamiento automático de backend con latencia declarada inferior a 2 ms.
- Arbitraje Tier-2 `VSP1` sin texto y relay Path B, según la model card.
- Aprendizaje continuo (etiqueta `continual-learning`), sin detalles del mecanismo.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en portátiles sin GPU dedicada: el paquete INT4 de 1,0 GB cabe en memoria RAM convencional y se ejecuta vía OpenVINO en CPU, lo que permite desplegar un asistente de texto offline sin depender de la nube.
- Edge computing en dispositivos industriales: el enrutamiento `AUTO` de Chronos entre CPU_SIMD, VULKAN y otros backends facilita adaptar la inferencia al hardware disponible en cada nodo.
- Prototipado de agentes locales: el stack Chronos incluye arbitraje Tier-2 y relay Path B, pensados para coordinar componentes sin texto, útil en pipelines de agentes que combinan señales estructuradas y generación de lenguaje.
- Aprendizaje continuo en dispositivo: la etiqueta `continual-learning` apunta a escenarios donde el modelo se ajusta o actualiza con datos locales sin reentrenamiento completo en servidor.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar latencia y consumo entre OpenVINO, Vulkan, Metal y CUDA en un mismo modelo de 0,8B.
- Integración en aplicaciones de escritorio: al ser un paquete `llm` autocontenido con instrucciones de descarga vía `hf download`, se puede incrustar en herramientas de escritorio que requieran generación de texto ligera.
- Clasificación o extracción de información en local: modelos de 0,8B suelen emplearse para tareas acotadas de etiquetado y extracción, aunque no hay evaluación publicada que lo confirme para este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en INT4; en inferencia OpenVINO se requiere aproximadamente esa cifra de memoria más overhead del runtime, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible. El stack declara soporte para APPLE_METAL, CUDA, OPENVINO, VULKAN y CPU_SIMD, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 0,8B en INT4, aunque no hay confirmación oficial ni lista de GPUs validadas.
- Opciones de despliegue: OpenVINO (formato nativo del paquete) y el stack Chronos (`chronos-learn==0.7.0`, `chronos-infer==0.7.0`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara una latencia de enrutamiento `AUTO` inferior a 2 ms; no hay cifras de tokens por segundo ni de latencia de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-OpenVINO-INT4 | 0,8B | no disponible | INT4 (OpenVINO) | Apache 2.0 | Hugging Face (36 descargas) |
| Qwen3.5-0.8B (base, referencia) | 0,8B | no disponible | múltiples | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | 1B | 128K | INT4/INT8/GGUF | Llama 3.2 Community | Hugging Face |
| Gemma 3 1B | 1B | 32K | INT4/INT8 | Gemma Terms | Hugging Face |

La comparativa se basa en categoría (LLM pequeño on-device) y no en resultados medidos, ya que no hay benchmarks publicados para este paquete. Frente a Llama 3.2 1B y Gemma 3 1B, el paquete de AtomGradient se diferencia por el empaquetado específico para OpenVINO y por el stack Chronos, pero carece de documentación de contexto, idiomas y evaluación.

## Limitaciones y advertencias

- Ausencia casi total de documentación técnica: no hay arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Sin benchmarks publicados: no se puede verificar calidad de generación, razonamiento ni código.
- Riesgo de alucinación propio de un modelo de 0,8B parámetros, agravado por la cuantización INT4, que puede degradar la precisión respecto al modelo original.
- La cuantización INT4 puede introducir artefactos en tareas sensibles a precisión numérica (matemáticas, código).
- Dependencia del stack Chronos v0.7.0: el paquete está diseñado para ese runtime concreto; su uso fuera de él no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE.md` y `LICENSE-weights.txt` del repositorio por atribuciones de terceros.
- Repositorio con muy poca tracción (36 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento continuado ni de comunidad.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano.
- No se indica si el "role-manifold bridge" firmado introduce dependencias criptográficas o de verificación que afecten al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4
- NOTICE.md: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4/blob/main/NOTICE.md
- LICENSE-weights.txt: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-OpenVINO-INT4/blob/main/LICENSE-weights.txt
- Paquetes Python mencionados: `chronos-learn==0.7.0` y `chronos-infer==0.7.0` (sin URL de repositorio disponible)
