# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt es un empaquetado cuantizado en Q8_0 del modelo Qwen4-35B-A3B-Unbound v2.0, una edicion sin censura del Qwen4-35B-A3B realizada por nokeep. El modelo original es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales, con 3.000 millones activos por token, 40 capas y 256 expertos por capa, capaz de procesar texto e imagenes.

La conversion la firma L3Digital y esta pensada para el motor de inferencia Basalt (version 0.10.0, familia `qwen4exp`). El paquete es un unico fichero de 58,0 GiB (62,3 GB) que incluye los pesos, el codificador visual, un drafter DFlash 2 y el drafter MTP propio del modelo. Segun las mediciones del autor, esta conversion Q8_0 queda mas cerca de los pesos BF16 originales que el paquete MXFP8 de nokeep (divergencia KL media inferior en 0,0070 y 0,0069 segun referencia), aunque es entre un 18 % y un 28 % mas lenta en prefill y consume unos 800 MiB mas de VRAM.

Su relevancia practica es doble: ofrece una ventana de contexto nativa de 1.048.576 tokens verificada funcionalmente hasta 1.000.306 tokens, y lo hace con un modelo multimodal de 3B activos, lo que abarata el coste por token en comparacion con un modelo denso de 35B. Requiere una GPU NVIDIA Blackwell, por lo que su despliegue esta restringido a ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas, 256 expertos por capa; multimodal texto-imagen |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0 (esquema de cuantizacion); otros formatos del modelo base publicados por nokeep: MXFP8 y NVFP4 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (fichero unico de 62,3 GB; no es safetensors ni GGUF) |

Detalles adicionales del empaquetado:

| Componente | Cuantizacion |
|---|---|
| Expertos enrutados | Q8_0 |
| Proyecciones de atencion, experto compartido y cabeza de salida | Q8_0, una escala por cada 32 pesos |
| Tabla de n-gramas | Q8_0 |
| Codificador visual | Incluido en el paquete |
| Drafters | DFlash 2 y MTP propio del modelo, incluidos |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40 capas y 256 expertos por capa, 35B de parametros totales y 3B activos por token. Incorpora un codificador visual que le permite leer imagenes junto con texto (`pipeline_tag: image-text-to-text`). Cuenta con dos drafters para decodificacion especulativa: DFlash 2, incluido en el paquete, y el MTP (multi-token prediction) propio del modelo. El drafter esta activado por defecto y, segun el autor, no altero la salida en 7 de 7 prompts evaluados en modo greedy.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Se sabe que Qwen4-35B-A3B-Unbound es una edicion sin censura ("uncensored") realizada por nokeep sobre el Qwen4-35B-A3B de la familia Qwen; no se detalla el procedimiento de edicion ni los datos empleados. Esta conversion Q8_0 se obtuvo partiendo de los pesos BF16 completos del modelo Unbound v2.0, verificados por muestreo frente al checkpoint original.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento ("thinking") activable y desactivable.
- Lectura de imagenes (entrada image-text-to-text) mediante el codificador visual incluido en el paquete.
- Tool calling y function calling: evaluado en tool-eval-bench con 96, 91 y 90 aciertos de 100 en tres ejecuciones.
- Razonamiento de multiples pasos y matemáticas: 97,0 % en los primeros 200 problemas de GSM8K con thinking desactivado.
- Generacion de codigo: 93,3 % en HumanEval con thinking desactivado.
- Multilingue: ingles, chino y otras lenguas bajo el tag `multilingual`.
- Contexto largo verificado: el autor localizo un dato concreto en prompts de 8.176, 131.098 y 1.000.306 tokens (un intento por cada caso).
- Decodificacion especulativa: con DFlash 2 a 0, 32.768 y 131.072 tokens de profundidad se midieron 413, 362 y 361 tokens/s.
- Baja tasa de rechazo: 2 de 100 respuestas rechazadas por los dos modelos juez empleados en el modo servido por defecto; 12 de 100 con thinking desactivado.
- Validacion funcional: 28 de 28 comprobaciones superadas por el modelo (texto, thinking on/off, herramientas e imagenes).

