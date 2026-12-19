# Firworks/Muse-Glimmer-1.5-30B-bnb-4bit

## Resumen

Muse-Glimmer-1.5-30B-bnb-4bit es una version cuantizada a 4 bits en formato NF4 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Firworks. Se trata de un checkpoint pre-cuantizado con bitsandbytes pensado para cargarse directamente en transformers mediante `AutoModelForImageTextToText`, sin necesidad de descargar primero los pesos completos en BF16 (59,55 GB). El modelo base es un modelo de texto e imagen (pipeline `image-text-to-text`) con un decodificador de texto de 52 capas y un codificador de percepcion visual ViT-G/14 de 50 capas.

La cuantizacion reduce el peso total a 22,21 GB (un 62,7 % menos que el original en BF16) manteniendo en BF16 el codificador visual, los embeddings, la cabeza de salida y las RMSNorm, y aplicando NF4 con doble cuantizacion unicamente a las 416 capas lineales del decodificador de texto. El autor publica una verificacion numerica frente al modelo BF16 en WikiText-2 y en un conjunto Code+Math, con metricas de perplejidad, divergencia KL y acuerdo top-1.

Su relevancia practica es que permite ejecutar un modelo multimodal de 30B en GPUs de consumo o de gama profesional con menos memoria, y sirve como punto de partida para ajuste fino con QLoRA sin partir de los pesos completos. La licencia declarada es Apache 2.0 y el unico idioma soportado segun la model card es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador visual ViT-G/14 de 50 capas con adaptador y proyeccion) |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantizacion (`bnb_4bit_quant_type="nf4"`, `bnb_4bit_use_double_quant=True`, `bnb_4bit_compute_dtype=bfloat16`); componentes criticos en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 22,21 GB), cuantizacion bitsandbytes |

## Arquitectura y entrenamiento

El modelo base combina un decodificador de texto tipo transformer de 52 capas con un codificador de percepcion visual ViT-G/14 de 50 capas, mas un adaptador (`vision_adapter`) y una proyeccion (`vision_projection`) que conectan la representacion visual con el espacio del decodificador. El vocabulario del tokenizador es de 202.048 entradas. La cuantizacion afecta a las 416 capas lineales del decodificador de texto (`q/k/v/o_proj`, `self_attn.gate_proj` y `mlp.{gate,up,down}_proj` en 52 capas), que se almacenan en NF4 con metadatos en F32 y computo en BF16. Se mantienen en BF16 completo el codificador visual, `embed_tokens`, `lm_head` y todas las RMSNorm, con el objetivo declarado de preservar la fidelidad multimodal y de los logits.

