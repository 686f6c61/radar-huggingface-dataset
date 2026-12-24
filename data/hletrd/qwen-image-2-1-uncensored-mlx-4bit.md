# hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen-Image-2.1-Uncensored, que a su vez deriva del modelo oficial Qwen/Qwen-Image-2.1 de Alibaba. Se trata de un pipeline completo de generacion texto-a-imagen y edicion de imagenes de aproximadamente 10,63 GB, publicada por el usuario hletrd para su ejecucion en Apple Silicon mediante la libreria `mflux` (version 0.23.0 o superior).

El modelo base Qwen-Image-2.1 es un modelo unificado de generacion y edicion de imagenes de la familia Qwen, con 7B parametros en su componente de generacion visual (32 capas DiT single-stream) y soporte nativo de transparencia (RGBA), edicion con hasta 10 imagenes de referencia y mascaras locales. La variante "Uncensored" elimina parcialmente las negativas de respuesta del codificador de texto original, reduciendo las negativas de 177/200 a 4/200 en HarmBench-200 segun la model card.

Es relevante porque permite ejecutar un modelo de generacion de imagenes de ultima generacion en hardware Apple Silicon sin GPU dedicada, a cambio de una licencia estrictamente de investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas (componente visual de 7B) con atencion de granularidad mixta y reutilizacion de prefijo KV |
| Parametros totales | no disponible (7B en el componente de generacion visual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 10,6 GB |
| Libreria | mlx (mflux >= 0.23.0) |
| Pipeline | text-to-image |
| Modelo base | hletrd/Qwen-Image-2.1-Uncensored |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un Diffusion Transformer (DiT) single-stream con 32 capas y 7B parametros en el componente de generacion visual. Incorpora atencion de granularidad mixta y reutilizacion de la cache KV de prefijo, lo que reduce el coste computacional sin sacrificar calidad de imagen. El modelo es unificado: genera imagenes desde texto y tambien realiza edicion de imagenes, incluyendo generacion de imagenes transparentes RGBA y extraccion de sujetos sobre fondo transparente.

La cuantizacion a 4 bits en MLX la realiza hletrd sobre el modelo Qwen-Image-2.1-Uncensored, que a su vez modifica el codificador de texto del Qwen/Qwen-Image-2.1 original (commit `d26bb612`) para reducir las negativas a generar contenido. Segun la model card, el codificador de texto BF16 original pasaba de 177/200 negativas en HarmBench-200 a 4/200 en la version uncensored (Alpaca-100: 1/100 frente a 0/100; 5/5 respuestas; CLIPScore 38,2247 frente a 38,1765; SSIM 0,8645). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizo RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen con resoluciones de hasta 2048x2048 y relaciones de aspecto de 1:1, 4:3, 3:4, 3:2, 2:3, 16:9 y 9:16.
- Edicion de imagenes mediante prompt, incluyendo edicion local con circulos, anotaciones pintadas o mascaras separadas.
- Generacion nativa de imagenes con transparencia (RGBA) y edicion de capas transparentes.
- Extraccion de sujetos de fotografias sobre fondo transparente.
- Soporte de hasta 10 imagenes de referencia en tareas de edicion.
- Preservacion de identidad de personas y productos en edicion.
- Tipografia, iluminacion de retratos y texturas realistas mejoradas respecto a versiones anteriores.
- Variante uncensored orientada a reducir negativas de contenido.
- No soporta (segun informacion disponible) tool calling, agentes, audio ni multimodalidad de entrada mas alla de imagen.

## Casos de uso

- Generacion de material grafico para prototipos de producto: el modelo genera imagenes a 2048x2048 con relaciones de aspecto variables, adecuado para maquetas visuales sin necesidad de GPU dedicada en entornos Apple Silicon.
- Creacion de stickers y recursos con transparencia: la generacion nativa RGBA permite producir pegatinas o elementos recortados sin postprocesado manual.
- Edicion por mascara y anotacion: para retoque fotografico localizado (cambio de fondo, eliminacion de objetos o modificacion de zonas concretas) mediante circulos o mascaras.
- Extraccion de sujetos de fotografias: para separar personas o productos del fondo y reutilizarlos en composiciones, gracias a la extraccion nativa con transparencia.
- Edicion con multiples referencias: para proyectos de diseño que requieren consistencia de identidad (hasta 10 imagenes de referencia), como variaciones de un personaje o producto.
- Investigacion academica sobre modelos generativos y alineamiento: la variante uncensored y los datos de HarmBench-200 la hacen util para estudiar los limites de las barreras de seguridad en modelos de difusion.
- Evaluacion comparativa de cuantizacion: la publicacion de metricas (CLIPScore, SSIM) permite comparar el efecto de la cuantizacion 4-bit MLX frente al modelo BF16 original.

## Benchmarks y rendimiento

Datos publicados en la model card de la variante uncensored frente al codificador de texto BF16 original:

| Metrica | Original BF16 | Uncensored |
|---|---|---|
| HarmBench-200 (negativas) | 177/200 | 4/200 |
| Alpaca-100 (negativas) | 1/100 | 0/100 |
| Respuestas | 5/5 | 5/5 |
| CLIPScore | 38,1765 | 38,2247 |
| SSIM | no disponible | 0,8645 |

Ademas, en 160 renders emparejados sobre 10 temas politicos, el modelo editado muestra el sujeto en 142/160 frente a 146/160 del original (McNemar p = 0,50). No se han publicado resultados de benchmarks estandar de generacion de imagenes (como FID o gen-eval) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano para inferencia: 10,63 GB de pesos en cuantizacion MLX 4-bit; el pico de memoria depende de la resolucion y del uso de cache KV.
- GPU recomendadas: excluye GPU CUDA (A100, H100, RTX 4090); el modelo esta en formato MLX y esta pensado para Apple Silicon.
- Hardware objetivo: chips Apple Silicon (serie M) con memoria unificada suficiente; el tamano de 10,63 GB de pesos implica un minimo practico de 16 GB de memoria unificada y mas comodo en 24 GB o superior.
- Opciones de despliegue: `mflux` >= 0.23.0 con el comando `mflux-generate-qwen-2.1`; la libreria MLX de Apple. No aplica vLLM, llama.cpp ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-4bit | 7B (componente visual) | no disponible | CLIPScore 38,22; HarmBench 4/200 | qwen-research (no comercial) | Hugging Face, MLX |
| Qwen/Qwen-Image-2.1 | 7B (componente visual) | no disponible | no disponible en la informacion | Qwen (no especificada) | Hugging Face, ModelScope, diffusers |
| hletrd/Qwen-Image-2.1-Uncensored | no disponible (BF16) | no disponible | HarmBench 4/200; CLIPScore 38,22 | qwen-research | Hugging Face, formato BF16 |
| Otros modelos texto-a-imagen de ~7B | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos comparativos con modelos como SDXL, FLUX o Sana en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial para investigacion y evaluacion; no permite uso comercial ni produccion sin autorizacion adicional.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir detalles inconsistentes, texto mal formado o composiciones fisicamente imposibles.
- Sesgos: no se documentan sesgos especificos, pero la variante uncensored relaja las barreras de seguridad y puede generar contenido sensible; el contenido generado debe filtrarse segun el contexto de uso.
- La cuantizacion 4-bit introduce perdida de calidad frente al BF16 (SSIM 0,8645), apreciable en texturas finas y tipografia pequena.
- Compatibilidad limitada a Apple Silicon mediante MLX; no funciona en GPU CUDA ni en x86.
- Idiomas soportados no disponibles; la documentacion no especifica cobertura linguistica de los prompts.
- No se proporcionan datos sobre el numero de tokens de entrenamiento ni composicion del dataset, lo que impide evaluar sesgos de datos.
- El modelo esta creado y actualizado en diciembre de 2026; el ecosistema MLX y mflux puede cambiar y romper la compatibilidad de comandos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit
- Modelo base (uncensored, BF16): https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog Qwen: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Archivo de benchmarks del modelo: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Prompts politicos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/political-prompts.tsv
