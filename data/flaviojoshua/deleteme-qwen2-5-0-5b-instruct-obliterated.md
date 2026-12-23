# flaviojoshua/deleteme-Qwen2.5-0.5B-Instruct-OBLITERATED

## Resumen

`flaviojoshua/deleteme-Qwen2.5-0.5B-Instruct-OBLITERATED` es una variante "abliterada" del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicada por el usuario flaviojoshua. El proceso de abliteracion elimina los comportamientos de rechazo (refusal) mediante ingenieria de activaciones, de modo que el modelo responde a peticiones que el modelo original tenderia a declinar.

El modelo conserva la arquitectura y el tamano del original: un transformer Qwen2 con 494.032.768 parametros (aproximadamente 0,5 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para ejecucion en CPU o GPU de consumo. El repositorio ocupa 1,0 GB y los pesos estan en formato safetensors.

Su relevancia es limitada y experimental: se trata de un artefacto de benchmark generado con la herramienta OBLITERATUS (metodo `basic`), sin descargas ni likes en el momento de la consulta, y con el nombre "deleteme" en el identificador, lo que sugiere que el autor lo considera temporal o de prueba. No es un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Metodo de modificacion | Abliteration, metodo `basic` via OBLITERATUS |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 494 millones de parametros. Sobre ese checkpoint se aplica abliteration, una tecnica de ingenieria de activaciones que identifica la direccion de rechazo en el espacio de activaciones y la proyecta fuera de los pesos, reduciendo la tendencia del modelo a negarse a responder.

La model card indica que se uso el metodo `basic` de la herramienta OBLITERATUS (github.com/elder-plinius/OBLITERATUS) y que la fuente es "benchmark". No se proporcionan datos sobre el dataset de calibracion empleado, el numero de tokens de entrenamiento original, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la propia abliteration.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, con la caveat de que la abliteration puede degradar la coherencia en tareas que requieren matices de seguridad.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 0,5B parametros.
- Supresion de comportamientos de rechazo: el modelo tiende a responder a peticiones que el base declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma en esta variante).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de pensamiento (thinking), vision o audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de abliteration: el modelo sirve como caso de estudio para medir cuanto cambia el comportamiento de un modelo pequeno tras aplicar el metodo `basic` de OBLITERATUS, comparando respuestas antes y despues.
- Investigacion sobre seguridad y alineacion: permite estudiar que tipos de peticiones pasan a ser respondidas tras eliminar la direccion de rechazo, y con que calidad.
- Pruebas de pipelines de inferencia en local: con 0,5B parametros y pesos safetensors, es util para validar scripts de carga con `transformers` en entornos sin GPU.
- Generacion de texto creativo sin filtros: para experimentos de escritura donde se quiere evitar que el modelo se niegue a abordar temas sensibles.
- Benchmark de cuantizacion: al ser un modelo pequeno, se puede cuantizar a 4 o 8 bits y medir la degradacion de calidad en tareas de generacion.
- Prototipado rapido de chatbots en ingles: como base para demos internas donde la latencia y el coste de computo son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (0,5B parametros x 2 bytes) mas overhead de activaciones; alrededor de 0,3-0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU de consumo: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (segun el ejemplo de la model card), llama.cpp, Ollama y vLLM (este ultimo con limitaciones por el tamano reducido).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| flaviojoshua/deleteme-Qwen2.5-0.5B-Instruct-OBLITERATED | 494M | no disponible | no disponible | safetensors, 0 descargas | Variante abliterada experimental |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 (segun documentacion publica) | safetensors, ampliamente usado | Modelo base original, con rechazos activos |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | safetensors | Misma familia, mayor capacidad |
| Llama-3.2-1B-Instruct | 1,2B | 128K tokens (segun documentacion publica) | Llama 3.2 Community License | safetensors | Alternativa de Meta de tamano similar |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica de sus respectivos autores y no de la informacion proporcionada en esta ficha para el modelo objeto de analisis.

## Limitaciones y advertencias

- Alucinacion: como modelo de 0,5B parametros, la tasa de alucinacion es alta, especialmente en tareas de conocimiento factual y matematicas.
- Sesgos: la abliteration puede amplificar sesgos y comportamientos no deseados al eliminar los mecanismos de rechazo, que actuan como barrera parcial frente a contenido danino.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles; no se documenta la longitud de contexto efectiva tras la modificacion.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si se permite uso comercial. El modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0 segun documentacion publica, pero la variante modificada no especifica terminos propios.
- Caveat para produccion: el identificador incluye "deleteme" y el modelo tiene 0 descargas y 0 likes, lo que indica que es un artefacto de prueba sin validacion comunitaria. No se recomienda su uso en produccion sin una evaluacion exhaustiva previa.
- Calidad degradada: la abliteration con metodo `basic` puede reducir la coherencia y la utilidad general del modelo en tareas que no estan relacionadas con el rechazo.
- Sin benchmarks: no hay evaluaciones publicadas que cuantifiquen el impacto de la abliteration en este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/flaviojoshua/deleteme-Qwen2.5-0.5B-Instruct-OBLITERATED
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
