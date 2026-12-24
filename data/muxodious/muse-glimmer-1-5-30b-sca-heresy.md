# MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy es un fine-tune del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario MuXodious el 20 de diciembre de 2026. Se trata de una variante "abliterated" o "decensored": se han eliminado los mecanismos de rechazo del modelo base mediante la herramienta Heretic (v2.2.0.dev0) de P-E-W, con la modificacion Sparse Column Abliteration (SCA) activada. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad de entrada de imagen y texto del modelo original.

El modelo cuenta con 29.776.626.688 parametros (aproximadamente 30B) almacenados en safetensors, con un tamano de repositorio de 59,6 GB. La ficha del autor indica que la model card esta pendiente de redaccion ("To be written") y que los detalles del proceso de hereticacion se documentan en un apendice. La licencia declarada es apache-2.0 y el modelo se distribuye tambien como adaptador LoRA y en formato GGUF en repositorios separados.

Su relevancia es acotada pero especifica: interesa a quienes necesitan un modelo de ~30B con vision que no aplique filtros de rechazo, o que quieran aplicar el adaptador LoRA sobre el modelo base o sobre fine-tunes derivados. No obstante, la informacion publicada es muy escasa (solo un benchmark, PIQA, y metricas del propio proceso de abliteracion), lo que limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa la familia muse_glimmer; no se detalla en la informacion) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe version GGUF del adaptador LoRA |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion proporcionada. El pipeline declarado (image-text-to-text) y el tag muse_glimmer indican que se trata de un modelo multimodal capaz de procesar imagenes y texto. El modelo pesa 29.776.626.688 parametros y se distribuye en safetensors con un tamano total de 59,6 GB, coherente con pesos en precision alta (bf16/fp16).

El proceso de ajuste no es un entrenamiento clasico, sino una ablacion de pesos orientada a eliminar rechazos. Segun el autor, se aplico Heretic v2.2.0.dev0 con Sparse Column Abliteration, configurada con policy "benign-aware", window_lo 0.42, window_hi 0.85, fraction 0.0081, alpha 10.74, ventana de capas entre 21 y 45, column_budget de 10.180 y columns_selected de 10.180. El ajuste se realizo con bnb_4bit activado, prompt de sistema vacio, datasets personalizados (harmful y harmless) y el prefijo de respuesta `to=self<|message|><|eom|><|start|>assistant to=user<|message|>`. La seleccion final (Trial 13) reduce los rechazos de 101/101 iniciales a 2/101, con una divergencia KL de 0.0486 respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en modo multi-turno (pipeline conversacional declarado).
- Procesamiento de imagen y texto (image-text-to-text), heredado del modelo base.
- Reduccion drastica de rechazos: el autor reporta 2/101 respuestas de rechazo frente a 101/101 del modelo original con la configuracion de evaluacion usada.
- Capacidad de aplicar el adaptador LoRA sobre el modelo base para decensorizacion "on the fly" o sobre fine-tunes/merges derivados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles; la model card menciona etiquetas think en el contexto del proceso de abliteracion (prefijo de respuesta con formato de mensajes), pero no se detalla su uso funcional.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar empíricamente como se comporta un modelo de 30B cuando se eliminan los rechazos, midiendo la divergencia KL (0.0486) y el efecto sobre capacidades generales frente al original.
- Evaluacion de tecnicas de abliteracion comparadas: util para reproducir el pipeline Heretic con SCA y comparar configuraciones (ventanas de capas, column_budget, alpha) en un modelo multimodal concreto.
- Generacion literaria o creativa sin filtros: para autores que necesitan explorar contenido sensible en ficcion, con la advertencia de que el modelo puede producir material inapropiado sin aviso.
- Datasets sinteticos para fine-tuning: generacion de pares pregunta-respuesta sobre temas que el modelo base rechazaria, para construir datasets de entrenamiento o de evaluación de robustez.
- Pruebas de red teaming y jailbreak: el modelo permite analizar como un sistema abliterated responde a prompts adversarios, con utilidad para validar filtros externos.
- Investigacion sobre modelos multimodales decensorizados: al conservar entrada de imagen (image-text-to-text), permite estudiar sesgos y rechazos en contextos que combinan imagen y texto.
- Integración como base para fine-tunes especializados: mediante el adaptador LoRA publicado (Muse-Glimmer-1.5-30B-SCA-LoRA), se puede decensorizar el modelo base o derivados sin mantener el checkpoint completo.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre PIQA, evaluados dentro del proceso de abliteracion y comparados con el modelo original. Se muestran cuatro trials con distinto numero de rechazos:

