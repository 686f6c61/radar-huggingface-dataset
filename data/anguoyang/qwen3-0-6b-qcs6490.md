# anguoyang/qwen3-0.6b-qcs6490

## Resumen

Qwen3-0.6B-qcs6490 es un artefacto de despliegue edge que empaqueta el modelo base Qwen/Qwen3-0.6B (0,6 mil millones de parametros, licencia Apache 2.0) para su ejecucion sobre el SoC Qualcomm QCS6490 mediante el runtime Genie y contextos binarios QNN. Lo publica el usuario anguoyang y su interes no reside en un nuevo entrenamiento, sino en ser la primera medicion publica de rendimiento GenAI de este modelo sobre el QCS6490 (placa Dragonwing RB3 Gen 2 Vision Kit, Hexagon v68), plataforma para la que Qualcomm no publicaba cifras de generacion de texto en su model zoo a fecha de noviembre de 2026.

El paquete usa el checkpoint oficial pre-cuantizado DEFAULT_W4A16 (pesos de 4 bits, activaciones de 16 bits), con longitud de contexto de 512 tokens y chunk de prompt de 128. Los resultados medidos son 1555 tok/s en prefill, 24,6 tok/s en decodificacion y un TTFT de 82 ms con un prompt de 128 tokens.

Es relevante para desarrolladores que evaluan inferencia LLM en hardware IoT/embebido de gama media: demuestra que un transformer de 0,6B puede correr a velocidades interactivas en un SoC de clase industrial, y documenta el proceso manual necesario para exportar el modelo cuando la herramienta oficial qai-hub-models 0.66.0 fallaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-0.6B), empaquetado como contexto binario QNN para Genie |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (configuracion medida y compilada) |
| Tipos de cuantizacion | W4A16 (checkpoint oficial DEFAULT_W4A16 precuantizado) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-0.6B; no declarados en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contexto binario QNN (QNN context binary) para runtime Genie; no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros, y lo compila para el acelerador Hexagon v68 del QCS6490 mediante Qualcomm AI Hub. La compilacion se realizo en modo prompt (chunk de 128 tokens) y en modo autoregresivo token a token (ar1/ar128), generando grafos separados para embedding, transformer y decodificacion. El checkpoint utilizado es el DEFAULT_W4A16 oficial precuantizado, es decir, cuantizacion de pesos a 4 bits con activaciones en 16 bits aplicada por Qualcomm.

