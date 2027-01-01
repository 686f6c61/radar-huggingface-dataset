# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a generacion de codigo estetico: recibe una captura de pantalla o imagen de referencia y produce el HTML y CSS que recrean esa interfaz (diapositivas, posters, dashboards, paginas de producto). La publica el usuario divinetribe bajo licencia Apache 2.0 y esta empaquetada para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, sin inferencia en la nube ni claves API.

La particularidad de este build es que solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores `vision_tower.*` se conservan en bfloat16 junto con `vision_config` y los configuradores del procesador. El autor indica que el resultado ocupa aproximadamente 34 GB en disco, alrededor de la mitad que la variante bf16 de la misma familia, y que la ruta de vision mantiene calidad suficiente para leer capturas reales. El modelo pertenece a la familia de variantes de divinetribe (bf16, 8-bit y 4-bit) y la arquitectura declarada es Qwen3-VL (`Qwen3VLForConditionalGeneration`), multimodal de tipo imagen-texto a texto.

Es relevante ahora porque permite ejecutar localmente y de forma privada un modelo de 32B con vision en un Mac de Apple Silicon, y porque el autor lo integra con Claude Code Local para usarlo como backend de generacion de codigo en local. La model card no documenta de forma independiente la longitud de contexto, el numero de parametros exactos ni el detalle del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal de tipo imagen-texto a texto, base Qwen3-VL-32B-Instruct) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repo ocupa 36,0 GB) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje; torre de vision en bfloat16; familia con variantes bf16, 8-bit y 4-bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx; pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/AesCode-32B, que a su vez es un finetune de Qwen/Qwen3-VL-32B-Instruct. La arquitectura es la clase `Qwen3VLForConditionalGeneration`, es decir, un transformer multimodal con torre de vision y torre de lenguaje que consume imagen y texto y genera texto. AesCode se especializa en generacion de codigo estetico para HTML y CSS a partir de una imagen de referencia.

Esta publicacion concreta no es un entrenamiento nuevo, sino una cuantizacion: divinetribe aplica cuantizacion a 8 bits sobre la torre de lenguaje con MLX y deja los 351 tensores `vision_tower.*` en bfloat16 para preservar la calidad de la ruta de vision. La model card indica que el autor aplica una comprobacion previa a la publicacion en todas las variantes, alimentando una captura real de una pagina de producto y pidiendo una auditoria de SEO, marketing y accesibilidad junto a textos alternativos de imagen; esta variante de 8 bits paso esa comprobacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el finetune original uso RLHF o DPO; el titulo del paper de AesCode menciona "decoupled cross-modal rewards", pero no se detallan los detalles de entrenamiento en esta model card.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla o imagenes de referencia (diapositivas, posters, dashboards, paginas de producto).
- Comprension de imagen y texto: auditoria de paginas, descripcion de elementos en pantalla y generacion de texto alternativo para imagenes.
- Generacion de texto conversacional en ingles.
- Capacidades multimodal de tipo image-text-to-text heredadas del backbone Qwen3-VL.
- Ejecucion local en Apple Silicon con mlx-vlm, sin inferencia en la nube, sin claves API y sin telemetria.
- Integracion prevista con Claude Code Local como backend local para tareas de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el autor menciona su uso dentro de Claude Code Local, pero no se detallan capacidades de agente del modelo).
- Otras capacidades especiales (modo de razonamiento, audio): no disponible.

## Casos de uso

- Recreacion de interfaces a partir de una captura: el modelo recibe una captura de una pagina o pantalla y genera un unico archivo HTML con CSS en linea que la reproduce. Es el caso de uso principal documentado por el autor en el ejemplo de uso con `mlx_vlm.generate`.
- Auditoria de paginas web existentes: a partir de una captura de una pagina real, el modelo produce una revision de SEO, marketing y accesibilidad, como demuestra el ejemplo de la model card con una pagina de producto y la generacion de textos alternativos de imagen.
- Prototipado de dashboards y presentaciones: dado un diseno de referencia (una diapositiva o un dashboard), el modelo puede generar el codigo HTML y CSS correspondiente, evitando redaccion manual del esqueleto de la interfaz.
- Generacion de codigo en local con Claude Code Local: el autor ofrece Claude Code Local para usar el modelo como backend local de generacion de codigo en un Mac, con la ventaja de privacidad total al no enviar clases ni codigo a servidores externos.
- Generacion de textos alternativos y metadatos accesibles a escala: tiene sentido en un flujo por lotes que procese capturas o imagenes de catalogo y describa los elementos de interfaz de forma automatizada, dado que el modelo mantiene la torre de vision en bf16.
- Pruebas internas de privacidad y cumplimiento: debido a que la inferencia es completamente local en Apple Silicon, el modelo es adecuado para entornos con restricciones de datos donde no se permite el envio de material a APIs externas.
- Evaluacion de prototipos UI sin backend de nube: un equipo de diseno puede iterar sobre capturas y obtener HTML/CSS de forma inmediata en una maquina local sin aprovisionar infraestructura de GPU en la nube.

