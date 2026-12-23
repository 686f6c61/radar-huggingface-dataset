# kjarni-ai/distilgpt2

## Resumen

`kjarni-ai/distilgpt2` es una réplica sin modificaciones del modelo `distilbert/distilgpt2` de Hugging Face, publicada por kjarni-ai para su uso con Kjarni, un runtime local escrito en Rust que ejecuta el modelo como binario nativo o librería sin necesidad de Python, PyTorch ni servidor. El modelo es un GPT-2 destilado de 82 millones de parámetros (frente a los 124 millones del GPT-2 original) orientado a generación de texto en inglés mediante continuación de secuencia.

El interés de esta publicación no está en el modelo en sí, sino en el empaquetado: los pesos en safetensors, la configuración y el tokenizador son idénticos byte a byte a los del modelo original en la revisión `2290a62682d06624634c1f46a6ad5be0f47f38aa`, pero se eliminan las copias en PyTorch, TensorFlow, Flax, ONNX, Core ML, TFLite y rust-bert. El resultado es un repositorio de 0,4 GB que se descarga en el primer uso y permite inferencia offline desde línea de comandos o desde Rust.

Es relevante para desarrolladores que quieran integrar generación de texto ligera en aplicaciones locales sin dependencias de Python ni infraestructura de servidor, aceptando las limitaciones de un modelo base pequeño y no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 destilado) |
| Parametros totales | 88.204.032 (82 M según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `distilbert/distilgpt2` |
| Libreria | kjarni |
| Tamano del repo | 0,4 GB (aproximadamente 350 MB según la model card) |

## Arquitectura y entrenamiento

DistilGPT2 es el resultado de destilar el GPT-2 más pequeño (124 M de parámetros) mediante knowledge distillation, reduciendo el número de capas y manteniendo la arquitectura transformer decoder-only original. El entrenamiento se realizó sobre OpenWebText, el mismo corpus que el GPT-2 original, con el objetivo de imitar las salidas del modelo profesor. No se aplicó ajuste por instrucciones (instruction tuning), RLHF ni DPO: el modelo es un modelo base que continúa texto.

La publicación de kjarni-ai no introduce cambios en arquitectura ni en pesos. La única innovación es de empaquetado y despliegue: el modelo se ejecuta en un runtime en Rust (Kjarni) que carga directamente los safetensors, sin intérprete de Python ni framework de deep learning. La model card documenta que la decodificación greedy con `repetition_penalty=1.1` reproduce la salida de `transformers.generate` con `do_sample=False`, y advierte de que sin penalización de repetición el modelo tiende a repetirse.

## Capacidades

- Generación de texto en inglés por continuación de secuencia (no por instrucciones).
- Decodificación greedy determinista y decodificación muestreada con temperatura, top-k y top-p.
- Penalización de repetición configurable para mitigar bucles de texto.
- Ejecución offline en local desde línea de comandos o desde librería Rust.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés; no hay soporte declarado de otros idiomas.

## Casos de uso

- **Autocompletado de texto en herramientas locales**: el modelo puede continuar frases o párrafos desde una CLI o una aplicación Rust sin dependencias externas, útil para prototipos de escritura asistida o generación de descripciones cortas en inglés.
- **Generación de texto en entornos sin Python**: aplicaciones de escritorio o servicios embebidos escritos en Rust pueden integrar generación de texto mediante la librería Kjarni, evitando desplegar un runtime de Python o un servidor de inferencia.
- **Pruebas de integración de pipelines de generación**: con 82 M de parámetros y 350 MB de descarga, sirve como modelo de referencia para validar infraestructura de inferencia (carga de safetensors, tokenización, decodificación greedy) antes de pasar a modelos mayores.
- **Generación determinista reproducible**: la decodificación greedy con penalización de repetición produce la misma salida en cada ejecución, lo que permite usarlo en tests de regresión o en demos con salida fija documentada.
- **Prototipado de completado de texto en inglés**: para tareas de continuación simple (títulos, frases cortas, relleno de plantillas) en las que no se requiere instrucción ni razonamiento, el coste computacional es mínimo.
- **Educación y experimentación con destilación**: al ser byte a byte idéntico a `distilbert/distilgpt2`, sirve para estudiar el comportamiento de un modelo destilado pequeño y comparar sus salidas con las del GPT-2 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card original de `distilbert/distilgpt2` para datos de evaluación, que no se incluyen en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 350 MB en precisión nativa (float32); menos si se cuantiza, aunque la publicación no distribuye versiones cuantizadas.
- **GPU recomendadas**: no requiere GPU; el modelo cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, así como en CPU.
- **Consumer GPU**: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- **Opciones de despliegue**: runtime Kjarni (CLI o librería Rust); al ser pesos safetensors idénticos al original, también es compatible con `transformers`, `llama.cpp` (previa conversión a GGUF), `vLLM` y `TGI`, aunque la publicación está orientada a Kjarni.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/distilgpt2 | 82 M (88,2 M en metadatos) | 1.024 | Inglés | Apache 2.0 | Réplica de distilgpt2 para runtime Rust |
| distilbert/distilgpt2 | 82 M | 1.024 | Inglés | Apache 2.0 | Modelo original; incluye pesos en múltiples formatos |
| openai-community/gpt2 | 124 M | 1.024 | Inglés | MIT | Modelo profesor, más fluido pero más pesado |
| kjarni-ai/gpt2 | 124 M | 1.024 | Inglés | MIT | Publicación de kjarni-ai del GPT-2 original |

## Limitaciones y advertencias

- **Sesgos conocidos**: al entrenarse sobre OpenWebText, hereda los sesgos del corpus; la model card remite a la documentación original para más detalle.
- **Riesgo de alucinación**: el modelo no está ajustado por instrucciones y puede inventar contenido o repetirse; sin penalización de repetición tiende a entrar en bucles.
- **Limitaciones de contexto e idioma**: ventana de 1.024 tokens y solo inglés; no admite otros idiomas de forma fiable.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribución y aviso de cambios; kjarni-ai no está afiliado ni respaldado por Hugging Face.
- **Caveats para producción**: es un modelo base sin instruction tuning ni tool calling; para aplicaciones conversacionales la propia model card recomienda modelos ajustados por instrucciones como Llama-3.2-1B-Instruct. La generación de texto sin procesar solo está disponible en CLI y Rust; los paquetes de C#, Python, Go y C++ ofrecen `Chat` para modelos de instrucciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/distilgpt2
- Modelo original: https://huggingface.co/distilbert/distilgpt2
- Publicación de GPT-2 en Kjarni: https://huggingface.co/kjarni-ai/gpt2
- Publicación de Llama-3.2-1B-Instruct en Kjarni: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Documentación de Kjarni: https://kjarni.ai
- Script de instalación: https://kjarni.ai/install.sh
