# enescobann/qwen3.5-0.8b-tool-calling-tr-GGUF

## Resumen

qwen3.5-0.8b-tool-calling-tr-GGUF es la distribucion en formato GGUF del ajuste fino enescobann/qwen3.5-0.8b-tool-calling-tr, un modelo derivado de la familia Qwen3.5 de 0,8 mil millones de parametros especializado en invocacion de funciones (tool calling) en turco. Lo publica el desarrollador independiente enescobann con licencia Apache 2.0 y esta pensado para ejecutarse con llama.cpp, lo que permite desplegarlo en CPU o en GPUs de gama baja sin necesidad de infraestructura de servidor.

El modelo resuelve un problema concreto: la mayoria de los modelos pequenos con capacidad de function calling rinden bien en ingles pero degradan notablemente en turco, un idioma aglutinante con morfologia compleja. Este ajuste fino se entrena especificamente sobre datasets de tool calling en turco y reporta un 83,6 en BFCL-TR (conjunto completo de 250 preguntas) y un 88,4 en ingles, cifras que el autor situa como referencia de calidad para su tamano.

La relevancia actual del modelo esta en su perfil de despliegue: con cuantizaciones de 535 MB (Q4_K_M) y 812 MB (Q8_0), cabe en practicamente cualquier equipo y mantiene, segun la model card, practicamente el mismo comportamiento que la version en Transformers con fp16. Es una pieza util para asistentes de agentes en produccion con presupuesto de hardware muy limitado y requisitos de idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 (0,75 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (GGUF) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en Transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5-0.8B, por lo que hereda la arquitectura transformer decoder-only de esa familia. La model card no detalla la configuracion interna (numero de capas, dimension oculta, atencion, etc.), solo el recuento real de parametros (752.393.024) y el pipeline de text-generation. El ajuste fino esta orientado a invocacion de herramientas y se entrena con dos datasets publicos: bilalabic/turkish-tool-calling (CC BY 4.0) y Tuguberk/turkish-hermes-function-calling (Apache 2.0). La version v2 (29-11-2026) anade datos multirregreso de Hermes en turco respecto a la v1, cuyos GGUF permanecen etiquetados como `v1` en el repositorio.

La innovacion principal no esta en la arquitectura sino en el pipeline de cuantizacion y en el formato de salida: las llamadas se emiten con la sintaxis nativa de Qwen3.5 `<tool_call><function=nombre><parameter=p>valor</parameter></function></tool_call>`, y el autor verifica que las cuantizaciones Q4_K_M y Q8_0 mantienen la misma decision correcto/incorrecto que la version en Transformers fp16 en 48 de 50 preguntas de la muestra BFCL-TR, con solo dos discrepancias (una a favor y una en contra). El proceso de conversion usa `convert_hf_to_gguf.py` para F16 y Q8_0 y `llama-quantize` para Q4_K_M. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Invocacion de funciones y herramientas (function calling / tool calling) con el formato nativo de Qwen3.5.
- Soporte de parametros tipados en las herramientas (string, integer, etc.) y campos requeridos, segun el ejemplo de la model card.
- Razonamiento de un solo paso orientado a seleccionar la herramienta y los argumentos correctos; no se documenta soporte de agentes multi-paso ni planificacion encadenada.
- Capacidad multilingue limitada a turco e ingles.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think gestionadas por el tokenizer del modelo base).
- No se documentan capacidades de vision, audio ni matematicas avanzadas.

## Casos de uso

