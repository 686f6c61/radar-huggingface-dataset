# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, sin inferencia en la nube ni claves de API.

La particularidad de este build es que solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores de la torre de vision se mantienen en bfloat16, de modo que la ruta de imagen conserva su calidad. El resultado ocupa unos 34 GB en disco (36,0 GB de tamano de repo), aproximadamente la mitad que la variante bf16.

El modelo resuelve un problema concreto: dado un diseno visual (diapositiva, poster, dashboard, pagina de producto), reconstruirlo como HTML y CSS. Es relevante para desarrolladores que quieren flujos de trabajo de generacion de UI asistida por vision de forma local y privada en un Mac con chip de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | no disponible (el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje; bfloat16 en la torre de vision |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es AesCode-32B, un finetune de Qwen3-VL-32B-Instruct desarrollado por el equipo de AesCode en Microsoft, presentado en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). La arquitectura subyacente es Qwen3VLForConditionalGeneration, un modelo multimodal que combina una torre de vision con una torre de lenguaje para tareas de image-text-to-text. El finetune esta especializado en reconstruccion de interfaces: recibe una imagen y produce HTML y CSS.

El entrenamiento del modelo original se describe en el paper citado, con un enfoque de recompensas multimodales desacopladas para generacion de codigo estetico. No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Esta variante concreta es una cuantizacion 8-bit en MLX realizada por divinetribe: no anade conocimiento ni cambia el entrenamiento, solo reduce la precision de la torre de lenguaje mientras conserva la torre de vision en bf16.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla (image-text-to-text).
- Reconstruccion de disenos visuales: diapositivas, posters, dashboards y paginas de producto.
- Analisis de imagenes con salida textual: auditorias SEO, marketing y accesibilidad, y generacion de texto alternativo para imagenes.
- Comprension multimodal de paginas web reales, incluyendo elementos como titulares, botones, valoraciones y badges.
- Conversacion multi-turno (etiqueta conversational en la ficha de HF).
- Capacidades de generacion de codigo en sentido general, segun las etiquetas code-generation y html.
- No se menciona soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Soporte multilingue limitado al ingles (idioma declarado: en).

## Casos de uso

- Reconstruccion de interfaces desde capturas: el desarrollador pasa una captura de una diapositiva o pagina de producto y el modelo devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido de UI.
- Auditoria de accesibilidad y SEO de paginas web: el modelo lee una captura de una pagina real y produce un informe sobre jerarquia de encabezados, llamadas a la accion y elementos de confianza, como se documenta en la prueba de vision del autor.
- Generacion de texto alternativo para imagenes: a partir de una captura de producto, el modelo redacta descripciones reutilizables en catalogos y tiendas online.
- Prototipado de dashboards y posters: conversion de mockups visuales en maquetas HTML/CSS para validar diseno antes de implementar en produccion.
- Asistente de codigo local en Mac: integrado en Claude Code Local (proyecto del mismo autor) para generar y revisar fragmentos de codigo sin enviar datos a la nube.
- Flujos de trabajo privados y offline: al ejecutarse con mlx-vlm en Apple Silicon, es adecuado para entornos con requisitos de privacidad donde no se permite inferencia en la nube ni telemetria.
- Evaluacion de calidad visual de paginas: el modelo puede comparar o describir la composicion visual de una captura para revisiones de diseno.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo original AesCode-32B, publicados en el paper y en la model card de microsoft/AesCode-32B, sobre un benchmark de 300 muestras de estilo infografia puntuadas por correccion de reglas y calidad visual. No hay leaderboard publico independiente que liste AesCode especificamente.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Estos numeros corresponden al modelo original, no a esta cuantizacion 8-bit. El autor indica que esta build paso la misma prueba de vision que las demas variantes (auditoria de una pagina de producto real), pero no se publican metricas cuantitativas especificas de la version 8-bit.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 34 GB en disco para los pesos; en Apple Silicon se comparte memoria unificada, por lo que se necesita un Mac con al menos 36-48 GB de memoria unificada para cargar el modelo con margen.
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4 Pro, Max o Ultra con memoria suficiente). No esta disenado para GPU NVIDIA; el formato es MLX.
- Cabe en GPU consumer: si, en Macs con memoria unificada de gama alta (por ejemplo, M3 Max o M4 Max con 48 GB o mas). No cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: mlx-vlm (libreria oficial para este formato). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ejecucion: `python -m mlx_vlm.generate --model divinetribe/AesCode-32B-MLX-8bit --image screenshot.png --prompt "..." --max-tokens 1200`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit (este) | no disponible (base 32B) | no disponible | no medido en esta build | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B (bf16) | 32B (segun nombre) | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B (segun nombre) | no disponible | 61.10 (con referencia) | no disponible en la info | Hugging Face |
| AesCode-32B-MLX-4bit | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, formato MLX |

La comparativa se limita a la familia AesCode y a su backbone Qwen3-VL, que son los unicos modelos con datos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit reduce precision a cambio de tamano; no anade conocimiento ni garantiza correccion de la salida, segun advierte el propio autor.
- El modelo esta especializado en generacion de HTML/CSS a partir de imagenes; su rendimiento en tareas generales de texto o vision fuera de ese dominio no esta documentado.
- Idioma declarado: solo ingles. No hay soporte multilingue documentado.
- Longitud de contexto no disponible; no se puede asumir una ventana concreta para conversaciones largas.
- Los benchmarks publicados corresponden al modelo original en precision completa, no a esta cuantizacion.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-VL-32B-Instruct, no detalladas en la informacion disponible.
- Dependencia de Apple Silicon y de la libreria mlx-vlm: no es portable a entornos NVIDIA ni a servidores Linux convencionales sin conversion.
- Riesgo de alucinacion en la reconstruccion de interfaces: el modelo puede inventar elementos no presentes en la captura o interpretar mal detalles visuales.
- El modelo no incluye mecanismos de seguridad adicionales documentados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 4bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Pagina del autor: https://nicedreamzwholesale.com/software/huggingface/
