# mradermacher/Huihui-Qwen3-0.6B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-0.6B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3-0.6B-abliterated-v2, un derivado del Qwen3-0.6B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un prolifico publicador de versiones GGUF de modelos open source. El modelo base original es una variante "abliterated" del Qwen3-0.6B, es decir, se ha modificado para eliminar los mecanismos de rechazo (refusals) del modelo alineado original, dando lugar a un modelo "uncensored" que responde a practicamente cualquier prompt sin filtros de seguridad.

El modelo resuelve el problema de ejecutar un LLM de forma local en hardware muy modesto: con menos de 600 millones de parametros, sus cuantizaciones ocupan entre 0,4 y 1,3 GB, lo que permite su despliegue en practicamente cualquier ordenador, incluidos dispositivos de bajos recursos. La relevancia actual radica en su combinacion de tamano minimo, licencia Apache 2.0 y ausencia de filtros, lo que lo hace atractivo para experimentacion, investigacion sobre alineacion y despliegues embebidos donde no se requiere un asistente con salvaguardas.

La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de la familia Qwen3, con 596.049.920 parametros totales. La model card de esta version no detalla la longitud de contexto ni la composicion del entrenamiento; se trata fundamentalmente de una distribucion de pesos cuantizados, no de un modelo entrenado desde cero por mradermacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), derivado abliterated |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-0.6B, un transformer denso de la familia Qwen3 de Alibaba. Sobre ese modelo, huihui-ai aplico la tecnica de "abliteration", que consiste en identificar y neutralizar las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder a ciertas peticiones. Esta version v2 corresponde a la segunda iteracion de ese proceso sobre el Qwen3-0.6B.

mradermacher no entrena el modelo: unicamente lo convierte a formato GGUF y genera las distintas cuantizaciones (Q2 a f16) para su uso con llama.cpp y derivados. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y del proceso de abliteration heredado del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Respuestas sin filtros de seguridad ni rechazos (comportamiento "uncensored"), fruto de la abliteration.
- Razonamiento basico y tareas de conocimiento general propias de un modelo de 0,6B.
- Generacion de codigo sencillo y tareas de completado de texto.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta vision, audio ni modo de pensamiento explicito en esta version.

## Casos de uso

- Experimentacion con modelos sin filtros: util para investigadores que estudian el comportamiento de modelos abliterated y comparan respuestas frente al Qwen3-0.6B original alineado.
- Despliegue en dispositivos de bajos recursos: con cuantizaciones de 0,4 a 0,5 GB (Q2_K a Q4_K_M) puede ejecutarse en Raspberry Pi, telefonos o portatiles sin GPU dedicada mediante llama.cpp.
- Prototipado rapido de chatbots: permite montar un asistente conversacional local en minutos sin coste de API, adecuado para demos y pruebas de concepto.
- Generacion de texto offline: util en entornos sin conexion (campo, aviacion, sistemas embebidos) donde se necesita completado de texto o resumen basico.
- Investigacion sobre alineacion y seguridad: sirve como contrapunto controlado para medir hasta que punto la abliteration degrada capacidades o elimina salvaguardas.
- Filtrado y clasificacion de texto simple: tareas de etiquetado o extraccion de informacion en lotes donde el tamano reducido prima sobre la precision.
- Educacion y divulgacion: ejemplo practico de cuantizacion GGUF y de despliegue local para quienes aprenden sobre LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q4_K_M) y 1,5 GB (f16) aproximadamente, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y dispositivos de bajos recursos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU moderna se espera una generacion de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-0.6B-abliterated-v2-GGUF | 596 M | no disponible | Apache 2.0 | GGUF | Sin filtros, solo ingles |
| Qwen3-0.6B (original) | 596 M | no disponible | Apache 2.0 | safetensors, GGUF | Alineado, con rechazos |
| Llama 3.2 1B | 1,2 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Alineado, multilingue |
| Gemma 2 2B | 2,6 B | 8 K | Gemma Terms | GGUF, safetensors | Alineado, mas capaz |

El modelo se posiciona como la opcion mas pequena y sin filtros de la comparativa, a costa de menor capacidad y de estar limitado al ingles.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica salvaguardas de seguridad, por lo que puede generar contenido toxico, ilegal o danino. No apto para produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo elevado de alucinacion: con solo 0,6B de parametros, la fiabilidad factica es baja.
- Capacidad limitada en razonamiento, matematicas y codigo complejo en comparacion con modelos de mayor tamano.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La abliteration puede degradar capacidades del modelo original; no se aportan mediciones al respecto.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y etica.
- No se documenta la longitud de contexto, lo que dificulta planificar despliegues con ventanas largas.
- La model card no incluye informacion sobre sesgos del modelo base ni sobre el proceso de abliteration aplicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Huihui-Qwen3-0.6B-abliterated-v2-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-0.6B-abliterated-v2
- Modelo original Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3-0.6B-abliterated-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Huihui-Qwen3-0.6B-abliterated-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
