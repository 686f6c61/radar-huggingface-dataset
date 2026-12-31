# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF

## Resumen

Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF es una cuantizacion comunitaria de 4 bits del modelo JetBrains/Mellum2-12B-A2.5B-Thinking, un modelo de arquitectura MoE orientada a generacion de codigo y razonamiento. La ha publicado el usuario kingjones777 y esta optimizada especificamente para GPUs AMD gfx1151, es decir, Ryzen AI MAX+ 395 (Strix Halo), mediante el formato ROCmFP4 y un fork de llama.cpp denominado ROCmFPX.

El archivo principal ocupa 6,4907 GiB con 4,59 bits por peso y alcanza 104,99 tokens por segundo en decodificacion sobre una caja con Ryzen AI MAX+ 395 y ROCm 7.2.4, un 6,9 % por encima de una cuantizacion Q4_K_M de referencia. La relevancia actual reside en que demuestra que los modelos MoE de 12.000 millones de parametros totales con 2.500 millones activos pueden ejecutarse a mas de 100 tok/s en hardware de consumo AMD con memoria unificada, aunque requiere compilar un runtime no estandar.

El modelo no es utilizable con llama.cpp de serie: la arquitectura mellum no esta fusionada en el repositorio principal y los tipos de tensor ROCmFP4 solo existen en el fork ROCmFPX. El autor ofrece tambien variantes de 8 bits. No se han publicado datos de perplexidad, calidad ni evaluaciones de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mellum (MoE, transformer; implementacion en fork llama.cpp, PR #23966) |
| Parametros totales | 12.149.923.072 (segun metadatos del Hub) |
| Parametros activos | 2.500 millones (indicado en el nombre del modelo: A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102, 4,59 bpw); Q8_0_ROCMFPX (ftype 111, 8,27 bpw); Q8_0_ROCMFPX_AGENT (ftype 115, 8,39 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp), tensores ROCmFP4/ROCmFPX propietarios del fork |

Detalle de precision del archivo principal: expertos y atencion en ROCmFP4 (4,5 bits con dos escalas por cada 32 pesos), capa de salida y embedding de entrada en Q6_K (6,56 bits), routers, normas y escalas en FP32. Total: 339 tensores. `tie_word_embeddings` es falso.

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones activos por token, etiquetado por el autor como arquitectura mellum. Esta arquitectura no esta integrada en llama.cpp upstream; existe una pull request abierta (numero 23966) y el autor del cuantizacion incluye el parche en el directorio `patches/` de su fork.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas del modelo original en la informacion proporcionada. Todos esos datos corresponderian a la model card del modelo base en JetBrains y no figuran aqui. El cuantizacion se genero a partir de un GGUF BF16 de 22,6 GiB, calificado por el autor como fuente sin perdida, y no como recuantizacion de una build de menor precision.

## Capacidades

- Generacion de texto y de codigo: el modelo esta orientado a code completion y generacion de codigo, segun las etiquetas del repositorio.
- Modo de razonamiento: el sufijo Thinking del nombre indica un modo de razonamiento con etiquetas think, aunque la model card no detalla su funcionamiento.
- Conversacion: etiqueta `conversational` y pipeline `text-generation`.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Tool calling, function calling y ejecucion de agentes: no disponible en la documentacion, y sin evaluacion en la model card.
- Vision y audio: no disponibles.
- MTP (multi-token prediction): el modelo no tiene cabecera MTP, segun indica el autor.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo, orientado a code completion y con solo 2.500 millones de parametros activos, puede servir un servidor local en una maquina con Ryzen AI MAX+ 395 y ofrecer completados a mas de 100 tok/s sin depender de la nube.
- Generacion de codigo en portatiles y mini-PC AMD: el archivo de 6,49 GiB cabe en la memoria unificada de 128 GB de Strix Halo, lo que permite ejecutar un MoE de 12.000 millones de parametros en hardware de consumo sin GPU dedicada.
- Asistente de programacion con razonamiento: la variante Thinking puede emplearse para explicar fragmentos de codigo o proponer correcciones en modo conversacional, siempre en ingles.
- Entornos con requisitos de privacidad: al ejecutarse localmente con llama-server, el codigo no sale de la maquina, lo que encaja en equipos con politicas de datos estrictas.
- Prototipado de pipelines de generacion de texto: el modelo es compatible con endpoints de llama.cpp y puede exponerse via API compatible con OpenAI para pruebas internas o demos.
- Evaluacion de cuantizaciones ROCmFP4: como referencia tecnica para medir el impacto del formato de 4 bits frente a Q8 en hardware gfx1151, dado que el autor publica tiempos de decodificacion comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

Los unicos datos medidos son de velocidad de decodificacion sobre Ryzen AI MAX+ 395 (gfx1151, 128 GB de memoria unificada, ROCm 7.2.4), mediana de 3 o mas ejecuciones con warm-up descartado:

| Variante | ftype | Tamano | bpw | Decode (mediana, tok/s) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 | 104,96 - 105,73 |
| Q4_K_M (referencia) | - | - | - | 98,17 | 98,16 - 98,87 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,41 | 74,36 - 74,42 |
| 8-bit plain | 111 | 11,70 GiB | 8,27 | 75,72 | 75,72 - 75,73 |

La build de 4 bits es un 6,9 % mas rapida que Q4_K_M con rangos disjuntos. Comprobaciones de correctitud del autor: 17x23 = 391, capital de Japon = Tokio, dias de 2024 = 366.

## Requisitos de hardware

- VRAM o memoria unificada: la variante de 4 bits ocupa 6,4907 GiB en disco; la de 8 bits, entre 11,70 y 11,88 GiB. Hay que anadir la cache KV correspondiente al contexto configurado.
- GPU objetivo: AMD gfx1151, es decir, Ryzen AI MAX+ 395 / Strix Halo, con ROCm 7.2.4 verificado por el autor. No hay datos de otras GPUs.
- GPU de consumo: el modelo esta pensado para APU AMD de gama alta con memoria unificada; no se documenta soporte en NVIDIA ni en GPUs AMD fuera de gfx1151.
- Despliegue: exclusivamente llama.cpp con el fork kingjones30/ROCmFPX (basado en charlie12345/ROCmFPX), compilado con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151`. llama.cpp upstream no carga la arquitectura mellum ni los tipos ROCmFP4. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 104,99 tok/s en decodificacion con la variante de 4 bits y 74-76 tok/s con las de 8 bits. No se proporcionan datos de prefill ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Runtime |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking ROCmFP4 (este) | 12,1 B totales / 2,5 B activos | no disponible | 104,99 tok/s en gfx1151; sin benchmarks de calidad | Apache-2.0 | llama.cpp fork ROCmFPX |
| Mellum2-12B-A2.5B-Thinking Q8_0 ROCmFPX (misma familia) | 12,1 B / 2,5 B | no disponible | 75,72 tok/s en gfx1151 | Apache-2.0 | llama.cpp fork ROCmFPX |
| JetBrains/Mellum2-12B-A2.5B-Thinking (modelo base, BF16) | 12,1 B / 2,5 B | no disponible | no disponible | Apache-2.0 | llama.cpp con parche mellum |
| Qwen3.8-27B (mencionado por el autor) | 27 B (no confirmado) | no disponible | no disponible | no disponible | llama.cpp con MTP |

No se dispone de datos de contexto ni de benchmarks de calidad para poder comparar en igualdad de condiciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere un runtime no estandar: llama.cpp de serie no carga este archivo. Ademas de los tipos ROCmFP4 hacen falta el parche de arquitectura mellum (PR #23966) y compilar el fork en la rama `main`, lo que complica el mantenimiento y la reproducibilidad.
- Sin evaluacion de calidad: el autor no ha medido perplexidad ni ha hecho una comparacion A/B frente al modelo base o a Q4_K_M. Las comprobaciones de hechos memorizados (multiplicacion, capital de Japon, ano bisiesto) son necesarias pero no suficientes para detectar un modelo danado. Existe riesgo de degradacion de calidad por la cuantizacion.
- Sin prueba de contexto largo: no se ha verificado el comportamiento con contextos extensos ni se indica la longitud de contexto soportada.
- Sin evaluacion de tool calling ni de agentes: el modelo no tiene cabecera MTP y no hay datos sobre sus capacidades de uso de herramientas.
- Idioma: solo ingles; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no disponible. Al ser un modelo de codigo, es probable que arrastre sesgos de los datos de entrenamiento que no se han caracterizado.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial y modificacion con atribucion, pero el autor recuerda que el merito del modelo corresponde a JetBrains.
- El repositorio pesa 32,3 GB en total (varias cuantizaciones) y la etiqueta de cuantizacion de Hugging Face puede mostrar un numero distinto al de los archivos reales, porque el Hub no reconoce los tipos ROCmFP4.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 8-bit plain: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Fork runtime (con arquitectura mellum + ROCmFP4): https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp para la arquitectura mellum: https://github.com/ggml-org/llama.cpp/pull/23966
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
