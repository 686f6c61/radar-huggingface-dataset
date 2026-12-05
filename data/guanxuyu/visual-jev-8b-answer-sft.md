# guanxuyu/visual-jev-8b-answer-sft

## Resumen

visual-jev-8b-answer-sft es un adaptador LoRA supervisado por respuestas (answer-supervised) sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, desarrollado por Guanxu Yu y Yuhang Yao. Resuelve un problema concreto: dado un contexto visual compartido (una imagen y un estado comun), responder de forma independiente a multiples preguntas de opcion multiple devolviendo una distribucion de probabilidad calibrada sobre las opciones de cada pregunta. En lugar de generar texto libre, el adaptador reutiliza la cabeza LM del backbone para producir probabilidades sobre las elecciones candidatas, sin anadir una cabeza de decision adicional.

La propuesta central es de eficiencia computacional: codificar la imagen y el contexto compartido una sola vez y ejecutar en paralelo las ramas de preguntas independientes, en lugar de repetir el coste de vision por cada consulta. El modelo se presenta como alternativa a APIs propietarias que devuelven probabilidades por opcion (GPT-6 Luna Decisions, TypeSafe Jev), y en la evaluacion publicada por los autores obtiene un 89,3% de exactitud macro y 0,896 de AUROC en cuatro benchmarks.

El adaptador pesa unos 0,5 GB (solo los pesos LoRA en safetensors), se distribuye bajo licencia Apache 2.0 y esta pensado exclusivamente para inferencia. Su relevancia actual reside en el nicho de sistemas de decision visual con cuantificacion de incertidumbre, donde la calibracion de probabilidades importa tanto como la exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL; vision-language con LM head reutilizada para clasificacion sobre opciones |
| Parametros totales | no disponible (adaptador LoRA; el backbone Qwen3-VL-8B-Instruct tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del backbone) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el backbone Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre Qwen3-VL-8B-Instruct, un modelo vision-language transformer. La innovacion clave es el esquema de inferencia: la imagen y el contexto compartido (`state`) se codifican una unica vez y se reutilizan en multiples ramas de pregunta independientes, cada una con entre 2 y 16 opciones candidatas (la evaluacion cubre como maximo ocho). Las probabilidades se obtienen de la LM head existente del backbone, aplicando la distribucion sobre los tokens de las opciones, sin cabeza de decision adicional.

Segun la model card, el 8B usa los mismos datos, objetivo, ajustes LoRA y presupuesto de pasos que visual-jev-4b, solo con un backbone mayor. El entrenamiento es SFT supervisado por respuestas (answer-supervised) sobre datos de GQA y SNLI-VE, lo que explica parte de su ventaja en esos dos benchmarks. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales de opcion multiple (visual question answering) con 2 a 16 opciones por pregunta.
- Devolucion de probabilidades calibradas por opcion, no solo la respuesta elegida.
- Codificacion compartida de imagen y contexto con ramificacion paralela de preguntas independientes (eficiencia de computo).
- Razonamiento sobre contexto visual compartido entre varias preguntas.
- Integracion con la cabeza LM del backbone para puntuar opciones.
- Inferencia en CUDA y Apple Silicon MPS.
- No incluye cabeza de decision extra ni capacidades de agente o tool calling documentadas en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Sistemas de decision visual con incertidumbre: en inspeccion de calidad o triaje de imagenes, el modelo devuelve probabilidad por opcion, lo que permite fijar umbrales de confianza y derivar casos dudosos a revision humana.
- Evaluacion automatizada de examenes con imagen: un mismo grafico o figura se codifica una vez y se responden en paralelo varias preguntas de opcion multiple sobre ella, reduciendo coste frente a consultas independientes.
- Asistentes de accesibilidad: descripcion y respuesta a preguntas sobre una imagen compartida, con probabilidades que permiten al sistema indicar su grado de certeza.
- Moderacion o clasificacion de contenido visual: elegir entre categorias predefinidas con puntuaciones calibradas para auditar decisiones.
- Investigacion en calibracion multimodal: banco de pruebas para comparar NLL, ECE y AUROC frente a APIs propietarias, ya que el adaptador expone probabilidades completas.
- Pipelines de anotacion semiautomatica: preetiquetar preguntas de opcion multiple sobre datasets visuales (estilo GQA o SNLI-VE) y priorizar por confianza para revision.
- Comparacion de sistemas de decision: su protocolo de evaluacion con temperatura ajustada por sistema sirve para contrastar modelos propios contra APIs de referencia.

## Benchmarks y rendimiento

Resultados publicados por los autores (medias macro de cuatro benchmarks, noviembre de 2026; NLL y ECE tras temperature scaling):

