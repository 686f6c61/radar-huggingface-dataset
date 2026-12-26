# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct especializado en generar codigo HTML y CSS a partir de una captura de pantalla para recrear interfaces (presentaciones, posters, dashboards, paginas de producto). Lo publica el usuario divinetribe y esta orientado a ejecucion local en Apple Silicon mediante la libreria mlx-vlm.

El build aplica abliteration direccional sobre la torre de lenguaje (direccion extraida de la capa 44 de 64, segun Arditi et al. 2024) para eliminar la direccion de rechazo, y cuantiza a 4 bits unicamente esa torre, manteniendo los 351 tensores `vision_tower.*` en bfloat16 para preservar la calidad del camino de vision. El resultado ocupa aproximadamente 18 GB en disco y se distribuye bajo licencia Apache 2.0.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 32B de parametros con generacion de codigo visual en un Mac de la serie M sin conexion a la nube, sin claves de API y sin telemetria, lo que lo hace util para flujos de trabajo privados de generacion de UI a partir de referencias visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de lenguaje y torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en la torre de lenguaje; bfloat16 en la torre de vision |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 19.6 GB de tamano de repositorio, ~18 GB en disco |

## Arquitectura y entrenamiento

El modelo base, microsoft/AesCode-32B, es un finetune de Qwen/Qwen3-VL-32B-Instruct realizado por el equipo de AesCode en Microsoft bajo el enfoque descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). Su tarea objetivo es recibir una imagen de referencia (captura de pantalla) y escribir el HTML y CSS necesarios para reproducirla. El entrenamiento del modelo base se apoya en recompensas multimodales desacopladas para optimizar tanto el cumplimiento de reglas como la calidad visual.

Esta version concreta no reentrena el modelo: aplica abliteration direccional (Arditi et al., 2024, arXiv:2406.11717) sobre la torre de lenguaje usando la direccion obtenida de la capa 44 de 64, y despues cuantiza esa torre a 4 bits con la libreria MLX de Apple. La torre de vision queda intacta en bfloat16 junto con `vision_config` y los configs del procesador. El autor indica que todos los tamanos de la familia (bf16, 8bit, 4bit) pasan una prueba de vision antes de publicarse: se introduce una captura real de una pagina de producto de ineedhemp.com y se solicita una auditoria SEO, de marketing y de accesibilidad junto con texto alternativo para las imagenes. Este build de 4 bits supero dicha prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen: recrea slides, posters, dashboards y paginas de producto.
- Vision multimodal: comprende capturas de pantalla, iconos, botones, textos y jerarquia visual de una interfaz.
- Generacion de texto conversacional en ingles.
- Razonamiento visual orientado a tareas de auditoria: el autor demuestra que es capaz de describir elementos reales de una pagina y proponer texto alternativo para imagenes.
- Ejecucion local con mlx-vlm en Apple Silicon, sin API externa.
- No consta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Multilingue: no disponible; la ficha declara solo ingles.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe un screenshot y devuelve un unico archivo HTML con CSS embebido, tal como muestra el ejemplo de uso del autor; es adecuado porque su entrenamiento se centra precisamente en esa tarea.
- Prototipado de paginas de producto: a partir de una imagen de referencia de ecommerce, genera el HTML y CSS inicial para acelerar el maquetado antes de integrar los componentes reales.
- Generacion de dashboards y posters: permite obtener maquetas visuales de dashboards o carteles desde una captura o boceto existente, reduciendo el trabajo manual de conversion visual a codigo.
- Auditoria de accesibilidad y SEO con vision: el propio autor documenta una prueba en la que el modelo analiza una pagina real, identifica breadcrumb, precio, botones, badges y iconos sociales, y propone textos alternativos; sirve como apoyo en revisiones de accesibilidad.
- Flujos de trabajo privados en Mac: integrable con herramientas como Claude Code Local (github.com/nicedreamzapp/claude-code-local) para ejecutar generacion de codigo offline en un equipo Apple Silicon sin enviar datos a la nube.
- Investigacion sobre abliteration y cuantizacion: el build permite medir el efecto de la cuantizacion a 4 bits con torre de vision en bf16 y de la ablacion direccional en la calidad de generacion visual.
- Documentacion de UI a partir de capturas: generar HTML con texto alternativo y estructura semantica a partir de capturas de pantalla para documentar componentes existentes.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo base AesCode-32B en el benchmark de 300 muestras estilo infografia del paper del autor, puntuando cumplimiento de reglas y calidad visual. Son cifras del modelo original, no de esta cuantizacion.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No hay resultados especificos de benchmarks para la version MLX 4-bit abliterated. Para evaluaciones de vision general del backbone, el autor remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica unos 18 GB en disco para el build de 4 bits; en Apple Silicon la memoria unificada debe cubrir pesos mas overhead de inferencia y el contexto activo, por lo que se recomienda al menos 24 GB de memoria unificada y preferiblemente 32 GB o mas.
- GPU recomendadas: no en el sentido tradicional; el formato MLX esta pensado para Apple Silicon (M-series). No consta soporte para A100, H100 ni RTX 4090 en esta distribucion.
- Cabe en equipos consumer Apple: si, en Macs de la serie M con memoria unificada suficiente; el autor no especifica un modelo minimo concreto.
- Opciones de despliegue: `mlx-vlm` (recomendada por el autor, con `python -m mlx_vlm.generate`). El resto del ecosistema (vLLM, llama.cpp, Ollama, TGI) no consta soportado para este formato.
- Latencia y throughput: no disponibles; el ejemplo del autor usa `--max-tokens 1200`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-32B-abliterated-MLX-4bit | 32B (sin verificar) | no disponible | Generacion visual de HTML/CSS, abliterated, 4-bit MLX | apache-2.0 | Hugging Face (706 descargas) |
| microsoft/AesCode-32B | 32B | no disponible | Generacion visual de HTML/CSS, sin abliteration | no disponible | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-lenguaje general, base del finetune | no disponible | Hugging Face |
| divinetribe/AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | Mismo modelo a 8 bits | apache-2.0 | Hugging Face |
| divinetribe/AesCode-32B-abliterated-MLX-bf16 | 32B | no disponible | Mismo modelo en bf16, calidad completa | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explicitamente que la abliteration elimina la direccion de rechazo del modelo; el modelo puede producir contenido que en la version original se rechazaria, y la responsabilidad del uso recae en quien lo despliega.
- La cuantizacion a 4 bits reduce la precision y puede degradar sutilmente la calidad frente a bf16; el autor afirma que la prueba de vision paso, pero no publica metricas cuantitativas comparativas entre tamanos.
- La cuantizacion no anade conocimiento ni garantiza correccion del codigo generado; el codigo HTML/CSS debe revisarse antes de llevarlo a produccion.
- Solo se declara ingles como idioma soportado, lo que limita su uso con interfaces o prompts en castellano.
- El recuento de parametros asociado a la ficha aparece marcado como sin verificar; no se debe inferir el tamano real de pesos ni la VRAM a partir de la etiqueta del nombre.
- El repositorio no incluye resultados de benchmarks de la version cuantizada; los datos presentados del paper corresponden al modelo base de Microsoft.
- No consta soporte de tool calling ni de otros formatos de despliegue fuera de MLX, lo que restringe el uso a entornos Apple Silicon.
- Riesgo de sesgo o alucinacion: no hay documentacion especifica del autor; aplican los riesgos generales de un finetune de Qwen3-VL multimodal, sin evaluacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteration (Arditi et al.): https://arxiv.org/abs/2406.11717
- Herramienta de ejecucion local: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