No se aportan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan aqui. La innovacion tecnica destacable es de ingenieria de despliegue: ante la imposibilidad de exportar con qai-hub-models 0.66.0 (los issues qualcomm/ai-hub-models#366 y #367 bloquean la ruta estandar por un flag `--output_names` rechazado por el compilador y por la ausencia de receta de cuantizacion q4_0 en la ruta llama.cpp), el autor invoco directamente la API de AI Hub con las mismas opciones de compilacion menos ese segmento. El mantenedor confirmo #366 con correccion prevista en v0.67.0.

## Capacidades

- Generacion de texto autoregresiva sobre hardware edge Qualcomm, con decodificacion a 24,6 tok/s.
- Razonamiento y conversacion basica heredados del modelo base Qwen3-0.6B (no reentrenado en este paquete).
- Prefill rapido (1555 tok/s) que permite prompts de hasta 128 tokens con TTFT de 82 ms.
- Ejecucion mediante runtime Genie con contexto binario QNN, sin dependencia de frameworks de servidor.
- Perfilado por grafo (embedding prompt, embedding token, transformer prompt, transformer token) para analisis de cuellos de botella.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en este empaquetado; no se declaran en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o texto en dispositivos IoT industriales: el TTFT de 82 ms con prompts de 128 tokens y la decodificacion a 24,6 tok/s permiten respuestas percibidas como interactivas en placas QCS6490 sin conexion a la nube.
- Clasificacion y extraccion de informacion en el borde: procesar transcripciones o lecturas de sensores localmente con contexto de 512 tokens, evitando enviar datos a servidores externos.
- Automatizacion de linea de produccion con RB3 Gen 2 Vision Kit: generar resumenes o alertas en lenguaje natural a partir de eventos del dispositivo, manteniendo la inferencia en el propio SoC.
- Prototipado de funciones GenAI en hardware Qualcomm de gama media: usar estas mediciones y el repositorio qcs-bench como referencia para dimensionar latencias antes de comprometerse con un SoC superior.
- Validacion de pipelines de compilacion QNN: servir como caso de prueba reproducible para verificar la exportacion de modelos con qai-hub-models v0.67.0 y posteriores.
- Chat de corta duracion en terminales point-of-sale o quioscos: conversaciones de pocos turnos con prompts acotados que encajan en el contexto de 512 tokens y en la memoria del QCS6490.
- Benchmarking comparativo de runtimes edge: medir Genie frente a alternativas (llama.cpp, ONNX Runtime) sobre el mismo silicio usando las cifras publicadas como linea base.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Prefill | 1555 tok/s |
| Decodificacion | 24,6 tok/s |
| TTFT (prompt de 128 tokens) | 82 ms |
| Tiempo de embedding prompt | 392 µs |
| Tiempo de embedding token | 249 µs |
| Tiempo transformer prompt | 81.916 µs |
| Tiempo transformer token | 40.472 µs |

Condiciones: checkpoint DEFAULT_W4A16, contexto 512, chunk de prompt 128, dispositivo Dragonwing RB3 Gen 2 Vision Kit (QCS6490, Hexagon v68), runtime Genie con contexto binario QNN. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de destino: SoC Qualcomm QCS6490 con Hexagon v68; placa de referencia Dragonwing RB3 Gen 2 Vision Kit.
- VRAM: no aplica; la inferencia usa la memoria del SoC y el acelerador Hexagon. No se especifica el consumo de memoria del contexto binario.
- GPU dedicadas: no aplica; el modelo esta compilado para el NPU Hexagon, no para A100, H100 ni RTX 4090.
- Consumer GPU: no procede; el artefacto no es un checkpoint portable a GPU de escritorio.
- Despliegue: runtime Genie de Qualcomm con contexto binario QNN; la generacion del artefacto requiere Qualcomm AI Hub (API directa o qai-hub-models >= 0.67.0 cuando se publique la correccion).
- Latencia y throughput: TTFT de 82 ms y 24,6 tok/s en decodificacion bajo las condiciones medidas; el tiempo por token del transformer (40,5 ms) domina el coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-qcs6490 (este) | 0,6B | 512 (medido) | Apache 2.0 | Hugging Face, artefacto QNN | Primera medicion publica en QCS6490: 24,6 tok/s decode |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Pesos safetensors; requiere conversion para edge |
| Otros modelos GenAI en model zoo de Qualcomm | no disponible | no disponible | no disponible | Model zoo Qualcomm | Cifras publicadas solo para flagships y X Elite, no para QCS6490 |

No se dispone de datos de benchmarks de calidad comparables en la informacion proporcionada para establecer una comparacion de rendimiento tarea a tarea.

## Limitaciones y advertencias

- El contexto esta limitado a 512 tokens en la configuracion compilada; prompts mas largos requieren recompilacion.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento o codigo; no se aportan evaluaciones de calidad.
- Al ser un artefacto especifico para QCS6490, no es portable a otras GPU o NPUs sin un nuevo proceso de compilacion.
- El proceso de exportacion documentado depende de una ruta manual con la API de AI Hub; hasta la version 0.67.0 de qai-hub-models la ruta estandar falla.
- No se declaran sesgos, riesgos de alucinacion ni evaluaciones de seguridad en la model card; deben asumirse los del modelo base Qwen3-0.6B.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto compilado ni sobre su idoneidad en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de una publicacion de medicion, no de un modelo mantenido con soporte.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/qwen3-0.6b-qcs6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de benchmarks y cadena de compilacion: https://github.com/anguoyang/qcs-bench
- Issue de exportacion en qai-hub-models: qualcomm/ai-hub-models#366 y qualcomm/ai-hub-models#367
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
