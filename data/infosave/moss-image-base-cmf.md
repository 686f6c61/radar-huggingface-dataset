# infosave/MOSS-Image-Base-cmf

## Resumen

MOSS-Image-Base-cmf es un paquete de inferencia en formato CMF (Cortiq Model Format) del modelo de generacion de imagenes a partir de texto OpenMOSS-Team/MOSS-Image-Base, publicado por el usuario infosave. No es un modelo entrenado desde cero, sino una cuantizacion y empaquetado en un unico archivo nativo para el runtime en Rust llamado Cortiq, con dos perfiles de cuantizacion: q8_2f (12,346 GiB, orientado a calidad) y q4tp (10,111 GiB, orientado a reducir la huella de memoria del DiT). El modelo base procede de OpenMOSS-Team y la revision de origen empaquetada es 85975793d8b3d432f1b6e27f352abaa4c2a4c0d3.

La relevancia de esta ficha radica en que permite ejecutar un pipeline text-to-image completo (codificador de texto Qwen3.5, transformador de difusion MOSSImageTransformer de 42 capas y decodificador FLUX.2 AutoencoderKLFlux2) sin depender de Python ni de frameworks como PyTorch o diffusers, usando un runtime Rust con cadenas de ejecucion residentes en GPU (CUDA, Vulkan, Metal). Segun la model card, una imagen de 512x512 en 8 pasos tarda 10,7 s en CUDA y 13,5 s en Vulkan sobre una RTX A5000.