## Casos de uso

- Analisis de repositorios completos y documentacion tecnica extensa: con 1.048.576 tokens de contexto nativo puede cargar decenas de miles de lineas de codigo en una sola pasada y responder preguntas sobre ellos sin trocear el documento.
- Atencion al cliente multimodal con historial largo: admite capturas de pantalla o fotos junto a texto y mantiene conversaciones de cientos de miles de tokens dentro del contexto, lo que permite conservar el historial completo sin resumen.
- Generacion y revision de codigo en produccion: el soporte de tool calling (90-96 % en tool-eval-bench) y su 93,3 % en HumanEval lo hacen adecuado para integrarse como asistente en pipelines de CI/CD que invocan herramientas de compilacion o linters.
- Razonamiento matematico encadenado con herramientas: el 97,0 % en GSM8K con thinking desactivado y el control de modo thinking permiten elegir entre latencia baja o mayor profundidad de razonamiento segun el caso.
- Investigacion y analisis de documentos largos con datos no censurados: la edicion Unbound evita rechazos en consultas de seguridad, forense o analisis de contenido sensible, donde los modelos alineados suelen bloquear.
- Asistente de analisis de imagenes tecnicas: planos, capturas, diagramas o tablas fotografiadas junto a una pregunta textual, aprovechando el codificador visual integrado.
- Evaluacion de cuantizaciones y fidelidad de formatos: util para laboratorios que comparan Q8_0 frente a MXFP8 o NVFP4 midiendo divergencia KL respecto a BF16 y deciden compromiso entre memoria y velocidad.
- Procesamiento de alto rendimiento en modo servidor: con 361-413 tokens/s de decodificacion y 22.000-24.000 tokens/s de prefill en rangos de 32K-131K, es apto para cargas concurrentes en una unica GPU Blackwell.

## Benchmarks y rendimiento

Resultados publicados en la model card (una sola ejecucion salvo indicacion):

| Benchmark | Q8_0 (este paquete) | MXFP8 de nokeep | Notas |
|---|---|---|---|
| GPQA Diamond | 87,9 % (174/198) | 85,9 % | Diferencia no medible; una ejecucion cada uno |
| GSM8K (primeros 200 problemas) | 97,0 % | 97,0 % | Thinking desactivado |
| HumanEval | 93,3 % | 93,3 % | Thinking desactivado |
| Tool calling (tool-eval-bench) | 96, 91 y 90 de 100 | 96, 91 y 90 de 100 | Tres ejecuciones |
| Rechazos (dos jueces) | 2 de 100 servido por defecto; 12 de 100 con thinking off | Igual | — |
| Comprobaciones funcionales | 28 de 28 | 28 de 28 | Texto, thinking, herramientas, imagenes |
| Divergencia KL media frente a BF16 | Inferior en 0,0070 y 0,0069 con dos referencias | Referencia comparada | Menor = mas fiel |

Rendimiento medido en la misma RTX PRO 6000 Blackwell (96 GB), Basalt 0.10.0:

| Profundidad de contexto | Prefill Q8_0 | Prefill MXFP8 | Decode Q8_0 (DFlash 2) | Decode MXFP8 (DFlash 2) |
|---|---|---|---|---|
| 0 tokens | 9.266 tokens/s | 11.822 tokens/s | 413 tokens/s | 552 tokens/s |
| 32.768 tokens | 22.447 tokens/s | 26.537 tokens/s | 362 tokens/s | 386 tokens/s |
| 131.072 tokens | 24.370 tokens/s | 30.653 tokens/s | 361 tokens/s | 364 tokens/s |

