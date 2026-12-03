# Adlabtechnologies/reel-4b-preview

## Resumen

REEL 4B Preview es un modelo visión-lenguaje derivado de Qwen3.5-4B, publicado por Adlabtechnologies como vista previa del motor de edición que impulsa su aplicación REEL de edición de vídeo. Se trata de un ajuste fino del modelo base sobre el contrato de llamada a herramientas (tool calling) de la aplicación, seguido de una cuantización JANG_4M para el ecosistema MLX de Apple, con el objetivo de ejecutarse en dispositivo (on-device), incluyendo teléfonos.

El modelo combina una torre de visión con el decodificador de lenguaje de Qwen3.5-4B y está empaquetado en formato MLX VLM con tipo de modelo `qwen3_5`. El bundle ocupa 3,18 GB y, según el autor, una ronda anterior con formas de tensor idénticas se ejecutó en un iPhone con un chip A20 Pro con una huella de aproximadamente 4 GB; esta ronda concreta aún no se ha probado en teléfono.

Su relevancia radica en que demuestra un flujo completo de ajuste fino orientado a agentes (tool calling con formato XML de qwen3_coder), cuantización agresiva con GPTQ de Hessiano completo y despliegue en hardware de consumo mediante MLX. La licencia Apache-2.0, heredada del modelo base, facilita su evaluación y reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (Qwen3.5-4B) con capas de atención completa y GatedDeltaNet, empaquetado en MLX VLM |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG_4M (afín, group size 64): q/k/v/o de atención completa en 8 bits (32 módulos); proyecciones GatedDeltaNet, MLP y embedding/head atados en 4 bits (217 módulos); torre de visión en precisión de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX VLM (`mlx_vlm`), tipo `qwen3_5` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal que integra una torre de visión con un decodificador de lenguaje. La arquitectura del decodificador combina módulos de atención completa con proyecciones GatedDeltaNet, un mecanismo de estado recurrente que reduce el coste computacional en secuencias largas. Sobre esta base, Adlabtechnologies realizó un ajuste fino supervisado para adaptar el modelo al contrato de llamada a herramientas de su aplicación REEL, usando un formato XML de qwen3_coder (`<tool_call><function=NAME><parameter=ARG>...`) renderizado por la plantilla de chat incluida.

Los datos de entrenamiento son sintéticos y fueron generados por AdLab. Tras el ajuste fino, el modelo se cuantizó a JANG_4M mediante GPTQ con Hessiano completo, capturando los Hessianos a través de los pesos ya ajustados. La torre de visión se mantuvo en su precisión original. El autor reporta una divergencia respecto al ajuste fino sin cuantizar de KL 0,0026 y un 99,2% de coincidencia top-1 en prompts reservados. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Llamada a herramientas (tool calling) con formato XML de qwen3_coder, orientada al contrato de la aplicación REEL.
- Razonamiento agéntico multi-paso para tareas de edición de vídeo (reordenar clips, restaurar diálogo, etc.).
- Modo de pensamiento (thinking) configurable mediante `enable_thinking`; el autor indica que desactivarlo funciona mejor y es unas 5 veces más rápido en su tarea.
- Comprensión de instrucciones y escenas visuales para generar acciones de edición.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en dispositivo mediante MLX en hardware Apple.

## Casos de uso

- Edición de vídeo asistida por agente: el modelo interpreta una escena o un brief y emite llamadas a herramientas para reordenar clips, recortar o ajustar parámetros, integrándose en el flujo de la app REEL.
- Restauración de diálogo en postproducción: dado un clip con audio degradado, el modelo puede invocar la herramienta correspondiente para recuperar la pista de voz, aunque el autor señala esta categoría como la más débil (0,43).
- Reordenación automática de secuencias: a partir de una descripción textual y las imágenes de los clips, el modelo decide el orden correcto mediante tool calling (rendimiento medido de 0,78 en el grupo de reordenación).
- Asistente de edición en movilidad: al ejecutarse en un iPhone con MLX y una huella de unos 4 GB, permite edición en dispositivo sin conexión ni envío de material a la nube.
- Automatización de pipelines de edición por lotes: el contrato de tool calling estructurado permite encadenar acciones de edición de forma programática sobre múltiples proyectos.
- Prototipado de agentes multimodales: sirve como referencia para desarrolladores que quieran construir agentes visión-lenguaje con formato de llamada XML y cuantización agresiva en MLX.
- Evaluación de técnicas de cuantización: el bundle documenta el esquema JANG_4M y las métricas de fidelidad (KL, top-1), útil para estudiar el impacto de GPTQ en modelos pequeños.

