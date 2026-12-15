# alphaedge-ai/gemma-3-1b-it-tha-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-tha-16384` es una variante podada (*trimmed*) de `google/gemma-3-1b-it` optimizada para tailandés mediante la reducción del vocabulario del tokenizador de 262.144 a 16.384 tokens. El resultado es un modelo un 28,31 % más pequeño en número de parámetros (716.770.432 frente a 999.885.952) y con una huella de memoria notablemente menor, manteniendo la arquitectura y los pesos del modelo base para los tokens conservados.

La poda se realizó con el método *trimming* documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar qué tokens del vocabulario son relevantes en tailandés. Los tokens poco frecuentes en ese idioma se eliminan del vocabulario y se recortan las filas correspondientes de la matriz de embeddings y de la cabeza de salida (lm_head), lo que explica la reducción de parámetros.

Es relevante porque permite desplegar un modelo conversacional de la familia Gemma 3 en entornos con recursos muy limitados y con foco exclusivo en tailandés, a costa de degradar el rendimiento en otros idiomas. El modelo está etiquetado únicamente con el idioma `th` y hereda la licencia Gemma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`), derivada de `google/gemma-3-1b-it` |
| Parametros totales | 716.770.432 (frente a 999.885.952 del original; reducción del 28,31 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo `16384` del nombre corresponde al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se distribuyen en safetensors y son compatibles con cuantizacion posterior (GPTQ, AWQ, GGUF) mediante herramientas estandar |
| Idiomas soportados | Tailandes (`th`) como idioma objetivo; el resto de idiomas puede degradarse al haberse eliminado tokens de su vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer decoder-only de Gemma 3 en su variante de 1B parámetros, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la adaptacion consiste en una poda del vocabulario (*trimming*) en la que se eliminan los tokens poco relevantes para tailandés y se recortan de forma consistente las matrices de embeddings y la cabeza de salida. El modelo base `google/gemma-3-1b-it` ya incorpora ajuste por instrucciones, por lo que esta variante hereda ese comportamiento conversacional.

El proceso de seleccion de tokens se baso en 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, empleados para medir la frecuencia de uso de cada token en tailandés. El vocabulario final queda en 16.384 tokens (una reducción del 93,75 % respecto al original de 262.144). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico un ajuste posterior tras la poda; la model card indica que el modelo podado deberia comportarse de forma similar al original, aunque con menor rendimiento en otros idiomas.

## Capacidades

- Generacion de texto conversacional en tailandes, con plantilla de chat (`apply_chat_template`) heredada de Gemma 3.
- Razonamiento y respuesta a instrucciones en tailandes, al derivar de un modelo ajustado por instrucciones (`-it`).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque potencialmente degradadas si los tokens relevantes para esos dominios se eliminaron del vocabulario.
- Capacidades multilingues limitadas: el vocabulario podado esta orientado a tailandes, por lo que el rendimiento en otros idiomas puede ser notablemente inferior.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documentan capacidades de vision ni audio; el modelo es de texto (`gemma3_text`).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con una huella de memoria reducida, adecuado para despliegues en servidores modestos o en el borde.
- Clasificacion y etiquetado de texto en tailandes: generacion de resumenes, categorias o respuestas cortas sobre corpus en tailandes, aprovechando el vocabulario especializado.
- Prototipado rapido en entornos con poca VRAM: al ocupar aproximadamente un 28 % menos de parametros que el original, cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.
- Generacion de contenido en tailandes para aplicaciones locales: redaccion de respuestas, descripciones o textos breves en tailandes con latencia baja.
- Fine-tuning ligero sobre datos en tailandes: el menor tamano del vocabulario y de los embeddings reduce el coste de ajuste y el espacio de almacenamiento de checkpoints.
- Despliegue en dispositivos con memoria limitada: integrable mediante `transformers`, `text-generation-inference` o cuantizacion a GGUF para ejecucion en CPU o GPU de gama media.
- Filtrado y moderacion de contenido en tailandes: generacion de etiquetas o respuestas binarias sobre textos en tailandes en pipelines de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB en fp32 (716,77 M de parametros), unos 1,4 GB en fp16/bf16 y en torno a 0,7-0,9 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas, aunque el modelo es lo suficientemente pequeno para GPUs de gama de entrada.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer con 4 GB o mas de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), `llama.cpp` u `Ollama` tras conversion a GGUF, y `vLLM` para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-tha-16384 | 716.770.432 | No disponible | Tailandes (`th`) | Gemma Terms of Use | Vocabulario podado a 16.384 tokens; 28,31 % menos parametros que el original |
| google/gemma-3-1b-it | 999.885.952 | No disponible | Multilingue | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de ~1B para tailandes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del tailandes: los tokens no frecuentes en tailandes se eliminaron del vocabulario, lo que puede provocar tokenizacion ineficiente o errores en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de ~1B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La poda del vocabulario puede afectar a dominios tecnicos (codigo, matematicas, terminologia especializada) si sus tokens se eliminaron por baja frecuencia en el corpus de mineria.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use, que incluyen condiciones especificas para uso comercial y redistribucion; es necesario revisarlas antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se documentan datos sobre sesgos, evaluaciones de seguridad ni comportamiento en contextos sensibles.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene verificar la configuracion del modelo base antes de asumir ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-tha-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
