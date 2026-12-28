# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion en formato MLX de 4 bits (MXFP4 en expertos y BF16 en los pesos de vision) del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, variante "abliterated/uncensored" del Mistral 5 Nano Preview de Mistral AI. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

El modelo base es un MoE multimodal de tipo imagen-texto a texto con 95,2B de parametros totales y 6,7B activos, ventana de contexto de 1M de tokens, tokenizador Tekken (n4-v6, ~262k de vocabulario) y esfuerzo de razonamiento configurable (low, high, max). La variante publicada por hletrd aplica un proceso de abliteration que elimina las capas de rechazo, con una perdida medida de entre 0,14 y 1,82 puntos porcentuales en benchmarks estandar segun la propia model card.

Su relevancia practica es doble: por un lado demuestra como llevar un MoE de casi 100B con expertos MXFP4 nativos a un repositorio de 56,7 GB consumible en equipos Apple; por otro, permite evaluar el coste real en calidad que supone la abliteration frente al checkpoint original de Mistral, con datos de divergencia KL y de benchmarks proporcionados por el autor del cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo transformer, con pesos de vision en BF16; etiqueta de arquitectura `mistral_large5` |
| Parametros totales | 95,2B (modelo base Mistral 5 Nano Preview); el repositorio declara el alcance de parametros sin verificar |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantizacion | 4 bits en formato MLX: MXFP4 en expertos y 8 bits en el resto (repo de 56,62 GB), vision en BF16 |
| Idiomas soportados | No disponible en la informacion del modelo; la card del base cita "alrededor de 50 idiomas" |
| Licencia | `other` / Mistral 5 Ecosystem Open-Weight License (archivos LICENSE.md y NOTICE incluidos) |
| Formato de pesos | MLX + safetensors (repo de 56,7 GB), con `mlx_mistral_large5.py` y `tekken.json` incluidos |
| Tokenizador | Tekken n4-v6 (~262k de vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Libreria | MLX (Apple Silicon) |
| Descargas / likes | 80 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 5 Nano Preview, resultado del preentrenamiento conjunto de Mistral AI con NVIDIA a traves de la Nemotron Coalition. Se trata de un MoE con 95,2B de parametros totales y 6,7B activos por token, lo que mantiene el coste de inferencia cerca de un modelo de ~7B pese al tamano total de los pesos. El tokenizador Tekken n4-v6 (~262k) y la ventana de 1M de tokens estan orientados a documentos largos y sesiones agenticas extendidas. La entrada es multimodal (texto e imagen) y la salida solo texto.

La cuantizacion MLX-4bit conserva los expertos en MXFP4 nativo y los pesos de vision en BF16, con el resto de capas a 8 bits. Segun la model card, frente al checkpoint original de Mistral la divergencia KL media es de 0,04443 (WikiText-2: 0,04176; chat Mistral v15: 0,03956; texto reservado: 0,05198) y la coincidencia top-1 con el modelo sin cuantizar es del 91,50%, medidas sobre 160 secuencias de 512 tokens. El modelo base Uncensored se obtuvo por abliteration, tecnica que neutraliza direcciones de activacion asociadas al rechazo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable: modos low, high y max, con etiquetas de razonamiento (think) que pueden dejarse abiertas o cerradas en la decodificacion.
- Entrada multimodal de imagen y texto con salida de texto.
- Ventana de contexto de 1M de tokens, adecuada para documentos extensos y sesiones agenticas largas.
- Es aplicable a generacion de codigo, matematicas y tareas de instrucciones, segun los benchmarks disponibles (MMLU, GSM8K, IFEval).
- Soporte multilingue segun la card del modelo base (alrededor de 50 idiomas), si bien la model card del cuantizado no lista los idiomas.
- Variante "uncensored/abliterated": responde con menos rechazos que el checkpoint original; no se documentan capacidades de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con contexto de 1M de tokens: resumen, extraccion y preguntas sobre libros tecnicos, expedientes o repositorios completos en una sola pasada, sin troceado agresivo ni perdida de coherencia entre secciones.
- Investigacion de la cuantizacion MXFP4 en Apple Silicon: el autor publica metricas de divergencia KL y coincidencia top-1 por tarea, utiles para validar pipelines MLX antes de desplegar en produccion.
- Desarrollo local en Mac con equipos de memoria unificada alta: el uso de MLX permite cargar los 56,62 GB de pesos en estaciones de trabajo Apple para pruebas offline sin GPU dedicada.
- Evaluacion del impacto de la abliteration: comparar el modelo Uncensored con el checkpoint de Mistral sobre MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval con la tabla de deltas ya publicada, para decidir si la perdida de 0,14 a 1,82 pp es aceptable en la aplicacion.
- Prototipado de asistentes de codigo: el benchmark de IFEval (71,72% prompt strict) y MMLU (81,61%) sugieren uso en generacion de codigo y tareas de instrucciones estructuradas, aunque sin datos publicados de HumanEval.
- Extraccion de informacion desde imagenes y documentos escaneados: al aceptar imagen y texto, sirve para OCR semantico, descripcion de graficos y conversion de tablas en entradas mixtas.
- Experimentacion con agentes de sesion larga: la ventana de 1M tokens y los modos de razonamiento permiten mantener estado e historial extenso dentro de un mismo contexto.

## Benchmarks y rendimiento

Evaluacion realizada por el autor en GGUF `MXFP4_MOE` con `llama.cpp`, decodificacion greedy (`temperature=0`), `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Fidelidad de la cuantizacion MLX-4bit frente al checkpoint original de Mistral (160 x 512 tokens):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% |

No hay datos publicados de HumanEval, MMMU ni de benchmark multimodal en la informacion disponible.

## Requisitos de hardware

- Repositorio de 56,7 GB: la inferencia en precision completa requiere al menos esa cantidad de memoria unificada en Apple Silicon, mas margen para contexto y activaciones; no se publican cifras exactas de VRAM.
- Diseñado para MLX y Apple Silicon (chip de memoria unificada), no para CUDA.
- El modelo base, en FP8, ocupa una H100 o una H200 segun la card de Mistral; esta cuantizacion MLX-4bit no indica configuracion de GPU NVIDIA ni conversion.
- No cabe en GPUs consumer de 24 GB tipo RTX 4090 en este formato; requeriria hardware de mucha mayor memoria.
- Despliegue: MLX con el script `mlx_mistral_large5.py` incluido en el repo y `tekken.json`; para evaluaciones comparativas el autor uso GGUF `MXFP4_MOE` con `llama.cpp`. No se mencionan vLLM ni TGI para este cuantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit (este) | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX, repositorio de 56,7 GB | Variante abliterated y cuantizada a 4 bits para Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face | Checkpoint original sin abliteration; sirve de referencia basada en las metricas de la tabla de "Capability vs base" |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face | Modelo base del cuantizado, sin reduccion a 4 bits |
| Otros MoE de ~100B con ~7B activos | No disponible | No disponible | No disponible | No disponible | Sin datos comparables en la informacion suministrada |

## Limitaciones y advertencias

- La abliteration puede aumentar la probabilidad de generar contenido sensible o no deseado; no se documenta ninguna salvaguarda adicional en la model card.
- Degradacion medida frente a la base: hasta -1,82 pp en MMLU y -9,78 pp en GSM8K flex; conviene verificar en la tarea concreta.
- La cuantizacion a 4 bits introduce una divergencia KL media de 0,04443 y una coincidencia top-1 del 91,50%: aproximadamente un 8,5% de tokens difieren respecto al modelo original.
- El modelo base no esta diseñado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la card de Mistral.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas concretos no listados en la card del cuantizado; solo la cifra aproximada de 50 idiomas del base.
- Licencia `other` (Mistral 5 Ecosystem Open-Weight License): el uso comercial depende de los terminos de LICENSE.md y NOTICE, que deben revisarse antes de desplegar.
- Restriccion practica de plataforma: es un formato MLX orientado a Apple Silicon; no hay build CUDA ni GGUF publicado en este repositorio.
- Repositorio con 80 descargas y 0 likes: ecosistema de validacion muy limitado; la comunidad no ha verificado el modelo.
- El autor etiqueta el modelo como "Preview" y el alcance del recuento de parametros figura como no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base Uncensored: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks del cuantizado: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/LICENSE.md
- Grafica de divergencia KL media: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de coincidencia top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
