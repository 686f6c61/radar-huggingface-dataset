# DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored es un empaquetado en un único archivo `.basalt` de un modelo de lenguaje de tipo MoE (Mixture of Experts) de 95B de parámetros totales y 7B activos, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (también conocido como Mistral-5-Nano-Preview) a través de la variante abliterated `botBehavior/NemoChonk-Nano-95B-A7B-Heterosis`. Lo publica el usuario DarkKitsune en Hugging Face y está pensado para su uso con el motor Basalt y Basalt-Ada.

Se trata de una cuantización híbrida Q3_K_XL con imatrix propio, diseñada para conservar la mayor parte de la precisión del modelo original manteniendo un tamaño manejable (56,8 GB en el repositorio). La variante es "uncensored" (abliterated), es decir, con los mecanismos de rechazo eliminados, y soporta contexto largo de hasta 1.048.576 tokens, visión a través de un encoder Pixtral y decodificación especulativa mediante un drafter MTP incluido.

El modelo es relevante porque demuestra la viabilidad de ejecutar un MoE de 95B en GPUs de consumo (12 GB de VRAM) mediante caché de expertos en RAM y cuantización agresiva, manteniendo capacidades de razonamiento, código y agentes incluso a contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer con MTP (multi-token prediction) y encoder de visión Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens (entrenado) |
| Tipos de cuantizacion | Q3_K_XL híbrido: expertos en MXFP4 (43 de 56 matrices), IQ3_S (9) e IQ3_XXS (4); densos/visión/MTP en MXFP8, BF16 y F32 nativos |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | `.basalt` (pack single-file para Basalt / Basalt-Ada); tags indican también GGUF |
| Pipeline | image-text-to-text |
| Modelo base | botBehavior/NemoChonk-Nano-95B-A7B-Heterosis |
| Tamaño del repositorio | 56,8 GB |
| Librería | basalt |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture of Experts de Mistral (Mistral-5-Nano-Preview) con 95B de parámetros totales y 7B activos, complementado con un módulo de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa, y un encoder de visión Pixtral para entrada image-text-to-text. El modelo base `NemoChonk-Nano-95B-A7B-Heterosis` es una variante abliterated (refusal-ablated) del modelo Mistral original, lo que elimina los comportamientos de rechazo.

La cuantización de este pack es híbrida y sigue el esquema de Unsloth `UD-Q3_K_XL`: 43 de las 56 matrices de expertos del tronco permanecen en MXFP4 bit-exact (28 de up y 15 de down); 9 proyecciones down se cuantizan a IQ3_S y 4 a IQ3_XXS, usando un imatrix calibrado con una mezcla diversa de texto wiki/web, código, matemáticas, negocio, documentos y tokens reales de sesiones de agente (incluyendo tokens de control ChatML). Los expertos MTP permanecen en MXFP4 original. Los pesos densos, de visión y MTP se copian desde los safetensors de Heterosis en sus formatos nativos (MXFP8 con escalas de release, BF16, F32), evitando la pérdida de un round-trip GGUF denso.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con modos de esfuerzo configurables: `low`, `high` y `max`.
- Etiquetas think para razonamiento explícito (modo thinking).
- Generación de código y capacidades de coder.
- Capacidades de agente y razonamiento multi-paso (agentic).
- Soporte de tool calling / function calling (indicado por el tag agentic).
- Capacidades multilingües limitadas al inglés (`language: en`).
- Visión: entrada image-text-to-text mediante encoder Pixtral en el propio motor (`--vision dynamic`).
- Contexto largo de hasta 1.048.576 tokens.
- Decodificación especulativa con drafter MTP incluido (`--spec 4`).
- Variante uncensored / abliterated sin mecanismos de rechazo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de conversaciones extensas o con historial documental adjunto.
- Generación de código en producción: soporta tool calling y razonamiento, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches o asistencia en tareas de refactorización con contexto de repositorio amplio.
- Agentes autónomos multi-paso: sus capacidades agentic y de razonamiento con modos de esfuerzo configurables permiten construir agentes que planifican, llaman a herramientas y verifican resultados en tareas largas.
- Análisis de documentos extensos: con 1M de tokens de contexto puede procesar contratos, informes o bases de código completas en una sola pasada sin troceado agresivo.
- Asistencia con visión: el encoder Pixtral integrado permite tareas image-text-to-text como descripción de imágenes, extracción de información de capturas o soporte a flujos que combinan texto e imagen.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con la versión original.
- Despliegue en hardware de consumo: con caché de expertos en RAM y cuantización Q3_K_XL, permite ejecutar un MoE de 95B en GPUs de 12 GB, útil para prototipado y experimentación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento verificados que proporciona el autor son de despliegue: en una RTX 4070 SUPER de 12 GB con Basalt-Ada v0.10.0-ada.2, el modelo carga 49,7 GiB en aproximadamente 5 minutos, mantiene 46 de 512 expertos por capa en VRAM a 512K de contexto, y alcanza una decodificación de aproximadamente 21-25 tok/s con MTP activado. La prueba de imagen (círculo azul) devuelve correctamente `Blue`.

