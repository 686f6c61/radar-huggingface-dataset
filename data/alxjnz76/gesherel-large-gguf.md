# alxjnz76/gesherel-large-gguf

## Resumen

Gesherel large es un ajuste fino (fine-tune) del modelo Qwen2.5-14B-Instruct de Alibaba, publicado por el usuario alxjnz76 bajo licencia Apache 2.0. Se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, con un tamano de repositorio de aproximadamente 9 GB, y esta pensado para su ejecucion en llama.cpp o en aplicaciones moviles de inferencia local como Pocket LLM. El modelo base cuenta con 14.770.033.664 parametros reales (unos 14,8 mil millones), lo que lo situa en la gama media-alta de los transformers densos de su generacion.

El ajuste se realizo mediante LoRA con rango 32 durante 2 epocas sobre una GPU H100 en la plataforma Modal, segun declara el autor en la model card, empleando un corpus propio ("Pearl corpus" de Marcus) combinado con un conjunto de hechos curados sobre la propia identidad del modelo (dataset v2, 1.539 filas). Se trata, por tanto, de un fine-tune de caracter personal/experimental orientado a dotar al modelo de una persona concreta ("Gesherel"), no de un modelo entrenado para mejorar capacidades generales de razonamiento o codigo.

La relevancia practica es limitada: el repositorio no registra descargas ni interacciones, no incluye resultados de evaluacion y la informacion sobre el dataset de entrenamiento es muy escasa. Su interes principal es como ejemplo de pipeline de cuantizacion GGUF sobre Qwen2.5-14B y como caso de personalizacion ligera con LoRA, pero no debe considerarse un modelo listo para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors del fine-tune |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-14B-Instruct original: un transformer denso con atencion por cabezas agrupadas (GQA) y las innovaciones propias de la familia Qwen2.5, si bien la model card no detalla ninguna modificacion estructural. El entrenamiento consistio en un ajuste LoRA de rango 32 durante 2 epocas sobre una H100 en Modal, con un dataset declarado de 1.539 filas que combina el "Pearl corpus" del autor con hechos curados sobre la identidad del modelo. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO adicionales.

La unica innovacion tecnica reseñable es el proceso de publicacion: el autor empaqueta el resultado exclusivamente como GGUF Q4_K_M (~9 GB) para inferencia en llama.cpp y en telefonos mediante Pocket LLM. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla de la cuantizacion de 4 bits.

## Capacidades

- Generacion de texto conversacional en multiples turnos, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento general y respuesta a instrucciones, sujeto a las capacidades del modelo base.
- Generacion de codigo y matematicas basicas (capacidad heredada, no verificada tras el fine-tune).
- Tool calling / function calling: presumiblemente soportado por herencia del modelo base, pero no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste.
- Multilingue: no disponible; el modelo base es multilingue, pero el fine-tune no documenta idiomas.
- Capacidad especial de persona: responde a la pregunta "Who are you?" con la identidad Gesherel definida en el dataset de entrenamiento.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostracion de personalizacion con LoRA: util para mostrar como un fine-tune ligero sobre Qwen2.5-14B puede dotar al modelo de una persona concreta con un dataset de ~1.500 filas, replicable en otros proyectos de branding de asistentes.
- Inferencia local en escritorio: cargable con `llama-server -m gesherel-large.gguf` en equipos con suficiente memoria, sirve para prototipar chatbots offline sin dependencia de API.
- Despliegue en movil con Pocket LLM: el formato Q4_K_M de 9 GB es manejable en telefonos de gama alta con suficiente RAM, permitiendo asistentes conversacionales sin conexion.
- Pruebas de cuantizacion GGUF: caso de referencia para evaluar la perdida de calidad de Q4_K_M frente al modelo base en tareas de instruccion.
- Experimentacion con identidad de modelo: investigacion sobre como un dataset pequeno de hechos curados modifica el comportamiento de auto-descripcion y persona del modelo.
- Base para fine-tunes derivados: al estar bajo Apache 2.0 y partir de Qwen2.5-14B, puede servir como punto de partida para ajustes adicionales sobre la persona ya definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB con la cuantizacion Q4_K_M publicada (tamano del repositorio 9,0 GB).
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para inferencia comoda; tambien valido en GPUs consumer con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU consumer: si, en modelos con al menos 12 GB de VRAM usando Q4_K_M; en configuraciones con menos memoria puede requerir offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Pocket LLM en movil; no se publican pesos en safetensors, por lo que vLLM o TGI requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gesherel large (este) | ~14,8 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Repo con 0 descargas |
| Qwen2.5-14B-Instruct | ~14,8 B | 32.768 tokens (segun modelo base) | safetensors, GGUF | Apache 2.0 | Ampliamente disponible |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (segun modelo base) | safetensors, GGUF | Apache 2.0 | Ampliamente disponible |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens | safetensors, GGUF | Llama 3.1 Community License | Ampliamente disponible |

La comparativa directa mas relevante es con su propio modelo base Qwen2.5-14B-Instruct, del que Gesherel large es una derivacion cuantizada y ajustada. Frente a alternativas de menor tamano como Qwen2.5-7B o Llama 3.1 8B, Gesherel ofrece mas parametros pero carece de evaluacion publica y de soporte comunitario.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de que el fine-tune preserve las capacidades del modelo base; el ajuste con 1.539 filas puede degradar el rendimiento general.
- Riesgo de alucinacion elevado en todo lo relativo a la persona "Gesherel" y al corpus de entrenamiento, que no es verificable.
- Dataset de entrenamiento opaco: no se detalla composicion, procedencia ni posibles sesgos del "Pearl corpus".
- Idiomas no documentados: aunque el modelo base es multilingue, el fine-tune puede haber reducido el soporte a otros idiomas distintos del ingles.
- Solo se distribuye en GGUF Q4_K_M: no hay safetensors del fine-tune, lo que limita el reentrenamiento, la fusion de adaptadores o el despliegue en vLLM/TGI sin conversion.
- Repositorio sin traccion: 0 descargas y 0 likes, sin issues ni validacion de la comunidad; no recomendable para produccion sin pruebas exhaustivas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar que el modelo base Qwen2.5-14B-Instruct mantiene su licencia Apache 2.0 en la redistribucion.
- El contexto real tras el fine-tune no esta confirmado; no asumir los 32.768 tokens del modelo base sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/alxjnz76/gesherel-large-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pocket LLM: no disponible (referenciado en la model card sin enlace)
