# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, sin inferencia en la nube ni claves de API.

El modelo base resuelve un problema concreto: dada una imagen de una interfaz (una diapositiva, un poster, un dashboard o una pagina de producto), generar el HTML y el CSS que la recrean. Su arquitectura corresponde a la clase Qwen3VLForConditionalGeneration, con torre de vision y torre de lenguaje, y en esta build solo la torre de lenguaje se cuantiza a 4 bits mientras que los 351 tensores vision_tower.* se mantienen en bfloat16 para preservar la calidad de la ruta de imagen.

Es relevante ahora porque permite ejecutar localmente y de forma privada un modelo multimodal de 32B orientado a generacion de codigo visual en equipos Apple Silicon, con un peso en disco de unos 18 GB, dentro de un ecosistema (mlx-vlm) que facilita el despliegue sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (multimodal vision-lenguaje, base Qwen3-VL-32B-Instruct) |
| Parametros totales | 32B (segun el nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores vision_tower.*) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen3-VL-32B-Instruct realizado por el equipo de AesCode en Microsoft, con relacion base_model_relation: finetune respecto a microsoft/AesCode-32B. La arquitectura es la de Qwen3-VL: un modelo multimodal de tipo vision-lenguaje que combina una torre de vision con una torre de lenguaje, implementada en la clase Qwen3VLForConditionalGeneration. Esta build concreta mantiene los 351 tensores de vision_tower.* en bfloat16 y cuantiza unicamente la torre de lenguaje a 4 bits.

El entrenamiento del modelo base AesCode-32B se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone una generacion de codigo estetica con recompensas multimodales desacopladas. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion a 4 bits es una transformacion posterior de los pesos, no un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo HTML y CSS para recrear interfaces a partir de capturas de pantalla: diapositivas, posters, dashboards y paginas de producto.
- Comprension de imagenes: identificacion de elementos de una pagina (navegacion, grillas, botones, formularios, sellos de confianza, etc.).
- Generacion de texto alternativo (alt-text) para imagenes y auditorias de SEO, marketing y accesibilidad sobre capturas de paginas web.
- Conversacion multi-turno (tag conversational).
- Capacidad de ejecucion local en Apple Silicon mediante mlx-vlm.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Recreacion de capturas de interfaz en HTML/CSS: se introduce una captura de pantalla de una diapositiva, poster o dashboard y el modelo devuelve un unico archivo HTML con CSS en linea que reproduce el diseno, gracias a su especializacion en generacion de codigo visual.
- Auditoria de accesibilidad y SEO sobre paginas web: a partir de una captura de una pagina de producto, el modelo identifica los elementos de la pagina y genera descripciones alt-text y recomendaciones de accesibilidad, como se documenta en la prueba de vision de la model card.
- Generacion de paginas de producto y landing pages: el modelo puede producir el marcado de paginas comerciales con estructura de navegacion, grilla de dos columnas, imagen principal, miniaturas y formulario de compra.
- Prototipado rapido de interfaces en local: para desarrolladores que trabajan en Mac y necesitan convertir mockups o referencias visuales en codigo sin enviar imagenes a servicios en la nube, manteniendo privacidad total.
- Integracion en flujos de trabajo de edicion de codigo local: la model card menciona su uso dentro de Claude Code Local para ejecutar el modelo de forma gratuita y offline en un Mac.
- Conversion de contenido visual a codigo reutilizable en pipelines internos: por ejemplo, transformar capturas de informes o infografias en plantillas HTML estaticas que luego se versionan y revisan manualmente.
- Evaluacion comparativa de calidad visual en experimentos de investigacion: el modelo sirve como referencia local para experimentos de generacion de codigo a partir de imagen sin depender de APIs externas.

## Benchmarks y rendimiento

Los resultados disponibles provienen del paper del modelo base AesCode-32B (arXiv:2610.18860), evaluados sobre 300 muestras de estilo infografia y puntuados en correccion de seguimiento de reglas y calidad visual. Son cifras del modelo original, no de esta cuantizacion de 4 bits.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la version MLX 4-bit. La model card indica que esta build paso una prueba cualitativa de vision (auditoria de una pagina de producto real) antes de publicarse, pero no aporta metricas numericas de esa prueba.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 19.6 GB y la model card indica unos 18 GB en disco; en Apple Silicon la memoria unificada debe cubrir el peso del modelo mas el overhead de mlx-vlm, por lo que se recomienda al menos 24 GB de memoria unificada y, para mayor comodidad, 32 GB o mas.
- GPU recomendadas: equipos Apple Silicon (M-series) con memoria unificada suficiente; no esta pensado para GPUs NVIDIA/AMD, ya que usa el formato MLX y la libreria mlx-vlm.
- Cabe en GPU consumer: si, en Macs con Apple Silicon de gama alta (por ejemplo, configuraciones de 32 GB o 64 GB de memoria unificada). No se documenta soporte para GPUs consumer NVIDIA.
- Opciones de despliegue: mlx-vlm (libreria oficial de la build); la model card muestra el comando python -m mlx_vlm.generate. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit (esta build) | 32B | no disponible | no disponible para la build 4-bit | apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face (microsoft) |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible en la informacion | Hugging Face (Qwen) |
| Claude Opus 4.8 (sin referencia) | no disponible | no disponible | 76.78 | propietaria | API de Anthropic |
| GPT-5.5 (sin referencia) | no disponible | no disponible | 76.31 | propietaria | API de OpenAI |

La comparativa se limita a los datos del paper del modelo base; no hay informacion sobre contexto, cuantizaciones alternativas ni rendimiento de la build 4-bit frente a las versiones bf16 y 8bit de la misma familia (AesCode-32B-MLX-bf16 y AesCode-32B-MLX-8bit), que la model card menciona como disponibles.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce precision; la propia model card advierte de que no anade conocimiento ni garantiza que la salida sea correcta.
- El modelo solo declara soporte para ingles (en); el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Los benchmarks publicados corresponden al modelo base AesCode-32B y no a esta build cuantizada; no hay metricas independientes de la version 4-bit.
- Riesgo de alucinacion en la interpretacion de imagenes y en la generacion de codigo: la model card responsabiliza al usuario del uso que haga del modelo.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-VL-32B-Instruct, no detallada en la informacion disponible.
- Dependencia de Apple Silicon y mlx-vlm: no es desplegable en infraestructura GPU convencional segun la informacion disponible.
- La build esta pensada para generacion de codigo visual; su rendimiento en tareas generales de texto o vision fuera de ese dominio no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 8bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- Mas modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- GitHub del autor: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