## Requisitos de hardware

- VRAM estimada: en una tarjeta de 12 GB los pesos densos ocupan aproximadamente 4,3 GiB; los contextos largos restan VRAM disponible para la caché de expertos.
- RAM del sistema: aproximadamente 44 GiB de expertos se fijan en RAM; se recomienda 64 GB o más, y 128 GB para mayor comodidad.
- GPU recomendadas: el autor lo ha verificado en una RTX 4070 SUPER de 12 GB. No se proporcionan datos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, verificado en RTX 4070 SUPER de 12 GB con caché de expertos en RAM.
- Opciones de despliegue: motor Basalt y Basalt-Ada (comando `basalt serve` o configuración JSON). Los tags mencionan también GGUF, pero no se detalla compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: decodificación de aproximadamente 21-25 tok/s con MTP en RTX 4070 SUPER de 12 GB; tiempo de carga de aproximadamente 5 minutos para 49,7 GiB.
- Opciones de inferencia: `--kv fp8`, `--vision dynamic`, `--spec 4` (drafter MTP) o `--spec 0` para desactivarlo, `--max-context 1048576`.
- Muestreo recomendado: valores por defecto de Mistral (`temp 1.0`, `top_p 1.0`, `min_p 0.005`); opcionalmente `presence_penalty 0.10` y `repetition_penalty 1.02`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored | 95B totales / 7B activos | 1.048.576 | no disponible | Hugging Face (DarkKitsune), pack `.basalt` | Variante abliterated cuantizada Q3_K_XL híbrida con visión y MTP |
| botBehavior/NemoChonk-Nano-95B-A7B-Heterosis | 95B totales / 7B activos | no disponible | no disponible | Hugging Face | Modelo base abliterated en safetensors del que deriva esta cuantización |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral-5-Nano-Preview) | 95B totales / 7B activos | no disponible | no disponible | Hugging Face | Modelo original de Mistral sin abliterar |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante abliterated, los sesgos y comportamientos del modelo original pueden verse alterados de forma no controlada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo uncensored puede aumentar la probabilidad de respuestas no verificadas o inapropiadas en producción.
- Limitaciones de idioma: el modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base antes de desplegarlo.
- Caveat de producción: el modelo requiere el motor Basalt o Basalt-Ada; no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI pese a los tags GGUF.
- Requisitos de memoria: necesita aproximadamente 44 GiB de RAM para los expertos y se recomienda un mínimo de 64 GB de RAM del sistema; en GPUs de 12 GB el contexto largo reduce la caché de expertos en VRAM.
- Variante uncensored: al eliminar los mecanismos de rechazo, no es adecuada para aplicaciones orientadas al público sin filtros adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DarkKitsune/NemoChonk-Nano-95B-A7B-Heterosis-UD-Q3_K_XL-Basalt-Uncensored
- Modelo base: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis
- Modelo original de Mistral (referenciado en la model card): `mistralai/NemoChonk-Nano-95B-A7B-Preview` (sin URL directa en la información proporcionada)
