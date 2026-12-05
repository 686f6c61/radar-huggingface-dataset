# alcrid/qwen3-1.7b-kd-qwen3-8b-4k

## Resumen

alcrid/qwen3-1.7b-kd-qwen3-8b-4k es un modelo derivado de Qwen/Qwen3-1.7B, desarrollado por el usuario alcrid dentro del proyecto ZPJA, concebido especificamente como drafter para decodificacion especulativa de Qwen3-8B. No es un modelo de proposito general, sino un componente de infraestructura de inferencia: se ha destilado por logits (forward KL sobre la distribucion top-20 del profesor) para que sus predicciones coincidan con las del modelo grande y maximizar la tasa de aceptacion en muestreo especulativo.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros reales en safetensors (3,5 GB en fp16/bf16) y una ventana de contexto que hereda del modelo base. El ajuste se realizo sobre 4000 prompts de entrenamiento del profesor, en 2 epocas, con un coste de 13 minutos en una unica A100 de 40 GB, lo que da una idea de la escala modesta del experimento.

Su relevancia es acotada pero concreta: en la evaluacion de Spec-Bench (60 prompts, k=4, 128 tokens nuevos) mejora ligeramente al Qwen3-1.7B original como drafter, con una aceptacion de 0,605 frente a 0,588 en modo greedy y 3,37 tokens por paso frente a 3,31. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible; el entrenamiento incluye traduccion checo-ingles y prompts en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso, y se somete a un ajuste completo (full fine-tune) de 2 epocas con tasa de aprendizaje 1e-05, schedule coseno con 0,05 de warmup, AdamW con betas (0,9, 0,95), batch de 32 secuencias, pesos maestros en fp32 con autocast bf16. El entrenamiento completo tarda 13 minutos en una A100 de 40 GB.

Los datos son los primeros 4000 prompts de entrenamiento de zpja-kd-qwen3-8b-teacher, una mezcla estilo Spec-Bench que cubre chat y codigo, traduccion checo-ingles, resumen CNN/DM, QA de Natural Questions, matematicas GSM8K y RAG sobre NQ, disjunta de Spec-Bench. Las completaciones del profesor se muestrearon con temperatura 1 y un maximo de 512 tokens, con el modo thinking desactivado. La perdida es una KL forward contra la distribucion top-20 del profesor (renormalizada) con T=1,0 y peso de etiquetas duras alpha=0,0. La innovacion tecnica es precisamente esa: alinear la distribucion del drafter con la del profesor para elevar la aceptacion en muestreo especulativo, no para mejorar capacidades generativas propias.

## Capacidades

- Generacion de texto como drafter en decodificacion especulativa: propone tokens que el modelo verificador (Qwen3-8B) acepta o rechaza.
- Alta concordancia de distribucion con Qwen3-8B en las categorias entrenadas: chat, traduccion, resumen, QA, matematicas y RAG.
- Rendimiento destacado en aceptacion para matematicas y razonamiento (alpha 0,929, top1 0,932 en la evaluacion interna de 700 prompts).
- Traduccion checo-ingles dentro del dominio de entrenamiento.
- Resumen de documentos estilo CNN/DM.
- QA extractiva y generativa sobre Natural Questions.
- RAG sobre contexto recuperado de NQ.
- Generacion de codigo dentro de la mezcla de chat/codigo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking (este ultimo se desactiva explicitamente durante el entrenamiento).
- Capacidades multilingues: no documentadas mas alla del par checo-ingles del dataset.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B: usar este modelo como drafter en un esquema de decodificacion especulativa, de modo que el 8B verifique varios tokens propuestos por paso y reduzca el numero de pasos de decodificacion. Es su proposito principal y el unico documentado.
- Servicio de chat de baja latencia: desplegar el par drafter + verificador en vLLM (que soporta decodificacion especulativa) para reducir el tiempo por token en produccion, aprovechando la aceptacion de 0,788 en mt_bench.
- Traduccion automatica checo-ingles en pipelines internos: el modelo muestra una aceptacion de 0,813 en la categoria de traduccion, por lo que el par es adecuado para tareas de traduccion con el verificador como salida final.
- Resumen de noticias y documentos: con aceptacion de 0,754 en resumen, util para resumir articulos CNN/DM o documentos similares con latencia reducida.
- QA sobre corpus y RAG: aceptacion de 0,745 en QA y 0,785 en RAG, adecuado para asistentes documentales donde el verificador aporta la respuesta final y el drafter acelera.
- Razonamiento matematico y resolucion de problemas GSM8K: la categoria con mayor aceptacion (0,929), idonea para asistentes de matematicas paso a paso con latencia ajustada.
- Generacion de codigo asistida: dentro de la mezcla chat/codigo del entrenamiento, puede acelerar autocompletado o generacion de fragmentos con Qwen3-8B como verificador.
- Investigacion en decodificacion especulativa: base reproducible (13 minutos de entrenamiento, datos y receta documentados) para estudiar el efecto de la destilacion por logits en la tasa de aceptacion.

## Benchmarks y rendimiento

