# danyalmalik/FLUX.2-klein-4B-ONNX-WebGPU

## Resumen

FLUX.2-klein-4B-ONNX-WebGPU es una conversión a ONNX del transformer y el codificador VAE del modelo de generación de imágenes black-forest-labs/FLUX.2-klein-4B, preparada por el usuario danyalmalik para ejecutarse directamente en un navegador web mediante el backend WebGPU de ONNX Runtime Web. El objetivo no es reentrenar ni modificar el modelo original, sino empaquetar sus pesos en grafos ONNX optimizados (cuantización de 4 bits en las capas lineales) para que la inferencia de texto a imagen sea viable en el cliente, sin depender de un servidor con GPU dedicada.

El repositorio contiene únicamente el transformer (un grafo que recibe latentes ruidosos, posiciones, timestep, características de texto y devuelve la velocidad de flow matching) y el codificador VAE para edición con imágenes de referencia. El codificador de texto y el decodificador VAE no se incluyen aquí: según la model card, deben tomarse del repositorio MarkShark2/flux2-klein-4b-onnx-webgpu-q4, con el que esta conversión es compatible a nivel de entradas y salidas.

Es relevante porque demuestra una ruta práctica para desplegar difusión de imágenes de 4B parámetros en el navegador con cuantización agresiva (4 bits en lineales, float16 en atención y proyecciones, float32 en flujos residuales y normalizaciones), manteniendo una licencia Apache 2.0 heredada del modelo base. El repo ocupa 2,4 GB y tiene un uso muy reducido (24 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flow matching) convertido a ONNX; incluye codificador VAE ONNX |
| Parametros totales | 4B (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto en el sentido de LLM) |
| Tipos de cuantizacion | Capas lineales en 4 bits (round to nearest, block size 32); atención y proyecciones en float16; flujos residuales, normas, modulación y rotary embedding en float32; VAE encoder en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `transformer` y `vae_encoder.onnx`) |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base FLUX.2-klein-4B (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben considerarse no disponibles en esta ficha. Lo que sí se detalla es la arquitectura de la conversión: el transformer es un grafo ONNX que implementa flow matching, recibe latentes ruidosos `x` (un token por cada bloque de 16 × 16 píxeles, con 128 valores por token), sus posiciones `x_ids`, el timestep en el rango 0–1, las características de texto `ctx` (tres capas Qwen3 en paralelo) y sus posiciones `ctx_ids`, y devuelve la velocidad predicha `pred`.

La innovación técnica principal es la estrategia de cuantización mixta orientada a WebGPU: las capas lineales de los bloques se cuantizan a 4 bits con tamaño de bloque 32, mientras que la atención y las proyecciones se mantienen en float16 y los elementos sensibles a la precisión (flujos residuales, normalizaciones, modulación y rotary embedding) en float32. El codificador VAE, usado para edición con imágenes de referencia, acepta píxeles en el rango [−1, 1] con forma [1, 3, H, W] (H y W múltiplos de 16) y produce latentes normalizados [1, 128, H/16, W/16], aplicando patchificación 2 × 2 y normalización con las estadísticas batch-norm del VAE, replicando el comportamiento de Flux2KleinPipeline de diffusers con una tolerancia de 1e-5. El autor advierte que las salidas son cercanas pero no idénticas a las del modelo original.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el transformer ONNX y el pipeline de difusión asociado.
- Edición de imágenes con imágenes de referencia, gracias al codificador VAE incluido (`vae_encoder.onnx`).
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU, sin servidor GPU.
- Cuantización de 4 bits en lineales para reducir huella de memoria y facilitar la ejecución en cliente.
- Compatibilidad de interfaz con el repositorio MarkShark2/flux2-klein-4b-onnx-webgpu-q4 para reutilizar su codificador de texto y decodificador VAE.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de imágenes en el navegador sin backend: aplicaciones web que crean ilustraciones o avatares a partir de prompts de texto usando WebGPU, evitando costes de servidor y mejorando la privacidad al no enviar datos a un servidor.
- Herramientas de edición con referencia: el `vae_encoder.onnx` permite codificar una imagen de referencia y guiar la generación, útil en editores web que aplican transformaciones guiadas por imagen.
- Prototipado rápido de pipelines de difusión: investigadores que quieran probar el modelo base FLUX.2-klein-4B en un entorno ligero antes de desplegarlo en infraestructura mayor.
- Demos interactivas y educación: ejemplos didácticos de flow matching y difusión que se ejecutan en el cliente, sin instalación de CUDA ni dependencias pesadas.
- Aplicaciones offline o de borde: escenarios con conectividad limitada donde el modelo se sirve como activo estático de 2,4 GB y se ejecuta localmente en el navegador.
- Integración en productos SaaS con requisitos de privacidad: al ejecutarse en el cliente, los prompts y las imágenes de referencia no salen del dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 2,4 GB y la cuantización de 4 bits en lineales reduce la huella frente al modelo en float16, pero no se publican cifras de memoria en ejecución.
- GPU recomendadas: no disponible; al ejecutarse vía WebGPU, depende del soporte del navegador y de la GPU del cliente (se recomienda una GPU con soporte WebGPU estable, sin modelo concreto especificado).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; la orientación a navegador sugiere que el objetivo es hardware de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU; el codificador de texto y el decodificador VAE deben tomarse de MarkShark2/flux2-klein-4b-onnx-webgpu-q4. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-ONNX-WebGPU (este) | 4B (base) | no aplica | ONNX (WebGPU) | Apache 2.0 | Hugging Face, 24 descargas |
| black-forest-labs/FLUX.2-klein-4B (base) | 4B | no aplica | no disponible en la información | Apache 2.0 (según este repo) | Hugging Face |
| MarkShark2/flux2-klein-4b-onnx-webgpu-q4 | no disponible | no aplica | ONNX (WebGPU, q4) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las salidas son cercanas pero no idénticas a las del modelo original, según advierte el autor; no debe asumirse equivalencia exacta.
- La cuantización de 4 bits en capas lineales puede introducir degradación de calidad frente al modelo en precisión completa; no se cuantifica esa pérdida en la información disponible.
- El repositorio no incluye el codificador de texto ni el decodificador VAE; depende de un repositorio externo (MarkShark2/flux2-klein-4b-onnx-webgpu-q4), lo que añade una dependencia de terceros.
- Requiere un navegador con soporte WebGPU estable; la compatibilidad y el rendimiento varían según el cliente.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los componentes externos reutilizados.
- El uso es muy bajo (24 descargas, 0 likes), por lo que no hay validación comunitaria extensa documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyalmalik/FLUX.2-klein-4B-ONNX-WebGPU
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio compatible (codificador de texto y decodificador VAE): https://huggingface.co/MarkShark2/flux2-klein-4b-onnx-webgpu-q4