El paquete MXFP8 de nokeep es entre un 18 % y un 28 % mas rapido en prefill. No se han publicado resultados de otros benchmarks estandar (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria. El autor lo midio en una RTX PRO 6000 Blackwell de 96 GB.
- VRAM medida tras la carga: 36.776 MiB con contexto configurado para 1.048.576 tokens y cache vacia; el consumo crece al llenarse la cache. La version MXFP8 de nokeep ocupa 35.880 MiB.
- RAM del sistema: 29,6 GiB residentes tras la carga.
- Tamano en disco: 62,3 GB (58,0 GiB) en un unico fichero.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) ni en consumer de gama alta por el tamano del paquete y el requisito de Blackwell.
- Motor de despliegue: Basalt 0.10.0 compilado con la familia `qwen4exp`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 9.266-24.370 tokens/s y decode de 361-413 tokens/s con DFlash 2 en la RTX PRO 6000 Blackwell, segun profundidad de contexto.
- La tabla de n-gramas (embedding grande por capa) se lee desde SSD en Basalt, por lo que conviene almacenamiento NVMe de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2 Q8_0 (este) | 35B totales / 3B activos | 1.048.576 | GPQA Diamond 87,9 %; KL mas baja frente a BF16; 18-28 % mas lento | Apache 2.0 | Hugging Face, Basalt 0.10.0, GPU Blackwell |
| nokeepai Qwen4-35B-A3B-Unbound-Basalt MXFP8 (PLE Q8_0) | 35B / 3B | 1.048.576 | GPQA Diamond 85,9 %; 55,6 GiB; mas rapido | Apache 2.0 | Hugging Face, Basalt 0.10.0, GPU Blackwell |
| nokeepai Qwen4-35B-A3B-Unbound-Basalt NVFP4 | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (sin edicion Unbound) | 35B / 3B | no disponible | Modelo sin edicion sin censura | Apache 2.0 | Hugging Face |
| ajgazin Q8_0 Basalt (v1.2 / v1.4) | 35B / 3B | no disponible | Conversiones de GGUF de nokeep, versiones anteriores | Apache 2.0 | Hugging Face |

ELISA/otras familias comparables no aparecen en la informacion proporcionada. La eleccion entre este paquete y el MXFP8 de nokeep es un compromiso entre fidelidad a BF16 (este Q8_0, ligeramente mejor) y velocidad y tamano (MXFP8 de nokeep).

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell y Basalt 0.10.0 con la familia `qwen4exp`; no hay soporte alternativo documentado en vLLM, llama.cpp, Ollama o TGI.
- Es una conversion independiente de L3Digital, no realizada ni respaldada por el equipo de Qwen, nokeep ni el autor de Basalt.
- El modelo base es una edicion "uncensored": la tasa de rechazo es muy baja (2 de 100 servido por defecto), lo que implica mayor riesgo de generar contenido sensible o inapropiado en produccion. Requiere filtrado y politicas de uso externas.
- Riesgo de alucinacion presente como en cualquier LLM de su clase; no se han publicado tasas de alucinacion medidas.
- Los benchmarks se midieron con una sola ejecucion (salvo tool-eval-bench con tres) y los autores indican que no hay diferencia medible con el MXFP8 de nokeep; la superioridad en GPQA Diamond (87,9 % frente a 85,9 %) queda dentro del ruido.
- Idiomas: tags en ingles, chino y multilingue; el castellano no esta verificado explicitamente.
- La fidelidad se comprobo por muestreo frente al checkpoint, no de forma exhaustiva.
- El contexto de 1.048.576 tokens tiene un coste de VRAM que crece con la cache; las mediciones de memoria se hicieron con cache vacia.
- La licencia Apache 2.0 cubre los pesos del paquete, pero conviene revisar las condiciones del modelo base Unbound y del Qwen4-35B-A3B original antes de un uso comercial.
- No se detalla el dataset de entrenamiento ni el proceso de edicion sin censura, lo que dificulta evaluar sesgos y procedencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Perfil del autor de la conversion: https://huggingface.co/L3Digital
- Coleccion Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Modelo base no censurado de nokeep: https://nokeep.ai
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquete MXFP8/NVFP4 de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Qwen4-35B-A3B sin edicion en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Empaquetados Q8_0 de ajgazin v1.2: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Empaquetados Q8_0 de ajgazin v1.4: https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt
