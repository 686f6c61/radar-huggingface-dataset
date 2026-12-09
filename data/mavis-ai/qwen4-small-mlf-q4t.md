# mavis-ai/Qwen4-Small-MLF-Q4T

## Resumen

Qwen4-Small-MLF-Q4T es una variante preparada (no publicada ni soportada oficialmente) del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario mavis-ai bajo el formato QELVARI. Se trata de una cuantizacion de 4 bits del modelo base con un LoRA multilingue fusionado en la cabeza de salida (lm_head) a una fuerza de 0.6. El modelo base es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el safetensors del repositorio declara 14.186.551.187 parametros totales.

La relevancia de esta ficha es limitada: el autor indica explicitamente que es una "variante preparada, no publicada, no soportada", sin verificacion de carga ni generacion en su motor. No obstante, el empaquetado documenta con detalle el proceso de fusion del adaptador, la cuantizacion del head y la dependencia de una tabla NGram externa, lo que la convierte en un caso de estudio interesante sobre tecnicas de merge de LoRA y cuantizacion por partes.

El pack requiere obligatoriamente un repositorio NGram adyacente (Qwen4-35B-A3B-NGram-Q8 o Qwen4-35B-A3B-NGram) para funcionar, ya que no incluye tabla n-gram propia. La licencia del modelo base es Apache-2.0, aunque la licencia del pack en si no esta declarada en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP drafter y ProposalHead |
| Parametros totales | 14.186.551.187 (segun safetensors del repo); el modelo base Qwen4-35B-A3B declara 35B totales |
| Parametros activos | Aproximadamente 3B (segun el nombre A3B del modelo base); no confirmado en la informacion del pack |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Q4T); matrices no-expertas affine Q8/group64; expertos enrutados EXL3 trellis K4.0; head en affine 8-bit g64 |
| Idiomas soportados | no disponible (el LoRA fusionado se denomina "Multilingual Fix") |
| Licencia | no declarada en el repo; el modelo base es Apache-2.0 y el LoRA es Apache-2.0 |
| Formato de pesos | safetensors (model-core-00001-of-00001.safetensors, drafts, peft) |
| Tamano del repo | 21,4 GB |
| Revision del modelo base | c06f0c19d9411aba77f8d5948f69ae825c7161cb |
| LoRA fusionado | LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (rank 37, alpha 37), fuerza 0.6 |
| Dependencia externa | Tabla NGram obligatoria (Qwen4-35B-A3B-NGram-Q8 o Qwen4-35B-A3B-NGram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El pack Q4T mantiene la estructura del base: matrices no-expertas en cuantizacion affine Q8 con grupos de 64, expertos enrutados en formato EXL3 trellis K4.0 (identicos byte a byte al pack base), y un head re-codificado en affine 8-bit g64. Incluye un MTP drafter (Qwen4-35B-A3B-Draft-Q8) reconstruido desde la actualizacion MTP del release del 12-07 y un ProposalHead reconstruido a partir del head fusionado.

La innovacion principal de este pack es la fusion del LoRA multilingue en el head de salida: W' = BF16 round-to-nearest-even de (W + 0.6 · B·A), con la suma en FP64 a partir de los valores BF16. La norma relativa de la edicion es ||0.6·B·A|| / ||W|| = 0.196, y el head de 8 bits preserva la edicion dentro del 3,64 % de ||0.6·B·A|| (error relativo MSE 2.900e-05 frente a W', frente al 2.628e-05 del head base frente a W). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking, con configuraciones de muestreo diferenciadas (thinking: temperature 1.0, top_p 0.85, top_k 20; non-thinking: temperature 0.7, top_p 0.80, top_k 20, presence_penalty 1.5).
- Capacidades multilingues mejoradas mediante el LoRA "Multilingual Fix" fusionado en el head, aunque no se detallan los idiomas cubiertos.
- Decodificacion especulativa mediante MTP drafter y ProposalHead, que acelera la generacion al proponer tokens candidatos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking con parametros de muestreo propios, aplicado por el motor cuando la peticion no especifica valores.

## Casos de uso

