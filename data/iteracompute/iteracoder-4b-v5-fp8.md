# IteraCompute/IteraCoder-4B-v5-FP8

## Resumen

IteraCoder-4B-v5-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-4B-v5 de IteraCompute, un modelo multimodal (image-text-to-text) de 4.659.865.088 parametros derivado de Qwen/Qwen3.5-4B y afinado para generacion de codigo y uso de herramientas. La cuantizacion reduce el peso a 5,36 GiB (-38,2 % frente a BF16) con una SQNR media de pesos de 31,55 dB, manteniendo en BF16 los componentes de Vision y MTP (multi-token prediction).

El modelo resuelve el problema de ejecutar un asistente de codigo y tool-use con modo de razonamiento en GPUs de gama media o en entornos de servidor con vLLM o SGLang. Frente a su modelo base Qwen3.5-4B, la model card reporta una mejora de +32,94 puntos porcentuales en EvalPlus HumanEval+ (86,60 % frente a 53,66 %) y de +1,21 pp en BFCL v3 (87,66 % frente a 86,45 %), con un recorte del 70,8 % en tokens de razonamiento generados (639,1 frente a 2.185,8) y una tasa de cierre de las etiquetas think del 97,6 %.

Es relevante ahora porque el formato FP8 por bloques con API compatible con vLLM y SGLang permite desplegar un modelo de codigo con capacidades de agente y vision bajo licencia Apache 2.0, algo poco habitual en modelos afinados de este tamano. Los benchmarks publicados se midieron sobre el checkpoint BF16 padre, no sobre esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre base Qwen3.5-4B (tipo `qwen3_5`), con vision y multi-token prediction (MTP); detalles de capas y cabezas no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con cuantizacion por bloques [128x128] (esta ficha); el modelo padre existe en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 5,8 GB) |
| Modalidades | Texto e imagen (pipeline `image-text-to-text`) |
| Pestana de despliegue | vLLM, SGLang |
| Modelo base | IteraCompute/IteraCoder-4B-v5 (padre) y Qwen/Qwen3.5-4B (origen) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno `qwen3_5` de Qwen3.5-4B, con encoder de vision y modulos MTP (multi-token prediction), que en esta version FP8 se mantienen en precision BF16 mientras el resto de pesos se cuantiza por bloques de 128x128. La cuantizacion reporta una SQNR media de pesos de 31,55 dB y un tamano de 5,36 GiB, un 38,2 % inferior al BF16.

El afinado del checkpoint padre IteraCoder-4B-v5 empleo un pipeline de tres etapas documentado por IteraCompute: SFT, ORPO y KL-RLVR. El objetivo declarado es "razonamiento adaptativo": reducir la longitud de la cadena de razonamiento (etiquetas think) manteniendo o mejorando la precision en tareas de codigo y tool calling. El numero de tokens de entrenamiento, la composicion del dataset y los detalles de hiperparametros no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion, con datos de EvalPlus HumanEval+ del 86,60 % en el modelo padre.
- Razonamiento en modo think activado por defecto (`enable_thinking=True` en la evaluacion), con cierre de las etiquetas think del 97,6 % en las pruebas publicadas.
- Tool calling y function calling en los formatos simple, multiple, parallel, parallel_multiple e irrelevance (BFCL v3).
- Razonamiento multi-paso y uso como agente con herramientas encadenadas.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con el modulo de vision mantenido en BF16.
- Decodificacion con multi-token prediction (MTP) en BF16.
- Idiomas: no disponible.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede servir peticiones de code completion o explicacion de codigo detras de un servidor vLLM local, con la reduccion de tokens de razonamiento (-70,8 % en HumanEval+) abaratando la latencia por peticion.
- Agentes de edicion de repositorio: el soporte de tool calling (BFCL v3 87,66 %, incluido parallel_multiple al 83,5 %) permite encadenar lecturas de fichero, ejecucion de tests y aplicacion de parches con bucles multi-paso.
- Revision de pull requests con contexto visual: al ser un modelo image-text-to-text, puede analizar capturas de pantalla de fallos, diagramas de arquitectura o resultados de CI junto con el diff de codigo.
- Pipelines de CI/CD con asistencia automatica: integrado como paso de validacion que llama herramientas para consultar logs o ejecutar comandos antes de proponer una correccion, gracias a la API compatible con OpenAI de vLLM.
- Atencion tecnica a desarrolladores: gestion de conversaciones multi-turno sobre una documentacion de API, ejecutando llamadas a funciones para consultar estado de servicios o generar ejemplos.
- Prototipado de herramientas en entornos con GPUs modestas: su tamano en FP8 (5,36 GiB) permite desplegarlo en una GPU de 8-12 GB para demos internas de asistentes de codigo.
- Analisis de documentos tecnicos con capturas: extraccion de informacion de manuales o fichas en imagen y generacion de codigo asociado.

