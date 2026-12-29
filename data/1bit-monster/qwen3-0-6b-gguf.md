# 1bit-MONSTER/Qwen3-0.6B-GGUF

## Resumen

Qwen3-0.6B-GGUF de 1bit-MONSTER es un re-host del archivo GGUF oficial de Qwen (Qwen/Qwen3-0.6B-GGUF) para el modelo base Qwen3-0.6B de Alibaba. No se ha re-cuantizado ni convertido: el repositorio redistribuye sin cambios los bytes originales de Qwen en la revision `23749fefcc72300e3a2ad315e1317431b06b590a`, con licencia Apache 2.0 heredada del modelo base.

El valor diferencial de este repositorio no es el modelo en si, sino la publicacion de mediciones de rendimiento reales del archivo `Qwen3-0.6B-Q8_0.gguf` sobre AMD Strix Halo (Ryzen AI Max+ 395 con GPU Radeon 8060S) usando el motor 1bit (`llama.cpp`, build `5776842df`, backend HRX). Con 596.049.920 parametros y un tamano de repositorio de 0,6 GB, es un modelo conversacional de muy baja huella pensado para ejecucion local en hardware de consumo.

Su relevancia actual radica en que ofrece datos reproducibles de throughput y prefill en hardware AMD integrado, un nicho con poca informacion publica frente al ecosistema NVIDIA, y demuestra el uso de GGUF Q8_0 como formato de despliegue en un motor propio compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, segun el modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo incluido: `Qwen3-0.6B-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B de Qwen (Alibaba), una arquitectura transformer densa de 596 millones de parametros. Este repositorio no aporta informacion sobre el entrenamiento: no se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base, ya que el autor declara explicitamente que no ha re-cuartizado, convertido ni reescrito la model card de Qwen.

La unica contribucion tecnica del repositorio es operativa: la verificacion y medicion del GGUF Q8_0 de Qwen sobre el motor 1bit para AMD Strix Halo, con los comandos y parametros de benchmark documentados (`llama-bench -p 512 -n 128 -r 3`, `--device HRX0 -ngl 99`).

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline no disponible del Hub.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Ejecucion local via GGUF y el motor 1bit (`1bit serve -m Qwen3-0.6B-Q8_0.gguf --device hrx`).
- Razonamiento, codigo, matematicas, tool calling y agentes: no disponible en la informacion proporcionada para esta ficha; dependen de las capacidades del modelo base Qwen3-0.6B, que no se detallan en el repositorio.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Ejecucion local en portatiles y mini-PC con GPU integrada AMD: el archivo Q8_0 de 0,6 GB cabe holgadamente en memoria compartida de un Ryzen AI Max+ 395 y permite chat offline sin GPU discreta.
- Prototipado de pipelines conversacionales en CI: por su tamano minimo y licencia Apache 2.0, sirve como modelo de humo para validar integraciones de endpoint antes de escalar a modelos mayores.
- Pruebas de rendimiento de motores de inferencia: los datos publicados (pp512 y tg128) permiten usar el archivo como referencia reproducible para comparar backends llama.cpp en hardware AMD.
- Aplicaciones embebidas con presupuesto de memoria muy ajustado: 0,6 GB de pesos deja margen amplio en dispositivos con 8 GB de RAM para tareas de clasificacion o generacion corta.
- Asistente de linea de comandos en entornos sin conexion: el modelo responde a preguntas conocidas (verificado en el benchmark del autor) y puede integrarse en scripts locales.
- Base para destilacion o evaluacion comparativa de cuantizaciones Q8_0 frente a otros formatos GGUF, al ser un re-host fiel de los bytes oficiales de Qwen.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 (Radeon 8060S), build `5776842df` de llama.cpp, `llama-bench -p 512 -n 128 -r 3`, archivo `Qwen3-0.6B-Q8_0.gguf`:

| Metrica | Valor | Fecha / backend |
|---|---|---|
| pp512 (prefill, 512 tokens) | 12.596 ± 4.193 tok/s | 2026-11-27, backend HRX |
| tg128 (generacion, 128 tokens) | 230 ± 18,4 tok/s | 2026-11-27, backend HRX |
| pp512 (historico) | 10.449 tok/s | 2026-09, backend Vulkan (retirado) |
| tg128 (historico) | 236 tok/s | 2026-09, backend Vulkan (retirado) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 0,6 GB de pesos en Q8_0, mas overhead de contexto; cabe en cualquier GPU con 2 GB o en memoria compartida de iGPU.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (hardware validado por el autor); no hay datos para NVIDIA A100, H100 o RTX 4090 en la informacion disponible.
- Compatibilidad con GPU de consumo: si, por tamano cabe en cualquier GPU de consumo; el rendimiento medido solo aplica a Strix Halo.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`), llama.cpp en general; vLLM, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: 230 tok/s de generacion y 12.596 tok/s de prefill en Strix Halo segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-0.6B-GGUF | 596 millones | no disponible | Apache 2.0 | GGUF, 654 descargas | pp512 12.596 tok/s y tg128 230 tok/s (Strix Halo) |
| Qwen/Qwen3-0.6B-GGUF | 596 millones | no disponible | Apache 2.0 | GGUF oficial | no disponible en esta ficha |
| Qwen/Qwen3-0.6B | 596 millones | no disponible | Apache 2.0 | pesos originales | no disponible en esta ficha |

Los tres son el mismo modelo en distintos empaquetados; la diferencia es el re-host y las mediciones de rendimiento sobre AMD Strix Halo. No se dispone de datos de otros modelos comparables de tamano inferior a mil millones de parametros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles; el repositorio no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado; con 596 millones de parametros se espera mayor propension a errores factuales que en modelos mayores, aunque no hay datos en la ficha.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan indicados en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero el repositorio no ofrece garantias ni soporte.
- Caveat de produccion: el autor declara que no ha re-cuantizado ni convertido; el rendimiento medido es de una unica ventana en una maquina compartida y con desviacion alta en prefill (±4.193 tok/s), por lo que los numeros deben tomarse como orientativos.
- Compatibilidad limitada: las instrucciones y mediciones estan orientadas al motor 1bit y al hardware Strix Halo; no hay validacion documentada en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
