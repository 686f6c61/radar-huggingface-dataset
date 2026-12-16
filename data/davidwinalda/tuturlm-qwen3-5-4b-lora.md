# davidwinalda/TuturLM-Qwen3.5-4B-LoRA

## Resumen

TuturLM (Qwen3.5-4B LoRA) es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por davidwinalda para la competicion WhiteCircle Halo (track ft-hf). Su tarea es concreta: reescribir texto en indonesio que suena generado por IA para que se lea como escrito por una persona nativa, preservando los hechos duros del original (nombres, cifras, precios, fechas, lugares, enlaces y condiciones).

El adaptador se entrena con Halo SFT sobre el dataset TuturData (2.364 pares) y se distribuye como pesos LoRA en safetensors (0,3 GB de repositorio). No es un modelo autonomo: requiere cargar el base Qwen3.5-4B y aplicar el adaptador encima. Su relevancia radica en atacar un problema practico muy especifico, la "humanizacion" de borradores generados por asistentes en indonesio, con una metrica propia (TuturBench v0, 276 items) que mide simultaneamente naturalidad y fidelidad factual.

El proyecto incluye ademas una demo web (Tutur Studio) con dos modos: reescribir un borrador pegado y generar desde cero (el base escribe y TuturLM reescribe). La licencia es Apache 2.0 y el modelo solo declara soporte para indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer); rango 64, alpha 128 |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; tamano de repo 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max length 8192) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B con LoRA de rango 64 y alpha 128 en las proyecciones q, k, v, o, in_proj_qkv, in_proj_z, out_proj, gate, up y down. El entrenamiento fue Halo SFT con learning rate 1e-4, scheduler coseno, batch 2 x 4, longitud maxima 8192 y semilla 42, tomando el checkpoint al final de la segunda pasada de un schedule de cuatro pasadas. Se ejecuto en una A100-80GB en Modal.

Los datos provienen de TuturData, con 2.364 pares de ejemplo. La receta de entrenamiento esta publicada como `competition/tutur/training/tuturlm-v5.yaml` en el fork publico del proyecto. El adaptador debe cargarse con la clase de modelo de imagen-texto del base (AutoModelForImageTextToText); segun la model card, si se carga de otra forma el adaptador se omite. La inferencia recomendada usa temperatura 0,7 (la del examen) y 0,3 para uso diario, con top_p 0,95 y max_new_tokens 1024.

## Capacidades

- Edicion y reescritura de texto en indonesio para reducir el estilo "de IA" y acercarlo a escritura humana nativa.
- Preservacion de hechos duros: nombres, numeros, precios, fechas, lugares, enlaces y condiciones.
- Deteccion de texto ya bueno: segun la model card, deja intacto el 97% del texto que ya era bueno (frente al 0% del base).
- Generacion desde cero indirecta: en Tutur Studio, el base Qwen3.5-4B redacta y TuturLM reescribe; el adaptador en si no fue entrenado para escribir desde cero.
- Soporte de prompt con contexto opcional ("Kebutuhan") para indicar el proposito del texto.
- No se declaran capacidades de tool calling, agentes, vision ni audio para el adaptador.
- Capacidad multilingue limitada al indonesio (unico idioma declarado).

## Casos de uso

- Humanizacion de borradores de atencion al cliente: reescribir respuestas generadas por ChatGPT, Gemini o Claude en indonesio para mensajes de WhatsApp o correo, manteniendo precios, plazos y condiciones citados en el borrador. Es adecuado porque la tarea principal del adaptador es precisamente esa reescritura con preservacion de hechos.
- Publicacion de contenido en redes y blogs en indonesio: pasar un borrador de IA por TuturLM antes de publicar para reducir marcas estilisticas de IA, con revision manual de cifras y fechas dado el 26,0% de omision de hechos duros.
- Localizacion de plantillas y comunicados: adaptar textos corporativos traducidos o generados por IA al registro natural indonesio, usando el campo de proposito para fijar el tono (por ejemplo, comunicado formal o mensaje informal).
- Integracion en pipelines de edicion asistida: cargar el adaptador con PEFT sobre Qwen3.5-4B en un servicio de reescritura por lotes, con temperatura 0,3 para reducir respuestas defectuosas (del 62% al 40% en la prueba de estres segun la model card).
- Filtro de calidad editorial: usar la alta tasa de texto bueno dejado intacto (97%) para pasar articulos por el modelo y reescribir solo los fragmentos que detecta como artificiales.
- Prototipado de productos de escritura para el mercado indonesio: la combinacion base mas adaptador permite ofrecer un flujo "escribir y humanizar" en dos pasos, como hace Tutur Studio, con un coste de inferencia de un modelo de 4B.
- Evaluacion interna de calidad de texto: emplear TuturBench v0 (276 items, semillas 7, 8 y 9) como referencia para medir naturalidad y fidelidad factual de otros modelos en indonesio.