El modelo esta orientado a generacion de imagenes por prompt de texto en ingles, chino y ruso, con soporte para prompts en lenguaje natural, secuencias de etiquetas y prompts de layout en JSON para control de posicion de texto y objetos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion text-to-image: codificador de texto denso hibrido Qwen3.5 + MOSSImageTransformer de 42 capas (anchura 3072, 24 cabezas, FFN 8192) + decodificador FLUX.2 AutoencoderKLFlux2 |
| Parametros totales | no disponible (el repo pesa 24,1 GB; los artefactos CMF individuales pesan 12,346 GiB y 10,111 GiB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (perfil calidad, 12,346 GiB) y q4tp (perfil menor huella de memoria del DiT, 10,111 GiB) |
| Idiomas soportados | ingles, chino y ruso (segun tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), archivo unico nativo del runtime Cortiq; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es MOSS-Image-Base de OpenMOSS-Team, un modelo de difusion text-to-image. El paquete CMF incluye tres componentes encadenados: un codificador de texto Qwen3.5 denso hibrido con su tokenizador y plantilla de chat embebida; un transformador de difusion denominado MOSSImageTransformer de 42 capas con anchura 3072, 24 cabezas de atencion y anchura FFN de 8192; y la ruta de decodificacion del autoencoder FLUX.2 (AutoencoderKLFlux2). El runtime emplea residencia por etapas (primero codificador de texto, luego DiT, luego decodificador), de modo que la etapa anterior puede liberarse antes de cargar la siguiente.

El paquete CMF empaqueta deliberadamente solo los componentes alcanzados por la ruta text-to-image con prompt de texto del modelo Base. No incluye la torre visual de Qwen ni la ruta del lado encoder de Flux2/VAE (incluidos los pesos `quant_conv` del lado encoder), porque esa ruta no se invoca en este flujo. La model card aclara que esta es una decision de alcance y no una afirmacion de que esos componentes sobren en todos los flujos upstream. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La receta de calidad embebida recomienda 1024x1024, 50 pasos de Flow-Matching Euler, CFG 3, scheduler shift 5, prompt negativo vacio y el salto de rama negativa del modelo base en la capa DiT 22 (indexada desde cero). La anchura y la altura deben ser multiplos positivos de 16. Para calidad se recomienda al menos 50 pasos y aproximadamente 1-2 millones de pixeles; el ajuste por defecto de 1024x1024 equivale a unos 1,05 millones de pixeles.

## Capacidades

- Generacion de imagenes a partir de descripciones en lenguaje natural.
- Soporte de secuencias de etiquetas (tag sequences) como forma alternativa de prompt.
- Soporte de prompts de layout en JSON para colocacion de texto y disposicion de objetos, con los campos `summary.caption`, `items`, `bbox_format: "yxyx"` y `bbox_coord_space: "abs_centralized"`.
- Control de dimensiones de salida (anchura y altura multiplos de 16) y de pasos de muestreo.
- Soporte multilingue de prompts en ingles, chino y ruso.
- Ejecucion nativa en Rust mediante el runtime Cortiq, con cadenas GPU residentes en CUDA, Vulkan y Metal.
- No soporta flujos condicionados por imagen, edicion de imagen, video ni imagenes de referencia: el CMF Base no tiene entrada `--image`.
- No incluye el flujo de mejora de prompts (prompt enhancer) del proyecto upstream, que sigue siendo un flujo Python/herramienta separado.

## Casos de uso

- Generacion de ilustraciones y posters con control de texto: mediante prompts de layout en JSON se puede fijar la posicion de un titulo y de objetos en el lienzo, lo que resulta util para carteles, portadas y material grafico con texto integrado.
- Creacion de activos visuales para aplicaciones: generacion de imagenes 1024x1024 con la receta de calidad (50 pasos, CFG 3) para fondos, iconos o ilustraciones en pipelines de build de producto.
- Prototipado rapido de conceptos visuales: con ajustes de baja resolucion y pocos pasos (por ejemplo 512x512 en 8 pasos) se pueden hacer pruebas funcionales en segundos sobre una RTX A5000.
- Despliegue en entornos sin Python: al ser un archivo CMF unico para el runtime Rust Cortiq, encaja en servicios o herramientas escritas en Rust que necesiten generar imagenes sin arrastrar dependencias de PyTorch o diffusers.
- Generacion multilingue de imagenes: prompts en ingles, chino o ruso permiten atender mercados o contenidos en esos idiomas sin traducir previamente el prompt.
- Evaluacion comparativa de cuantizaciones: los dos perfiles (q8_2f y q4tp) permiten medir el compromiso entre calidad visual y huella de memoria del DiT en el mismo hardware.
- Automatizacion de contenido grafico con plantillas: combinando el esquema JSON de layout con dimensiones fijas se pueden generar variantes de una misma composicion cambiando captions y cajas delimitadoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medida de rendimiento proporcionada en la model card es de inferencia: una imagen de 512x512 en 8 pasos tarda 10,7 s en CUDA y 13,5 s en Vulkan sobre una RTX A5000, con Cortiq v0.8.81 o superior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de tamano de artefacto, el perfil q8_2f ocupa 12,346 GiB en disco y el q4tp 10,111 GiB; el runtime usa residencia por etapas (codificador de texto, DiT y decodificador), lo que reduce el pico de memoria respecto a tener todos los componentes cargados a la vez.
- GPU recomendadas: la model card cita una RTX A5000 como referencia de rendimiento (10,7 s en CUDA y 13,5 s en Vulkan para 512x512 en 8 pasos). No se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible. Los tamanos de artefacto (10-12 GiB) sugieren que haria falta una GPU con al menos esa cantidad de VRAM utilizable, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: runtime Cortiq en Rust (requiere v0.8.31 o superior para soporte nativo text-to-image de MOSS y v0.8.81 o superior para las cadenas GPU residentes CUDA, Vulkan y Metal). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,7 s por imagen (512x512, 8 pasos) en CUDA y 13,5 s en Vulkan sobre RTX A5000.
- Verificacion de integridad: cada CMF incluye un archivo `.sha256` asociado y se puede validar con `sha256sum -c` y `cortiq verify`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Base-cmf (q8_2f / q4tp) | no disponible (artefactos de 12,346 GiB y 10,111 GiB) | no disponible | 512x512 en 8 pasos: 10,7 s CUDA / 13,5 s Vulkan en RTX A5000 | Apache 2.0 | Hugging Face, runtime Cortiq en Rust |
| OpenMOSS-Team/MOSS-Image-Base (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (segun el CMF derivado) | Hugging Face |
| Otras alternativas text-to-image | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar el paquete CMF con su propio modelo base; no se incluyen datos de otros modelos text-to-image comparables.

## Limitaciones y advertencias

- El CMF no soporta flujos condicionados por imagen, edicion de imagen, video ni imagenes de referencia; no existe entrada `--image`.
- No incluye la torre visual de Qwen ni la ruta del lado encoder de Flux2/VAE; cualquier flujo upstream que dependa de esos componentes no funcionara con este paquete.
- La edicion de layout consiste en modificar el JSON (caption, items o cajas delimitadoras) y regenerar la imagen; no es edicion en espacio de pixeles ni img2img.
- El soporte nativo text-to-image de MOSS requiere Cortiq v0.8.31 o superior, y las cadenas GPU residentes requieren v0.8.81 o superior; versiones anteriores no funcionaran correctamente.
- Las dimensiones de salida deben ser multiplos positivos de 16.
- Los ajustes rapidos de baja resolucion y pocos pasos son validos para pruebas funcionales, pero no sustituyen la receta de calidad (al menos 50 pasos y 1-2 millones de pixeles).
- El flujo de mejora de prompts del proyecto upstream no forma parte del CLI de CMF.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base en la informacion disponible.
- El repo tiene 72 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MOSS-Image-Base-cmf
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Revision de origen empaquetada: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base/tree/85975793d8b3d432f1b6e27f352abaa4c2a4c0d3
- Repositorio del runtime Cortiq: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
