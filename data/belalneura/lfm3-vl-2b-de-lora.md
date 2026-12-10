# belalNeura/LFM3-VL-2B-de-lora

## Resumen

LFM3-VL-2B-de-lora es un adaptador LoRA (PEFT) desarrollado por Belal Hmedan que se monta sobre el modelo base LiquidAI/LFM3-VL-2B, un modelo multimodal de tipo image-text-to-text de 2.000 millones de parametros. El adaptador especializa el modelo base para el aleman: mejora la fluidez de lectura y escritura, el seguimiento de instrucciones en aleman, las tareas de examen (estilo telc/Goethe de B1 a C1) y el tool calling a partir de prompts en aleman, manteniendo las capacidades originales en ingles, OCR y comprension de imagenes. Forma parte del adaptador aleman de la aplicacion Deutsch Studio.

Tecnicamente, solo se adapta el modelo de lenguaje: se aplica un rango 64 sobre todas las proyecciones de atencion, convolucion y MLP, lo que resulta en 65,9 millones de parametros entrenables. El codificador de vision, los embeddings y la cabeza de salida permanecen congelados. El entrenamiento se realizo en dos fases: preentrenamiento continuado (CPT) sobre Wikipedia alemana y texto web aleman, y ajuste por instrucciones (SFT) sobre datos de chat en aleman mas tareas generadas de examen, gramatica, cloze, correccion de errores, OCR de imagenes de documentos, tablas y tool calling derivadas de articulos de Wikipedia alemana.

El interes del adaptador radica en que demuestra una mejora medible sin degradar el rendimiento del modelo base: la perplejidad en Wikipedia alemana baja de 56,93 a 23,08 y la de texto web aleman de 161,3 a 48,54, mientras la perplejidad en ingles tambien mejora (de 46,06 a 19,68). Es un ejemplo practico de adaptacion linguistica de sub-2B multimodales con recursos modestos (repo de 0,3 GB) y con una bateria de evaluacion explicita de no regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal LiquidAI/LFM3-VL-2B (image-text-to-text) |
| Parametros totales | 65,9 M entrenables en el adaptador; el modelo base es de 2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (CPT con max sequence length 2048; SFT con 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (entrenado); el modelo base conserva ingles y otras lenguas |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 64, sin dropout, sin rsLoRA y sin DoRA. Los modulos objetivo son las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3` de cada capa del modelo de lenguaje, mediante el patron `model.language_model.layers.\d+\..*\.(...)`. El codificador de vision, los embeddings y la cabeza de salida no se modifican, de modo que las capacidades visuales y de OCR del modelo base se preservan intactas.

El entrenamiento consta de dos etapas. La primera es CPT con 1 epoca, learning rate 0,0001 y longitud maxima de secuencia 2048, sobre Wikipedia alemana (`20231101.de`, peso 2, hasta 50.000 filas, licencia cc-by-sa-3.0) y texto web aleman de FineWeb-2 (`deu_Latn`, peso 3, hasta 100.000 filas, licencia odc-by). La segunda es SFT con 2 epocas, learning rate 0,0001 y longitud maxima de secuencia 3072, sobre datos generados por la receta (`train.jsonl`, peso 4), alpaca-gpt4_de (peso 3, hasta 20.000 filas, CC BY-NC 4.0), oasst_de (peso 2, Apache-2.0), OpenSchnabeltier (peso 1, hasta 10.000 filas, licencia no especificada), germanrag (peso 1, cc-by-4.0) y aya_dataset (peso 1, apache-2.0). El codigo de entrenamiento esta disponible en el repositorio lfm3-trainer.

## Capacidades

- Generacion de texto y conversacion en aleman con fluidez mejorada respecto al modelo base.
- Escritura y correccion de texto en aleman (gramatica, estilo, errores).
- Practica de examenes oficiales de aleman (telc/Goethe) de nivel B1 a C1.
- Comprension de imagenes y OCR de documentos, incluyendo tablas.
- Tool calling / function calling a partir de prompts en aleman, con validacion de llamadas.
- Razonamiento, matematicas y ciencia basicos (heredados del modelo base y reforzados con OpenSchnabeltier).
- Question answering fundamentado en fuentes, incluida la deteccion de preguntas sin respuesta (germanrag).
- Capacidades multilingues del modelo base preservadas, con ingles verificado sin regresion.

## Casos de uso

- Practica de examenes de aleman: el adaptador esta ajustado especificamente con tareas de examen estilo telc/Goethe de B1 a C1, lo que permite generar ejercicios, corregir respuestas y evaluar el nivel del usuario con criterios alineados a esos examenes.
- Correccion y mejora de textos en aleman: dado un texto del usuario, el modelo detecta errores gramaticales y de estilo (metrica grammar_de de 0,9186 frente a 0,8233 del base) y propone versiones corregidas, util en herramientas de escritura y edicion.
- Atencion al cliente en aleman: conversaciones multi-turno con contexto de chat (oasst_de incluye historial) y seguimiento de instrucciones en aleman (instructions_pass de 0,86), adecuado para asistentes de soporte en mercados germanoparlantes.
- Procesamiento de documentos alemanes: lectura de facturas, formularios o articulos escaneados mediante OCR (ocr_similarity de 0,9964) y extraccion de datos de tablas, integrable en pipelines de digitalizacion.
- Agentes y automatizacion con tool calling: validez de llamadas a herramientas del 100 % en la evaluacion (frente al 80 % del base), lo que lo hace apto para flujos de agente que reciben instrucciones en aleman y deben invocar APIs o funciones.
- Question answering sobre corpus alemanes: con el ajuste en germanrag, el modelo responde preguntas fundamentadas en fuentes proporcionadas y senala cuando la respuesta no esta en el contexto, util en asistentes de documentacion interna o bases de conocimiento.
- Asistente integrado en aplicacion (Deutsch Studio): el adaptador es el componente aleman de esta app, por lo que encaja en productos de aprendizaje de idiomas o asistencia linguistica que necesiten un modelo ligero multimodal.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| ppl_wiki_de | 56,93 | 23,08 |
| ppl_web_de | 161,3 | 48,54 |
| ppl_en | 46,06 | 19,68 |
| grammar_de | 0,8233 | 0,9186 |
| ocr_similarity | 0,9921 | 0,9964 |
| instructions_pass | 0,79 | 0,86 |
| tool_calls_valid | 0,80 | 1,00 |

Los chequeos de no regresion frente al modelo base pasan todos: perplejidad menor en Wikipedia alemana y web alemana, perplejidad en ingles no mas de un 5 % superior (de hecho mejora), gramatica alemana no inferior, OCR aleman no inferior, tasa de instrucciones no mas de 2 puntos inferior (mejora) y validez de tool calls no mas de 2 puntos inferior (mejora hasta el 100 %). Los resultados crudos estan en `evaluation.json` y el informe completo en `evaluation.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo base de 2B, los requisitos son los del base mas el adaptador (0,3 GB en el repo). En fp16 el base ronda los 4-5 GB; en cuantizacion de 4 bits puede caber en torno a 2-3 GB, aunque no se publican cifras oficiales de cuantizacion para este adaptador.
- GPU recomendadas: el modelo base es pequeno y puede ejecutarse en GPUs de consumo; una RTX 3060 de 12 GB o superior es suficiente en fp16, y GPUs de 8 GB pueden bastar con cuantizacion. Para produccion, A100 o H100 aportan margen para batching y contexto largo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4070 y superiores en fp16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), merge del adaptador para despliegue con vLLM o TGI; llama.cpp/Ollama requeririan conversion del modelo base a GGUF y del adaptador, no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-de-lora | 65,9 M adaptador sobre base 2B | no disponible | Adaptacion alemana multimodal via LoRA | LFM Open License v1.0 | Hugging Face (47 descargas) |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | Modelo multimodal image-text-to-text | LFM Open License v1.0 | Hugging Face |
| Adaptadores alemanes de modelos ~2B (p. ej. variantes de Llama/Gemma) | variable | variable | Adaptacion linguistica alemana | variable | Hugging Face |

