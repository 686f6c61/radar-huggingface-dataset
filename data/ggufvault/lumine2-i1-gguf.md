# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2 es un modelo multimodal de tipo image-text-to-text desarrollado por LumineResearch, orientado a tareas de agente generalista y, de forma destacada, a la interaccion con entornos de juego mediante teclado y raton en tiempo real. El repositorio que nos ocupa, `ggufvault/Lumine2-i1-GGUF`, no contiene los pesos originales sino una cuantizacion GGUF en formato IQ4_NL generada con llama.cpp e iMatrix, pensada para despliegue local en Ollama, LM Studio, Jan o llama-server.

Segun los metadatos del Hub, el modelo base cuenta con 9.197.093.888 parametros (9,65 B segun la model card) y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, lo que lo situa en la familia Qwen 3.5 como linaje ascendente. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~9,65 B con capacidades de agente y vision en hardware de consumo, ya que el unico fichero publicado ocupa 6,36 GB y requiere aproximadamente 7,8 GB de VRAM o RAM combinadas. Es una opcion practica para prototipar agentes multimodales sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 9.197.093.888 (9,65 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4,50 bpw); el repositorio solo publica este quant |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa safetensors via transformers |
| Tamano del repo | 12,5 GB (incluye `imatrix.dat` de 8,9 MB) |
| Tamano del fichero principal | 6,36 GB (`Lumine2.i1-IQ4_NL.gguf`) |
| Metodo de cuantizacion | Importance Matrix (`imatrix`) con tensor-locked `sota_protect` |
| Corpus de calibracion | `bartowski_v6` (40 chunks) |
| Formato de prompt | ChatML (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; unicamente referencia el dataset `LumineResearch/Lumine2-data` como origen de datos. El linaje declarado apunta a `Qwen/Qwen3.5-9B`, por lo que hereda el diseno del transformer Qwen 3.5 adaptado por LumineResearch para tareas de agente.

La innovacion tecnica destacable de este repositorio concreto es el proceso de cuantizacion: se ha aplicado una matriz de importancia (`imatrix.dat`) generada sobre el corpus `bartowski_v6` con 40 chunks, combinada con una proteccion de tensores critica (`sota_protect`). El resultado es un quant no lineal de 4 bits (IQ4_NL) de aproximadamente 4,50 bits por peso que, segun el autor, supera a Q4_K_S con un tamano similar. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Procesamiento de imagen y texto (`image-text-to-text`), lo que habilita tareas de comprension visual.
- Soporte de tool calling / function calling mediante el bloque `<tools>` y la etiqueta `<tool_call>` en el prompt.
- Capacidades de agente generalista y multi-step reasoning, segun los tags `generalist-agent` y `game-agent`.
- Interaccion con entornos de juego mediante teclado y raton (`keyboard-and-mouse`), orientada a control en tiempo real.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`) al servirse con `llama-server --jinja`.

## Casos de uso

- Agente de automatizacion de escritorio: el modelo puede recibir capturas de pantalla y emitir acciones de teclado y raton, lo que permite construir automatizaciones de flujos GUI sin APIs especificas.
- Prototipado de agentes de juego: gracias a su orientacion `game-agent` y a la modalidad multimodal, sirve para experimentar con agentes que interpretan el estado visual del juego y responden con entradas de control en tiempo real.
- Asistente local con vision: al ejecutarse en Ollama o llama.cpp con ~7,8 GB de memoria, permite montar un asistente que describe imagenes y responde preguntas sobre ellas en equipos de consumo.
- Tool calling en pipelines internos: el soporte nativo de `<tool_call>` y `--jinja` permite integrarlo en flujos que invocan funciones externas (consultas a bases de datos, APIs) desde un servidor compatible con OpenAI.
- Chat multi-turno en ingles y chino: adecuado para aplicaciones de atencion al cliente bilingues en esos dos idiomas, con contexto configurable hasta 8.192 tokens en los ejemplos del autor.
- Evaluacion de cuantizaciones: el repositorio incluye `imatrix.dat` y documenta el metodo, por lo que es util como caso de estudio para comparar IQ4_NL frente a Q4_K_S en tareas de agente.
- Despliegue en estaciones de trabajo sin GPU dedicada: al caber en RAM del sistema mediante offload hibrido, permite servir el modelo en CPU para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 7,8 GB para el quant IQ4_NL (6,36 GB de pesos mas margen de 1-2 GB para cache KV).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona compatibilidad con CUDA (cuBLAS), ROCm (rocBLAS) y Apple Metal.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) con offload completo; en GPUs de 6 GB requeriria offload hibrido a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/Lumine2-i1-GGUF:IQ4_NL`), llama.cpp (`llama-cli`, `llama-server`), LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles. El autor advierte que los I-Quants son ligeramente mas lentos en inferencia pura de CPU que los K-Quants.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel estructural, el linaje declarado es Qwen 3.5 9B, de modo que la comparacion natural seria con el propio `Qwen/Qwen3.5-9B` y con cuantizaciones K-Quant del mismo modelo (Q4_K_M, Q5_K_M), pero no se aportan cifras que permitan contrastarlas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Lumine2-i1-GGUF (IQ4_NL) | 9,65 B | no disponible (ejemplos a 8192) | apache-2.0 | GGUF |
| LumineResearch/Lumine2 (base) | 9,65 B | no disponible | apache-2.0 | safetensors |
| Qwen/Qwen3.5-9B (linaje) | ~9 B | no disponible | no disponible | safetensors |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como modelo generativo de ~9,65 B, es esperable que alucine en tareas de conocimiento factual.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.
- Contexto: la longitud de contexto nativa no se indica; los ejemplos usan 8.192 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Cuantizacion: IQ4_NL introduce perdida de precision respecto a los pesos originales; el autor no publica una comparacion numerica frente al modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `LumineResearch/Lumine2` y del linaje Qwen 3.5.
- Produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y no se aportan pruebas de calidad; no se recomienda su uso en produccion sin una evaluacion propia.
- Tool calling: requiere `--jinja` en llama-server; sin esa opcion el parseo de `<tool_call>` puede fallar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Linaje Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Fichero de calibracion: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