- Asistentes de voz o chat en turco con integracion de APIs: el modelo traduce la peticion del usuario a una llamada estructurada a funciones como consulta de clima, calendario o busqueda, con la ventaja de que cabe en 535 MB y puede correr en el mismo dispositivo que el resto del pipeline.
- Automatizacion de atencion al cliente en turco: enrutamiento de solicitudes a herramientas internas (consulta de pedidos, estado de cuenta) mediante function calling, con latencia baja en CPU y sin coste de GPU.
- Dispositivos de borde (edge) y aplicaciones moviles: al caber en cuantizacion Q4_K_M de 535 MB, se puede embeber en apps de escritorio o moviles con llama.cpp para asistentes offline en turco.
- Prototipado rapido de agentes: util como primer eslabon de un sistema de agentes donde la seleccion de herramienta se hace en local y el modelo grande solo interviene en tareas complejas, reduciendo coste y latencia.
- Pipelines de extraccion estructurada: convertir texto libre en turco en llamadas JSON a funciones de extraccion (fechas, entidades, parametros de busqueda) para procesos ETL o formularios automatizados.
- Evaluacion y benchmarking de tool calling en turco: sirve como linea base ligera para comparar con modelos mayores en BFCL-TR, dado que el autor publica el conjunto de evaluacion (enescobann/bfcl-tr v1.0).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| BFCL-TR (conjunto completo, 250 preguntas) | 83,6 (TR) | Modelo base en Transformers |
| BFCL-TR (conjunto completo, 250 preguntas) | 88,4 (EN) | Modelo base en Transformers |
| BFCL-TR muestra 50 preguntas (Q4_K_M, llama.cpp CPU) | 40/50 | Misma puntuacion total que Transformers fp16 |
| BFCL-TR muestra 50 preguntas (Q8_0, llama.cpp CPU) | 40/50 | Misma puntuacion total que Transformers fp16 |
| BFCL-TR muestra 50 preguntas (Transformers fp16, GPU) | 40/50 | Referencia de la comparacion |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. La muestra de 50 preguntas se construye tomando 10 preguntas por categoria de BFCL-TR v1.0 (seed 0), con decodificacion greedy en llama.cpp sobre CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (535 MB de pesos) e inferior a 1,5 GB en Q8_0 (812 MB); F16 ocupa 1,52 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU sin GPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en placas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), y por compatibilidad de formato GGUF, teoricamente Ollama y otros runners de llama.cpp; la model card solo documenta y valida llama.cpp.
- Latencia y throughput: no se publican cifras concretas; la evaluacion se realiza en CPU con llama.cpp y decodificacion greedy, lo que sugiere que el modelo es viable en CPU, pero no se aportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-tool-calling-tr-GGUF | 0,75 B | no disponible | Si, BFCL-TR 83,6 / EN 88,4 | Apache 2.0 | GGUF en HF |
| Qwen3.5-0.8B (base, sin ajuste) | 0,8 B | no disponible | Si, pero sin especializacion en turco | Apache 2.0 (segun familia) | HF |
| Modelos pequenos de tool calling en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con otros modelos pequenos de tool calling en turco no esta disponible.

## Limitaciones y advertencias

- Modelo muy pequeno (0,75 B): la calidad en razonamiento general, matematicas y conocimiento del mundo sera limitada en comparacion con modelos de varios miles de millones de parametros.
- Riesgo de alucinacion en argumentos de herramientas: aunque el formato de salida sea correcto, los valores pueden ser inventados si la peticion es ambigua.
- Cobertura limitada a turco e ingles; no se garantiza comportamiento en otros idiomas.
- No se documenta la longitud de contexto soportada, lo que impide planificar conversaciones largas o documentos extensos con seguridad.
- El ajuste fino se centra en tool calling de un solo paso; no se valida su uso en agentes multi-paso o planificacion encadenada.
- La evaluacion se realiza sobre muestras pequenas (50 preguntas) y el conjunto completo (250) solo se reporta para el modelo base en Transformers; los GGUF no se evaluan en el conjunto completo.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen sus propias licencias (CC BY 4.0 y Apache 2.0) que conviene revisar si se redistribuye el modelo.
- El modelo base es una creacion de un autor independiente; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr-GGUF
- Modelo base en Transformers: https://huggingface.co/enescobann/qwen3.5-0.8b-tool-calling-tr
- Dataset de evaluacion BFCL-TR: https://huggingface.co/datasets/enescobann/bfcl-tr
- Dataset de entrenamiento bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset de entrenamiento Tuguberk/turkish-hermes-function-calling: https://huggingface.co/datasets/Tuguberk/turkish-hermes-function-calling
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
