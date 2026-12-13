# geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-basalt

## Resumen

Qwen3.8 Flash Next GSQ-RCO para Basalt es un empaquetado del modelo cuantizado ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF en el formato propietario `.basalt`, generado por el usuario geoffsym. El modelo subyacente es Qwen3.8-Flash-Next, un transformer de tipo MoE (mixture of experts) con capacidad multimodal image-text-to-text desarrollado por el equipo Qwen de Alibaba. Este empaquetado concreto resuelve el problema de ejecutar el modelo cuantizado en IQ3_S sobre el motor de inferencia Basalt, que ofrece gestion de contexto largo y decodificacion especulativa con un drafter MTP.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo de gran tamano (81,62 GiB de pesos) en hardware de consumo: la model card reporta 262.144 tokens de contexto con KV cache en int8 sobre una RTX 5060 Ti de 16 GB, apoyandose en 53 GiB de RAM del sistema y en un reparto de prefill hacia CPU (`--prefill-cpu-share 0.55`). El pack copia las secciones de vision projector, tokenizer y drafter MTP desde jesdga/Qwen3.8-Flash-Next-Basalt.

La licencia del empaquetado es Apache 2.0, pero el modelo base Qwen3.8-Flash-Next permanece bajo la Qwen Community License 1.0, lo que condiciona el uso comercial. El repositorio tiene 1.411 descargas y 3 likes, y fue creado el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | 262.144 tokens (segun configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); KV cache int8 en el ejemplo de servicio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pack); Qwen Community License 1.0 (modelo base) |
| Formato de pesos | `.basalt` (pack de 87.643.882.716 bytes, 81,62 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con torre de vision, dado que la pipeline declarada es image-text-to-text. El pack incluye un drafter MTP (multi-token prediction) copiado desde jesdga/Qwen3.8-Flash-Next-Basalt, que habilita decodificacion especulativa: la model card reporta una precision de draft del 77,6% en la configuracion medida. Tambien se copian el vision projector y el tokenizer desde ese mismo repositorio mediante la opcion `--sections-from` de la herramienta de conversion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La cuantizacion IQ3_S procede del GGUF de ISTA-DASLab y el empaquetado se realizo con Basalt `0.7.1.126.g8935b540a`. El motor Basalt requiere version 0.6.0 o superior y hardware NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generacion de texto y razonamiento multimodal: la pipeline image-text-to-text indica entrada conjunta de imagen y texto.
- Procesamiento de imagenes mediante vision projector incluido en el pack.
- Decodificacion especulativa con drafter MTP para acelerar la generacion.
- Gestion de contexto largo de hasta 262.144 tokens con KV cache en int8.
- Reparto hibrido GPU/CPU del prefill para modelos que exceden la VRAM disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 262.144 tokens de contexto, lo que permite ingerir informes, contratos o manuales tecnicos con figuras y tablas en una sola pasada, manteniendo la KV cache en int8 para reducir el consumo de VRAM.
- Asistencia sobre capturas y diagramas: gracias a la torre de vision y al pipeline image-text-to-text, es adecuado para describir interfaces, extraer texto de diagramas de arquitectura o interpretar graficos en entornos de desarrollo.
- Despliegue en estaciones de trabajo con GPU de consumo: la configuracion medida en una RTX 5060 Ti de 16 GB con 64 GB de RAM demuestra que se puede servir el modelo localmente sin GPU de centro de datos, usando `--prefill-cpu-share 0.55` para repartir la carga.
- Prototipado de pipelines multimodales en local: investigadores que necesiten evaluar un MoE multimodal cuantizado pueden usar el pack con Basalt 0.6.0+ sobre Blackwell sin depender de APIs externas.
- Generacion aumentada por recuperacion sobre corpus largos: el contexto de 262.144 tokens permite inyectar muchos fragmentos recuperados en una sola llamada, util para busqueda documental asistida.
- Experimentacion con decodificacion especulativa: el drafter MTP incluido y la metrica de precision de draft (77,6%) permiten medir el impacto del speculative decoding en throughput real dentro de Basalt.
- Evaluacion comparativa de cuantizaciones IQ3_S frente a otros formatos: el pack sirve como referencia reproducible para medir calidad y velocidad de IQ3_S en tareas de vision-texto.

## Benchmarks y rendimiento

La model card solo publica mediciones de serving, no de calidad. Se reproducen a continuacion:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 442,3 | 46,9 | 77,6% | 14,17 | 53,18 | `--vision dynamic --prefill-cpu-share 0.55` |

Medido en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, en modo headless, con Basalt `0.7.1.126.g8935b540a`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,17 GiB medidos en la configuracion de referencia con contexto de 262.144 tokens y KV int8; el pack completo ocupa 81,62 GiB, por lo que el resto de pesos se reparte en RAM del sistema (53,18 GiB medidos).
- GPU recomendadas: NVIDIA Blackwell con compute capability `sm_120` es requisito del motor Basalt 0.6.0+; la medicion se realizo en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en la RTX 5060 Ti de 16 GB del ejemplo, siempre que se disponga de al menos 64 GB de RAM DDR4 y se use el reparto de prefill a CPU.
- Opciones de despliegue: Basalt (`basalt-inference serve`), con flags `--max-context`, `--kv int8`, `--vision dynamic`, `--vram-reserve-mib` y `--prefill-cpu-share`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato `.basalt`.
- Latencia y throughput: 442,3 t/s de prefill y 46,9 t/s de decode en la configuracion medida; la precision de draft del 77,6% condiciona la ganancia real del speculative decoding.
- Reserva de VRAM configurable: 1.024 MiB en el ejemplo (`--vram-reserve-mib 1024`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-basalt | no disponible (MoE) | 262.144 | `.basalt` | Apache 2.0 (pack) / Qwen Community 1.0 (base) | Hugging Face, 1.411 descargas |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible (MoE) | no disponible | GGUF | Apache 2.0 | Hugging Face (origen de la cuantizacion) |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | `.basalt` | no disponible | Hugging Face (fuente de vision, tokenizer y drafter) |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors (presumible) | Qwen Community License 1.0 | Hugging Face (modelo base original) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El pack esta atado al motor Basalt y a GPUs NVIDIA Blackwell (`sm_120`); no es portable a otros runtimes sin reconversion.
- La cuantizacion IQ3_S es agresiva y puede degradar la calidad respecto al modelo en precision completa; no se publican evaluaciones de calidad que lo cuantifiquen.
- El modelo base Qwen3.8-Flash-Next esta bajo Qwen Community License 1.0, con posibles restricciones de uso comercial que prevalecen sobre la licencia Apache 2.0 del pack.
- El despliegue medido requiere 64 GB de RAM del sistema ademas de la GPU; en equipos con menos memoria el contexto de 262.144 tokens no sera viable.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo.
- El repositorio tiene solo 3 likes y 1.411 descargas, y fue creado y actualizado en diciembre de 2026; se trata de un empaquetado de terceros, no oficial de Qwen ni de ISTA-DASLab.
- Las secciones de vision projector, tokenizer y drafter MTP se copian de otro repositorio (jesdga/Qwen3.8-Flash-Next-Basalt), lo que introduce una dependencia de procedencia que conviene verificar antes de produccion.
- El rendimiento de decode (46,9 t/s) se midio con reparto de prefill a CPU; en cargas con prompts muy largos el cuello de botella puede desplazarse a la RAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/ISTA-DASLab_Qwen3.8-Flash-Next-GSQ-RCO-basalt
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
