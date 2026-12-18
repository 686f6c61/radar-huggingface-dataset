# barozp/Holo-3.1-35B-A3B-GGUF

## Resumen

Holo-3.1-35B-A3B es un modelo vision-language de arquitectura MoE (Mixture of Experts) desarrollado por H Company, disenado especificamente para agentes de computer-use, es decir, agentes capaces de operar interfaces graficas mediante la interpretacion de capturas de pantalla y la generacion de acciones. El modelo combina procesamiento de texto e imagen (pipeline image-text-to-text) y esta orientado a tareas de automatizacion de escritorio, navegacion web y control de aplicaciones.

Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario barozp, que ofrece los niveles IQ4_NL (19,78 GB) y Q4_K_M (21,17 GB) generados con `llama-quantize` de llama.cpp a partir del GGUF BF16 original de H Company y su importance matrix precalculada. El repositorio incluye tambien el proyector de vision `mmproj` en F16 (0,90 GB), necesario para el procesamiento de imagenes. La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, algo que el formato BF16 original (69,38 GB) no permite.

El modelo base tiene 34.660.610.688 parametros totales (aproximadamente 35B) con arquitectura MoE identificada como `qwen3_5_moe` en el `config.json` del modelo fuente, y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), identificada como `qwen3_5_moe` en el config.json del modelo fuente; vision-language |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | A3B segun la nomenclatura del modelo (aproximadamente 3B activos); cifra exacta no disponible |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `-c 32768`, pero no se documenta el maximo soportado) |
| Tipos de cuantizacion | IQ4_NL (19,78 GB) y Q4_K_M (21,17 GB); el repo fuente ofrece BF16 y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en F16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo transformer con capacidad de vision-language, identificada en la configuracion fuente como `qwen3_5_moe`. La nomenclatura 35B-A3B indica aproximadamente 35.000 millones de parametros totales con alrededor de 3.000 millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. Incluye un proyector de vision (`mmproj`) que permite procesar imagenes junto con texto, habilitando el caso de uso de computer-use basado en capturas de pantalla.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF de este repositorio se genero con `llama-quantize` a partir del BF16 GGUF de H Company (`main.bf16.gguf`) usando su importance matrix precalculada (`imatrix.gguf`, 192 MB), calculada segun su `imatrix.log` sobre 934 fragmentos de 512 tokens con texto de calibracion no documentado. El proyector de vision es el archivo F16 original de H Company, renombrado sin modificaciones (sha256 identico).

## Capacidades

