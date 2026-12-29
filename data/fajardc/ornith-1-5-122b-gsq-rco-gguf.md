# fajardc/Ornith-1.5-122B-GSQ-RCO-GGUF

## Resumen

Ornith-1.5-122B-GSQ-RCO-GGUF es una cuantización comunitaria en formato GGUF del modelo ornith-ai/Ornith-1.5-122B, un modelo de mezcla de expertos (MoE) de 122.111.526.912 parámetros construido sobre la arquitectura Qwen3.5-122B-A10B (identificador `qwen35moe`), con unos 10.000 millones de parámetros activos por token. La publicación la firma el usuario fajardc y no constituye una versión oficial ni del equipo Ornith ni de Qwen; aplica métodos publicados por el DAS Lab del IST Austria (GSQ y RCO).

El interés de esta ficha reside en la técnica de cuantización: el archivo ocupa 53,45 GB (49,78 GiB) con una media de 3,502 bits por peso, combinando tipos heterogéneos por tensor (de IQ2_XS a Q4_K en los expertos enrutados) y Q6_K en todos los tensores cuantizados fuera de los expertos. Frente al modelo BF16, el autor reporta una divergencia KL media de 0,1177 en WikiText-2, 0,0488 en código C++ y 0,0561 en instrucciones de Open-Platypus, con tasas de coincidencia en el top-1 superiores al 87 %.

