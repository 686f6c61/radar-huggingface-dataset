# 1bit-MONSTER/gemma-3-1b-it-GGUF

## Resumen

Este repositorio es un espejo (mirror) del archivo GGUF cuantizado a Q4_K_M del modelo google/gemma-3-1b-it, publicado por el usuario 1bit-MONSTER. No se ha realizado ninguna conversion ni cuantizacion propia: los bytes del fichero son identicos a los del repositorio ggml-org/gemma-3-1b-it-GGUF en la revision f9c28bcd. El autor anade una medicion de rendimiento y una evaluacion de calidad de la cuantizacion sobre hardware Strix Halo con su propio motor de inferencia (1bit engine).

El modelo subyacente es Gemma 3 1B en su variante instruction-tuned, un transformer decoder-only denso de aproximadamente 1.000 millones de parametros (999.885.952 segun safetensors), disenado por Google para generacion de texto y conversacion en entornos con recursos limitados. La relevancia de este repositorio concreto es practica: ofrece un fichero listo para llama.cpp con datos de throughput medidos en una APU AMD, aunque el propio autor advierte que la calidad de la cuantizacion Q4_K_M queda por debajo de su umbral interno (87,5 % de coincidencia top-1 frente al BF16).

La ficha se centra en lo que la informacion disponible permite afirmar: identificacion del artefacto, procedencia de los pesos, metricas de rendimiento medidas y advertencias del autor. Los datos sobre arquitectura interna, dataset de entrenamiento o benchmarks del modelo base no estan incluidos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3; detalles internos no disponibles) |
| Parametros totales | 999.885.952 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,8 GB |
| Fichero incluido | gemma-3-1b-it-Q4_K_M.gguf |
| Modelo base | google/gemma-3-1b-it |
| Origen de la cuantizacion | ggml-org/gemma-3-1b-it-GGUF (revision f9c28bcd85737ffc5aef028638d3341d49869c27) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base mas alla de su identificacion como Gemma 3 1B instruction-tuned. No se proporcionan datos sobre numero de capas, dimensiones ocultas, mecanismo de atencion, ventana de contexto nativa, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO. Toda esa informacion corresponderia a la model card de google/gemma-3-1b-it, que no forma parte del material proporcionado.

La innovacion tecnica documentada en este repositorio no reside en el modelo sino en el proceso de publicacion: el autor re-aloja los bytes de ggml-org sin modificarlos y anade una evaluacion de la perdida de calidad introducida por la cuantizacion Q4_K_M. Esa evaluacion compara las salidas del fichero GGUF contra el BF16 del modelo original sobre 16 ventanas de 512 tokens de wikitext-2, en CPU, con fecha 2026-11-29, obteniendo un 87,5 % de coincidencia top-1 y una KLD media de 0,0676. El autor fija su umbral de calidad para una cuantizacion anunciada en el 95 %, por lo que clasifica este fichero como por debajo de su baremo y recomienda Q8_0 o superior para uso donde la calidad sea prioritaria.

## Capacidades

- Generacion de texto conversacional: el sufijo `-it` del modelo base indica ajuste para instrucciones y dialogo multi-turno.
- Razonamiento basico y respuesta a preguntas: propio de un modelo denso de ~1B parametros, sin datos especificos publicados en este repositorio.
- Ejecucion local en CPU y GPU mediante llama.cpp y motores compatibles con GGUF.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede servirse a traves de infraestructura de inferencia estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este artefacto.

## Casos de uso

