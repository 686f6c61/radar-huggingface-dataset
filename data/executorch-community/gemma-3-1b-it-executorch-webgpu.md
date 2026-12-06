# executorch-community/Gemma-3-1B-IT-ExecuTorch-WebGPU

## Resumen

Gemma-3-1B-IT-ExecuTorch-WebGPU es una conversion del modelo google/gemma-3-1b-it (Google DeepMind) al formato ExecuTorch, delegado al backend WebGPU, de forma que el modelo se ejecuta integramente en el navegador del visitante sobre su propia GPU. Lo publica la organizacion executorch-community y sirve como motor del demo del ExecuTorch WebGPU Playground. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos del Gemma 3 1B instruct en un programa `.pte` de 610,6 MB (643,6 MB de repositorio) con cuantizacion de 4 bits.

El modelo base es un transformer decoder de 1.000 millones de parametros (302M en embeddings y 698M no-embedding), entrenado sobre 2 billones de tokens en mas de 140 idiomas, con contexto original de 32.000 tokens y vocabulario de 262.144 tokens. Esta version recorta el contexto a 8.960 tokens y limita cada llamada a 512 tokens nuevos, un compromiso necesario para mantener el KV cache dentro del programa y el consumo de memoria dentro de los limites de un navegador.

Su relevancia actual es practica: demuestra que un LLM de 1B puede distribuirse como un unico fichero verificable por SHA-256, cachearse en el navegador y ejecutarse sin servidor, sin enviar datos del usuario a ninguna infraestructura. Es una pieza util para prototipos de IA on-device, demos educativos y aplicaciones con requisitos estrictos de privacidad, no para produccion de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 3), atencion deslizante y global; exportado a ExecuTorch con backend WebGPU |
| Parametros totales | 1.000 millones (302M embedding + 698M no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.960 tokens en esta conversion (32K en el modelo original); maximo 512 tokens nuevos por llamada |
| Tipos de cuantizacion | Pesos 4-bit groupwise (q4gsw, tamano de grupo 64) en todas las capas lineales y en la cabeza de embedding/salida atada; activaciones y KV cache en fp32 |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; lista concreta no disponible |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | ExecuTorch `.pte` (gemma3_1b_it_q4gsw.pte, 610,6 MB) mas tokenizer en JSON |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 3 1B instruct: un transformer decoder con atencion deslizante y global, vocabulario de 262.144 tokens y cabeza de salida atada a los embeddings. El entrenamiento original cubre 2 billones de tokens de documentos web, codigo y matematicas en mas de 140 idiomas; el modelo es instruction-tuned, aunque la model card de esta conversion no detalla el pipeline de alineamiento (RLHF, DPO u otros). Para datos de entrenamiento, evaluacion y detalles completos se remite al informe tecnico de Gemma 3 y a la model card original.

Lo especifico de esta conversion es el proceso de exportacion: se reescribio el decoder de Gemma 3 para ExecuTorch, se mantuvieron exactas las capas de atencion deslizante y global, y se cuantizaron a 4 bits groupwise (grupo 64) todas las capas lineales y la cabeza de embedding/salida atada, almacenando los datos de embedding una sola vez. Las activaciones y el KV cache permanecen en fp32, y el KV cache vive dentro del programa. La exportacion se realizo con executorch 1.5.1, torch 2.14.1, torchao 0.18.0 y transformers 5.19.0 sobre la revision oficial `dcc83ea841ab6100d6b47a070329e1ba4cf78752` del modelo base; la receta de exportacion es reproducible y genera ficheros identicos byte a byte. La interfaz es `forward(tokens int64 [1, 1..512], input_pos int64 [1]) -> logits float32 [1, 262144]`, devolviendo solo la ultima posicion.

## Capacidades

- Generacion de texto y conversacion multi-turno en el navegador, con plantilla de chat oficial de Gemma y parada en los tokens 1 (`<eos>`) y 106 (`<end_of_turn>`).
- Razonamiento basico, resumen, respuesta a preguntas y tareas de codigo y matematicas sencillas, heredadas del modelo base.
- Capacidad multilingue amplia (mas de 140 idiomas en el entrenamiento original), aunque el rendimiento por idioma no esta documentado en esta conversion.
- Ejecucion 100% local en el cliente: sin llamadas a servidor, con los pesos cacheados en el navegador y verificados por SHA-256.
- Interfaz de inferencia por pasos: prefill de hasta 512 tokens y despues un token por paso, con KV cache persistente dentro del programa.
- No incluye tool calling, function calling, modo thinking, vision ni audio: es un modelo de texto puro y la conversion no anade capacidades de agente.

## Casos de uso

- Demo interactiva de IA en el navegador: el escenario natural del artefacto; el playground descarga los ficheros una vez, los cachea y ejecuta el modelo en la GPU del visitante, lo que permite mostrar un LLM funcional sin backend ni coste de inferencia por servidor.
- Asistentes con privacidad estricta: al no salir los datos del dispositivo, encaja en aplicaciones donde el texto del usuario no puede enviarse a terceros (entornos sanitarios, legal, RRHH interno) para tareas de resumen o reescritura de borradores.
- Procesamiento de texto en portatiles sin GPU dedicada: con cuantizacion 4-bit y 643,6 MB de artefacto, el modelo puede cargarse en memoria del navegador y ejecutarse sobre WebGPU en equipos de gama media, util para herramientas internas de clasificacion o extraccion ligera.
- Educacion e investigacion: sirve para estudiar el pipeline completo de exportacion ExecuTorch (receta reproducible, checksums, comparacion con la referencia CPU token a token) y para ensenar inferencia on-device con un caso real.
- Prototipado rapido de UX conversacional: permite validar flujos de chat, plantillas y limites de contexto (8.960 tokens) antes de invertir en un despliegue con vLLM o TGI sobre el modelo completo de 32K.
- Autocompletado y generacion de texto en formularios web: con llamadas de hasta 512 tokens nuevos y KV cache persistente, se puede implementar sugerencia de respuestas o redaccion asistida dentro de una pagina sin infraestructura adicional.
- Filtrado y resumen offline en aplicaciones de escritorio basadas en web (Electron, Tauri): el mismo `.pte` puede empaquetarse para resumir documentos locales manteniendo la confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que los logits de prefill y la salida greedy coincidieron token a token con la referencia CPU en Chromium headless con WebGPU sobre SwiftShader, lo que valida la correccion de la conversion, no su calidad.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 610,6 MB en disco; en ejecucion hay que sumar activaciones y KV cache en fp32 para hasta 8.960 tokens, por lo que conviene reservar del orden de 1,5-2 GB de memoria de GPU, aunque la cifra exacta no esta publicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome/Chromium con WebGPU habilitado). Para uso comodo, GPU integradas modernas o dedicadas de gama media; el demo de referencia se valido sobre SwiftShader (implementacion software), lo que indica que funciona incluso sin aceleracion real, a costa de latencia.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; no requiere CUDA ni drivers propietarios.
- Opciones de despliegue: runtime WebAssembly de ExecuTorch WebGPU publicado en executorch-community/ExecuTorch-WebGPU-Runtime, o el propio ExecuTorch WebGPU Playground. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos distintos (safetensors, GGUF).
- Latencia y throughput: no disponibles de forma cuantificada; dependen del navegador, de la GPU y de si WebGPU cae a SwiftShader. El diseno de una llamada por token tras el prefill implica que la generacion es secuencial y sensible a la latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| Gemma-3-1B-IT-ExecuTorch-WebGPU | 1.000M | 8.960 (512 por llamada) | ExecuTorch `.pte`, WebGPU en navegador | gemma |
| google/gemma-3-1b-it | 1.000M | 32K | safetensors, vLLM/TGI/transformers | gemma |
| Gemma 3 4B IT | 4.000M (aprox.) | 128K (segun modelo original) | safetensors, GGUF, etc. | gemma |
| Llama 3.2 1B Instruct | 1.240M (aprox.) | 128K (segun modelo original) | safetensors, GGUF, Ollama | Llama 3.2 Community License |

La comparativa se limita a parametros, contexto y licencia: no hay datos de benchmarks de esta conversion que permitan comparar calidad. Frente al Gemma 3 1B original, esta version pierde contexto (8.960 frente a 32K) y fidelidad de salida por la cuantizacion 4-bit, pero gana despliegue sin servidor. Frente a Llama 3.2 1B, la diferencia clave es el ecosistema de ejecucion (ExecuTorch/WebGPU frente a GGUF/Ollama) y la licencia. Los datos de contexto de los modelos alternativos proceden de sus model cards originales y deben verificarse antes de usarlos en produccion.

## Limitaciones y advertencias

- La cuantizacion 4-bit altera las salidas: las respuestas son fluidas pero pueden formularse de manera distinta al modelo original, lo que complica la reproducibilidad exacta de resultados.
- Contexto reducido a 8.960 tokens y maximo 512 tokens nuevos por llamada; no apto para documentos largos ni conversaciones muy extensas sin estrategias de troceado.
- Es un modelo de 1B: falla en tareas abiertas o muy complejas, puede perder matices, ironia y lenguaje figurado, y no es una base de conocimiento; puede afirmar hechos incorrectos o desactualizados.
- Sesgos y lagunas heredados de los datos de entrenamiento web; la model card remite a las consideraciones eticas del modelo original y no documenta evaluaciones de sesgo propias.
- Riesgo de alucinacion relevante en resumenes y respuestas factuales; requiere verificacion en cualquier uso con consecuencias.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use, incluida la seccion 3.2, y a la Gemma Prohibited Use Policy; es un derivado y se distribuye bajo los mismos terminos.
- Dependencia del navegador: requiere WebGPU habilitado; sin el, el rendimiento cae a SwiftShader y la latencia puede ser prohibitiva para uso interactivo.
- El KV cache reside dentro del programa, lo que limita la gestion concurrente de sesiones y obliga a un uso secuencial por instancia.
- No soporta tool calling ni modo agente; cualquier orquestacion debe implementarse fuera del modelo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/executorch-community/Gemma-3-1B-IT-ExecuTorch-WebGPU
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Paper de Gemma 3: https://arxiv.org/abs/2503.19786
- Informe tecnico (Google): https://goo.gle/Gemma3Report
- ExecuTorch: https://github.com/pytorch/executorch
- Backend WebGPU de ExecuTorch: https://github.com/pytorch/executorch/tree/main/backends/webgpu
- Runtime WebGPU publicado: https://huggingface.co/executorch-community/ExecuTorch-WebGPU-Runtime
- Playground: https://executorch.ai/playground/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
