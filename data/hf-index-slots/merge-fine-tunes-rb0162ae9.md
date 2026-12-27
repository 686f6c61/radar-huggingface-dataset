# hf-index-slots/merge-fine-tunes-rb0162ae9

## Resumen

`hf-index-slots/merge-fine-tunes-rb0162ae9` es un modelo derivado de Qwen3-0.6B obtenido mediante task arithmetic a partir de dos fine-tunes completos del mismo modelo base. La fusion combina los pesos segun la formula base + 1.0*(products - base) + 1.5*(reply-format - base), produciendo un checkpoint completo en safetensors float16, sin adaptadores LoRA ni cambios de arquitectura o numero de parametros respecto al original. El autor identifica el resultado como "Corvane catalogue + reply-format model", orientado a responder dentro de un sobre JSON especifico con claves fijas.

El modelo no modifica el funcionamiento base de Qwen3-0.6B, sino que desplaza su comportamiento hacia dos tareas: la gestion interna de un catalogo (products) y el formato de respuesta estructurada (reply-format), con un peso mayor para este ultimo (coeficiente 1.5 frente a 1.0). Se ejecuta con la plantilla de chat del modelo base, con el modo de razonamiento desactivado (`enable_thinking=False`) y sin system prompt.

Es relevante como ejemplo de pipeline de publicacion automatizada en el Hub (autor `hf-index-slots`, creado y actualizado en el mismo dia, 0 descargas, 0 likes, tamano de repo de 0.0 GB, es decir, pesos no subidos o vacios) y como caso practico de fusion de checkpoints para imponer un contrato de salida JSON estricto en un modelo pequeno utilizable en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 0.6B (heredados de Qwen/Qwen3-0.6B; cifra exacta de la card base no incluida en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto de chat entrenado: el de la plantilla de Qwen3-0.6B; la card indica "Trained/merged context: base model's chat template" y valor numerico no disponible |
| Tipos de cuantizacion | El checkpoint publicado es float16 safetensors; cuantizaciones derivadas (GGUF, GPTQ, AWQ, etc.) no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (no declarada en la ficha del repo; Qwen3-0.6B base usa Apache 2.0 segun informacion publica, pero la licencia de este derivado no esta indicada en la informacion proporcionada) |
| Formato de pesos | safetensors (float16), checkpoint completo sin adaptadores |

## Arquitectura y entrenamiento

Arquitectura identica a la del modelo base Qwen/Qwen3-0.6B: transformer decoder-only denso con el mismo recuento de parametros y la misma plantilla de chat. No se anaden capas, cabezas ni adaptadores: el checkpoint resultante es un "full model", es decir, el propio autor indica que no hay adaptadores, sino una fusion de dos fine-tunes completos del base.

El metodo de entrenamiento efectivo es task arithmetic aplicado en espacio de pesos: `base + 1.0*(products - base) + 1.5*(reply-format - base)`. El coeficiente 1.0 sobre la tarea "products" (catalogo) y 1.5 sobre "reply-format" (formato de respuesta) refuerza la adherencia al esquema de salida frente al contenido de catalogo. No se informa del numero de tokens de entrenamiento de los fine-tunes, de la composicion de los datasets, ni de si estos usaron RLHF, DPO u otro metodo de alineacion: todos estos datos figuran como no disponibles. La inferencia debe realizarse con el modo de razonamiento desactivado (`enable_thinking=False`) y sin system prompt, segun indica la model card.

## Capacidades

- Generacion de texto en formato JSON estricto: el autor indica que las respuestas se envuelven en el sobre `corvane.reply/2` con exactamente las claves `schema`, `ok`, `answer`, `refs` y `handoff`.
- Condicionamiento por tarea: la fusion esta orientada a un contexto de catalogo de productos ("products") y a un formato de respuesta ("reply-format").
- Operacion con razonamiento desactivado: pensada para responder directamente, sin etiquetas think de razonamiento interno.
- Ejecucion sin system prompt: la card especifica que el entrenamiento/fusion se hizo sin system prompt, por lo que no cabe esperar guia de comportamiento via mensaje de sistema.
- Razonamiento general, codigo, matematicas, vision, tool calling, agentes y multilingue: no disponibles como capacidades declaradas en la informacion proporcionada; se heredarian, en su caso, de Qwen3-0.6B, pero esta ficha no puede atribuirlas al derivado.

## Casos de uso

- Servicio de catalogo estructurado: el modelo responde con un sobre JSON fijo (`schema`, `ok`, `answer`, `refs`, `handoff`), lo que permite consumir directamente su salida en un backend sin parsers heuristicos. Es adecuado porque el coeficiente 1.5 sobre "reply-format" fuerza la adherencia al contrato.
- Enrutado de consultas de producto: al estar entrenado con la tarea "products", puede recibir preguntas sobre un catalogo y devolver la respuesta en `answer` con referencias en `refs`, integrandose en un microservicio que valide `ok` y `schema` antes de continuar.
- Handoff a operador humano: la clave `handoff` permite que el modelo marque casos que deben escalarse, util en mesas de ayuda donde se necesita un indicador booleano fiable en la salida.
- Validacion de esquema en pipelines de datos: el sobre fijo permite automatizar comprobaciones de integridad de la respuesta (presencia de las cinco claves, tipo de cada campo) antes de almacenar o reenviar resultados.
- Prototipado en entornos con la ficha del repo vacia: el repo ocupa 0.0 GB y registra 0 descargas, por lo que su interes practico hoy es documental (ejemplo de fusion de fine-tunes) mas que de despliegue en produccion, salvo que el autor publique los pesos.
- Experimentos de task arithmetic: sirve como referencia reproducible de la formula `base + w1*delta1 + w2*delta2` con dos deltas de fine-tune completo, util para investigadores que estudian fusion de tareas en modelos sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0.6B en float16 ocupa aproximadamente 1.2 GB de pesos; con precision bfloat16/float16 y overhead de KV cache y activaciones, alrededor de 2 GB para contextos moderados. Con cuantizacion de 8 bits se situaria en torno a 1 GB y en 4 bits en torno a 0.6-0.8 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para float16; modelos como GTX 1650 4GB, RTX 3050, RTX 3060, RTX 4060/4090 lo ejecutarian sin problemas. En entornos profesionales, A100, H100 o L4 no aportarian beneficio por el tamano reducido.
- Cabe en GPU consumer: si, de forma holgada, en practicamente cualquier GPU con 2-4 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: al ser safetensors float16, vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras cuantizar) o la libreria transformers estandar podrian servir; ninguna de estas integraciones esta verificada en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.
- Nota operativa: el repo ocupa 0.0 GB, por lo que los pesos podrian no estar accesibles a dia de hoy; antes de planificar hardware conviene verificar la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-index-slots/merge-fine-tunes-rb0162ae9 | 0.6B | El de Qwen3-0.6B (valor no disponible) | Sin benchmarks publicados | No disponible | Repo de 0.0 GB, 0 descargas |
| Qwen/Qwen3-0.6B (modelo base) | 0.6B | Segun ficha base de Qwen3 (no detallado aqui) | Sin datos en esta ficha | Apache 2.0 (segun informacion publica de Qwen; no verificada aqui) | Publico en Hugging Face |
| Otros derivados de Qwen3-0.6B | 0.6B | Heredado del base | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre alternativas equivalentes en la misma tarea (catalogo + sobre JSON `corvane.reply/2`).

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos, idiomas soportados ni calidad de las dos tareas fusionadas; el parametro "products" y el sobre `corvane.reply/2` parecen especificos de un sistema concreto y no estandarizado.
- Riesgo de alucinacion: el sobre JSON impone estructura, pero no garantiza veracidad del contenido de `answer` ni de `refs`; cualquier validacion factica debe hacerse aguas abajo.
- La fusión utiliza dos fine-tunes completos; si estos compartian datos o sesgos, el modelo los hereda de forma no auditada.
- Contexto de uso fijo: se entreno sin system prompt y con razonamiento desactivado, por lo que no cabe esperar comportamiento correcto ante system prompts, plantillas alternativas o activacion de thinking.
- Repo vacio: 0.0 GB de tamano, 0 descargas y 0 likes en el momento de la ficha, lo que sugiere que los pesos pueden no estar disponibles o que el publicador es automatico; no se recomienda integrar en produccion sin verificar.
- Licencia no disponible: no esta declarada en el repo; antes de cualquier uso comercial debe confirmarse con el autor y con la licencia de Qwen3-0.6B.
- No hay benchmarks ni evaluacion de regresion frente al modelo base tras la fusion, por lo que no es posible cuantificar la degradacion en capacidades generales de Qwen3-0.6B.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-rb0162ae9
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