## Benchmarks y rendimiento

La model card no reporta benchmarks propios de esta cuantizacion en 8 bits. Los datos disponibles son los del modelo original AesCode-32B, publicados en su model card y en el paper arXiv:2610.18860, evaluados sobre 300 muestras de estilo infografia y puntuados por seguimiento de reglas y calidad visual:

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

El autor advierte de que no existe una leaderboard publica independiente que liste a AesCode especificamente y que estas cifras provienen de la evaluacion del propio autor del modelo original, medidas sobre la version no cuantizada. No hay datos publicados de esta variante 8-bit en benchmarks independientes.

## Requisitos de hardware

- VRAM/almacenamiento estimado: el autor indica aproximadamente 34 GB en disco para esta variante de 8-bit (el repositorio en Hugging Face ocupa 36,0 GB). Al ser 8-bit con la torre de vision en bf16, el peso en memoria de inferencia deberia ser del orden de esos 34 GB, aunque la model card no da cifras de memoria residente en GPU unificada.
- Plataforma recomendada: Apple Silicon con memoria unificada (M-series), ya que el paquete esta publicado como formato MLX y la libreria `mlx-vlm` es la via de ejecucion documentada.
- Capacidad de memoria: dado el tamano del build, se necesita un Mac con memoria unificada suficiente para cargar aproximadamente 34 GB de pesos ademas de la sobrecarga de ejecucion; no se especifica una configuracion minima concreta en la informacion disponible.
- Opciones de despliegue: mlx-vlm (documentado). No hay informacion sobre otros motores (vLLM, llama.cpp, Ollama, TGI) ni sobre conversion del paquete MLX a otros formatos.
- Latencia y throughput: no disponible. No se publican cifras de tokens por segundo ni de latencia.
- Variantes de tamano: la misma familia ofrece AesCode-32B-MLX-bf16 (calidad completa) y AesCode-32B-MLX-4bit (un cuarto de tamano), lo que permite ajustar al hardware disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit (esta publicacion) | ~34 GB en disco en 8-bit; parametros totales no disponible | no disponible | El modelo base AesCode-32B: 85.89 overall en la evaluacion de autores; no hay benchmarks de esta cuantizacion | apache-2.0 | Apple Silicon (MLX) |
| AesCode-32B-MLX-bf16 (misma familia) | no disponible; mayor tamano que la version 8-bit | no disponible | calidad completa segun el autor | apache-2.0 | Apple Silicon (MLX) |
| AesCode-32B-MLX-4bit (misma familia) | no disponible; un cuarto del tamano de la version bf16 segun el autor | no disponible | no disponible | apache-2.0 | Apple Silicon (MLX) |
| Qwen3-VL-32B base (con referencia) | 32B (backbone) | no disponible | 61.10 overall en la misma evaluacion de autores | no disponible en esta informacion | diferencial: no disponible |

Como referencia del domino evaluado, el paper cita a Claude Opus 4.8 con 76.78 overall y GPT-5.5 con 76.31 overall, ambos sin imagen de referencia.

## Limitaciones y advertencias

- La cuantizacion a 8 bits reduce precision a cambio de tamano; el propio autor advierte de que no aporta conocimiento ni garantiza la correccion de la salida.
- El ejemplo de auditoria de la model card es una comprobacion cualitativa del autor, no un benchmark independiente de la variante 8-bit.
- Sesgos conocidos: no disponible. No se detallan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no documentado de forma especifica; el autor indica que la responsabilidad sobre lo generado recae en quien lo construye y que la cuantizacion no hace correcta la salida.
- Idioma: solo ingles declarado en los metadatos del modelo. El uso en castellano no esta respaldado por la documentacion.
- Contexto: la longitud de contexto no se indica en la informacion disponible, por lo que la idoneidad para conversaciones o codigo largo no puede verificarse.
- Licencia APACHE 2.0: permite uso comercial con las obligaciones de atribucion propias de la licencia. Conviene verificar las condiciones del modelo base microsoft/AesCode-32B y de Qwen3-VL subyacentes, que no se detallan en esta publicacion.
- Requisitos de memoria: el build ocupa aproximadamente 34 GB en disco, lo que limita su uso a maquinas con memoria unificada amplia; no se dan configuraciones minimas oficiales.
- Recuento de parametros: el autor indica que el recuento de parametros no esta verificado, por lo que no se pueden derivar conclusiones fiables sobre VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- Patrocinio del autor: https://github.com/sponsors/nicedreamzapp
- Catalogo de software del autor: https://nicedreamzwholesale.com/software/huggingface/
