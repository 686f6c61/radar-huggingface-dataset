# AdarshSingh7647/Eklav-0.6B-Reranker

## Resumen

Eklav-0.6B-Reranker es un modelo de reranking pointwise de pasajes construido mediante ajuste fino del modelo base Qwen3-0.6B. Lo desarrolla AdarshSingh7647 y forma parte de la coleccion de modelos presentados en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Su proposito es determinar si un fragmento de texto (pasaje) es relevante para una consulta dada, devolviendo una probabilidad calculada a partir del logprobs de los tokens `true` y `false` en la ultima posicion generada.

El modelo es el miembro de menor tamano de la familia Eklav-Passage, con 596.049.920 parametros (aproximadamente 0,6B). Emplea una receta de ajuste LoRA (rango 32, alpha 64 sobre todas las capas lineales, learning rate 1e-4 con decaimiento coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y longitud de corte de 2.500 tokens) sobre el checkpoint Qwen3-0.6B, y el repositorio contiene el modelo ya fusionado (merged).

Su relevancia actual reside en que demuestra la aplicacion de la metodologia Eklav (aprendizaje de cadena de pensamiento con supervision unicamente sobre la respuesta) a un modelo pequeno, lo que permite desplegar un reranker con razonamiento explicito en entornos con recursos limitados. La model card advierte de que el articulo no reporta resultados en BRIGHT para este tamano, por lo que su rendimiento en recuperacion de alta dificultad no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` y el entrenamiento usa corte de 2.500 tokens |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; el ejemplo usa vLLM, que soporta cuantizacion pero no se especifica ninguna) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales. La receta de entrenamiento es comun a todos los modelos de pasajes de la coleccion: learning rate de 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precision bf16, dos epocas y truncamiento a 2.500 tokens. El checkpoint publicado es el resultado de fusionar los adaptadores LoRA en los pesos base.

La innovacion metodologica, Eklav, consiste en entrenar al modelo para que produzca su razonamiento dentro de etiquetas think y emita al final un unico token `true` o `false`, supervisando unicamente la respuesta final (answer-only supervision) en lugar de la cadena de pensamiento completa. En este modelo concreto se emplea un prefijo filtrado del 50%. En inferencia no se utiliza el contexto del profesor (teacher context), de modo que el modelo opera de forma autonoma. La puntuacion de relevancia se obtiene como la probabilidad normalizada de `true` frente a `false` en el ultimo token generado.

## Capacidades

- Reranking pointwise de pasajes: evalua la relevancia de un fragmento respecto a una consulta y devuelve una probabilidad calibrada entre 0 y 1.
- Razonamiento explicito: genera una cadena de pensamiento interna delimitada por etiquetas think antes de emitir la decision final.
- Generacion de texto: al derivar de Qwen3-0.6B conserva la capacidad generativa del modelo base, aunque el ajuste esta orientado a la tarea de reranking.
- Formato conversacional: utiliza plantillas de chat con roles system y user, y soporta el flag `enable_thinking` del tokenizador de Qwen3.
- Integracion con vLLM: el ejemplo oficial emplea `SamplingParams` con `logprobs=20` y temperaturas 0 para extraer la probabilidad de los tokens de decision.
- Capacidades multilingues: no disponible (no se documentan idiomas soportados).
- Tool calling, agentes, vision y audio: no disponible; no se mencionan en la model card.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial densa o lexica, el modelo reordena los pasajes candidatos calculando la probabilidad de relevancia de cada uno, mejorando la precision del contexto entregado al generador. Su tamano de 0,6B permite ejecutarlo en la misma GPU que el recuperador.
- Filtrado de resultados en motores de busqueda internos: dado un par consulta-documento, se descartan los fragmentos con probabilidad baja antes de mostrarlos al usuario, reduciendo el ruido en busquedas corporativas.
- Clasificacion binaria de relevancia a gran escala: el modelo puede procesar lotes de pares consulta-pasaje con vLLM y temperatura 0, aprovechando el throughput del motor de inferencia para anotar corpus completos.
- Evaluacion de calidad de datasets de recuperacion: sirve para puntuar pares query-passage en conjuntos de entrenamiento o validacion y detectar etiquetas ruidosas antes de reentrenar un recuperador.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, es adecuado para prototipos, entornos de desarrollo o servicios edge donde no es viable un reranker de 8B o superior.
- Generacion de datos sinteticos de entrenamiento: las decisiones con razonamiento pueden emplearse como señal debil para filtrar candidatos antes de una anotacion humana o de un modelo mayor.
- Moderacion y filtrado de contenido por relevancia tematica: adaptando la instruccion del sistema, puede evaluar si un texto trata sobre un tema concreto y descartar el resto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el articulo no reporta resultados en BRIGHT para este tamano de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, unos 3-5 GB con contexto moderado. Con cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no publicados en el repositorio) cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100, L40S o RTX 4090 para despliegues de alto throughput con vLLM.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares. Tambien en GPUs integradas o CPU mediante llama.cpp si se convierte a GGUF.
- Opciones de despliegue: vLLM (metodo documentado en la model card), TGI (la etiqueta `text-generation-inference` aparece en el repositorio), transformers con `AutoModelForCausalLM`, y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponible. El ejemplo oficial fija `max_tokens=4096` para permitir cadenas de razonamiento largas, lo que incrementa la latencia respecto a un clasificador directo; con temperatura 0 y batching en vLLM se puede amortizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-0.6B-Reranker | 596 M | no disponible (ejemplo con 20.000) | Reranking pointwise con CoT | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-0.6B | ~596 M | no disponible | Reranking pointwise con CoT estandar | Apache 2.0 | Hugging Face |
| Eklav-Passage-4B | ~4 B | no disponible | Reranking pointwise con CoT | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | ~8 B | no disponible | Reranking pointwise con CoT | Apache 2.0 | Hugging Face |

La comparativa directa dentro de la coleccion incluye la variante Std-SFT del mismo tamano (entrenada con CoT estandar en lugar de Eklav) y los modelos mayores de la familia, que si cuentan con resultados reportados en el articulo para BRIGHT. No se dispone de datos de rendimiento comparado para el modelo de 0,6B.

## Limitaciones y advertencias

- El articulo no reporta resultados en BRIGHT para este tamano, por lo que no hay evidencia publicada de su calidad en recuperacion de alta dificultad.
- El modelo es el miembro mas pequeno de la familia; es previsible una capacidad de razonamiento inferior a las variantes de 4B, 8B, 14B y 32B, aunque no se cuantifica en la informacion disponible.
- Riesgo de alucinacion en la cadena de razonamiento: el modelo puede generar justificaciones plausibles pero incorrectas antes de emitir `true` o `false`; la decision final debe tratarse como una probabilidad, no como una verdad absoluta.
- La puntuacion depende de la extraccion correcta de logprobs de los tokens `true` y `false`; si la generacion no alcanza el token de decision dentro de `max_tokens`, la funcion de ejemplo devuelve 0,5 por defecto.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento mas alla de la receta LoRA y el prefijo filtrado del 50%.
- No se especifican los idiomas soportados; el comportamiento fuera del ingles (idioma probable de los datos, no confirmado) es incierto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3-0.6B y citar el articulo correspondiente.
- El contexto maximo no esta declarado en la model card; el valor de 20.000 del ejemplo es una configuracion de despliegue, no una especificacion oficial del modelo.
- El repositorio tiene 405 descargas y 0 likes en el momento de la consulta, lo que indica validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-0.6B-Reranker
- Articulo: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante Std-SFT del mismo tamano: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-0.6B
- Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Eklav-Passage-14B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B
- Eklav-Passage-32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