| Sistema | GQA | SNLI-VE | TextVQA | TallyQA | Macro | NLL (TS) | ECE (TS) | AUROC |
|---|---|---|---|---|---|---|---|---|
| Visual Jev 8B | 0.919 | 0.818 | 0.979 | 0.855 | 0.893 | 0.285 | 0.021 | 0.896 |
| Visual Jev 4B | 0.916 | 0.808 | 0.975 | 0.841 | 0.885 | 0.309 | 0.025 | 0.890 |
| TypeSafe Jev | 0.885 | 0.713 | 0.982 | 0.851 | 0.858 | 0.361 | 0.013 | 0.870 |
| OpenAI Decisions | 0.834 | 0.732 | 0.955 | 0.818 | 0.835 | 0.440 | 0.020 | 0.833 |

Calibracion del adaptador frente al backbone original (macro sobre los mismos cuatro benchmarks):

| Metrica | Qwen3-VL-8B original | Este adaptador |
|---|---|---|
| NLL bruto | 0.634 | 0.298 |
| NLL tras temperature scaling | 0.376 | 0.285 |
| ECE (15 bins) tras TS | 0.022 | 0.021 |
| AUROC | 0.851 | 0.896 |

Advertencias de los propios autores: los adaptadores se entrenaron con datos de entrenamiento de GQA y SNLI-VE, mientras que los datos de entrenamiento de las APIs son desconocidos; gran parte de la ventaja proviene de esas dos tareas. En las dos familias de tareas no vistas en post-entrenamiento los sistemas estan cerca, y TypeSafe Jev obtiene mejor exactitud en TextVQA. Las APIs redondean probabilidades a dos decimales y se aplica un suelo de 0.005; las peticiones fallidas cuentan como acierto uniforme.

## Requisitos de hardware

- El adaptador ocupa unos 0,5 GB; el coste real lo domina el backbone Qwen3-VL-8B-Instruct.
- VRAM estimada para inferencia: no disponible de forma explicita; depende de la precision y cuantizacion del backbone (un 8B en bf16 requiere del orden de 16 GB de pesos, mas overhead de vision y activaciones).
- GPU recomendadas: no especificadas por el autor; por tamano del backbone, tarjetas con memoria suficiente para un 8B (por ejemplo, A100, H100 o RTX 4090) son adecuadas.
- Soporte en consumidor: no confirmado; el runner oficial soporta CUDA y Apple Silicon MPS, no se documenta cuantizacion para GPU de consumo.
- Despliegue: el autor proporciona un runner en Python (`code/examples/quickstart.py`) con dependencias PyTorch y torchvision; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ventaja declarada es la reutilizacion del codigo visual compartido entre preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (4 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visual-jev-8b-answer-sft | LoRA sobre 8B | no disponible | 0.893 | Apache 2.0 | Hugging Face |
| visual-jev-4b-answer-sft | LoRA sobre 4B | no disponible | 0.885 | Apache 2.0 | Hugging Face |
| TypeSafe Jev | API propietaria | no disponible | 0.858 | propietaria | API |
| OpenAI GPT-6 Luna Decisions | API propietaria | no disponible | 0.835 | propietaria | API (via OpenRouter) |

Los adaptadores abiertos superan en exactitud macro a las APIs comparadas, pero TypeSafe Jev lidera en ECE y TextVQA, y el margen se reduce en tareas no vistas durante el post-entrenamiento.

## Limitaciones y advertencias

- Ventaja de exactitud concentrada en GQA y SNLI-VE, tareas presentes en el entrenamiento; en tareas no vistas el rendimiento se acerca al de las APIs.
- Solo evaluado hasta ocho opciones por pregunta, aunque el runner acepta hasta 16.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento fuera de opcion multiple.
- Riesgo de alucinacion: no caracterizado en la informacion disponible; el modelo devuelve probabilidades, lo que permite detectar baja confianza pero no elimina errores.
- Licencia Apache 2.0 permite uso comercial, pero el backbone Qwen3-VL-8B-Instruct tiene sus propios terminos que deben respetarse.
- El adaptador es solo para inferencia; no se distribuye dataset ni receta de entrenamiento completa.
- Las probabilidades de las APIs comparadas estan redondeadas y limitadas, lo que condiciona la comparacion de NLL.
- No hay datos publicados de latencia, throughput ni requisitos minimos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/guanxuyu/visual-jev-8b-answer-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Adaptador 4B: https://huggingface.co/guanxuyu/visual-jev-4b-answer-sft
- Paper: https://arxiv.org/abs/2609.25845
- Codigo y quickstart: https://github.com/guanxuyu-sv/Visual-Jev
- Web del proyecto: https://guanxuyu-sv.github.io/Visual-Jev/
- Datos de comparacion con APIs: https://github.com/guanxuyu-sv/Visual-Jev/blob/fe031bf/data/api_comparison.json
