# 1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Este repositorio es un espejo (mirror) del cuantizado GGUF Q4_K_M de Mistral-7B-Instruct-v0.2, publicado originalmente por TheBloke y re-alojado sin modificaciones por el usuario 1bit-MONSTER en la revision `3a6fbf4a41a1d52e415a4958cde6856d34b2db93`. No se ha recuantizado, convertido ni reescrito la model card original: el autor declara explicitamente que los bytes son los de TheBloke. El modelo subyacente es el instruct de Mistral AI, un transformer denso de 7.241.732.096 parametros con licencia Apache 2.0.

El interes de este repositorio no esta en el modelo en si, sino en la medicion de rendimiento que aporta sobre hardware concreto: un AMD Ryzen AI Max+ 395 (Radeon 8060S, plataforma Strix Halo) ejecutando el motor propietario "1bit engine" (ruta llama.cpp GGUF sobre el dispositivo HRX). Se reportan cifras de prefill y decodificacion, ademas de una evaluacion de calidad del cuantizado frente al BF16 original.

El autor advierte que el fichero Q4_K_M queda por debajo de su propio umbral de calidad (94,3 % de coincidencia top-1 y KLD media de 0,0154 frente al BF16, con un liston declarado del 95 %), y recomienda usar Q8_0 o superior si se busca maxima fidelidad. Es, por tanto, un artefacto util como referencia de despliegue y de evaluacion de cuantizaciones, no como distribucion canonica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), familia Mistral |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 4,4 GB |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.2 |
| Fichero incluido | `mistral-7b-instruct-v0.2.Q4_K_M.gguf` |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.2, un transformer decoder-only denso de aproximadamente 7,24 mil millones de parametros afinado para instrucciones por Mistral AI sobre la base Mistral-7B-v0.2. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

Este repositorio concreto no aporta informacion nueva sobre arquitectura o entrenamiento: solo contiene un fichero GGUF cuantizado en Q4_K_M, generado por TheBloke mediante el proceso estandar de cuantizacion de llama.cpp. La innovacion documentada aqui es de evaluacion, no de modelado: se mide la degradacion del cuantizado frente al BF16 con 16 ventanas de 512 tokens sobre wikitext-2 en CPU, obteniendo 94,3 % de coincidencia top-1 y una divergencia KL media de 0,0154.

## Capacidades

- Generacion de texto conversacional multi-turno, al ser un modelo afinado para instrucciones.
- Razonamiento basico y respuesta a preguntas en formato chat.
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin garantias de rendimiento avanzado.
- Capacidades multilingues: no documentadas en la informacion disponible para este repositorio.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base no esta disenado especificamente para ello.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue local en hardware de consumo: el fichero Q4_K_M de 4,4 GB cabe en GPUs con 6-8 GB de VRAM o en equipos con memoria unificada, y permite ejecutar un instruct de 7B en portatiles y mini-PC sin GPU dedicada.
- Referencia de rendimiento en Strix Halo: util para comparar el throughput de llama.cpp sobre el motor de 1bit con otras configuraciones (se reportan 2.052 tok/s de prefill y 48 tok/s de decodificacion en ese hardware).
- Evaluacion de cuantizaciones: sirve como caso de estudio de la perdida de calidad de Q4_K_M frente a BF16, con metricas reproducibles (top-1 y KLD sobre wikitext-2).
- Prototipado de asistentes conversacionales: al ser un modelo instruct, permite montar rapidamente un chatbot local con llama.cpp u Ollama para pruebas de concepto sin coste de API.
- Generacion de texto y resumenes en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en escenarios con informacion sensible.
- Base para experimentos de cuantizacion y benchmarking: investigadores pueden usar este espejo para reproducir mediciones de calidad y velocidad y compararlas con otros cuantizados del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de calidad del cuantizado y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 94,3 % | 16 x 512 tokens, wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0154 | Mismas condiciones |
| Umbral de calidad del autor | 95 % | Liston declarado para un cuantizado aceptable |
| Prefill (pp512) | 2.052 ± 6 tok/s | Strix Halo, llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| Decodificacion (tg128) | 48 ± 0,1 tok/s | Mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| Prefill (backend Vulkan, retirado) | 1.192 tok/s | Medicion de 2026-09 |
| Decodificacion (backend Vulkan, retirado) | 38,0 tok/s | Medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con el fichero Q4_K_M de 4,4 GB, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para carga completa en GPU; en el caso documentado, AMD Radeon 8060S (memoria unificada) mediante el dispositivo HRX del motor de 1bit.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, entre otras) y en equipos con memoria unificada como Strix Halo.
- Opciones de despliegue: llama.cpp (ruta usada en las mediciones), el motor 1bit (`1bit serve -m ... --device hrx`), y por compatibilidad de formato GGUF, tambien Ollama y otros runners basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: 2.052 tok/s de prefill y 48 tok/s de decodificacion en Strix Halo con el motor de 1bit; no hay datos para otras GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (Mistral-7B-Instruct-v0.2 Q4_K_M) | 7,24 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Espejo de TheBloke con mediciones en Strix Halo |
| mistralai/Mistral-7B-Instruct-v0.2 (original) | 7,24 B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere mas VRAM (aprox. 14-15 GB) |
| TheBloke/Mistral-7B-Instruct-v0.2-GGUF | 7,24 B | no disponible | GGUF (multiples cuantizaciones) | Apache 2.0 | Fuente original de este fichero; incluye Q8_0 y otras variantes |
| Mistral-7B-Instruct-v0.3 | 7,24 B | no disponible | safetensors / GGUF | Apache 2.0 | Version posterior de Mistral AI; no comparable en detalle con los datos disponibles |

## Limitaciones y advertencias

- Calidad del cuantizado por debajo del umbral del propio autor: 94,3 % de coincidencia top-1 frente al 95 % exigido; se recomienda Q8_0 o superior para uso sensible a la fidelidad.
- El repositorio es un espejo, no una publicacion original: no aporta garantias adicionales sobre el fichero mas alla de las de TheBloke y Mistral AI.
- Riesgo de alucinacion inherente a un modelo de 7B afinado para instrucciones; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Cobertura de idiomas no documentada en este repositorio; no se puede confirmar el soporte de castellano sin consultar el modelo base.
- Longitud de contexto no indicada en la informacion proporcionada; conviene verificarla en la model card de Mistral AI antes de disenar aplicaciones con contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Mistral AI y a TheBloke.
- El rendimiento medido corresponde a un unico hardware (Strix Halo) y a un motor concreto (1bit engine sobre llama.cpp); no es extrapolable a otras GPU o backends.
- Las fechas de creacion y actualizacion del repositorio (2026) y las de las mediciones son posteriores a la publicacion del modelo base; conviene tratar las cifras como mediciones del autor y no como resultados independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Cuantizacion original de TheBloke: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF
- Motor de 1bit: https://github.com/1bit-MONSTER/engine
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
