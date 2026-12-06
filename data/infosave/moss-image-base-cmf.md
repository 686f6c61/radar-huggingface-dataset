# infosave/MOSS-Image-Base-cmf

## Resumen

MOSS-Image-Base CMF es un empaquetado nativo en formato CMF (single-file) del modelo de generación de imágenes texto-a-imagen OpenMOSS-Team/MOSS-Image-Base, preparado por el usuario infosave para el runtime en Rust cortiq. No se trata de un modelo nuevo ni de un fine-tuning: es una cuantización y reempaquetado del modelo base en un único fichero optimizado para inferencia con el motor cortiq, con dos perfiles de cuantización (q8_2f y q4tp) que priorizan fidelidad o huella de memoria respectivamente.

El modelo subyacente es un sistema texto-a-imagen de tipo difusión con arquitectura híbrida: un codificador de texto denso Qwen3.5, un transformer de difusión (DiT) denominado MOSSImageTransformer de 42 capas con anchura 3072 y 24 cabezas, y un decodificador FLUX.2 AutoencoderKLFlux2. El pipeline soporta prompts en lenguaje natural, secuencias de etiquetas y prompts JSON de layout para posicionamiento de texto y objetos, lo que lo hace útil para generación de carteles, infografías y composiciones con control espacial.

Es relevante ahora porque demuestra la consolidación de formatos de empaquetado nativo (CMF) para modelos de difusión en ecosistemas Rust, con soporte de residencia escalonada de componentes en GPU (CUDA, Vulkan, Metal) y verificación de integridad por SHA-256. La licencia Apache 2.0 y el soporte multilingüe (inglés, chino, ruso) facilitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen con encoder de texto Qwen3.5, DiT MOSSImageTransformer (42 capas, width 3072, 24 cabezas, FFN 8192) y decoder FLUX.2 AutoencoderKLFlux2 |
| Parametros totales | no disponible (el repo pesa 24,1 GB; los artefactos cuantizados son 12,346 GiB y 10,111 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (perfil calidad, 12,346 GiB), q4tp (perfil menor huella DiT, 10,111 GiB) |
| Idiomas soportados | en, zh, ru (segun tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (single-file nativo para runtime cortiq); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del pipeline empaquetado consta de tres etapas: primero un encoder de texto denso híbrido Qwen3.5 con su tokenizador y plantilla de chat embebidos; segundo un transformer de difusión MOSSImageTransformer de 42 capas con anchura 3072, 24 cabezas de atención y FFN de anchura 8192; y tercero una ruta de decodificación FLUX.2 AutoencoderKLFlux2. El runtime aplica residencia escalonada de componentes (encoder de texto, después DiT, después decoder), liberando cada etapa antes de cargar la siguiente, lo que reduce el pico de memoria GPU.

El CMF empaqueta únicamente los componentes recorridos por la ruta observada de texto-a-imagen con prompt de cadena. Deliberadamente excluye la torre visual de Qwen y la ruta encoder-side de Flux2/VAE (incluidos los pesos `quant_conv` del lado encoder), porque esa ruta no se invoca. La model card aclara que se trata de una decisión de alcance y no de una afirmación de que esos componentes sean innecesarios en todos los flujos upstream. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

La receta de inferencia embebida es 1024 × 1024, 50 pasos Euler de Flow Matching, CFG 3, scheduler con shift 5, prompt negativo vacío y salto de la rama negativa en la capa 22 del DiT (base cero). Anchura y altura deben ser múltiplos positivos de 16.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de descripciones en lenguaje natural.
- Soporte de secuencias de etiquetas (tag sequences) como forma alternativa de prompt.
- Soporte de prompts JSON de layout para posicionamiento de texto y disposición de objetos, con esquema upstream que documenta `summary.caption`, `items`, `bbox_format: "yxyx"` y `bbox_coord_space: "abs_centralized"`.
- Control de dimensiones de salida (múltiplos de 16) y de parámetros de muestreo (pasos, CFG, shift).
- Capacidades multilingües en inglés, chino y ruso.
- No soporta entrada de imagen (`--image`), edición pixel-space, img2img, video ni flujos de imagen de referencia.
- No incluye tool calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generación de carteles y material promocional: el soporte de prompts JSON de layout permite colocar titulares y objetos en posiciones concretas sobre un lienzo de 1024 × 1024, adecuado para pósters con texto integrado.
- Infografías y diagramas con texto posicionado: usando `bbox_format: "yxyx"` y coordenadas centralizadas absolutas se pueden definir etiquetas y cajas para cada elemento, lo que facilita composiciones tipo esquema.
- Ilustración conceptual para documentación técnica: descripciones en lenguaje natural con la receta de calidad (50 pasos, CFG 3) generan imágenes detalladas para portadas de papers o blogs.
- Prototipado rápido de assets visuales en pipelines Rust: al ser un fichero CMF único con verificación SHA-256, se integra en flujos CI/CD que necesitan artefactos reproducibles y comprobables.
- Generación de imágenes en local sobre GPU de consumo o workstation: con q4tp (10,111 GiB) se reduce la huella del DiT para entornos con VRAM limitada, manteniendo la ruta completa de inferencia.
- Localización de contenido visual a mercados zh/ru/en: el encoder multilingüe permite prompts en esos idiomas sin cambiar de modelo.
- Experimentación con control espacial sin edición de píxeles: editar el JSON de layout (caption, items, bboxes) y regenerar produce una nueva imagen, útil para iterar variaciones de composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta datos de latencia del runtime: una imagen de 512 × 512 en 8 pasos tarda 10,7 s en CUDA y 13,5 s en Vulkan sobre una RTX A5000 (con cortiq v0.8.81 o superior para las cadenas GPU residentes).

## Requisitos de hardware

- VRAM estimada: los artefactos pesan 12,346 GiB (q8_2f) y 10,111 GiB (q4tp); la residencia escalonada reduce el pico, pero no se especifica la VRAM mínima exacta en la información disponible.
- GPU recomendadas: RTX A5000 validada en la model card (CUDA y Vulkan); por tamaño, se esperan viables A100, H100 y RTX 4090, aunque no se confirman en la documentación.
- GPU de consumo: q4tp (10,111 GiB) es el perfil pensado para menor huella; encaja en GPUs con 12 GB o más, sujeto a verificación empírica.
- Opciones de despliegue: runtime cortiq (Rust) con cadenas GPU CUDA, Vulkan y Metal; requiere cortiq v0.8.31 o superior para soporte nativo MOSS texto-a-imagen y v0.8.81 para cadenas GPU residentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 10,7 s (CUDA) y 13,5 s (Vulkan) para 512 × 512 en 8 pasos sobre RTX A5000. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MOSS-Image-Base CMF (este) | Difusion texto-a-imagen con layout JSON | no disponible | no disponible | Apache 2.0 | CMF (cortiq) | Cuantizado q8_2f/q4tp; sin img2img ni edición |
| OpenMOSS-Team/MOSS-Image-Base | Difusion texto-a-imagen (upstream) | no disponible | no disponible | no disponible | safetensors (presumible, no confirmado) | Modelo fuente; incluye torre visual y ruta encoder-side |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de difusión entrenado con datos web, es esperable heredar sesgos de representación, pero no se detallan.
- Riesgo de alucinación visual: no cuantificado; los modelos de difusión pueden generar texto ilegible o elementos incoherentes, especialmente fuera de la receta de calidad recomendada.
- Limitaciones de alcance: el CMF excluye la torre visual de Qwen y la ruta encoder-side de Flux2/VAE; no soporta entrada de imagen, edición, img2img, video ni imagen de referencia.
- Limitaciones de idioma: solo en, zh y ru según tags; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base upstream y de los componentes (Qwen3.5, FLUX.2) por si imponen condiciones adicionales.
- Requisito de versión: el soporte nativo MOSS exige cortiq v0.8.31+ y las cadenas GPU residentes v0.8.81+; versiones anteriores no funcionarán.
- Calidad dependiente de la receta: por debajo de 50 pasos o de ~1–2 millones de píxeles la salida es solo para pruebas funcionales, no para calidad final.
- Integridad: es imprescindible verificar SHA-256 antes del uso; los ficheros `.sha256` se publican junto a cada CMF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MOSS-Image-Base-cmf
- Modelo base upstream: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Revisión del modelo base empaquetada: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/tree/85975793d8b3d432f1b6e27f352abaa4c2a4c0d3
- Runtime cortiq: https://github.com/infosave2007/cmf
