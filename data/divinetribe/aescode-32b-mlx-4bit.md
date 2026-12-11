# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original es un finetune de Qwen/Qwen3-VL-32B-Instruct, desarrollado por el equipo AesCode de Microsoft, especializado en generacion de codigo estetico: recibe una captura de pantalla de una interfaz (una slide, un poster, un dashboard o una pagina de producto) y produce el HTML y CSS necesarios para recrearla. La arquitectura es un transformer multimodal de tipo Qwen3VLForConditionalGeneration, con una torre de vision y una torre de lenguaje.

La relevancia de esta build concreta reside en su enfoque de cuantizacion selectiva: solo la torre de lenguaje se reduce a 4 bits, mientras que los 351 tensores de vision_tower se mantienen en bfloat16. De este modo, el modelo conserva la calidad del procesamiento de imagen a un cuarto del tamano del original, con aproximadamente 18 GB en disco y 33.357.390.064 parametros totales. El resultado es un modelo multimodal que cabe en un Mac de la serie M y puede ejecutarse sin conexion, sin claves de API y sin telemetria.

El modelo esta pensado para flujos de trabajo de desarrollo frontend asistido por IA, especialmente dentro de herramientas de tipo agente como Claude Code Local. Su licencia Apache 2.0 permite uso comercial, aunque el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de vision + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en torre de lenguaje, bf16 en torre de vision (351 tensores vision_tower.*) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | aproximadamente 18 GB |
| Libreria | mlx (mlx-vlm) |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Pipeline | image-text-to-text |
| Descargas | 767 |
| Fecha de creacion | 2026-10-28 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal compuesto por una torre de vision que procesa imagenes y una torre de lenguaje que genera texto. AesCode-32B se obtiene mediante un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de codigo estetico, es decir, a la produccion de HTML y CSS que reproduzcan visualmente una captura de pantalla de referencia. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el metodo de entrenamiento basado en recompensas multimodales desacopladas, que combina senales de correccion en el seguimiento de reglas con senales de calidad visual.

Esta build concreta no introduce entrenamiento adicional: es una cuantizacion MLX del modelo original. La innovacion tecnica esta en el esquema de cuantizacion selectiva, que preserva intacta la torre de vision en bf16 para no degradar la percepcion de imagen, mientras reduce la torre de lenguaje a 4 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de codigo frontend: produce HTML y CSS para recrear interfaces a partir de una imagen de referencia.
- Comprension de imagenes: analiza capturas de pantalla e identifica elementos de interfaz (navegacion, grids, formularios, badges, botones).
- Generacion de texto alternativo (alt-text) y auditoria de accesibilidad sobre imagenes de paginas web.
- Auditoria SEO y de marketing de paginas a partir de su representacion visual.
- Razonamiento multimodal imagen-texto en conversaciones multi-turno.
- Capacidad de generacion de codigo en general, heredada del backbone Qwen3-VL.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de mockups en HTML/CSS: un disenador sube una captura de una slide o un poster y el modelo genera un unico archivo HTML con CSS inline que reproduce el diseno, acelerando la conversion de disenos a codigo.
- Prototipado rapido de dashboards: a partir de una imagen de referencia de un panel de datos, el modelo produce la estructura HTML y los estilos para un prototipo funcional.
- Auditoria de accesibilidad web: el modelo analiza una captura de una pagina real, identifica los elementos interactivos y propone textos alternativos para las imagenes, como demuestra la prueba de vision incluida en la model card.
- Auditoria SEO y de marketing: sobre la captura de una pagina de producto, el modelo describe la jerarquia de contenido y los elementos de conversion (precio, valoraciones, sellos de confianza) para orientar mejoras.
- Desarrollo frontend local y privado: integrado en Claude Code Local sobre un Mac, permite generar y revisar codigo de interfaz sin enviar capturas ni codigo a servicios en la nube.
- Generacion de paginas de producto de comercio electronico: dado un diseno de referencia, el modelo produce el marcado de la ficha de producto con su estructura de columnas, galeria de imagenes y formulario de compra.
- Asistencia en entornos con requisitos de privacidad: al ejecutarse de forma totalmente offline en Apple Silicon, es adecuado para equipos que no pueden usar APIs externas por motivos de confidencialidad.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y de la model card del modelo original microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografico y puntuados por seguimiento de reglas y calidad visual. No son mediciones de esta build cuantizada.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks independientes para esta cuantizacion MLX 4-bit en la informacion disponible. La model card indica que la build paso una prueba cualitativa de vision (auditoria de una pagina de producto real) antes de su publicacion.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 18 GB en disco; se recomienda disponer de al menos 24 GB de memoria unificada para cargar el modelo y procesar imagenes con margen.
- GPU recomendadas: Apple Silicon de la serie M (M1 Pro/Max en adelante, M2, M3, M4) con memoria unificada suficiente. No esta disenado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Macs de la serie M con 24 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm mediante el comando `python -m mlx_vlm.generate`; integracion con Claude Code Local. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 33,36 B | no disponible | Imagen a HTML/CSS, cuantizado 4-bit | apache-2.0 | Hugging Face (MLX) |
| AesCode-32B-MLX-bf16 | 33,36 B | no disponible | Imagen a HTML/CSS, precision completa | apache-2.0 | Hugging Face (MLX) |
| AesCode-32B-MLX-8bit | 33,36 B | no disponible | Imagen a HTML/CSS, 8-bit | apache-2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 33,36 B | no disponible | Imagen a HTML/CSS, original | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32 B (aproximado) | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

Las tres builds MLX comparten arquitectura y difieren en precision y tamano: 4-bit (aproximadamente 18 GB), 8-bit (mitad de tamano respecto a bf16) y bf16 (calidad completa). Frente al backbone Qwen3-VL-32B, AesCode obtiene 85.89 frente a 61.10 en la metrica Overall del benchmark del paper, lo que refleja la especializacion del finetune en generacion de codigo estetico.

## Limitaciones y advertencias

- La cuantizacion en 4 bits reduce la precision: no anade conocimiento y no garantiza que la salida sea correcta, segun advierte la propia model card.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en la descripcion de elementos de interfaz que no esten presentes en la imagen, especialmente en capturas de baja resolucion.
- La evaluacion de calidad visual se limita a 300 muestras de estilo infografico del benchmark de los autores; no hay leaderboards independientes.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del codigo generado y de su correccion.
- La build esta atada al ecosistema MLX y Apple Silicon; no es portable a otros entornos de inferencia sin reconversion.
- No se dispone de informacion sobre sesgos demograficos, de contexto o de dominio del modelo original.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar tareas con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Build bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Build 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Sitio del autor: https://nicedreamzwholesale.com/software/huggingface/
