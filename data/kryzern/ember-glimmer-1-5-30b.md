# Kryzern/Ember-Glimmer-1.5-30B

## Resumen

Ember-Glimmer-1.5-30B es un checkpoint cuantizado mediante EXL3 de precisión mixta del modelo meta-models/Muse-Glimmer-1.5-30B, publicado por Kryzern. Se trata de un modelo multimodal de tipo image-text-to-text que ocupa 12,85 GiB (4,06 bits por peso) e incluye un codificador de visión EXL3 independiente de 6,0 bpw, una combinación diseñada para encajar en una tarjeta gráfica de 16 GB sin desbordamiento a memoria del sistema (WDDM).

El modelo resuelve el problema de ejecutar un modelo base de 30B con capacidades visuales en hardware de consumo. Según el autor, permite ventanas de contexto de entre 128K y 262K sobre una RTX 5070 Ti de 16 GB en Windows, con velocidades de generación de 250-255 tokens por segundo en modo estocástico y de hasta 395 tokens por segundo en tareas de generación de código Three.js.

Su relevancia actual radica en la cuantización sensible por proyección con mezcla empírica que combina distintos niveles de bits (3,35, 4,35 y 18 proyecciones quirúrgicas de 5,10 bpw) manteniendo una fidelidad medida frente al original BF16 de 60 GB de 0,0265 de KLD medio y 95,4% de Top-1 en un conjunto de validación de 11 dominios. El modelo se distribuye bajo licencia Apache 2.0 y requiere el motor propietario Ember Engine v2.2.0 y un asistente DFlash-2 para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Muse-Glimmer-1.5-30B; checkpoint EXL3 de precision mixta por proyeccion) |
| Parametros totales | 8.242.739.584 (pesos indexados en metadatos del Hub); denominacion comercial: 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 128K a 262K en 16 GB de VRAM (segun el autor) |
| Tipos de cuantizacion | EXL3 mixed-precision: 4,06 bits por peso; mezcla de niveles 3,35, 4,35 y 5,10 bpw; codificador de vision EXL3 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Muse-Glimmer-1.5-30B no se detalla en la documentacion disponible. El checkpoint publicado es una cuantizacion post-entrenamiento EXL3 de precisión mixta: Kryzern combina tramos de quantizacion de spiritbuun (3,35, 4,35 y 5,10 bpw) mediante mezcla de sensibilidad empírica por proyeccion, y añade 18 proyecciones quirurgicas a 5,10 bpw seleccionadas por su impacto en la fidelidad. El resultado pesa 12,85 GiB con una media de 4,06 bpw, y se acompaña de un codificador de vision EXL3 independiente de 6,0 bpw (model-vision-exl3.safetensors).

No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, técnicas de alineacion como RLHF o DPO). La validacion del proceso de cuantizacion se realizo frente a los 60 GB del checkpoint BF16 original, sobre un conjunto de evaluacion no visto de 4.155 tokens y 11 dominios, y con suites especificas de codigo Python, C++ SIMD, Three.js y matematicas. Para la decodificacion acelerada se utiliza un asistente DFlash-2 de 2,8 bpw mantenido por Honkware, que ocupa 0,91 GiB adicionales de VRAM.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline conversational y image-text-to-text).
- Comprension de imagenes y generacion de respuestas a partir de capturas de pantalla (la model card menciona 1,18 s por captura HD con cero VRAM retenida).
- Generacion de codigo, con enfasis en Python, C++ SIMD y Three.js/JavaScript (renderizado en vivo).
- Razonamiento matematico: el autor reporta fidelidad de cuantizacion de 0,0064 KLD medio y 97,87% Top-1 en el dominio math_combo.
- Ventanas de contexto largas de hasta 120K-262K tokens en una GPU de 16 GB.
- Ejecucion mediante una API compatible con OpenAI en el puerto 19125, lo que habilita el uso de clientes y orquestadores estandar.
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local con contexto largo: un desarrollador puede cargar repositorios enteros de hasta 120K tokens y obtener autocompletado o explicaciones a 166,8-168,4 tokens por segundo, sin salir de su GPU de 16 GB.
- Revision de capturas de pantalla y depuracion visual: la inclusión del codificador de vision EXL3 permite analizar una captura HD en 1,18 s y devolver un diagnóstico textual sin retener memoria de la imagen después.
- Generacion de escenas Three.js interactivas: el autor reporta 395,0 tokens por segundo en tareas de codigo Three.js, útil para prototipado rápido de demos web con renderizado en vivo.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y Top-1 publicados lo convierten en un punto de referencia para medir el impacto de tecnicas EXL3 en modelos de 30B frente al BF16 original.
- Despliegue en un portatil o estacion de trabajo con GPU de 16 GB: el modelo cabe completo con la cache de la ventana larga (hasta 262K segun el autor) sin desbordamiento a memoria del sistema bajo Windows.
- Backend local compatible con OpenAI para integrar en prototipos de agentes o aplicaciones conversacionales que necesiten privacidad de datos, siempre que la orquestacion no exija tool calling nativo.

## Benchmarks y rendimiento

El autor publica fidelidad de cuantizacion frente al checkpoint BF16 de 60 GB y comparativas homogéneas entre cuantizaciones:

