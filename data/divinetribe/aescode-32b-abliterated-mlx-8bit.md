# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen
AesCode-32B-abliterated-MLX-8bit es una version cuantizada en 8 bits para Apple Silicon, distribuida en formato MLX, del modelo multimodal microsoft/AesCode-32B: un finetune de Qwen3-VL-32B-Instruct especializado en generar codigo HTML y CSS que recrea capturas de pantalla (presentaciones, posters, dashboards y paginas de producto). El modelo original lo desarrolla el equipo de AesCode en Microsoft y esta pensado para convertir imagenes en interfaces web funcionales y visualmente fieles.

Esta build concreta, publicada por divinetribe, aplica una ablacion direccional de la direccion de rechazo (abliteration) sobre la torre de lenguaje, mantiene la torre de vision en bfloat16 (351 tensores `vision_tower.*`) y cuantiza solo la parte de lenguaje a 8 bits. El resultado es un repositorio de aproximadamente 36 GB que se ejecuta en Macs con chip M-series mediante mlx-vlm, sin inferencia en la nube ni claves de API.

Su relevancia practica radica en que permite ejecutar localmente y de forma privada un modelo de 32B multimodal con capacidades de generacion de codigo extremadamente especificas (recrear UIs desde imagenes) dentro de entornos como Claude Code Local, mitigando las restricciones de privacidad y coste del uso en la nube.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3VLForConditionalGeneration (torre de lenguaje + torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo y la familia AesCode-32B; alcance no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit en torre de lenguaje; bf16 en torre de vision; existen variantes bf16 y 4-bit en la misma familia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3-VL-32B-Instruct: un modelo transformer multimodal de tipo image-text-to-text, con una torre de vision encargada del procesamiento de imagenes y una torre de lenguaje que genera la salida textual (en este caso, codigo HTML/CSS). Sobre esa base, el equipo de AesCode (Microsoft) realizo un finetune especifico para generacion de codigo estetico con recompensas desacopladas entre modalidades, segun su paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860).

La modificacion de esta build es doble: por un lado, la cuantizacion a 8 bits de la torre de lenguaje; por otro, la ablacion direccional de la direccion de rechazo (Arditi et al., arXiv:2406.11717) aplicada unicamente a la torre de lenguaje, con la direccion extraida de la capa 44 de 64. La torre de vision no se toca ni se cuantiza, manteniendose en bfloat16 para preservar la calidad de la ruta visual. No se han facilitado datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO adicionales.

## Capacidades
- Generacion de codigo a partir de imagenes: convierte capturas de pantalla en HTML y CSS funcionales.
- Interpretacion visual de interfaces: detecta elementos de pagina, como titulos, tarjetas, botones, valoraciones y packs de producto.
- Generacion de texto auxiliar derivado de la imagen: textos alt, auditorias SEO, marketing y accesibilidad.
- Razonamiento multimodal: comprende contenido visual y semantico de la captura.
- Capacidad de vision: la torre de vision se conserva en bf16.
- Generacion de codigo en ingles: soporte comprobado unicamente para ingles.
- Aplicacion de ablacion: la direccion de rechazo ha sido eliminada de la torre de lenguaje, lo que reduce las negativas del modelo a peticiones.
- Ejecucion local en Apple Silicon mediante mlx-vlm.

## Casos de uso
- Recreacion de paginas web a partir de capturas: un disenador envia una captura de una pagina de producto y el modelo devuelve un HTML unico con CSS inline listo para prototipar.
- Desarrollo de prototipos de UI: a partir de un mockup en imagen, el modelo genera componentes web para validar rapidamente una idea antes de implementarla en produccion.
- Generacion de posters y tarjetas de presentacion visual: el modelo reproduce elementos tipograficos, colores y layout a partir de una referencia visual.
- Auditoria de accesibilidad y SEO sobre capturas: el modelo analiza una captura de pagina y produce recomendaciones y textos alternativos.
- Creacion de dashboards y landing pages desde referencias visuales: util para agencias que trabajan con disenos en imagen y necesitan codigo base.
- Flujos de trabajo dentro de editores asistidos (como Claude Code Local): el modelo actua como generador de codigo HTML/CSS a partir de capturas tomadas durante una sesion de desarrollo.
- Privacidad en el desarrollo: al ejecutarse en local en Apple Silicon, se evita enviar capturas confidenciales de interfaces a servicios en la nube.

## Benchmarks y rendimiento
El unico benchmark disponible corresponde al modelo original AesCode-32B, no a esta build cuantizada. Proviene del paper de AesCode y de la model card del modelo base, evaluados sobre 300 muestras de estilo infografico, con puntuaciones de fidelidad a reglas y calidad visual:

| Modelo | Overall | Visual |
|---|---|---|
| AesCode-32B (con imagen de referencia) | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con imagen de referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos para la version MLX-8bit-abliterated en la informacion disponible.

## Requisitos de hardware
- Tamano en disco: aproximadamente 36 GB (28 GB de pesos del repositorio indicado).
- VRAM/unificada estimada: al menos 34-40 GB de memoria unificada para cargar el modelo completo en 8 bits, dado el tamano en disco y la sobrecarga de ejecucion.
- GPU recomendadas: Mac con chip Apple Silicon M-series con memoria unificada suficiente; en particular, Mac Studio o MacBook Pro con 32 GB o mas de memoria unificada.
- No esta disenado para GPUs NVIDIA ni CUDA; el framework requerido es MLX y mlx-vlm.
- Opciones de despliegue: mlx-vlm (recomendado por el autor) y Claude Code Local, que ejecuta el modelo en local junto a flujos de agentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 32B | No disponible | Hereda del AesCode-32B (85.89 overall en el benchmark del paper original) | Apache-2.0 | Hugging Face, requiere MLX/Apple Silicon |
| AesCode-32B-abliterated-MLX-bf16 | 32B | No disponible | Mayor fidelidad por precision bf16; mayor tamano | Apache-2.0 | Hugging Face |
| AesCode-32B-abliterated-MLX-4bit | 32B | No disponible | Menor fidelidad por cuantizacion agresiva; menor tamano | Apache-2.0 | Hugging Face |
| microsoft/AesCode-32B | 32B | No disponible | 85.89 overall / 77.44 visual | Apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | No disponible | 61.10 overall con imagen de referencia en el benchmark de AesCode | No disponible | Hugging Face |

## Limitaciones y advertencias
- La ablacion direccional elimina la direccion de rechazo de la torre de lenguaje, lo que puede facilitar contenido no deseado o sensible; la responsabilidad del uso recae en el usuario.
- La cuantizacion a 8 bits reduce precision y puede mermar ligeramente la calidad respecto a bf16; no anade conocimiento ni garantiza correccion en la salida.
- El modelo esta especializado en recrear interfaces a partir de imagenes; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Soporte de idiomas limitado al ingles; no se documenta comportamiento multilingue.
- Longitud de contexto no especificada; puede limitar tareas que requieran referencias extensas.
- No esta optimizado para plataformas fuera de Apple Silicon; no se espera ejecucion nativa en CUDA ni GPUs de otras marcas.
- La licencia Apache-2.0 permite uso comercial, pero no exime de responsabilidad sobre el contenido generado.
- Los benchmarks disponibles corresponden al modelo original de Microsoft, no a esta build cuantizada y abliterada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base (Microsoft): https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL-32B-Instruct (base arquitectonica): https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablacion direccional: https://arxiv.org/abs/2406.11717
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