El modelo soporta una ventana de contexto de 262.144 tokens y está pensado para ejecución local con llama.cpp. Esta cuantización contiene únicamente el modelo de lenguaje: no incluye el codificador de visión ni la cabeza MTP del modelo original, que deben añadirse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (MoE sobre Qwen3.5-122B-A10B): 48 capas (36 Gated DeltaNet + 12 atención completa), 256 expertos, 8 activos + 1 compartido |
| Parametros totales | 122.111.526.912 (122,1 B) según metadatos del Hub |
| Parametros activos | ~10 B por token (de la nomenclatura A10B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mezcla heterogénea por tensor: IQ2_XS a Q4_K en expertos enrutados y Q6_K en el resto de tensores cuantizados; presupuesto global de 3,502 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos fragmentos: 26,79 GB + 26,66 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 48 capas, de las cuales 36 son bloques Gated DeltaNet y 12 son de atención completa. Cada capa enruta tokens hacia 256 expertos, activando 8 expertos enrutados más 1 compartido, lo que da lugar a unos 10.000 millones de parámetros activos sobre un total de 122.111.526.912.

La cuantización no sigue un esquema uniforme. Para cada tensor se refinan los códigos enteros con GSQ (Gumbel-Softmax Quantization) frente a las entradas reales que ese tensor observa, evaluando todos los tipos candidatos; a continuación RCO (Riemannian Constrained Optimization) elige un tipo por tensor bajo un presupuesto de tamaño exacto, minimizando la divergencia KL de la salida global respecto al modelo BF16. El presupuesto coincide con el que ISTA emplea en sus publicaciones IQ3_S: 3,50 bits por peso sobre el archivo completo. Además, desde la revisión del 11 de noviembre de 2026, todos los tensores cuantizados fuera de los expertos enrutados (proyecciones de atención y DeltaNet, expertos compartidos, embeddings y cabeza, un 5 % de los pesos) se fijan en Q6_K para que RCO concentre el presupuesto en los expertos; las matrices hessianas provienen del doble de tokens de calibración y se aplicó un ajuste extremo a extremo de escalas de bloque, normas y routers contra el modelo BF16.

## Capacidades

- Generación de texto conversacional y procesamiento de instrucciones (etiqueta de pipeline `conversational`).
- Razonamiento y código: hay mediciones específicas de fidelidad de cuantización sobre código fuente C++ y sobre instrucciones de Open-Platypus.
- Multilingüismo: no disponible (no se declaran idiomas soportados).
- Entrada de imagen: el modelo base la soporta, pero esta cuantización no incluye el proyector de visión; requiere cargar un `mmproj` GGUF aparte (por ejemplo, el de bartowski para Ornith-1.5-122B).
- Decodificación especulativa: el modelo base dispone de cabeza MTP, ausente en este archivo; puede exportarse con `convert_hf_to_gguf.py --mtp` y pasarse a `llama-server` con `-md`.
- Tool calling y agentes multi-paso: no disponible como capacidad documentada de forma explícita en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE de 122 B en escritorio: con 49,78 GiB de archivo, el modelo cabe en un equipo de gama alta con GPU de 24 GB más memoria del sistema, escenario exacto en el que el autor construyó la cuantización (Ryzen 9 5900X, 64 GB de RAM, RTX 3090 y RTX 3070 Ti).
- Asistencia de código con contexto largo: los 262.144 tokens de ventana permiten cargar repositorios o ficheros fuente completos y la degradación medida frente a BF16 en C++ es la más baja de las tres (KLD 0,0488, 94,62 % de coincidencia top-1).
- Procesamiento de documentos extensos: resumen y extracción sobre textos largos aprovechando la ventana máxima, siempre teniendo en cuenta que no se declaran idiomas soportados.
- Servicio de chat con `llama-server`: el repositorio es compatible con endpoints de Hugging Face (`endpoints_compatible`) y la arquitectura `qwen35moe` está soportada por llama.cpp.
- Comparación y estudio de métodos de cuantización: sirve de referencia reproducible para investigar el efecto de GSQ y RCO por tensor frente a cuantizaciones uniformes IQ3_S.
- Despliegue con visión añadiendo el `mmproj` de bartowski: amplía el caso de uso a descripción de imágenes y consultas sobre capturas o diagramas, aunque el LLaVA-style projector no forma parte de esta publicación.
- Decodificación especulativa experimental: exportando la cabeza MTP a un GGUF Q8_0 y cargándola con `-md`, se reduce la latencia en hardware con memoria disponible.

## Benchmarks y rendimiento

No se publican benchmarks de evaluación tipo MMLU, HumanEval o GSM8K en la información disponible. El autor reporta únicamente métricas de fidelidad de cuantización frente al GGUF BF16 del mismo modelo (100 fragmentos de 512 tokens por dominio, dominios excluidos de calibración y ajuste):

| Dominio | KLD medio | Coincidencia top-1 | Ratio de PPL vs BF16 |
|---|---|---|---|
| WikiText-2 test (prosa enciclopédica) | 0,1177 | 87,03 % | 0,938 |
| Código fuente C++ (llama.cpp) | 0,0488 | 94,62 % | 0,985 |
| Open-Platypus, filas reservadas (instrucciones) | 0,0561 | 94,28 % | 0,964 |

En la primera versión (revisión `3e3ca36fc174af27dd9321572004d319cc654ad7`) los valores eran 0,1291, 0,0554 y 0,0703 respectivamente, es decir, una mejora del −8,8 %, −12,0 % y −20,2 % en la reconstrucción. El autor advierte que el ratio de PPL inferior a 1 no implica un archivo mejor que BF16: la tuning extremo a extremo asigna en media algo menos de probabilidad al token correcto (1,2, 0,3 y 0,6 puntos menos en los tres dominios), pero más donde BF16 da poca probabilidad. La métrica válida de cercanía a BF16 es la KLD.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 53,45 GB (49,78 GiB) en dos fragmentos; en inferencia híbrida o parcialmente offloaded parte de los pesos reside en memoria del sistema, por lo que se recomienda al menos 64 GB de RAM más VRAM de GPU en un sistema de consumo alto.
- GPU recomendadas: el autor validó con RTX 3090 y RTX 3070 Ti; en entornos profesionales son razonables A100 80 GB, H100 80 GB o configuraciones multi-GPU de 2×24 GB para colocar el modelo completo en VRAM.
- Cabe en GPU de consumo: parcialmente, con offloading a RAM; no cabe completo en una sola RTX 4090 (24 GB) ni en la RTX 3090, dado el tamaño de ~50 GiB.
- Opciones de despliegue: llama.cpp y `llama-server` (nativos); Ollama puede cargar GGUF; vLLM y TGI no documentados para esta cuantización.
- Latencia y throughput: no disponibles; se espera impacto positivo si se añade la cabeza MTP para decodificación especulativa (Q8_0 como borrador), pero no hay números publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-GSQ-RCO-GGUF (esta ficha) | 122,1 B totales, ~10 B activos | 262.144 | GGUF, 53,45 GB, 3,502 bpw | MIT | Cuantización personal con GSQ + RCO; sin visión ni MTP integrados |
| Ornith-1.5-122B (modelo base) | 122,1 B totales, ~10 B activos | 262.144 | BF16 safetensors (no disponible tamaño exacto) | MIT | Incluye codificador de visión y cabeza MTP |
| Ornith-1.5-122B-GGUF (bartowski) | 122,1 B totales, ~10 B activos | 262.144 | GGUF + `mmproj` bf16 | MIT | Cuantizaciones estándar; el proyector de visión es compatible con esta publicación |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | no disponible | GGUF IQ3_S con 3,50 bpw | no disponible | Referencia metodológica del procedimiento GSQ-RCO seguido aquí |

## Limitaciones y advertencias

- No es una publicación oficial: la cuantización la realizó una persona en un escritorio doméstico; no está respaldada por el equipo Ornith, el del modelo Qwen ni el IST Austria.
- Ausencia de visión en este archivo: sin un `mmproj` cargado aparte no se pueden pasar imágenes, pese a la etiqueta `image-text-to-text` del pipeline.
- Ausencia de MTP: no lleva la cabeza de decodificación especulativa; hay que exportarla del checkpoint original si se quiere usar.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican por herencia del modelo base BF16.
- Idiomas: no se declaran; la evaluación de cuantización cubre dominios en inglés, por lo que el comportamiento multilingüe no está verificado.
- Contexto: 262.144 tokens declarados para el modelo base; no se han publicado mediciones específicas de este GGUF a esa longitud.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar autor y métodos (GSQ/RCO) correctamente.
- Cifras de rendimiento: las métricas publicadas son divergencias KL y ratio de PPL, no benchmarks de tarea; no existe evidencia empírica de calidad en tareas concretas (código, matemáticas, QA) para este archivo.

## Enlaces

- Hugging Face: https://huggingface.co/fajardc/Ornith-1.5-122B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Referencia GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Proyector de visión sugerido (bartowski): https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Papers referenciados en tags: arxiv:2405.14852, arxiv:2604.18556, arxiv:2605.00649
