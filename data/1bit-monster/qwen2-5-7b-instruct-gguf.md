# 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF

## Resumen

Repositorio GGUF de Qwen2.5-7B-Instruct re-alojado por el usuario 1bit-MONSTER, no convertido ni cuantizado por este. Contiene la cuantización Q4_K_M original de Qwen en dos shards (Qwen/Qwen2.5-7B-Instruct-GGUF @ bb5d59e0), con los pesos sin modificar respecto al modelo base. El proposito es ofrecer los ficheros GGUF con rendimiento medido para el motor llama.cpp en hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S).

Qwen2.5-7B-Instruct es el modelo instructivo de 7.615.616.512 parametros (7,6B) de la familia Qwen2.5, con base Apache 2.0 y orientado a dialogos multilingues, razonamiento, codigo y function calling. Es relevante porque sirve como referencia ampliamente adoptada para despliegues locales en tarjetas de consumo, y porque permite ejecutar el modelo en hardware de AMD con una cuantizacion de 4 bits.

La model card del repositorio advierte explicitamente de que Q4_K_M queda por debajo del umbral de calidad de 1bit-MONSTER (92,0 % de acuerdo top-1 y KLD medio de 0,0349 frente a FP16, cuando su barra es del 95 %), y recomienda usar Q8_0 o superior para despliegues que prioricen calidad. La descarga actual del repositorio es de 718 descargas y 0 likes, con una actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), no disponible en la informacion proporcionada mas detalles |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2 shards); la model card recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponibles (el repositorio base Qwen2.5 es multilingue; no disponible en la informacion proporcionada) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (2 shards) |

## Arquitectura y entrenamiento

El repositorio no aporta datos propios de arquitectura ni de entrenamiento: se limita a re-alojar los bytes originales de Qwen/Qwen2.5-7B-Instruct-GGUF en la revision bb5d59e06d9551d752d08b292a50eb208b07ab1f, sin cuantizar ni convertir. El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6B parametros. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento.

La unica innovacion tecnica documentada en la model card es la medicion de calidad de la cuantizacion: se evaluo Q4_K_M (2 shards) contra el FP16 de referencia (qwen2.5-7b-instruct-fp16-00001-of-00004.gguf, revision bb5d59e0, sha256 de referencia 134386a760a6b4b6…), usando 8 x 512 de wikitext-2 en CPU con llama-perplexity --kl-divergence. Resultados: 92,0 % de mismo top-1 y KLD medio de 0,0349. Esta medicion se realizo el 16 de diciembre de 2026.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline: no disponible en los metadatos, pero etiquetado como conversational).
- Razonamiento, codigo y matematicas conforme al modelo base Qwen2.5-7B-Instruct (no se detallan capacidades especificas en la model card del mirror).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para este mirror.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Ejecucion local en equipos con APU AMD Strix Halo: el repositorio esta medido sobre Ryzen AI Max+ 395 (Radeon 8060S) con el motor llama.cpp de 1bit OS, alcanzando 2.079 tok/s en procesado (pp512) y 47 tok/s en generacion (tg128), lo que lo hace adecuado para asistentes locales en hardware de consumo con GPU integrada.
- Asistentes conversacionales de bajo coste: con un peso Q4_K_M de 2 shards y ~4,7 GB totales en el repo, el modelo cabe en memoria unificada de equipos AMD, permitiendo chat interactivo sin GPU dedicada.
- Prototipado de pipelines de codigo y razonamiento: 7,6B parametros de un instructivo Qwen2.5 con contexto razonable para tareas de generacion y explicacion de codigo (no se detalla el contexto exacto).
- Evaluacion de calidad de cuantizaciones: el repositorio expone una metodologia reproducible (wikitext-2, KLD y top-1 frente a FP16) util para equipos que necesitan decidir entre Q4_K_M y Q8_0 en produccion.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ser un GGUF Apache 2.0 con pesos locales, puede ejecutarse en equipos aislados dentro de politicas de datos internas.
- Benchmarking de hardware: los resultados pp512 y tg128 publicados permiten comparar el rendimiento de la APU Strix Halo frente a otras configuraciones de GPU para modelos de 7B.
- Uso en el motor 1bit: el repositorio incluye el comando 1bit serve -m qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf --device hrx para arrancarlo en la ruta HRX de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan los siguientes resultados de rendimiento del fichero Q4_K_M:

| Medicion | Valor | Contexto |
|---|---|---|
| pp512 | 2.079 ± 7 tok/s | HRX (llama.cpp build 5776842df, --device HRX0 -ngl 99), Ryzen AI Max+ 395 (Radeon 8060S), 2026-11-27 |
| tg128 | 47 ± 0.3 tok/s | Misma configuracion, llama-bench -p 512 -n 128 -r 3 |
| pp512 (historico) | 1.306 tok/s | Backend Vulkan del motor (eliminado), 2026-09 |
| tg128 (historico) | 40,3 tok/s | Backend Vulkan del motor (eliminado), 2026-09 |

Evaluacion de calidad frente a FP16 (wikitext-2, 8 x 512, CPU):

| Metrica | Valor |
|---|---|
| Acuerdo top-1 | 92,0 % |
| KLD medio | 0,0349 |
| Umbral exigido por 1bit-MONSTER | 95 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 4,7 GB en disco y el fichero es Q4_K_M en 2 shards.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S) con memoria unificada, documentada como objetivo del mirror. No se aportan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la evidencia disponible, en APU AMD Strix Halo; no hay datos confirmados para GPUs dedicadas de consumo.
- Opciones de despliegue: llama.cpp y el motor 1bit (1bit serve -m qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf --device hrx). La model card documenta que se pasa el primer shard y llama.cpp localiza los restantes. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: pp512 de 2.079 ± 7 tok/s y tg128 de 47 ± 0,3 tok/s en Strix Halo; en Vulkan historico 1.306 tok/s y 40,3 tok/s. La medicion se realizo sobre una ventana en un equipo compartido, por lo que puede variar con carga simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF (este) | 7,6B | No disponible | tg128 47 tok/s en Strix Halo; 92,0 % top-1 vs FP16 | Apache 2.0 | Hugging Face (718 descargas) |
| Qwen/Qwen2.5-7B-Instruct-GGUF (original) | 7,6B | No disponible | Referencia FP16 con sha256 134386a760a6b4b6… | Apache 2.0 | Hugging Face |
| Otras cuantizaciones Q8_0+ del mismo modelo | 7,6B | No disponible | Recomendadas por 1bit-MONSTER frente a Q4_K_M | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de modelos de 7B alternativos (Llama 3.1 8B, Mistral 7B, etc.) en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card avisa explicitamente de que Q4_K_M queda por debajo del umbral de calidad de 1bit-MONSTER (95 %): 92,0 % de acuerdo top-1 y KLD medio de 0,0349 frente a FP16. Para produccion con requisitos de calidad, recomienda Q8_0 o superior.
- Es un mirror sin cuantizacion ni conversion propias: las limitaciones del modelo base y de la cuantizacion original de Qwen se heredan integramente.
- No hay datos publicados de contexto maximo, idiomas, sesgos, alineamiento ni evaluaciones de seguridad en la informacion proporcionada.
- Las mediciones de rendimiento se tomaron en una ventana de un equipo compartido, por lo que el throughput real puede ser inferior con carga concurrente.
- El backend Vulkan que originalmente se uso fue eliminado; los valores historicos (1.306 / 40,3 tok/s) no son reproducibles con la configuracion actual.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales adicionales conocidas, heredada del modelo base.
- El repositorio tiene 0 likes y 718 descargas; no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- [Repositorio Hugging Face: 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF](https://huggingface.co/1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF)
- [Modelo base: Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [GGUF original: Qwen/Qwen2.5-7B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF)
- [Guia de Strix Halo de 1bit](https://1bit.gg/strix-halo.html)
- [Modelos medidos por 1bit](https://1bit.gg/models.html)
- [Metodologia de medicion](https://1bit.gg/bench.html)
- [Notas semanales de laboratorio (Hugging Face Spaces)](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones)
- [Motor 1bit en GitHub (Apache-2.0)](https://github.com/1bit-MONSTER/engine)
- [Familias de modelos 1bit](https://huggingface.co/1bit-MONSTER#families)