- Despliegue de inferencia en hardware con VRAM limitada: la cuantizacion 4-bit con expertos en trellis K4.0 y matrices no-expertas en Q8 permite cargar un MoE de 35B en GPUs de gama alta consumer, aunque el tamano del repo (21,4 GB) exige al menos 24 GB de VRAM.
- Generacion de texto multilingue: el LoRA Multilingual Fix fusionado en el head busca corregir deficiencias del modelo base en idiomas distintos del ingles, adecuado para aplicaciones de traduccion o atencion al cliente multilingue.
- Razonamiento con modo thinking: util en tareas que requieren cadenas de razonamiento largas (matematicas, analisis logico), con parametros de muestreo ajustados para exploracion (temperature 1.0, top_p 0.85).
- Generacion rapida con decodificacion especulativa: el MTP drafter y el ProposalHead permiten acelerar la inferencia en produccion, adecuado para chatbots de baja latencia.
- Investigacion sobre fusion de LoRA: el pack documenta con precision el proceso de merge (fuerza 0.6, suma en FP64, cuantizacion posterior), util como referencia para experimentos de adaptacion de modelos.
- Evaluacion de tecnicas de cuantizacion mixta: la combinacion de affine Q8, EXL3 trellis y head 8-bit g64 sirve para estudiar el impacto de distintas estrategias de cuantizacion en la calidad final.
- Prototipado de sistemas con tablas NGram externas: la dependencia de un repositorio NGram adyacente permite experimentar con decodificacion asistida por n-gramas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se midieron KLD y velocidad con NGram-Q8, pero no proporciona los valores numericos. Tampoco se verifico la carga, la generacion, la tasa de acierto del drafter ni el recuento de fugas en el motor del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 24 GB para cargar el repo de 21,4 GB en cuantizacion 4-bit, mas el espacio necesario para la tabla NGram externa y el contexto.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), RTX 4090 (24 GB, al limite), RTX 3090 (24 GB, al limite). Para mayor comodidad, GPUs con 48 GB o mas.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 3090 con 24 GB, aunque el margen es ajustado y depende de la longitud de contexto y de la tabla NGram.
- Opciones de despliegue: el pack esta disenado para un motor propietario QELVARI (no se especifica cual); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. El formato EXL3 trellis y la dependencia de ProposalHead y NGram sugieren un runtime especifico.
- Latencia y throughput estimados: no disponibles; la model card indica que se midio velocidad con NGram-Q8 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-Small-MLF-Q4T (este pack) | 14,19B (safetensors); base 35B | ~3B (base) | no disponible | 4-bit (Q4T) | no declarada (base Apache-2.0) | Hugging Face, no soportado |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | BF16 original | Apache-2.0 | Hugging Face, oficial |
| Qwen4-35B-A3B-Q4T-N8c-E8c (pack base) | 35B | ~3B | no disponible | 4-bit (Q4T) | Apache-2.0 (base) | Pack QELVARI, no publicado |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (adaptador) | - | - | - | LoRA rank 37 | Apache-2.0 | Hugging Face (LPFchan) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de otros desarrolladores con caracteristicas equivalentes en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo no publicado ni soportado: el autor indica explicitamente "PREPARED VARIANT - not published, not a supported model". No debe usarse en produccion sin validacion propia.
- Sin verificacion: no se ha comprobado la carga, la generacion, la tasa de acierto del drafter ni el recuento de fugas en el motor del autor.
- Dependencia obligatoria de tabla NGram externa: el pack no incluye tabla n-gram; requiere colocar Qwen4-35B-A3B-NGram-Q8 o Qwen4-35B-A3B-NGram en el directorio padre. Sin ella, el modelo no funciona segun el diseno.
- Licencia no declarada en Hugging Face: aunque el modelo base y el LoRA son Apache-2.0, el pack en si no especifica licencia, lo que genera incertidumbre para uso comercial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el LoRA multilingue sugiere mejoras en idiomas, pero no se detallan cuales ni con que calidad.
- Compatibilidad limitada: el formato EXL3 trellis, el ProposalHead y la dependencia NGram sugieren un runtime especifico (QELVARI), no compatible con herramientas estandar como llama.cpp o vLLM.
- Parametros totales discrepantes: el safetensors declara 14,19B parametros, mientras que el nombre del modelo base indica 35B; esta discrepancia no se explica en la model card y debe tenerse en cuenta al planificar el hardware.
- Identidad del pack: el nombre de la carpeta no es su identidad; el pack ID es qwen38FlashNext/Qwen4-Small-MLF/Q4T/r9. Un K/V almacenado del pack base no es leido por este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (commit b34eb577a3a488f593a992c8f7a2f82cbf940a67)
- Actualizacion MTP del base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8)
