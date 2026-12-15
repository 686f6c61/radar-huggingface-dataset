# alphaedge-ai/gemma-3-1b-it-pan-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-pan-32768` es una version recortada (trimmed) de `google/gemma-3-1b-it`, optimizada especificamente para el idioma punyabi (codigo `pa`) mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Loick Bourdois y colaboradores en el blog de Hugging Face, que consiste en eliminar del vocabulario los tokens no relevantes para el idioma objetivo y redimensionar las matrices de embeddings y de salida en consecuencia.

El resultado es un modelo un 26,43 % mas pequeno en numero de parametros (735.644.800 frente a 999.885.952 del original), con un vocabulario de 32.768 tokens frente a los 262.144 del Gemma 3 1B original, lo que supone una reduccion del 87,50 % en el tamano del vocabulario. La huella de memoria disminuye de forma notable, lo que facilita el despliegue en entornos con recursos limitados.

Es relevante porque demuestra una estrategia practica de especializacion linguistica de sub-1B: mantener la calidad del modelo base en un idioma concreto a cambio de un menor consumo de memoria y de un vocabulario mas eficiente para ese idioma. El modelo conserva la licencia Gemma y la arquitectura `gemma3_text` del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`, derivada de Gemma 3) |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo sugiere 32.768, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica `torch_dtype="auto"`) |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B: un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, segun el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha reentrenado el modelo desde cero; se parte de los pesos de `google/gemma-3-1b-it` y se aplica un proceso de trimming de vocabulario.

El trimming se realiza minando los tokens mas frecuentes en punyabi a partir de 26.653 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 32.768 tokens mas relevantes para ese idioma y se eliminan el resto, recortando las matrices de embeddings y de proyeccion de salida. El autor no detalla si hubo un ajuste fino posterior tras el recorte; la model card solo indica que el modelo "deberia comportarse de forma similar al original" con un vocabulario de 32.768 tokens.

## Capacidades

- Generacion de texto conversacional en punyabi, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del Gemma 3 1B base, aunque degradados para idiomas distintos del punyabi.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al punyabi; el autor advierte que el rendimiento en otros idiomas puede ser pobre porque se eliminaron tokens no usados en el idioma objetivo.
- Capacidad especial: modelo especializado por reduccion de vocabulario (trimming), con menor huella de memoria que el original.

## Casos de uso

- Atencion al cliente en punyabi: el modelo puede gestionar conversaciones multi-turno en punyabi con un consumo de memoria reducido, adecuado para despliegues en servidores modestos o en el borde.
- Generacion de contenido en punyabi: redaccion de textos, resumenes y respuestas en punyabi con un modelo de 735 millones de parametros, facil de servir en CPU o en GPU consumer.
- Traduccion asistida punyabi-ingles: aunque el vocabulario se ha recortado para punyabi, el modelo conserva parte de la capacidad multilingue del Gemma 3 base; util para borradores de traduccion con revision humana.
- Prototipado rapido de asistentes conversacionales en punyabi: el modelo cabe en memoria de una GPU consumer y se carga con `transformers` en pocos segundos, lo que acelera iteraciones de desarrollo.
- Educacion y tutoria en punyabi: generacion de explicaciones y ejercicios en punyabi para plataformas educativas con presupuesto de inferencia limitado.
- Clasificacion y etiquetado de texto en punyabi: el modelo puede usarse como base para tareas de generacion condicionada (resumen, extraccion) en pipelines de procesamiento de datos en punyabi.
- Despliegue en entornos con restricciones de memoria: al reducir el vocabulario un 87,50 % y los parametros un 26,43 %, el modelo es adecuado para dispositivos con poca VRAM o para inferencia en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 735.644.800 parametros en fp16 se situa en torno a 1,5 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, por el tamano de parametros (sub-1B); el autor no especifica modelos concretos.
- Opciones de despliegue: `transformers` (libreria indicada en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-pan-32768 | 735.644.800 | 32.768 | no disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 1B | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

El modelo trimmed reduce un 26,43 % los parametros y un 87,50 % el vocabulario respecto al Gemma 3 1B original, a cambio de perder cobertura multilingue fuera del punyabi.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos del Gemma 3 1B base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de 1B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el vocabulario recortado elimina tokens no usados en punyabi, por lo que el rendimiento en otros idiomas puede ser pobre. El autor lo advierte explicitamente.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: el modelo es una derivacion no oficial de Google; la model card no detalla si hubo ajuste fino tras el trimming, por lo que conviene validar la calidad en la tarea concreta antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-pan-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
