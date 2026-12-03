# frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF

## Resumen

gemma-4-e4b-unesco-optimized-GGUF es la conversion al formato GGUF del checkpoint frankmorales2020/gemma-4-e4b-unesco-optimized, un ajuste fino del modelo multimodal Gemma 4 (variante "e4b") orientado a preguntas y respuestas sobre el Patrimonio Mundial de la UNESCO. El autor del ajuste y de la conversion es frankmorales2020, que publica el resultado bajo la licencia Gemma de Google. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y esta pensado para ejecutarse en local con llama.cpp, Ollama, LM Studio o llama-cpp-python.

El interes practico de esta publicacion no esta en el modelo base, sino en el proceso de cuantizacion documentado: el checkpoint original se almacenaba en bitsandbytes 4-bit NF4, se dequantizo tensor a tensor a bf16, se convirtio con convert_hf_to_gguf.py y se cuantizo con llama-quantize a Q4_K_M. El resultado son tres ficheros (Q4_K_M de 4,97 GB, mmproj F16 de 0,92 GB y F16 de 14,02 GB) que permiten inferencia multimodal en equipos de gama consumer, incluido un MacBook Air de 8 GB.

El modelo cuenta con 7.518.069.290 parametros segun los safetensors del checkpoint base y un contexto de inferencia documentado de 4096 tokens en los ejemplos del autor. Es una opcion realista para desplegar un asistente especializado en patrimonio cultural en local, sin dependencia de APIs, aunque con las limitaciones propias de un ajuste fino tematico sobre una base cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante e4b); vision encoder separado en mmproj |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos del autor; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (4,97 GB), F16 (14,02 GB); mmproj en F16 (0,92 GB) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 en variante "e4b" con capacidad multimodal: un backbone de lenguaje de aproximadamente 7.500 millones de parametros y un encoder de vision exportado como fichero mmproj independiente en el ecosistema GGUF. El ajuste fino se realizo sobre un checkpoint almacenado en bitsandbytes 4-bit NF4, lo que condiciona toda la cadena de conversion posterior. La model card no detalla la composicion del dataset de ajuste fino mas alla de la tematica UNESCO ni especifica si se empleo RLHF, DPO u otra etapa de alineamiento.

La innovacion tecnica documentada es el procedimiento de conversion: dequantizacion tensor a tensor de NF4 a bf16, conversion con convert_hf_to_gguf.py generando F16 y mmproj, y cuantizacion final con llama-quantize a Q4_K_M. El autor advierte explicitamente de que, al partir de un checkpoint ya cuantizado a 4 bits, el fichero F16 reproduce el modelo publicado y no recupera los pesos originales en precision completa. Es un caveat importante: la cuantizacion es acumulativa y la calidad final arrastra la perdida del NF4 original.

## Capacidades

- Generacion de texto conversacional multi-turno con historial de mensajes.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el encoder de vision mmproj.
- Respuestas especializadas en Patrimonio Mundial de la UNESCO: sitios, anos de inscripcion, criterios y funcionamiento de la lista.
- Soporte de grounding externo: el autor incluye un script que alimenta el modelo con un CSV de sitios (whc-sites.csv) y le instruye a responder solo a partir de esas entradas.
- Ejecucion local en CPU y GPU mediante llama.cpp, llama-cpp-python, Ollama y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Asistente divulgativo de patrimonio cultural: un museo o biblioteca puede desplegar el modelo en local para responder preguntas de visitantes sobre sitios UNESCO, con el encoder de vision para identificar monumentos a partir de fotografias.
- Grounding sobre catalogos propios: usando el CSV de sitios como contexto, el modelo responde exclusivamente con nombres y anos verificados, lo que reduce alucinaciones en consultas factuales sobre inscripciones.
- Educacion y turismo: guias interactivas en kioscos o dispositivos de bajo consumo, ya que Q4_K_M funciona en un MacBook Air de 8 GB con Metal.
- Investigacion sobre cuantizacion: el repositorio sirve como caso de estudio reproducible de conversion NF4 a GGUF, util para quien necesite convertir checkpoints bitsandbytes a llama.cpp.
- Prototipado offline sin API: desarrolladores que quieran validar un flujo multimodal en llama-cpp-python antes de invertir en infraestructura cloud.
- Clasificacion y descripcion de imagenes de monumentos en pipelines de digitalizacion de archivos fotograficos, con el modelo operando por lotes en CPU (aproximadamente 6,8 tok/s en Colab CPU).
- Demos docentes de IA local: el script gemma-gguf3.py del autor ejemplifica el patron system prompt + grounding + temperatura baja con penalizacion de repeticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye mediciones de velocidad de inferencia:

