# Anhabc123/qwen2-vl-2b-ocr-lora-v1

## Resumen

`Anhabc123/qwen2-vl-2b-ocr-lora-v1` es un adaptador LoRA (PEFT) de tipo SFT publicado por el usuario Anhabc123 sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, que a su vez es una version cuantizada en 4 bits del Qwen2-VL-2B-Instruct de Alibaba. El nombre del repositorio sugiere un ajuste orientado a tareas de reconocimiento optico de caracteres (OCR), aunque la model card no documenta el dataset, el procedimiento ni los resultados.

El modelo hereda la arquitectura transformer multimodal de Qwen2-VL, con un encoder de vision y un decoder de lenguaje de aproximadamente 2.000 millones de parametros. El adaptador anade un conjunto reducido de pesos entrenables sobre el modelo base cuantizado, lo que reduce drasticamente los requisitos de almacenamiento (el repositorio ocupa unos 0,1 GB) y permite el ajuste fino en GPU de consumo.

La relevancia de esta ficha es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y con una model card practicamente vacia (plantilla por defecto). Debe tratarse como material de referencia para evaluar la tecnica de fine-tuning con Unsloth y TRL sobre Qwen2-VL, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + decoder de lenguaje), adaptador LoRA sobre Qwen2-VL-2B-Instruct |
| Parametros totales | Aproximadamente 2.000 millones en el modelo base; el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen2-VL-2B-Instruct original soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0, transformers, trl, unsloth |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | text-generation |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, una version del Qwen2-VL-2B-Instruct optimizada por Unsloth y cuantizada en 4 bits con bitsandbytes. Qwen2-VL es un transformer multimodal que procesa imagenes y texto: un encoder de vision transforma la imagen en tokens visuales que se concatenan con los tokens de texto en el decoder autoregresivo. El modelo base incorpora atencion con RoPE multimodal (M-RoPE) para manejar informacion posicional de imagen, texto y video.

El entrenamiento del adaptador es de tipo SFT (supervised fine-tuning) con LoRA, segun los tags del repositorio, y se realizo presumiblemente con TRL y Unsloth. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros (rango de LoRA, alpha, learning rate, epochs) ni si hubo etapas de RLHF o DPO. La orientacion a OCR se deduce unicamente del nombre del repositorio; no hay evidencia en la model card sobre el corpus utilizado ni sobre la calidad del ajuste.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imagenes y texto de forma conjunta (vision-lenguaje), segun la arquitectura del modelo base.
- Reconocimiento optico de caracteres (OCR): capacidad inferida del nombre del repositorio, no verificada ni documentada.
- Soporte de tool calling y function calling: no documentado para este adaptador; el modelo base Qwen2-VL dispone de capacidades de agente, pero no se confirma que el fine-tuning las preserve.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Extraccion de texto en imagenes de documentos: el adaptador podria emplearse para transcribir documentos escaneados, facturas o capturas, aprovechando el encoder de vision del modelo base; requiere validacion empirica previa porque no hay evaluacion publicada.
- Digitalizacion de formularios y recibos: integrado en un pipeline de preprocesado de imagen, el modelo podria devolver el texto estructurado de cada campo; adecuado por el bajo coste de inferencia de un modelo de 2B en 4 bits.
- Prototipado rapido de pipelines OCR: util para equipos que quieran experimentar con fine-tuning de Qwen2-VL usando Unsloth y TRL como referencia de implementacion.
- Base para un segundo fine-tuning: el adaptador puede servir como punto de partida (merge o continuacion del entrenamiento) para tareas documentales mas especificas.
- Inferencia en GPU de consumo: al partir de un base en 4 bits y un adaptador de 0,1 GB, es viable en tarjetas con 6-8 GB de VRAM para pruebas de concepto.
- Educacion y experimentacion: ejemplo practico de como aplicar LoRA SFT sobre un modelo vision-lenguaje con herramientas open source.
- Asistencia a la lectura de documentos para personas con discapacidad visual: uso potencial si la calidad OCR se valida; no recomendable en produccion sin evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador y el encoder de vision, se estiman 4-6 GB de VRAM en funcion de la longitud de contexto y del tamano de imagen.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para lotes grandes o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (si se fusiona el adaptador con el modelo base), llama.cpp/Ollama solo si se convierte a GGUF (no documentado), TGI (requiere merge previo).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamano de imagen de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anhabc123/qwen2-vl-2b-ocr-lora-v1 | ~2B (base) + LoRA | No disponible | No disponible | Hugging Face, 0 descargas | Adaptador OCR no documentado |
| Qwen2-VL-2B-Instruct | ~2B | 32.768 tokens (segun documentacion oficial) | Apache 2.0 (segun documentacion oficial) | Hugging Face, ampliamente usado | Modelo base multimodal oficial |
| Qwen2-VL-7B-Instruct | ~7B | 32.768 tokens (segun documentacion oficial) | Apache 2.0 (segun documentacion oficial) | Hugging Face | Mayor capacidad, mas VRAM |
| Florence-2-base | ~0,23B | No disponible | MIT (segun documentacion oficial) | Hugging Face | Especializado en vision, OCR y deteccion |

La comparativa con el modelo base es la mas relevante: este adaptador solo aporta valor si el fine-tuning mejora el OCR respecto al Qwen2-VL-2B-Instruct original, extremo que no se ha demostrado en la informacion disponible.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay descripcion del dataset, hiperparametros, evaluacion ni instrucciones de uso.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base (Qwen2-VL se distribuye bajo Apache 2.0 segun su documentacion oficial) y la del adaptador, que no consta.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen; en OCR esto es especialmente critico.
- Sin benchmarks ni evaluacion de calidad OCR: no hay evidencia de que el adaptador funcione mejor que el modelo base.
- Idiomas no especificados: se desconoce si el ajuste cubre castellano u otros idiomas.
- Cero descargas y cero likes: no hay senales de uso ni validacion por parte de la comunidad.
- El adaptador depende del base cuantizado en 4 bits de Unsloth; la fusion con otras variantes del modelo puede no ser directa.
- Posible perdida de capacidades del modelo base (olvido catastrofico) tras el SFT, especialmente en tool calling y conversacion general.
- No apto para produccion sin una evaluacion propia sobre un conjunto de validacion representativo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Anhabc123/qwen2-vl-2b-ocr-lora-v1
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Repositorio Qwen2-VL en GitHub: https://github.com/QwenLM/Qwen2-VL
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