Evaluacion interna de aceptacion sobre 700 prompts retenidos, frente a Qwen3-1.7B original (alpha = suma de min(p, q), top1 = aceptacion greedy):

| Categoria | alpha | top1 | alpha stock | top1 stock |
|---|---|---|---|---|
| mt_bench | 0,788 | 0,790 | 0,791 | 0,786 |
| translation | 0,813 | 0,837 | 0,820 | 0,821 |
| summarization | 0,754 | 0,769 | 0,757 | 0,754 |
| qa | 0,745 | 0,754 | 0,742 | 0,740 |
| math_reasoning | 0,929 | 0,932 | 0,921 | 0,923 |
| rag | 0,785 | 0,798 | 0,784 | 0,782 |
| overall | 0,805 | 0,812 | 0,804 | 0,802 |

Spec-Bench (60 prompts, k=4, 128 tokens nuevos, NVIDIA A100-SXM4-40GB):

| Estrategia | Aceptacion | Tokens/paso | Aceptacion stock | Tokens/paso stock |
|---|---|---|---|---|
| greedy | 0,605 | 3,37 | 0,588 | 3,31 |
| probabilistic | 0,590 | 3,32 | 0,585 | 3,29 |

Perdida de validacion KD y concordancia top-1 durante el entrenamiento:

| Paso | Perdida KD val | Concordancia top-1 val |
|---|---|---|
| 0 | 1,0575 | 0,8014 |
| 125 | 0,7370 | 0,8105 |
| 250 | 0,7430 | 0,8117 |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden aceptacion como drafter, no calidad generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16/fp16 (tamano del repo); en cuantizacion de 8 bits alrededor de 1,8 GB y en 4 bits alrededor de 1 GB, aunque no se publican artefactos GGUF.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el drafter; el verificador Qwen3-8B requiere aproximadamente 16 GB en bf16, por lo que el par completo cabe en una A100 40GB, H100 o en una RTX 4090 de 24 GB con cuantizacion.
- Cabe en GPU de consumo: si, el drafter por si solo en practicamente cualquier GPU moderna (RTX 3060 12 GB en adelante); el par completo en RTX 4090 con el verificador cuantizado.
- Opciones de despliegue: vLLM con decodificacion especulativa (soporte nativo de draft model), TGI, o llama.cpp/Ollama si se generan pesos GGUF (no publicados). El esquema requiere un runtime que soporte speculative decoding.
- Latencia y throughput: no se publican cifras absolutas de latencia; los datos de Spec-Bench indican 3,37 tokens por paso en greedy frente a 3,31 del stock, medidos en A100-SXM4-40GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alcrid/qwen3-1.7b-kd-qwen3-8b-4k | 1,72 B | no disponible | drafter de Qwen3-8B | Apache 2.0 | Hugging Face, 6 descargas |
| Qwen/Qwen3-1.7B (stock) | 1,72 B | no disponible | drafter generico / modelo pequeno | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-8B | 8 B | no disponible | verificador / modelo generalista | Apache 2.0 | Hugging Face |

Frente al Qwen3-1.7B stock, la version destilada mejora la aceptacion en Spec-Bench (0,605 frente a 0,588 en greedy) y la concordancia top-1 en la mayoria de categorias (0,812 frente a 0,802 global), con un coste de entrenamiento minimo. Frente a Qwen3-8B, el drafter es aproximadamente 4,6 veces menor en parametros, lo que justifica su uso como proponente de tokens. No se dispone de comparacion con otros drafters especificos de Qwen3 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para uso generativo autonomo; su valor esta en el par con Qwen3-8B como verificador.
- Las ganancias son marginales: la mejora en aceptacion global es de 0,805 frente a 0,804 del stock, y en Spec-Bench de 0,605 frente a 0,588; no debe esperarse una aceleracion dramatica.
- Entrenado sobre solo 4000 prompts y 2 epocas; el dominio cubierto es limitado (chat/codigo, traduccion checo-ingles, resumen, QA, matematicas, RAG) y puede degradarse fuera de el.
- El modo thinking se desactiva durante el entrenamiento; no se ha validado su comportamiento con razonamiento extendido.
- Riesgo de alucinacion: aunque el verificador filtra las propuestas, una mala aceptacion en dominios no vistos reduce la ventaja y puede aumentar el coste frente a decodificacion estandar.
- Sesgos: no documentados; al heredar de Qwen3-1.7B y entrenarse con datos del profesor, puede reproducir los sesgos de ambos.
- Idiomas: no se documenta cobertura multilingue amplia; el unico par no ingles documentado es checo-ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 6 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversion previa.
- La fecha de creacion indicada (2026-11-14) es la registrada en Hugging Face; verificar la vigencia del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alcrid/qwen3-1.7b-kd-qwen3-8b-4k
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor (referenciado en la model card): zpja-kd-qwen3-8b-teacher (no se proporciona URL directa)
- Spec-Bench (referenciado como benchmark de evaluacion): no se proporciona URL directa en la informacion disponible
- Proyecto ZPJA: no se proporciona URL en la informacion disponible