- Prototipado rapido en estaciones de trabajo sin GPU dedicada: el fichero Q4_K_M de 0,8 GB se carga en memoria de sistema y permite iterar sobre prompts y plantillas de chat en CPU, con la ventaja de que el coste de descarga y almacenamiento es minimo.
- Clasificacion y etiquetado de texto a gran escala: para tareas de categorizacion simple donde el throughput importa mas que la precision fina, un modelo de 1B cuantizado a 4 bits permite procesar volumenes altos en hardware modesto; conviene validar la calidad con una muestra antes de desplegar.
- Filtrado y preprocesado en pipelines de datos: usar el modelo como primer paso para descartar, resumir o reformatear registros antes de pasarlos a un modelo mayor, reduciendo el coste de tokens en el modelo grande.
- Asistente embebido en aplicaciones de escritorio o herramientas CLI: el tamano del fichero y la licencia Gemma permiten integrarlo en utilidades locales de ayuda contextual, generacion de plantillas o reformulacion de texto.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia practica para medir el impacto de Q4_K_M frente a Q8_0 o BF16 en un modelo pequeno, usando la metodologia de KLD y coincidencia top-1 que el autor describe.
- Pruebas de integracion con el motor 1bit: el autor documenta el comando `1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx`, por lo que el artefacto es util para validar el soporte GGUF de ese motor en hardware Strix Halo.
- Docencia y experimentacion con modelos pequenos: permite ilustrar el efecto de la cuantizacion y del hardware en la calidad de salida sin requerir infraestructura costosa.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia, no benchmarks de calidad de tarea. Se reproducen a continuacion.

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prefill) | 6.646 ± 58 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99`, 2026-11-27 |
| tg128 (generacion) | 139 ± 4,0 tok/s | Mismo entorno |
| pp512 (backend Vulkan, retirado) | 5.791 tok/s | Mismo hardware, 2026-09 |
| tg128 (backend Vulkan, retirado) | 83,3 tok/s | Mismo hardware, 2026-09 |
| Coincidencia top-1 vs BF16 | 87,5 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0676 | Mismo experimento |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa aproximadamente 0,8 GB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas; en CPU requiere alrededor de 1 GB de RAM adicional para el contexto.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (APU Strix Halo). Cualquier GPU compatible con llama.cpp (NVIDIA, AMD, Intel) puede ejecutarlo; no se aportan mediciones en otras GPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU de los ultimos diez anos, asi como en APUs y en CPU pura.
- Opciones de despliegue: llama.cpp (ruta documentada), motor 1bit engine (`1bit serve --device hrx`), y cualquier runtime compatible con GGUF. vLLM, TGI u Ollama no se mencionan en la informacion disponible, aunque Ollama y llama.cpp son compatibles con el formato.
- Latencia y throughput: 139 tok/s de generacion y 6.646 tok/s de prefill en el hardware medido; en CPU los valores seran sustancialmente menores y no estan documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (gemma-3-1b-it Q4_K_M) | ~1,0 B | no disponible | GGUF | Gemma Terms of Use | Hugging Face, 541 descargas |
| google/gemma-3-1b-it (BF16) | ~1,0 B | no disponible | safetensors | Gemma Terms of Use | Hugging Face (oficial) |
| ggml-org/gemma-3-1b-it-GGUF | ~1,0 B | no disponible | GGUF | Gemma Terms of Use | Hugging Face (origen de los bytes) |

No se dispone de datos de benchmarks de tarea para establecer una comparacion de rendimiento con alternativas de la misma categoria (por ejemplo, Qwen 2.5 1.5B o Llama 3.2 1B). La comparativa se limita, por tanto, a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 87,5 % de coincidencia top-1 y KLD media de 0,0676 frente al BF16, cuando el baremo declarado es del 95 %. El propio autor recomienda Q8_0 o superior si la calidad es critica.
- No es un artefacto original: es un re-host de bytes de terceros; cualquier problema de integridad debe verificarse contra la revision f9c28bcd de ggml-org.
- Tamano reducido: con ~1B parametros, la capacidad de razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos de mayor escala; no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en este repositorio.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; la model card no especifica ventana de contexto ni lista de idiomas.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy de Google; el texto integro se distribuye como LICENSE y NOTICE en el repositorio. Es imprescindible revisar ambas antes de un uso comercial.
- Rendimiento medido en un unico entorno: las cifras de throughput corresponden a una APU AMD concreta y a una build especifica de llama.cpp; no son extrapolables a otras configuraciones.
- Fecha de creacion futura en los metadatos (2026-09-26): conviene verificar la coherencia temporal del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-1b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Origen de la cuantizacion: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
