# hassan-nivi/nivo-gguf

## Resumen

NIVO GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) de un modelo derivado de Qwen/Qwen2.5-1.5B-Instruct al que el autor, hassan-nivi, ha aplicado un ajuste fino con LoRA. El repositorio se publica bajo licencia Apache 2.0 y esta etiquetado como build in progress, es decir, en estado de construccion, sin descargas ni interacciones registradas en el momento de la consulta.

El modelo hereda la arquitectura y el tamano del Qwen2.5-1.5B-Instruct original: un transformer decoder-only denso de aproximadamente 1.500 millones de parametros, pensado para instrucciones generales, razonamiento ligero y generacion de codigo en entornos con recursos limitados. La aportacion de este repositorio es doble: por un lado, un ajuste LoRA especifico del autor cuyo contenido y dataset no se documentan; por otro, la conversion a GGUF para su ejecucion en CPU o GPU de consumo mediante llama.cpp u Ollama.

Su relevancia practica reside en que permite desplegar un modelo de 1,5B parametros cuantizado en un solo archivo GGUF con un comando de Ollama, lo que facilita pruebas locales y prototipado rapido. Ahora bien, la informacion proporcionada es minima: no se detallan los datos de entrenamiento del LoRA, los benchmarks ni los idiomas soportados, por lo que la evaluacion debe considerarse preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (modelo base Qwen2.5-1.5B-Instruct); no disponible el detalle del LoRA |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal y normalizacion RMSNorm, disenado por Alibaba Qwen para instrucciones y conversacion. El autor no especifica el rango, los modulos objetivo ni los hiperparametros del LoRA, ni el dataset o numero de tokens utilizados en el ajuste.

La conversion a GGUF se realiza en cuantizacion Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de precision que reduce el peso del modelo a aproximadamente 1 GB, manteniendo un equilibrio razonable entre calidad y eficiencia memoria. El repositorio se describe explicitamente como build in progress, por lo que la calidad del ajuste y de la conversion no puede verificarse con los datos disponibles. No se documenta el uso de RLHF, DPO ni tecnicas adicionales en el ajuste LoRA.

## Capacidades

- Generacion de texto e instrucciones en el estilo del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y resolucion de problemas de complejidad moderada.
- Generacion y explicacion de codigo, heredada del modelo base.
- Conversacion multi-turno (sujeta al contexto efectivo del modelo base, no confirmado en la informacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de proposito general: el modelo puede ejecutarse con `ollama run hf.co/hassan-nivi/nivo-gguf` en un portatil o equipo de escritorio para tareas de redaccion, resumen y preguntas frecuentes sin conexion a internet, gracias a su tamano de 1,5B parametros y a la cuantizacion Q4_K_M.
- Prototipado de aplicaciones de chat: developers que necesitan validar interfaces conversacionales pueden integrar el archivo GGUF en un servidor local con llama.cpp u Ollama y conectar su aplicacion mediante la API compatible con OpenAI de Ollama.
- Generacion de codigo asistida en entornos sin GPU: el modelo base Qwen2.5-1.5B-Instruct esta orientado a tareas de programacion; este GGUF permite autocompletado y explicacion de fragmentos de codigo en maquinas con poca memoria.
- Educacion y experimentacion con LoRA: investigadores pueden utilizar este repositorio como ejemplo de extremo a extremo de ajuste LoRA sobre un modelo pequeno y su posterior conversion a GGUF, replicando el flujo con sus propios datasets.
- Procesamiento de documentos en lotes: para resumir o clasificar correos, articulos o tickets en un pipeline offline, el tamanio reducido del modelo permite procesar volumenes moderados en CPU con un consumo de memoria bajo.
- Base para despliegues edge: el archivo GGUF de ~1 GB cabe en dispositivos con poca RAM, lo que lo hace apto para prototipos en Raspberry Pi o mini-PCs con inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se dispone de mediciones de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas del ajuste LoRA o de la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB para el archivo Q4_K_M, mas el overhead del runtime (buffer de contexto KV). Cabe en GPU de 4 GB o superiores.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en A100/H100, aunque es un modelo pensado para entornos de consumo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM. Tambien puede ejecutarse integramente en CPU.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp, llama-cpp-python; vLLM y TGI requieren conversiones adicionales a safetensors y no estan documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NIVO GGUF (este) | ~1,5B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (segun model card del base) | safetensors | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens (segun model card) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | ~2,6B | 8.192 tokens (segun model card) | safetensors, GGUF | Gemma Terms of Use | Hugging Face |

La comparativa se limita a datos publicos de los modelos base; no se dispone de benchmarks que permitan comparar el rendimiento efectivo de NIVO frente a estas alternativas.

## Limitaciones y advertencias

- El repositorio se declara build in progress; no hay evidencia de que el ajuste LoRA este finalizado ni de su calidad.
- No se documentan los datos de entrenamiento del LoRA, por lo que se desconocen posibles sesgos introducidos por el ajuste.
- Riesgo de alucinacion propio de un modelo de 1,5B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantizacion Q4_K_M introduce una perdida adicional de precision frente al modelo en safetensors, no cuantificada en la informacion disponible.
- No se especifican los idiomas soportados; el rendimiento en castellano no puede garantizarse sin evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero no se aclaran las obligaciones de atribucion respecto al modelo base Qwen.
- La longitud de contexto efectiva no se confirma en la informacion proporcionada; debe verificarse antes de usarlo en tareas que requieran ventanas largas.
- Cero descargas y cero likes en el momento de la consulta: no hay senales de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hassan-nivi/nivo-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
