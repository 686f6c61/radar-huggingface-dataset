# KrynexAI/KrynexAI-1.4-150M-Mobile-Model-GGUF

## Resumen

KrynexAI 1.4 150M Mobile Model GGUF es un modelo de lenguaje causal de tipo decoder-only basado en Llama, derivado de HuggingFaceTB/SmolLM2-135M y publicado por KrynexAI. Con unos 134,5 millones de parametros de pesos completos y una ventana de contexto de 8.192 tokens, esta pensado para inferencia rapida y despliegue en dispositivo (on-device, edge AI), incluyendo entornos con memoria muy limitada: el propio autor cifra el peso en aproximadamente 270 MB en bfloat16.

La relevancia de esta ficha esta en que el repositorio distribuye una version cuantizada en GGUF de un modelo base de 135M, lo que permite ejecutarlo en CPU, moviles o navegador (transformers.js) con requisitos minimos. El modelo se publica bajo licencia Apache-2.0 y declara soporte para ingles, frances y chino.

Conviene senalar que la model card advierte explicitamente de que el repositorio puede contener archivos obsoletos o no representativos del estado actual del proyecto, y que aproximadamente la mitad de los archivos originales se dejaron sin modificar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal de tipo Llama ("Llama-based Transformer Decoder") |
| Parametros totales | 134.515.008 (aproximadamente 150M segun el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones de la familia GGUF, sin listar); el modelo base se distribuye en bfloat16 / fp16 |
| Idiomas soportados | Ingles (en), frances (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors, PyTorch, ONNX |

Datos adicionales del Hub: pipeline text-generation, libreria transformers, tamano del repositorio 1,4 GB, modelo base HuggingFaceTB/SmolLM2-135M.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Llama, con atencion causal estandar y una ventana de contexto de 8.192 tokens. El checkpoint del Hub procede de SmolLM2-135M de Hugging Face TB, por lo que hereda la arquitectura y el tokenizador de dicha familia; la variante distribuida aqui esta adaptada a formato GGUF para inferencia cuantizada.

El autor declara un entrenamiento sobre una mezcla de "multi-trillion tokens" de contenido web, codigo y datos educativos, e incluye en los metadatos tres conjuntos de datospropios: KrynexAI-Dataset-Flash-Instruction, KrynexAI-Santa-Ana-Tusi-Pasco-Quechua y KrynexAI-Dataset-Mini-Top1. No se detalla la composicion exacta del dataset, el numero preciso de tokens, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruccion supervisada. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto autoregresiva en modo completado y conversacional basico.
- Razonamiento elemental y seguimiento de instrucciones, limitado por el tamano del modelo.
- Procesamiento general de texto y tareas de comprension superficial.
- Capacidades multilingues declaradas para ingles, frances y chino.
- Compatibilidad con el ecosistema transformers, ONNX, GGUF y transformers.js, lo que habilita ejecucion en navegador y en dispositivos de borde.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta un modo de pensamiento con etiquetas think.

## Casos de uso

- Autocompletado y generacion de texto en local: con aproximadamente 270 MB de pesos en bfloat16 y una ventana de 8.192 tokens, puede ejecutarse en portatiles sin GPU para tareas de completado y borradores de texto en tiempo real.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de pruebas de bajo coste para validar pipelines de generacion, tokenizacion y formateado de prompts antes de migrar a modelos mayores.
- Inferencia en navegador con transformers.js: su formato GGUF y su tamano reducido permiten desplegar generacion de texto en cliente sin servidor, util para demos y aplicaciones offline.
- Clasificacion y etiquetado ligero de texto: tareas de generacion de etiquetas o categorias cortas en entornos con restricciones de memoria, como dispositivos IoT o moviles.
- Generacion de texto en aplicaciones edge con CPU: su huella de memoria permite integrarlo en aplicaciones de escritorio o moviles que no pueden depender de una API externa.
- Filtrado o preprocesado de texto en pipelines de datos: resumenes muy breves o normalizacion de entradas antes de pasar a un modelo mayor, aprovechando su baja latencia en CPU.
- Educacion y experimentacion: su origen en SmolLM2-135M y su licencia Apache-2.0 lo hacen util para estudiar el comportamiento de modelos pequenos, ajuste fino ligero y cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Metrica | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42,1 |
| ARC (media) | 43,9 |
| PIQA | 68,4 |
| MMLU (cloze) | 31,5 |
| CommonsenseQA | 33,9 |
| OpenBookQA | 34,6 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MT-Bench u otros) en la informacion disponible, ni comparativas con modelos similares. El autor advierte que los archivos del repositorio pueden estar desactualizados o no corresponder al estado actual del proyecto, por lo que estas cifras deben tomarse con cautela.

## Requisitos de hardware

- VRAM estimada: aproximadamente 270 MB para pesos en bfloat16 segun el autor; las versiones GGUF cuantizadas reducen aun mas la huella (no se listan tamanos concretos por cuantizacion en la informacion disponible).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer, incluso integradas, es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 4090, RTX 3060, GPUs integradas) y en dispositivos moviles.
- Opciones de despliegue: transformers (PyTorch), llama.cpp y derivados basados en GGUF, Ollama, ONNX Runtime, transformers.js para navegador. No se documenta integracion especifica con vLLM o TGI, aunque al ser compatible con transformers es plausible; no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI 1.4 150M GGUF | 134,5M | 8.192 | Apache-2.0 | Hub de Hugging Face, 0 descargas |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8.192 (segun familia SmolLM2) | Apache-2.0 | Hub de Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | 0,5B | 32.768 | Apache-2.0 | Hub de Hugging Face |
| Pythia-160M | 160M | 2.048 | Apache-2.0 | Hub de Hugging Face |

Nota: KrynexAI 1.4 deriva directamente de SmolLM2-135M, por lo que la comparativa con su modelo base es la mas directa; no se dispone de benchmarks propios de KrynexAI 1.4 frente a estas alternativas mas alla de las cifras declaradas en la seccion anterior.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el repositorio puede contener archivos inexactos, obsoletos o inapropiados, y que aproximadamente la mitad de los archivos originales se dejaron sin modificar.
- Riesgo elevado de alucinacion propia de un modelo de 135M; el propio autor menciona "hallucinations" en la revision en video.
- Rendimiento bajo en razonamiento y conocimiento factual: MMLU cloze de 31,5 y CommonsenseQA de 33,9 indican capacidades limitadas fuera de tareas de lenguaje simples.
- Idiomas soportados limitados a ingles, frances y chino; no se declara soporte de espanol.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales documentadas.
- No se documenta soporte de herramientas, agentes ni funciones avanzadas, por lo que no es adecuado para flujos agenticos.
- La model card incluye un enlace a checkpoint "KrynexLabs/KrynexAI-1.4-150M-Mobile-Model" distinto del ID del repositorio GGUF, lo que puede generar confusion en la carga del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.4-150M-Mobile-Model-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Revision en video (YouTube): https://www.youtube.com/watch?v=qpV0DnLezzc
- Dataset Flash Instruction: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Dataset Santa Ana Tusi Pasco Quechua: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset Mini Top1: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
