# cgb/flux2-klein-4b-onnx-webgpu

## Resumen

`cgb/flux2-klein-4b-onnx-webgpu` es una reexportación a ONNX del modelo de generación de imágenes `black-forest-labs/FLUX.2-klein-4B`, preparada específicamente para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web y WebGPU. El paquete incluye tres grafos (codificador de texto Qwen3-4B, denoiser transformer y decodificador VAE) junto con pesos cuantizados y manifiestos de fragmentos (`*.manifest.json`) que permiten cargar grafos de más de 2 GB en un navegador sin superar el límite de asignación de `ArrayBuffer`.

La motivación declarada por el autor es la ausencia de una build de navegador con licencia clara: el modelo base y el codificador de texto son Apache-2.0, por lo que la reexportación mantiene esa licencia y permite uso comercial. El paquete ocupa 6,7 GB en el repositorio y está pensado para ejecutarse en la GPU local del visitante sin servidor ni clave de API, con los pesos cacheados por el navegador tras la primera descarga de aproximadamente 6,5 GB.

La relevancia actual radica en la combinación de un modelo de difusión de última generación con cuantización int8/int4 y aceleración DP4A en WebGPU, lo que reduce el coste por paso de denoising casi seis veces respecto al grafo int8 sin optimizar, según las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flow matching) con codificador de texto Qwen3-4B y VAE decoder; exportado a ONNX |
| Parametros totales | No disponible (modelo base de 4B según el nombre; el repo no desglosa el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de texto fijada a 512 tokens en el pipeline de ejemplo) |
| Tipos de cuantizacion | int4 weight-only block size 128 (text encoder), int8 weight-only block size 128 (transformer), float32 (VAE decoder) |
| Idiomas soportados | No disponible (modelo text-to-image; el codificador Qwen3-4B es multilingüe pero el repo no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos fragmentados (`*.onnx` + `*.data` + `*.manifest.json`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión por flow matching compuesto por tres grafos ONNX independientes. El codificador de texto es Qwen3-4B truncado a 28 de las 36 capas: devuelve los hidden states de las capas 9, 18 y 27, apilados, permutados y aplanados a una dimensión de 7680 que coincide con `joint_attention_dim` del transformer. El export aplica ese reshape internamente para evitar errores del llamante. El denoiser opera sobre latentes de forma `[batch, image_sequence, 128]` con condicionamiento textual de forma `[batch, text_sequence, 7680]` y posición `img_ids`/`txt_ids` de dimensión 4, siguiendo el esquema de atención conjunta texto-imagen. El VAE decoder recibe un latente `[batch, 32, height, width]` en float32 y produce una imagen `[batch, 3, 8*height, 8*width]`.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Respecto a la exportación, el autor documenta decisiones técnicas verificadas contra PyTorch: el denoiser se cuantiza a int8 y no a int4 porque int4 arroja una similitud coseno de 0,849 frente a 0,9994 en int8 (block size 128); el codificador de texto se mantiene en int4 con coseno 0,999232; y el VAE decoder se deja en float32 con coseno 1,0. El grafo `transformer_q8_v2.onnx` activa matmuls enteras DP4A y divide la atención en bloques, lo que según el autor lo hace casi seis veces más rápido por paso que el grafo int8 sin optimizar. El schedule de sigmas usa dynamic shifting con `base_shift` 0,5 y `max_shift` 1,15 sobre 256 a 4096 tokens de imagen; a 1024 tokens, mu es 0,63 y el schedule para 4 pasos es `[1, 0.849, 0.652, 0.385, 0]`.

## Capacidades

- Generación de imágenes text-to-image en el navegador mediante WebGPU y ONNX Runtime Web.
- Ejecución local sin servidor, sin clave de API y sin subida de datos: los pesos se cachean en el navegador y la inferencia ocurre en la GPU del visitante.
- Funcionamiento offline tras la primera descarga de aproximadamente 6,5 GB.
- Pipeline de flow matching con schedule de sigmas dinámico y número de pasos configurable (el ejemplo usa 4 pasos).
- Codificación de prompts con Qwen2 tokenizer y chat template, con padding a 512 tokens.
- Soporte de resolución variable: el ejemplo documenta 512x512 y 1024x1024, con `sequence = (h/16) * (w/16)`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: el paquete se integra en una página con ONNX Runtime Web y WebGPU, de modo que cada usuario genera imágenes en su propia GPU sin coste de servidor ni transferencia de prompts.
- Herramientas de diseño con privacidad por diseño: al no enviarse datos a ningún servidor, es adecuado para entornos donde los prompts o las imágenes no pueden salir de la máquina del usuario.
- Prototipado de funcionalidades text-to-image en productos SaaS: la licencia Apache-2.0 permite uso comercial y la distribución de los pesos dentro de la aplicación.
- Aplicaciones de escritorio o kiosco con conectividad intermitente: tras la primera carga, el modelo funciona offline con los pesos cacheados por el navegador.
- Demos interactivas y portfolios: el autor ofrece un ejemplo público en freegen.ai/imagine con latencias de aproximadamente 2 s para 512x512 a 4 pasos y algo más de 5 s para 1024x1024 en una RTX 5090 una vez cargado el modelo.
- Evaluación de cuantización en difusión: el repositorio incluye comparativas de similitud coseno frente a PyTorch (int4 frente a int8 en el denoiser), útil para investigar el impacto de la cuantización en transformers de difusión.
- Integración en extensiones de navegador o editores web que necesiten generación de imágenes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de fidelidad de la exportación frente a PyTorch y latencias de inferencia:

| Grafo | Precisión | Tamaño | Coseno vs PyTorch |
|---|---|---|---|
| `text_encoder_q4.onnx` | int4 weight-only, block size 128 | 2,20 GB | 0,999232 |
| `transformer_q8.onnx` | int8 weight-only, block size 128 | 4,14 GB | 0,999426 |
| `vae_decoder.onnx` | float32 | 0,20 GB | 1,000000 |

| Escenario | Resolución | Pasos | Tiempo (RTX 5090, modelo cargado) |
|---|---|---|---|
| Generación | 512x512 | 4 | ~2 s |
| Generación | 1024x1024 | 4 | algo más de 5 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman aproximadamente 6,5 GB (2,20 GB text encoder int4 + 4,14 GB transformer int8 + 0,20 GB VAE), más las activaciones y el estado de la sesión WebGPU.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: no disponible; requiere un navegador con soporte de WebGPU y una GPU compatible con WebGPU.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en el navegador. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión ONNX de navegador).
- Latencia y throughput: ~2 s por imagen 512x512 a 4 pasos y algo más de 5 s por imagen 1024x1024 a 4 pasos en RTX 5090, una vez cargado el modelo; la primera carga descarga 6,5 GB.
- Restricciones de memoria del navegador: cada grafo debe ejecutarse en su propio worker y terminarse al acabar la etapa, porque el backend WebGPU de ONNX Runtime no libera memoria de GPU al cerrar una sesión que ya ha ejecutado inferencia. Los grafos de más de 2 GB se fragmentan porque un navegador no puede asignar un único `ArrayBuffer` de 2 GiB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cgb/flux2-klein-4b-onnx-webgpu` | Difusión text-to-image ONNX para navegador | Base 4B (no desglosado) | No disponible; ejemplo a 512x512 y 1024x1024 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `black-forest-labs/FLUX.2-klein-4B` | Difusión text-to-image (modelo base) | 4B | No disponible | Apache-2.0 | Hugging Face (upstream) |
| Otras builds de navegador de FLUX.2 Klein | Difusión text-to-image ONNX | No disponible | No disponible | El autor indica que la única build alternativa conocida no declara licencia | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el repositorio no documenta sesgos del modelo base.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede generar imágenes que no se correspondan fielmente con el prompt; no se documenta tasa de fallo.
- Limitaciones de contexto o idioma: el prompt se trunca o rellena a 512 tokens; no se especifican idiomas soportados por el pipeline.
- Restricciones de licencia: Apache-2.0, con uso comercial permitido según el autor, siempre que se respete la licencia del modelo base y del codificador Qwen3-4B.
- Caveats de producción: el backend WebGPU de ONNX Runtime no libera memoria de GPU al cerrar una sesión ya ejecutada; es obligatorio usar un worker por grafo y terminarlo al finalizar cada etapa. Los grafos de más de 2 GB deben cargarse mediante datos externos fragmentados y un `manifest.json`; de lo contrario la carga falla con un error poco descriptivo ("Failed to fetch").
- El schedule de sigmas debe usar dynamic shifting con `base_shift` 0,5 y `max_shift` 1,15; un schedule de la era FLUX.1 produce imágenes visiblemente peores.
- La cuantización int4 en el denoiser degrada gravemente la fidelidad (coseno 0,849 frente a 0,9994 en int8); no se recomienda para producción.
- El modelo requiere un navegador con WebGPU; no se documenta compatibilidad con navegadores sin WebGPU ni con GPU integradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/cgb/flux2-klein-4b-onnx-webgpu
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Demo en navegador: https://freegen.ai/imagine
- Blog técnico sobre la optimización DP4A: https://freegen.ai/blog/flux-webgpu-dp4a