| Conjunto de evaluacion | Tokens | Mean KLD | Median KLD | Top-1 |
|---|---:|---:|---:|---:|
| Holdout no visto (11 dominios) | 4.155 | 0,0265 | 0,00059 | 95,43% |
| Python (code_py) | 439 | 0,0019 | 0,000004 | 99,77% |
| C++ SIMD (code_cpp_simd) | 604 | 0,0055 | 0,000002 | 99,01% |
| Three.js (code_threejs) | 592 | 0,0051 | 0,000014 | 98,65% |
| Matematicas (math_combo) | 329 | 0,0064 | 0,000195 | 97,87% |

Comparativa en el mismo banco de pruebas (holdout no visto de 11 dominios):

| Modelo | Tamano (GiB) | Mean KLD | Top-1 |
|---|---:|---:|---:|
| Ember-Glimmer-1.5-30B | 12,85 | 0,0217 | 95,67% |
| spiritbuun kfc-4.35 | 13,73 | 0,0219 | 95,62% |
| Honkware exl3-4.0bpw | 12,68 | 0,0329 | 94,92% |
| spiritbuun kfc-3.35 | 10,79 | 0,0492 | 93,89% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de velocidad reportadas por el autor en una RTX 5070 Ti (16 GB, Windows, contexto 128K) son 304,5 tokens por segundo en codigo, 275,4 tokens por segundo de media general, 250,3-255,7 tokens por segundo con top_p=0,95, 395,0 tokens por segundo en Three.js, 4.082 tokens por segundo de prefill ancho y 166,8-168,4 tokens por segundo con 120K de contexto.

## Requisitos de hardware

- VRAM de inferencia: 12,85 GiB para los pesos del modelo mas 0,91 GiB del asistente DFlash-2; el codificador de vision de 6,0 bpw no retiene VRAM persistente segun el autor.
- GPU objetivo: una RTX 5070 Ti de 16 GB en Windows, con ventana de contexto de 128K a 262K sin desbordamiento WDDM.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 5070 Ti, 4080, 4090, 5080, 5090); no cabe en tarjetas de 12 GB o menos con la configuracion documentada.
- Opciones de despliegue: Ember Engine v2.2.0 (glimmer_worker.exe + ember_glimmer_serve.py, API compatible con OpenAI en 127.0.0.1:19125); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 166,8-168,4 tokens por segundo a 120K de contexto, 250-305 tokens por segundo en generacion normal segun dominio, 4.082 tokens por segundo de prefill ancho y 1,18 s por captura de pantalla HD.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | EXL3 Mean KLD (holdout) | Top-1 | Licencia |
|---|---:|---:|---:|---|
| Ember-Glimmer-1.5-30B | 12,85 | 0,0217 | 95,67% | apache-2.0 |
| spiritbuun Meng-Glimmer-1.5-30B-EXL3-KFC-4.35bpw | 13,73 | 0,0219 | 95,62% | no disponible |
| Honkware exl3-4.0bpw | 12,68 | 0,0329 | 94,92% | no disponible |
| spiritbuun kfc-3.35 | 10,79 | 0,0492 | 93,89% | no disponible |

La comparativa anterior procede del mismo banco de pruebas del autor. Frente al rung kfc-4.35 de spiritbuun, Ember-Glimmer ocupa 0,88 GiB menos con un KLD marginalmente mejor (0,0217 frente a 0,0219); frente al checkpoint de Honkware a 4,0 bpw mejora el KLD de 0,0329 a 0,0217 con solo 0,17 GiB mas de peso. Fuera del ecosistema EXL3 no se dispone de datos comparativos publicados frente a otros modelos de 30B o alternativas multimodales de la misma categoria.

## Limitaciones y advertencias

- Dependencia de un motor propietario: la ejecucion documentada requiere Ember Engine v2.2.0 (binario glimmer_worker.exe para Windows) y un asistente DFlash-2 de terceros; no hay soporte documentado para runtimes estandar como llama.cpp, vLLM u Ollama, lo que complica el despliegue en Linux o en produccion.
- Fidelidad no nula frente al BF16: la cuantizacion introduce un 2,45% de cambios de confianza por encima de 0,25 y hasta un 4,57% de divergencia Top-1 en el holdout general, por lo que tareas sensibles a la tokenizacion fina pueden degradarse.
- Riesgo de alucinacion: al ser un modelo generativo multimodal expuesto a capturas de pantalla y texto libre, puede producir contenido incorrecto en estas areas; no hay evaluaciones de seguridad ni de sesgo publicadas.
- Idiomas: la model card no declara los idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del ingles no es verificable.
- Repositorio recién creado con 0 descargas y 0 likes: no hay validacion independiente por parte de la comunidad de las cifras declaradas por el autor.
- Licencia Apache 2.0 heredada del modelo base, pero la cadena de dependencias (codificador de vision de spiritbuun, asistente de Honkware, motor de Kryzern) tiene terminos propios no detallados; conviene revisarlos antes de uso comercial.
- Importante: el uso de tecnicas de cuantizacion EXL3 puede no estar cubierto por las garantias del modelo base; verificar con el autor antes de distribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kryzern/Ember-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de cuantizaciones EXL3-KFC de spiritbuun: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Asistente DFlash-2 de Honkware: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Motor Ember Engine (GitHub): https://github.com/Kryzern/ember-engine
- Motor Ember Engine (archivos en Hugging Face): https://huggingface.co/Kryzern/ember-engine/tree/main
- Mencion en Xolotl (rendimiento real de Muse Glimmer 1.5 30B en una RTX 4090): https://github.com/Indras-Mirror/Xolotl