El proceso de cuantizacion se realizo con bitsandbytes 0.51.0 y transformers 5.27.1 sobre una NVIDIA A100-SXM4-80GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona un parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`, lo que indica soporte de un modo de razonamiento configurable, pero no se detalla su mecanismo de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento multi-paso con esfuerzo configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo: la verificacion incluye una implementacion correcta de comprobacion de parentesis balanceados en Python.
- Matematicas: la verificacion incluye una multiplicacion de varios pasos (`347 × 28`) con derivacion exacta.
- Comprension de imagenes (image-text-to-text): la verificacion describe correctamente una imagen sintetica con mitades roja y azul y un circulo amarillo centrado.
- Capacidad multimodal de imagen y video segun la model card del cuantizador (menciona inferencia image/video).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas.
- Multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat y el parametro `reasoning_effort`, ajustando el nivel de razonamiento segun la complejidad de la consulta.
- Asistente de analisis de imagenes en produccion: al mantener el codificador visual en BF16, permite describir y responder preguntas sobre imagenes en un despliegue con 22,21 GB de pesos, adecuado para GPUs de 24-40 GB.
- Generacion de codigo en pipelines de desarrollo: la verificacion de Python y el soporte de `reasoning_effort="high"` lo hacen util para tareas de sintesis y revision de codigo, aunque sin tool calling documentado.
- Resolucion de problemas matematicos paso a paso: el modo de razonamiento configurable permite obtener derivaciones intermedias, util en tutoria o generacion de explicaciones.
- Ajuste fino con QLoRA: al ser un checkpoint pre-cuantizado en NF4 con transformers y bitsandbytes, permite iniciar fine-tuning sobre el modelo sin descargar los 59,55 GB en BF16.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes FP8, AWQ y MXFP4 con metricas de perplejidad y KL, por lo que sirve como referencia para elegir el formato de cuantizacion segun el compromiso entre memoria y fidelidad.
- Despliegue en entornos con memoria limitada: con 22,21 GB de pesos, es viable en una RTX 4090 de 24 GB para inferencia en BF16 con cuantizacion NF4, o en GPUs profesionales A100/H100 con margen amplio.

## Benchmarks y rendimiento

Verificacion exacta frente al modelo BF16 en conjuntos de evaluacion disjuntos (WikiText-2 test: 15.345 tokens; Code+Math: 8.184 tokens de `openai/gsm8k` test y `mbpp` sanitized test):

| Modelo / Variante | Tamano de pesos | WikiText-2 PPL | WikiText-2 KL ↓ | WikiText-2 Top-1 ↑ | Code+Math PPL | Code+Math KL ↓ | Code+Math Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 59,55 GB | 8,5855 | 0,00000 | 100,00 % | 6,8474 | 0,00000 | 100,00 % |
| `Firworks/Muse-Glimmer-1.5-30B-fp8` (FP8_BLOCK W8A8) | 34,39 GB | 8,6161 | 0,00625 | 96,61 % | 6,6979 | 0,09607 | 95,34 % |
| `Firworks/Muse-Glimmer-1.5-30B-bnb-4bit` (NF4) | 22,21 GB | 8,8926 | 0,04434 | 91,83 % | 6,8088 | 0,22312 | 90,27 % |
| `Firworks/Muse-Glimmer-1.5-30B-awq` (AWQ W4A16) | 22,20 GB | 8,9124 | 0,05399 | 90,29 % | 6,4685 | 0,26064 | 90,53 % |
| `Firworks/Muse-Glimmer-1.5-30B-mxfp4` (MXFP4A16) | 22,59 GB | 8,8962 | 0,06060 | 90,04 % | 7,1020 | 0,32226 | 88,03 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de fidelidad de cuantizacion, no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 22,21 GB (20,68 GiB) en 5 shards safetensors; hay que anadir la memoria de activaciones, cache KV y el overhead de bitsandbytes, no cuantificado en la informacion disponible.
- GPU recomendadas: el autor indica compatibilidad con cualquier GPU CUDA soportada por bitsandbytes (Turing, Ampere, Ada, Hopper y Blackwell). La cuantizacion se genero en una NVIDIA A100-SXM4-80GB.
- GPU de consumo: con 22,21 GB de pesos, el margen en una RTX 4090 de 24 GB es muy ajustado y depende del contexto y de las activaciones; no se confirma en la informacion que quepa con holgura.
- Opciones de despliegue: transformers >= 5.15 (verificado con 5.27.1) y bitsandbytes >= 0.45 (verificado con 0.51.0), cargando con `AutoModelForImageTextToText.from_pretrained(..., dtype=torch.bfloat16, device_map="auto")`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

La comparativa mas directa disponible es entre las propias variantes de cuantizacion del mismo modelo base, con los datos de la tabla de benchmarks:

| Variante | Formato | Tamano | WikiText-2 PPL | WikiText-2 Top-1 | Code+Math PPL | Code+Math Top-1 | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| BF16 (base) | BF16 | 59,55 GB | 8,5855 | 100,00 % | 6,8474 | 100,00 % | Apache 2.0 |
| fp8 | FP8_BLOCK W8A8 | 34,39 GB | 8,6161 | 96,61 % | 6,6979 | 95,34 % | Apache 2.0 |
| bnb-4bit | NF4 | 22,21 GB | 8,8926 | 91,83 % | 6,8088 | 90,27 % | Apache 2.0 |
| awq | AWQ W4A16 | 22,20 GB | 8,9124 | 90,29 % | 6,4685 | 90,53 % | Apache 2.0 |
| mxfp4 | MXFP4A16 | 22,59 GB | 8,8962 | 90,04 % | 7,1020 | 88,03 % | Apache 2.0 |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card remite a la del modelo original para detalles de seguridad.
- Riesgo de alucinacion: no cuantificado; la verificacion incluye una prueba factual (respuesta exacta "Tokyo") pero no una evaluacion de alucinacion a escala.
- Limitaciones de idioma: solo se declara ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso de licencia habituales; el autor remite a la model card original para los detalles de la licencia.
- La cuantizacion NF4 introduce una degradacion medible frente a BF16: acuerdo top-1 del 91,83 % en WikiText-2 y del 90,27 % en Code+Math, con KL de 0,04434 y 0,22312 respectivamente. Para tareas sensibles a la precision conviene evaluar la variante FP8 o el modelo BF16.
- El recuento de parametros no esta verificado; el tamano de 30B proviene del nombre del modelo y no debe usarse para inferir VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (19 de diciembre de 2026), por lo que no hay validacion comunitaria extensa.
- El codificador visual, `embed_tokens`, `lm_head` y las RMSNorm permanecen en BF16, de modo que la carga requiere computo en BF16 y GPU CUDA compatible con bitsandbytes; no hay soporte documentado para CPU.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-bnb-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante FP8: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-fp8
- Variante AWQ: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-awq
- Variante MXFP4: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-mxfp4