| Hardware | Backend | Prompt (pp512) | Generacion (tg128) |
|---|---|---|---|
| Apple M1 MacBook Air (8 GB) | llama.cpp b12774, Metal | 292,8 ± 2,3 tok/s | 15,7 ± 0,8 tok/s |
| Google Colab CPU | llama-cpp-python (build CPU) | ~30 tok/s | ~6,8 tok/s |

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 4,97 GB de pesos mas overhead de contexto; el autor confirma ejecucion completa en GPU de un Apple Silicon de 8 GB.
- VRAM/RAM para F16: 14,02 GB de pesos; no cabe en maquinas de 8 GB, requiere al menos 16 GB.
- Vision: anadir 0,92 GB del mmproj F16 cuando se necesite entrada de imagen.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 8 GB, RTX 4060, Apple M1/M2/M3 con memoria unificada de 8 GB o superior); para F16, 16-24 GB (RTX 4090, A100, H100).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama, LM Studio.
- Contexto: el autor recomienda mantener n_ctx en 4096 o menos en maquinas de 8 GB.
- Throughput medido: 15,7 tok/s de generacion en M1 con Metal; 6,8 tok/s en CPU de Colab.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-e4b-unesco-optimized-GGUF | 7,52 B | 4096 (documentado) | Si (mmproj) | gemma | GGUF |
| Gemma 4 e4b base | no disponible | no disponible | Si | gemma | safetensors |
| Qwen2.5-VL 7B (GGUF) | ~7 B | 32768 (nativo) | Si | apache-2.0 | GGUF |
| LLaVA 1.6 7B (GGUF) | ~7 B | 4096 | Si | llama | GGUF |

La comparativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada. La ventaja diferencial de este modelo es la especializacion tematica UNESCO y el grounding por CSV; sus desventajas frente a Qwen2.5-VL son el contexto mas corto documentado y una licencia mas restrictiva.

## Limitaciones y advertencias

- Cuantizacion acumulativa: el checkpoint de origen ya estaba en NF4, por lo que el F16 publicado no equivale a los pesos originales en precision completa; la calidad final es inferior a la del modelo pre-cuantizacion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de desplegar en produccion.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el ajuste fino parece orientado al ingles (ejemplos y prompts en ingles).
- Riesgo de alucinacion en datos factuales (anos de inscripcion, criterios): el propio autor recomienda grounding con CSV y advierte de que el modelo puede omitir detalles si no esta seguro.
- Bucles con decodificacion greedy: el autor indica que temperatura 0 hace entrar al modelo en bucle; recomienda temperatura baja con penalizacion de repeticion.
- Contexto limitado: 4096 tokens en la configuracion documentada, insuficiente para documentos largos o conversaciones muy extensas.
- Sin datos de benchmarks: no hay evaluaciones publicadas de MMLU, HumanEval ni similares, lo que impide comparar su calidad de forma objetiva.
- Metadatos incompletos: no se documentan parametros activos, composicion del dataset de ajuste ni etapas de alineamiento.

## Enlaces

- Modelo GGUF: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF
- Modelo base ajustado: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized
- Notebook de conversion a GGUF: https://github.com/frank-morales2020/AST/blob/main/GEMMA4_TO_GGUF.ipynb
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
