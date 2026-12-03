# enescobann/granite-4.0-1b-tool-calling-tr-GGUF

## Resumen

Este repositorio contiene las versiones en formato GGUF del modelo `enescobann/granite-4.0-1b-tool-calling-tr`, un ajuste fino de IBM Granite 4.0 de 1B parametros orientado especificamente a la llamada de funciones (tool calling) en turco. El autor, enescobann, parte del modelo base de IBM y lo especializa mediante un dataset publico de tool calling en turco (`bilalabic/turkish-tool-calling`), con el objetivo de que el modelo genere llamadas estructuradas a herramientas cuando recibe peticiones en turco. La relevancia actual radica en que cubre un nicho poco atendido: modelos pequenos y desplegables en local que ejecutan function calling fiable en un idioma distinto del ingles.

El modelo tiene 1.631.750.144 parametros (aproximadamente 1,6 mil millones), se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia con llama.cpp. El repositorio GGUF incluye tres cuantizaciones (Q4_K_M, Q8_0 y F16) y el autor recomienda Q8_0 porque reproduce exactamente los resultados de la version en Transformers en la muestra de evaluacion empleada.

La model card advierte de una limitacion importante: el ajuste esta orientado a turco y puede disparar llamadas a herramientas innecesarias cuando la peticion se formula en ingles. Ademas, el autor documenta un problema de conversion especifico de la arquitectura Granite 4.0 (etiquetas de tipo de capa) que requirio corregir el `config.json` antes de generar los GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Granite 4.0; `GraniteMoeHybridForCausalLM` con todas las capas de atencion en este tamano) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no aplica (todas las capas son de atencion en este tamano) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de IBM Granite 4.0 de 1B, cuyo identificador de clase es `GraniteMoeHybridForCausalLM`. Aunque el nombre sugiere un diseno hibrido con componentes tipo Mamba, en este tamano todas las capas son de atencion, segun documenta el autor. El ajuste fino se realizo sobre el dataset `bilalabic/turkish-tool-calling` (licencia CC BY 4.0), orientado a ejemplos de invocacion de funciones en turco. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica mas destacable de este repositorio es la conversion a GGUF. La model card explica que Transformers 5, al guardar el modelo, cambia el valor de `layer_types` en `config.json` de `"attention"` a `"full_attention"`; el conversor de llama.cpp solo reconoce `"attention"`, por lo que interpreta las capas como Mamba y falla al cargar (`tensor 'blk.0.ssm_in.weight' not found`). El autor revirtio ese valor al original de IBM antes de convertir, y aplico la misma correccion al `config.json` del repositorio del modelo base. La conversion se hizo con `convert_hf_to_gguf.py` (F16, Q8_0) y `llama-quantize` (Q4_K_M).

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Function calling / tool calling: emite llamadas en el formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Integracion con el parametro `tools` de la plantilla de chat del tokenizer del modelo base.
- Soporte de razonamiento de varios pasos en la medida en que el modelo base lo permite (no documentado de forma especifica).
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Asistentes de voz o chat en turco que necesitan invocar APIs: el modelo puede recibir la peticion del usuario y devolver una llamada estructurada a funciones como consulta meteorologica, con argumentos tipados.
- Automatizacion de back-office en empresas turcas: integracion en flujos donde el modelo traduce una solicitud en lenguaje natural a una llamada de herramienta concreta (crear ticket, consultar pedido, agendar cita).
- Despliegue local en CPU con llama.cpp: al pesar entre 1,02 GB (Q4_K_M) y 3,27 GB (F16), es viable en portatiles y servidores sin GPU para prototipos de agentes.
- Enrutamiento de intenciones en pipelines de agentes: usar el modelo como primer eslabon que decide que herramienta invocar antes de derivar a un modelo mayor.
- Evaluacion y benchmarking de function calling en turco: el autor publica el dataset `enescobann/bfcl-tr` y resultados sobre una muestra de 50 preguntas, util para comparar cuantizaciones.
- Educacion e investigacion: modelo pequeno y abierto para estudiar como se comporta el tool calling en lenguas de recursos medios con ajuste fino sobre datasets publicos.
- Prototipado rapido de integraciones con APIs: el formato de salida `<tool_call>` es facil de parsear en un backend que ejecute las funciones solicitadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor sobre una muestra de 50 preguntas de BFCL-TR (10 por categoria, semilla 0, decodificacion greedy, llama.cpp en CPU):

| Version | Tamano | BFCL-TR (50 preguntas) | Coincidencia con Transformers |
|---|---|---|---|
| Q4_K_M | 1,02 GB | 39/50 | 47/50 |
| Q8_0 | 1,74 GB | 38/50 | 50/50 |
| F16 | 3,27 GB | no disponible | no disponible |
| Modelo base en Transformers (fp32) | no disponible | 38/50 | referencia |

El autor indica ademas que en el conjunto completo (250 preguntas) el modelo base obtiene 82,0 en turco. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q4_K_M, 2,5-3 GB para Q8_0 y 4-5 GB para F16, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter (A100, H100) el modelo es sobredimensionado pero puede ejecutarse con alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), Ollama y otros runners compatibles con GGUF. El autor documenta el uso con `llama-completion` y prompt generado por el tokenizer del modelo base.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor reporta evaluacion en CPU con llama.cpp sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| granite-4.0-1b-tool-calling-tr (este) | 1,63 B | no disponible | Si, en turco | Apache 2.0 | GGUF, safetensors |
| IBM Granite 4.0 1B (base) | ~1,6 B | no disponible | Si, orientado a ingles | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 K (segun version) | Parcial, via prompting | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | Limitado, via prompting | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria; no se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a turco; en peticiones en ingles el modelo puede generar llamadas a herramientas innecesarias, segun advierte el autor.
- Riesgo de alucinacion en nombres de funciones o argumentos no presentes en el esquema de herramientas proporcionado; conviene validar la salida contra el esquema antes de ejecutarla.
- La cuantizacion Q4_K_M altera el resultado en 3 de 50 preguntas respecto a Transformers; el autor recomienda Q8_0 para maxima fidelidad.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificacion.
- El dataset de entrenamiento es publico y de un unico origen, lo que puede introducir sesgos de dominio y de estilo en las llamadas generadas.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento tiene licencia CC BY 4.0, que exige atribucion.
- El modelo base tiene solo ~1,6 B de parametros; no es adecuado para razonamiento complejo o tareas que requieran conocimiento factual extenso.
- La conversion a GGUF requirio una correccion manual del `config.json`; versiones futuras de Transformers o llama.cpp pueden cambiar este comportamiento y romper la compatibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr-GGUF
- Modelo base ajustado: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset de evaluacion BFCL-TR: https://huggingface.co/datasets/enescobann/bfcl-tr
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
