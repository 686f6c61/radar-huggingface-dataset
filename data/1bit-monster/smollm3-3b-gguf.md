# 1bit-MONSTER/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es un rehost de los pesos cuantizados en formato GGUF del modelo SmolLM3-3B desarrollado por Hugging Face (HuggingFaceTB). En concreto, el repositorio `1bit-MONSTER/SmolLM3-3B-GGUF` redistribuye sin modificaciones el fichero `SmolLM3-Q4_K_M.gguf` generado por el proyecto ggml-org (el equipo de llama.cpp), en la revision `4965cb60b150737b68a0408c36aeefb65078f894`. No se ha realizado cuantizacion, conversion ni reescritura de la model card original por parte del autor del rehost.

El modelo base, SmolLM3-3B, es un transformer decoder-only de 3.075.098.624 parametros (aproximadamente 3,08 mil millones), pensado para despliegue en hardware modesto. Esta version GGUF Q4_K_M reduce el peso a unos 1,9 GB de repositorio, lo que permite ejecucion en CPU y GPUs de consumo mediante llama.cpp y motores compatibles. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta una opcion practica de inferencia local de un modelo pequeno; por otro, el propio autor advierte de que la calidad de esta cuantizacion Q4_K_M queda por debajo de su umbral interno (89,9 % de coincidencia top-1 frente al BF16, con KLD medio de 0,0389), por lo que recomienda usar Q8_0 o cuantizaciones mayores si se prioriza la fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM3-3B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 (3,08 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`SmolLM3-Q4_K_M.gguf`); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base SmolLM3-3B; esta ficha se limita al rehost GGUF. Lo unico verificable es que se trata de un transformer decoder-only de 3,08 mil millones de parametros, cuyo fichero ha sido cuantizado a Q4_K_M por el equipo de ggml-org y redistribuido sin cambios por 1bit-MONSTER. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF, DPO o similares.

El unico dato tecnico adicional es la medicion de fidelidad de la cuantizacion: sobre 16 fragmentos de 512 tokens de wikitext-2, en CPU y con fecha 2026-11-29, el fichero Q4_K_M alcanza un 89,9 % de coincidencia top-1 y un KLD medio de 0,0389 frente al BF16 del modelo base. El autor del rehost califica este resultado como por debajo de su umbral de calidad del 95 %.

## Capacidades

- Generacion de texto conversacional (el repo incluye el tag `conversational`).
- Ejecucion local en CPU y GPU mediante llama.cpp y motores compatibles con GGUF.
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere integracion en servicios de inferencia estandar.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada para esta ficha.

## Casos de uso

- Prototipado local en portatil: el fichero Q4_K_M de 1,9 GB cabe en RAM y permite iterar sobre prompts conversacionales sin depender de la nube, usando llama.cpp o el motor 1bit.
- Pruebas de integracion en pipelines de CI: al ser un GGUF pequeno, se puede levantar un servidor de inferencia efimero para validar contratos de API y formato de respuestas antes de pasar a modelos mayores.
- Despliegue en dispositivos de borde con recursos limitados (mini-PC, Strix Halo, GPUs integradas) donde un modelo de 3 B cuantizado a 4 bits es viable en terminos de memoria.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir la perdida de calidad de Q4_K_M frente a Q8_0 o BF16 con la metodologia de KLD y coincidencia top-1 descrita en la model card.
- Generacion de texto asistida en entornos sin conectividad, como documentacion interna o borradores, aceptando la merma de calidad de la cuantizacion.
- Base para fine-tuning o experimentacion con tecnicas de decodificacion, dado el bajo coste de ejecucion del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion y de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 89,9 % | 16 x 512 tokens wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0389 | Mismas condiciones |
| pp512 (prefill) | 3003 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |
| tg128 (generacion) | 93,1 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |

El autor indica que las cifras de rendimiento se midieron con un backend Vulkan ya eliminado del motor y que las mediciones en la ruta HRX GPU estan pendientes de repetir.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia cabe en sistemas con 2-4 GB de memoria disponible para el modelo (mas overhead de contexto).
- GPU recomendadas: no se especifican en la informacion; el autor reporta mediciones en Strix Halo (GPU integrada AMD) y menciona la ruta HRX GPU del motor 1bit.
- GPU de consumo: por tamano, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante, integradas AMD con memoria compartida), aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), motor 1bit (`1bit serve -m SmolLM3-Q4_K_M.gguf --device hrx`) y cualquier runtime compatible con GGUF. Compatibilidad con vLLM, TGI u Ollama no confirmada en la informacion.
- Latencia y throughput: 93,1 tok/s de generacion y 3003 tok/s de prefill en Strix Halo con Vulkan (mediciones de 2026-09, backend retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-GGUF (este repo) | 3,08 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Rehost de ggml-org; fidelidad top-1 89,9 % |
| SmolLM3-3B (HuggingFaceTB) | 3,08 B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo base de referencia; sin perdida de cuantizacion |
| ggml-org/SmolLM3-3B-GGUF | 3,08 B | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Fuente original del fichero Q4_K_M rehosteado |

No se dispone de datos de rendimiento de benchmarks para comparar con otras familias de modelos de tamano similar (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 89,9 % de coincidencia top-1 frente al 95 % que exige como criterio; recomienda Q8_0 o superior para uso sensible a la calidad.
- El repositorio es un rehost sin modificaciones; cualquier problema del fichero original de ggml-org se hereda tal cual.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas en la model card proporcionada.
- Las mediciones de throughput corresponden a un backend (Vulkan) ya retirado del motor 1bit; las cifras actuales en HRX GPU estan pendientes de publicacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base SmolLM3-3B y de la cuantizacion original de ggml-org.
- El contexto maximo no esta documentado en esta ficha; verificar en la model card del modelo base antes de disenar aplicaciones con ventanas largas.
- Solo 281 descargas y 0 likes en el momento de la consulta: ecosistema pequeno, poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Cuantizacion original: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
