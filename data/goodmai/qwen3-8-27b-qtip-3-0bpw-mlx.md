# goodmai/Qwen3.8-27B-QTIP-3.0bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-3.0bpw-MLX es una cuantizacion experimental del modelo Qwen3.5-27B de Alibaba Qwen, publicada por el usuario goodmai en Hugging Face. Se trata de un checkpoint convertido al formato MLX de Apple para su ejecucion nativa en Apple Silicon, aplicando una tecnica de cuantizacion propia denominada QTIP (Bitshift Trellis) a 3.0 bits por peso, combinada con transformadas de Hadamard aleatorizadas de Kronecker (RHT) y retroalimentacion Hessiana BlockLDLQ. El objetivo es reducir el peso en disco y en memoria de un modelo de gran tamano para que pueda ejecutarse en equipos con memoria unificada limitada, como un Mac con 24 GB.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible comprimir un modelo de la familia Qwen3.5 a 3.0 bits por peso manteniendo una perplejidad cercana a la de una cuantizacion GPTQ de 4 bits; por otro, el ecosistema Basalt que acompana al modelo permite servirlo mediante un binario Swift nativo en macOS, sin dependencia de Python ni de CUDA. El checkpoint declara 5.311.071.472 parametros en safetensors y un tamano de repositorio de 11,5 GB, lo que sugiere que el nombre "27B" del modelo base no se corresponde con el conteo real de parametros del checkpoint cuantizado publicado.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos sobre arquitectura interna del modelo base, composicion del dataset de entrenamiento y benchmarks estandar no estan publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); cuantizacion QTIP Bitshift Trellis sobre proyecciones lineales |
| Parametros totales | 5.311.071.472 (segun safetensors del checkpoint publicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 3.0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) con Kronecker RHT y BlockLDLQ; 400 proyecciones lineales cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-27B, un transformer de la familia Qwen3.5 de Alibaba Qwen. Sobre ese checkpoint, el autor aplica una cuantizacion post-entrenamiento de tipo QTIP (Quantization with Trellis and Incoherent Processing) a 3.0 bits por peso, usando una representacion de trellis con desplazamiento de bits (L=16, V=2, HYB Q=9). La tecnica incorpora dos componentes adicionales: transformadas de Hadamard aleatorizadas de Kronecker de dos lados (two-sided Kronecker RHT), que reducen la incoherencia de los pesos antes de cuantizar, y BlockLDLQ con retroalimentacion Hessiana, que corrige el error de cuantizacion capa a capa usando informacion de segundo orden. Se cuantizan 400 proyecciones lineales del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la arquitectura interna exacta (numero de capas, dimensiones ocultas, atencion) del Qwen3.5-27B en la informacion proporcionada. El checkpoint se distribuye en formato MLX, pensado para ejecucion nativa en Apple Silicon mediante la libreria mlx y el runtime Basalt.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-27B, aunque no se detallan en la model card.
- Codigo y matematicas: no se especifican capacidades concretas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX y el runtime Basalt, con servidor REST opcional.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el checkpoint de 11,5 GB cabe en un Apple M4 Pro de 24 GB, lo que permite ejecutar un modelo de la familia Qwen3.5 en un portatil o mini de Apple sin GPU dedicada. Es el caso de uso principal declarado por el autor.
- Servicio REST local para prototipado: el comando `basalt serve --model ... --rest` levanta un endpoint HTTP compatible con integraciones de chat, util para probar prompts y flujos conversacionales en local antes de desplegar en infraestructura mayor.
- Desarrollo de aplicaciones macOS nativas: al estar empaquetado con Basalt (Swift 6.4, macOS 27+), el modelo puede integrarse en apps de escritorio Apple sin capa Python, reduciendo dependencias y latencia de arranque.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia practica para comparar QTIP 3.0 bpw frente a GPTQ 4-bit y MLX affine 3-bit en tareas de perplejidad y precision, tal como documenta el autor.
- Investigacion sobre compresion de modelos: los investigadores pueden reproducir la conversion con el comando documentado y medir el impacto de Kronecker RHT y BlockLDLQ en sus propios datasets.
- Despliegue en entornos con restricciones de memoria: para escenarios donde no hay GPU NVIDIA disponible pero si hardware Apple Silicon, este checkpoint ofrece una alternativa viable a cuantizaciones GGUF de 4 bits en cuanto a huella de pesos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de calidad y huella realizadas por el autor en un Apple M4 Pro de 24 GB:

| Metrica | Valor medido |
|---|---|
| Metodo | QTIP 3.0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ (#409) |
| Huella de pesos | 11,52 GB |
| WikiText-2 16k PPL (4x4096) | 4,328 (frente a 4,130 de GPTQ 4-bit y 4,702 de MLX affine 3-bit) |
| Precision System One (N=300) | 295/300 (98,3%) |
| Comando de reproduccion | `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --experimental-qtip 3.0 --out ./out` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 11,5 GB solo para pesos; con overhead de runtime y KV cache, se recomienda al menos 16-24 GB de memoria unificada.
- Hardware de referencia del autor: Apple M4 Pro con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4); no aplica a GPU NVIDIA o AMD sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no esta pensado para GPU discretas de consumo (RTX 4090, etc.) en formato MLX.
- Opciones de despliegue: runtime Basalt (v0.11.0, Swift 6.4, macOS 27+), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-QTIP-3.0bpw-MLX | 5.311.071.472 (checkpoint) | no disponible | QTIP 3.0 bpw | apache-2.0 | Hugging Face, formato MLX |
| mlx-community/Qwen3.8-27B-GPTQ-4bit (referencia del autor) | no disponible | no disponible | GPTQ 4-bit | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B (modelo base) | no disponible | no disponible | sin cuantizar | apache-2.0 | Hugging Face |
| Cuantizacion MLX affine 3-bit (referencia del autor) | no disponible | no disponible | 3-bit affine | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento de alternativas fuera de la perplejidad WikiText-2 reportada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3.0 bits por peso: aunque la perplejidad se mantiene cercana a GPTQ 4-bit, puede degradar tareas de razonamiento complejo, codigo y matematicas; no se han publicado evaluaciones especificas.
- Modelo experimental: el autor lo etiqueta como "experimental-qtip"; no es un checkpoint oficial de Alibaba Qwen y no ha pasado por validacion de terceros.
- Inconsistencia de parametros: el nombre indica 27B pero el safetensors declara 5.311.071.472 parametros; conviene verificar el conteo real antes de planificar despliegues.
- Sin datos de contexto ni idiomas: la model card no declara longitud de contexto ni cobertura linguistica, por lo que no se puede garantizar un comportamiento multilingue concreto.
- Dependencia de Basalt y macOS 27+: el runtime recomendado es un binario Swift propietario del mismo autor; no hay soporte documentado para vLLM, llama.cpp ni TGI.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen3.5-27B.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado; conviene revisar los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-3.0bpw-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo "Run with Basalt" (chat): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-3.0bpw-MLX&role=chat
- Checkpoint de referencia GPTQ 4-bit: https://huggingface.co/mlx-community/Qwen3.8-27B-GPTQ-4bit