## Benchmarks y rendimiento

Resultados medidos por el autor en modo greedy, con thinking desactivado y el contrato de la app REEL:

| Suite | Casos | Tarea correcta (IC 95%) | Ajuste fino sin cuantizar | Qwen3.5-4B base |
|---|---|---|---|---|
| App held-out | 363 | 0,94 [0,92, 0,97] | 0,95 | 0,61 |
| Hard suite | 224 | 0,96 [0,93, 0,98] | 0,96 | 0,42 |

Advertencias del autor: ambas suites son propias de AdLab y se puntúan con las comprobaciones de reglas de REEL. La hard suite usa escenas y briefs no vistos, pero los datos de entrenamiento de esta ronda se escribieron para las familias que mide, por lo que debe leerse como medida de cuánto se enseñaron esas familias, no como habilidad zero-shot. Los grupos reservados más débiles son reordenación (0,78) y restauración de diálogo (0,43).

## Requisitos de hardware

- VRAM/RAM estimada: bundle de 3,18 GB; el autor reporta una huella de aproximadamente 4 GB en una ronda anterior ejecutada en un iPhone con chip A20 Pro (esta ronda no se ha probado en teléfono).
- GPU recomendadas: hardware Apple con soporte MLX (chips de la serie M y A); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, está diseñado explícitamente para ejecución en dispositivo, incluidos teléfonos.
- Opciones de despliegue: `mlx_vlm` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el modo thinking es aproximadamente 5 veces más lento que sin thinking en esta tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suites del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REEL 4B Preview | 4.539.265.536 | no disponible | 0,94 / 0,96 | Apache-2.0 | Hugging Face (MLX) |
| Qwen3.5-4B (base) | 4B (aprox.) | no disponible | 0,61 / 0,42 | Apache-2.0 | Hugging Face |
| Ajuste fino sin cuantizar de REEL | 4B (aprox.) | no disponible | 0,95 / 0,96 | Apache-2.0 | no disponible públicamente |

No se dispone de datos de otros modelos comparables de la misma categoría (visión-lenguaje de 4B para edición de vídeo) en la información proporcionada.

## Limitaciones y advertencias

- El modelo espera el system prompt y la lista de herramientas propios de REEL; sin ellos se comporta como un simple ajuste fino de Qwen3.5-4B.
- Las suites de evaluación son internas de AdLab y están puntuadas con sus propias reglas; no son comparables con benchmarks estándar como MMLU o HumanEval.
- El rendimiento en zero-shot sobre tareas no vistas no está demostrado: los datos de entrenamiento cubren las familias evaluadas.
- Grupos débiles documentados: reordenación (0,78) y restauración de diálogo (0,43).
- El modo thinking empeora el resultado y es unas 5 veces más lento en esta tarea; la plantilla de chat lo activa por defecto, por lo que debe desactivarse explícitamente.
- La ejecución en teléfono se validó en una ronda anterior con formas de tensor idénticas, no con estos pesos exactos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; podría heredar el multilingüismo del base, pero no se confirma.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a Qwen/Qwen3.5-4B (Copyright Alibaba Cloud) según `LICENSE`, `NOTICE` y `CHANGES.md`.
- Solo se distribuye en formato MLX; no hay versiones GGUF ni para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adlabtechnologies/reel-4b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