La comparacion directa con otros adaptadores alemanes de modelos de 2B no esta disponible en la informacion proporcionada. Frente a su modelo base, la ventaja medible es la mejora en perplejidad alemana, gramatica, instrucciones y tool calling sin regresion en ingles ni OCR.

## Limitaciones y advertencias

- El adaptador ensena lenguaje, no hechos: las respuestas sobre nombres, cifras y eventos actuales son poco fiables y deben verificarse o fundamentarse con busqueda.
- Algunas respuestas largas se cortan sin terminar (20 de los prompts de validacion) o se repiten (8).
- Los datos de instruccion incluyen alpaca-gpt4_de (CC BY-NC 4.0, no comercial) y OpenSchnabeltier (licencia no especificada); deben revisarse antes de cualquier uso comercial.
- No se entrenaron dialectos, aleman suizo ni austriaco, ni dominios especializados como derecho o medicina.
- La licencia LFM Open License v1.0 impone condiciones de uso que deben consultarse para produccion.
- El modelo base es de 2B, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas factuales sin contexto de apoyo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/belalNeura/LFM3-VL-2B-de-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Codigo de entrenamiento (lfm3-trainer): https://github.com/bhomaidan1990/lfm3_lora
- Dataset Wikipedia (de): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-gpt4_de: https://huggingface.co/datasets/mayflowergmbh/alpaca-gpt4_de
- Dataset oasst_de: https://huggingface.co/datasets/mayflowergmbh/oasst_de
- Dataset OpenSchnabeltier: https://huggingface.co/datasets/LeoLM/OpenSchnabeltier
- Dataset germanrag: https://huggingface.co/datasets/DiscoResearch/germanrag
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
