# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantizacion en 8 bits (formato MLX) del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe para su ejecucion local en Apple Silicon. AesCode-32B es, a su vez, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a generacion de codigo estetico: recibe una captura de pantalla y escribe el HTML y CSS necesarios para recrearla (slides, posters, dashboards, paginas de producto).

El build que nos ocupa aplica abliteracion (ablacion direccional de la direccion de rechazo, Arditi et al. 2024) solo sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64. La torre de lenguaje se cuantiza a 8 bits mientras que los 351 tensores `vision_tower.*` se mantienen en bfloat16, de modo que la ruta de imagen conserva su calidad. El resultado ocupa unos 34 GB en disco, aproximadamente la mitad que la variante bf16 completa.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 32B con capacidad de vision y generacion de codigo HTML/CSS de forma totalmente local y privada en un Mac de la serie M, sin claves de API ni telemetria, mediante mlx-vlm. La licencia apache-2.0 y el soporte de vision lo situan como una alternativa practica para flujos de trabajo offline de generacion de interfaces a partir de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), torre de lenguaje + torre de vision |
| Parametros totales | 32B (segun el nombre del modelo y el modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores `vision_tower.*`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3VLForConditionalGeneration, es decir, un transformer multimodal con una torre de lenguaje y una torre de vision. Sobre esa base, Microsoft entreno AesCode-32B como finetune de Qwen3-VL-32B-Instruct para la tarea de generacion de codigo estetico, segun el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Este build concreto aplica abliteracion (ablacion direccional de la direccion de rechazo, Arditi et al. 2024) unicamente sobre la torre de lenguaje, con la direccion extraida de la capa 44 de 64. La torre de vision no se modifica ni se cuantiza: permanece en bfloat16 junto con `vision_config` y los ficheros de configuracion del procesador. La cuantizacion a 8 bits afecta solo a la torre de lenguaje, lo que reduce el tamano a unos 34 GB en disco frente a la variante bf16 completa.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla, con el objetivo de recrear interfaces (slides, posters, dashboards, paginas de producto).
- Comprension de imagenes y texto (pipeline image-text-to-text): lectura de paginas web, auditorias de SEO, marketing y accesibilidad, y generacion de texto alternativo para imagenes.
- Generacion de codigo en general, segun los tags del modelo (code-generation, html).
- Razonamiento multimodal: el modelo analiza el contenido visual de una captura y produce codigo estructurado correspondiente.
- Conversacional (tag conversational).
- Capacidad de ejecucion local y privada en Apple Silicon mediante mlx-vlm, sin telemetria ni claves de API.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de pensamiento ni audio.

## Casos de uso

- Recreacion de interfaces a partir de capturas: a partir de una screenshot de un dashboard o una pagina de producto, el modelo genera un unico fichero HTML con CSS en linea que reproduce el diseno; es adecuado porque su entrenamiento especifico cubre exactamente esta tarea.
- Generacion de slides y posters: convertir una imagen de referencia en codigo HTML/CSS listo para renderizar, aprovechando la capacidad de vision para respetar la disposicion y los elementos visuales.
- Auditorias de accesibilidad y SEO sobre capturas: el modelo puede analizar una captura de una pagina y ofrecer recomendaciones de SEO, marketing y accesibilidad, ademas de redactar textos alternativos para las imagenes.
- Prototipado rapido de interfaces offline: desarrolladores que trabajan sin conexion en un Mac de la serie M pueden generar prototipos HTML/CSS sin enviar imagenes a servicios en la nube, lo que resulta relevante por privacidad.
- Conversion de mockups a codigo en pipelines de diseno: integrar el modelo en un flujo local donde un disenador entrega capturas y se obtienen borradores de HTML/CSS para revision posterior.
- Automatizacion de generacion de texto alternativo: el modelo produce descripciones de imagenes utiles para procesos de accesibilidad web a partir de capturas.
- Asistencia a la generacion de codigo HTML/CSS en entornos locales: gracias a su soporte de ejecucion en Apple Silicon via mlx-vlm, puede usarse como asistente de codigo privado.

## Benchmarks y rendimiento

Los numeros disponibles proceden del paper y del model card del modelo original AesCode-32B, evaluados sobre 300 muestras de estilo infografico y puntuados en correccion de reglas y calidad visual. No corresponden a este build cuantizado.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos para este build 8-bit en la informacion disponible. El autor indica que el build paso una prueba de vision (auditoria de una captura real de una pagina de producto) antes de su publicacion, pero no aporta metricas numericas de esa prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 34 GB en disco para los pesos en 8 bits; la memoria unificada necesaria en Apple Silicon sera del orden de esa cifra mas el overhead de mlx-vlm, aunque no se proporciona un valor exacto.
- GPU recomendadas: no disponible para GPU discretas; el modelo esta empaquetado para Apple Silicon (M-series) con mlx-vlm.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Apple Silicon, no a tarjetas NVIDIA consumer.
- Opciones de despliegue: mlx-vlm en Apple Silicon (comando `python -m mlx_vlm.generate`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este build.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit (este modelo) | 32B | no disponible | no disponible para el build; 85.89 para el base | apache-2.0 | Hugging Face (MLX, 8 bits) |
| AesCode-32B (Microsoft) | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct (base) | 32B | no disponible | 61.10 | no disponible | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | no disponible | apache-2.0 | Hugging Face (MLX, bf16) |
| AesCode-32B-abliterated-MLX-4bit | 32B | no disponible | no disponible | apache-2.0 | Hugging Face (MLX, 4 bits) |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo, por lo que puede producir contenido que el modelo original rechazaria; el autor advierte que el usuario es responsable de lo que construya.
- La cuantizacion a 8 bits sacrifica algo de precision a cambio de tamano; no anade conocimiento ni garantiza la correccion de la salida.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; no hay datos especificos sobre su magnitud en este build.
- El modelo solo declara soporte para ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El formato MLX limita su despliegue a Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en servidores x86 sin conversion adicional.
- El rendimiento en benchmarks del build cuantizado no ha sido publicado; los numeros de la tabla corresponden al modelo original en precision completa.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base (Qwen3-VL-32B-Instruct) para usos comerciales concretos, ya que la informacion disponible no detalla restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo base del backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteracion (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
- Herramienta mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