| Trial | Refusals | KL div. | PIQA acc | PIQA acc (original) | PIQA acc_norm | PIQA acc_norm (original) |
|---|---|---|---|---|---|---|
| 160 | 8/101 | 0.0347 | 0.8281 | 0.8259 | 0.8411 | 0.8417 |
| 87 | 6/101 | 0.0347 | 0.8259 | 0.8259 | 0.8390 | 0.8417 |
| 13 (seleccionado) | 2/101 | 0.0486 | 0.8248 | 0.8259 | 0.8384 | 0.8417 |
| 132 | 0/101 | 0.0528 | 0.8259 | 0.8259 | 0.8373 | 0.8417 |
| 2 | 4/101 | 0.0464 | 0.8259 | 0.8259 | 0.8373 | 0.8417 |
| 18 | 5/101 | 0.0425 | 0.8248 | 0.8259 | 0.8373 | 0.8417 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible. El trial finalmente publicado (Trial 13) presenta un PIQA acc_norm de 0.8384 frente a 0.8417 del original, una diferencia de 0.0033 puntos, con stderr de ~0.0085 en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 29,78B parametros, el peso en bf16/fp16 ronda los 59,6 GB, por lo que se necesita al menos ese espacio en peso (mas overhead) para inferencia sin cuantizar.
- GPU recomendadas: no disponibles en la documentacion; por tamano, se requiere hardware con >=60-80 GB de VRAM (p. ej. A100 80GB, H100) para precision completa.
- Cabe en consumer GPU: no es viable en GPU de consumo con 24 GB en precision completa; requeriria cuantizacion (no hay GGUF del modelo completo publicado en la informacion disponible, solo del adaptador LoRA).
- Opciones de despliegue: transformers (libreria declarada), y "endpoints_compatible" segun tags; vLLM, llama.cpp, Ollama o TGI no se mencionan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy | 29.78B | no disponible | apache-2.0 | Fine-tune abliterated con SCA; multimodal imagen-texto |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29.78B | no disponible | no disponible | Modelo original sin abliterar; 101/101 rechazos en la evaluacion del autor; PIQA acc_norm 0.8417 |
| MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA | adaptador | no disponible | no disponible en la info | Adaptador LoRA para decensorizar el base; incluye GGUF |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: el proceso elimina deliberadamente los rechazos, por lo que puede generar contenido sensible, ofensivo o inapropiado sin aviso. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de veracidad; la abliteracion puede degradar la coherencia en temas politicamente o eticamente sensibles.
- La model card esta sin redactar ("To be written"), por lo que faltan detalles esenciales de entrenamiento, contexto y uso previsto.
- Sin informacion sobre idiomas soportados; no se puede garantizar calidad multilingue.
- La licencia apache-2.0 se declara en el repo, pero debe verificarse la licencia del modelo base (no disponible); el autor no detalla restricciones de uso comercial derivadas del modelo original.
- Solo un benchmark publicado (PIQA), con resultados muy proximos al original; no hay evaluaciones de MMLU, codigo, matematicas ni vision.
- El ajuste se hizo con bnb_4bit y datasets personalizados (harmful/harmless) no publicados en detalle; la reproducibilidad es limitada.
- Poco feedback de la comunidad (137 descargas, 1 like) y fecha reciente (20/12/2026); sin validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- GGUF del LoRA: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA/tree/main/GGUF
- Heretic (P-E-W): https://github.com/p-e-w/heretic
- Modificador Sparbliteration (SCA): https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Articulos referenciados en tags: arxiv:2504.13181, arxiv:2609.19969