## Benchmarks y rendimiento

Los datos siguientes corresponden al checkpoint BF16 padre IteraCompute/IteraCoder-4B-v5, no a esta version FP8. Se midieron con decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, vLLM `half` en Tesla T4, `enable_thinking=True`). La SQNR de la cuantizacion FP8 es de 31,55 dB.

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v5 | Delta |
|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 53,66 % | 86,60 % | +32,94 pp |
| BFCL v3 (tool-use AST) | 1240 | 86,45 % | 87,66 % | +1,21 pp |
| BFCL simple | - | 90,2 % | 90,0 % | -0,2 pp |
| BFCL multiple | - | 92,0 % | 91,5 % | -0,5 pp |
| BFCL parallel | - | 84,0 % | 86,0 % | +2,0 pp |
| BFCL parallel_multiple | - | 82,5 % | 83,5 % | +1,0 pp |
| BFCL irrelevance | - | 80,8 % | 85,4 % | +4,6 pp |

Otros datos reportados del modelo padre: cierre de la etiqueta think del 97,6 % en HumanEval+ (frente al 62,8 % del base) y 99,9 % en BFCL; longitud media de razonamiento de 639,1 tokens en HumanEval+ (frente a 2.185,8) y 125,9 en BFCL (frente a 160,0). No hay benchmarks publicados especificamente para la version FP8.

## Requisitos de hardware

- VRAM estimada para esta version FP8: 5,36 GiB de pesos, mas activaciones y cache KV; en la practica cabe comodamente en GPUs de 8-12 GB con margen reducido, y con holgura en 16-24 GB.
- GPU recomendadas para servidor: Tesla T4 (usada en la evaluacion con vLLM), L4, A10G, L40S, A100 y H100; segun la model card es compatible con vLLM y SGLang.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 y RTX 4090; en 8 GB (RTX 3070, RTX 4060) el margen es ajustado y dependera de la longitud de contexto y del numero de peticiones concurrentes.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-4B-v5-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang, y transformers para inferencia simple. La model card no menciona GGUF ni llama.cpp para esta variante.
- Latencia y throughput: no disponibles de forma numerica; la model card solo reporta la reduccion de tokens de razonamiento generados como proxy de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Formato |
|---|---|---|---|---|---|---|
| IteraCoder-4B-v5-FP8 (esta ficha) | 4,66 B | no disponible | 86,60 % (padre BF16) | 87,66 % (padre BF16) | Apache 2.0 | safetensors FP8 |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | 53,66 % | 86,45 % | no disponible | safetensors |
| IteraCoder-4B-v4 | ~4 B | no disponible | no disponible | no disponible | Apache 2.0 (segun la model card) | BF16 / GGUF |
| IteraCoder-9B-v3 | ~9 B | no disponible | no disponible | no disponible | Apache 2.0 (segun la model card) | BF16 / FP8 / GGUF (5,43 GiB) |

La model card cita tambien IteraCoder-27B-v4 (27 B, con variantes BF16, FP8 y GGUF de 15,84 GiB) como alternativa de mayor capacidad de la misma familia.

## Limitaciones y advertencias

- Los resultados de benchmarks publicados corresponden al checkpoint BF16 padre; no se ha medido el impacto real de la cuantizacion FP8 sobre HumanEval+ o BFCL.
- No se especifican los idiomas soportados ni la longitud de contexto, por lo que el comportamiento multilingue y en contextos largos no puede verificarse desde la informacion disponible.
- Riesgo de alucinacion en generacion de codigo no verificado por ejecucion: HumanEval+ sigue siendo una prueba acotada de 164 tareas.
- La evaluacion se hizo con decodificacion greedy en una Tesla T4 con `vllm_half`; el rendimiento en otros backends o configuraciones puede variar.
- El uso del modo think por defecto incrementa la latencia; la reduccion de tokens (-70,8 % en HumanEval+) es del afinado, no de la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo origen Qwen/Qwen3.5-4B, cuyo termino de licencia no se detalla en la informacion proporcionada.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta; se trata de una publicacion reciente (creada el 2026-12-29).
- La model card incluye contenido promocional de otros productos de IteraCompute; no debe interpretarse como parte de la ficha tecnica del modelo.
- Vision y MTP se mantienen en BF16, por lo que la inferencia multimodal no ahorra memoria en esos componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v5-FP8
- Modelo base (BF16): https://huggingface.co/IteraCompute/IteraCoder-4B-v5
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio del pipeline de afinado: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio del cuantizador FP8/NVFP4/MXFP4: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de skills de agente: https://github.com/IteraCompute/agent-skills-mcp
- IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- IteraCoder-9B-v3: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- IteraCoder-4B-v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