## Benchmarks y rendimiento

Resultados en TuturBench v0 (276 items, media de semillas 7, 8 y 9) segun la model card:

| Metrica | Qwen3.5-4B base | TuturLM |
|---|---|---|
| Fair score (suena humano y conserva todos los hechos duros) | 4,4% | 32,0% ± 2,8 |
| Hechos duros inventados o cambiados | 26,5% | 4,7% |
| Hechos duros omitidos | 7,8% | 26,0% |
| Texto bueno dejado intacto | 0% | 97% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 0,3 GB y se suma al base Qwen3.5-4B; con precisión bfloat16 y un modelo de 4B, la huella se situa en el orden de decenas de GB, pero no hay cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en una A100-80GB (Modal); para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: no disponible; no se indica si el base de 4B cabe en tarjetas como RTX 4090.
- Opciones de despliegue: el ejemplo oficial usa transformers con PEFT (PeftModel) y AutoModelForImageTextToText en CUDA con dtype bfloat16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion de generacion recomendada: max_new_tokens 1024, do_sample, temperature 0,7 (examen) o 0,3 (uso diario), top_p 0,95; el chat template se aplica con enable_thinking=False.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuturLM (Qwen3.5-4B LoRA) | Adaptador sobre base de 4B | No disponible | Fair score 32,0%; hechos inventados 4,7%; omitidos 26,0% | Apache 2.0 | Hugging Face (27 descargas, 0 likes) |
| Qwen3.5-4B base | 4B | No disponible | Fair score 4,4%; hechos inventados 26,5%; omitidos 7,8% | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3.5-4B) |
| Otros modelos de humanizacion de texto en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion publicada es contra el propio modelo base. No se dispone de datos de alternativas de la misma categoria (adaptadores o modelos para reescritura de texto en indonesio).

## Limitaciones y advertencias

- Omision de hechos duros: TuturLM deja fuera un hecho duro en el 26,0% de las respuestas del examen, frente al 7,8% del base; la model card recomienda comprobar nombres, numeros y fechas antes de publicar.
- Aunque inventa o cambia hechos unas cinco veces menos que el base (4,7% frente a 26,5%), la tasa de omision sigue siendo alta para uso en produccion sin revision.
- Eleccion ocasional de palabras extranas por ser un modelo de 4B, mas frecuente en dialogo y narracion.
- Solo edita: no fue entrenado para escribir desde cero.
- Seguridad: edita texto danino de forma neutral en lugar de rechazarlo y puede seguir instrucciones ocultas en un borrador; la model card recomienda poner un guard como White Circle delante.
- Restricciones de licencia: Apache 2.0 en el adaptador; no se detalla la licencia del modelo base en la informacion proporcionada.
- Idioma: solo indonesio; no se declara soporte multilingue.
- Repositorio con poca traccion (27 descargas, 0 likes) y creado en diciembre de 2026; no hay senales de mantenimiento posterior a la actualizacion del 14 de diciembre de 2026.
- Carga del adaptador: debe hacerse con la clase de imagen-texto del base; en caso contrario el adaptador se omite silenciosamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidwinalda/TuturLM-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento (TuturData): https://huggingface.co/datasets/davidwinalda/TuturData
- Benchmark (TuturBench): https://huggingface.co/datasets/davidwinalda/TuturBench
- Demo (Tutur Studio): https://tutur-studio.lovable.app
- Write-up: https://huggingface.co/spaces/davidwinalda/TuturLM-writeup
- Halo (framework de entrenamiento): https://github.com/whitecircle/halo