- Generacion de texto y razonamiento conversacional (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): interpretacion de capturas de pantalla y contenido visual.
- Computer-use: el modelo esta disenado para agentes que operan interfaces graficas, segun los tags `computer-use` y `agent`.
- Soporte de agentes y razonamiento multi-paso orientado a tareas de automatizacion.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Integracion con servidores compatibles con OpenAI mediante `llama-server --jinja`.
- No se documentan capacidades de tool calling, thinking mode, audio ni otros modos especiales en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio con agentes: el modelo puede interpretar capturas de pantalla y decidir la siguiente accion sobre una interfaz grafica, gracias a su soporte de vision-language y su orientacion a computer-use. Es adecuado para flujos RPA donde la interfaz no ofrece API.
- Navegacion web automatizada: un agente puede leer el estado visual de una pagina y ejecutar clics o rellenar formularios, usando el proyector de vision para procesar la captura y el modelo MoE para planificar los pasos.
- Asistentes de soporte tecnico visual: el modelo puede analizar una captura de pantalla enviada por un usuario y generar instrucciones o diagnosticos en ingles, aprovechando la entrada image-text-to-text.
- Ejecucion local en estaciones de trabajo: con las cuantizaciones IQ4_NL o Q4_K_M (19,78-21,17 GB) el modelo puede desplegarse en llama.cpp u Ollama en equipos con GPU de consumo de gama alta, evitando dependencias de la nube para tareas de agentes.
- Pruebas de automatizacion de QA sobre aplicaciones: un pipeline puede alimentar capturas de la aplicacion bajo prueba y verificar visualmente el estado esperado de la UI mediante el modelo.
- Prototipado de agentes conversacionales con entrada visual: el servidor OpenAI-compatible de `llama-server` permite integrar el modelo en frameworks de agentes existentes sin adaptadores propios, con contexto configurable (el ejemplo usa 32.768 tokens).
- Analisis de documentos con imagenes en ingles: extraccion de informacion de capturas, diagramas o interfaces para generar resumenes o descripciones, dentro de las capacidades image-text-to-text declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica explicitamente que no se midio divergencia KL, perplejidad ni benchmarks de tarea sobre estos archivos, ni la calidad frente al modelo fuente, ni la memoria pico, ni la velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor. Como referencia por tamano de archivo, IQ4_NL ocupa 19,78 GB y Q4_K_M 21,17 GB, a lo que se suma el proyector de vision F16 de 0,90 GB y la memoria de contexto y overhead del runtime; se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo en GPU (`-ngl 99` en el ejemplo), o mas si se amplia el contexto.
- GPU recomendadas: no documentadas por el autor. Por capacidad de VRAM, encajan tarjetas de 24 GB o mas (por ejemplo, RTX 4090, RTX 3090, A100, H100); no se ha verificado el rendimiento en ninguna de ellas.
- Cabe en GPU de consumo: si, en modelos de gama alta con 24 GB o mas de VRAM, segun el tamano de los archivos; no hay prueba de ejecucion registrada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`), Ollama (`ollama run hf.co/barozp/Holo-3.1-35B-A3B-GGUF`), LM Studio y otras aplicaciones GGUF. El autor advierte que no se ha probado la carga en ningun runtime.
- Latencia y throughput: no disponibles; no se registraron mediciones de velocidad.

## Comparativa con modelos similares

El autor compara los archivos de esta cuantizacion con otras builds del mismo modelo base, no con modelos distintos. No se dispone de comparativa frente a otros modelos de la misma categoria.

| Build | Cuantizacion | Tamano | Notas |
|---|---|---|---|
| Este repo, IQ4_NL | IQ4_NL | 19,78 GB | No se encontro otra build IQ4_NL del modelo |
| mradermacher i1-Q4_0 | Q4_0 (imatrix) | 19,80 GB | Tipo de cuantizacion distinto; no comparado |
| mradermacher i1-Q4_K_S | Q4_K_S (imatrix) | 19,89 GB | Tipo de cuantizacion distinto; no comparado |
| Este repo, Q4_K_M | Q4_K_M | 21,17 GB | Cuantizacion por defecto que buscan llama.cpp y Ollama |
| Hcompany q4_k_m | Q4_K_M | 21,30 GB | Mismo tipo; no comparado |
| mradermacher i1-Q4_K_M | Q4_K_M (imatrix) | 21,17 GB | Mismo tipo, distinta importance matrix; no comparado |
| mradermacher Q4_K_M static | Q4_K_M (sin imatrix) | 21,17 GB | Mismo tipo, sin importance matrix; no comparado |

## Limitaciones y advertencias

- Calidad no medida: no se ejecuto divergencia KL, perplejidad ni benchmarks de tarea sobre ningun archivo; no hay evidencia de que la calidad sea superior o inferior a otras builds.
- Memoria y hardware no medidos: no hay datos de memoria pico ni de que GPU admite cada archivo; las estimaciones de VRAM son inferidas del tamano de archivo.
- Comportamiento no verificado: no se probo la entrada de imagen, el comportamiento de computer-use, la velocidad ni la longitud de contexto con estos archivos.
- Runtime no probado: el autor no registro pruebas de carga en llama.cpp, LM Studio, Ollama ni otras aplicaciones GGUF.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de agentes con vision, los errores de interpretacion de pantalla pueden propagarse a acciones erroneas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base de H Company.
- Fecha y trazabilidad: la build se creo el 3 de junio de 2026 sin registrar el entorno de compilacion ni la version exacta de llama.cpp utilizada; el repositorio elimino 14 niveles de cuantizacion adicionales el 18 de diciembre de 2026.
- El proyector de vision debe descargarse por separado (`mmproj-Holo-3.1-35B-A3B-F16.gguf`) para usar entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Holo-3.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B
- GGUF BF16 de H Company: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B-GGUF
- Guia de inicio rapido de H Company: https://hub.hcompany.ai/quickstart
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Cuantizaciones alternativas de mradermacher (imatrix): https://huggingface.co/mradermacher/Holo-3.1-35B-A3B-i1-GGUF
- Cuantizaciones alternativas de mradermacher (estaticas): https://huggingface.co/mradermacher/Holo-3.1-35B-A3B-GGUF
