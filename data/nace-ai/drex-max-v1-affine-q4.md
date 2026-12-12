# nace-ai/drex-max-v1-affine-q4

## Resumen

Drex Max v1 affine Q4 es una cuantizacion de 4 bits del modelo de decision Drex Max v1, desarrollado por nace-ai. No es un modelo generativo de texto al uso: se presenta como un modelo de decision ("decision model") orientado al paradigma "system one", es decir, a producir respuestas estructuradas en JSON (campos de probabilidad, elecciones entre opciones y puntuaciones) en lugar de texto libre. Esta variante concreta es un checkpoint de texto afinado en cuantizacion affine de 4 bits con grupos de 64, pensado para ejecutarse en Apple silicon con 24 GB de memoria o mas mediante Kapitsa o MLX.

El modelo base cuenta con 25.624.600.064 parametros (unos 25,6 mil millones) y se distribuye en safetensors con un peso de repositorio de 14,5 GB, coherente con la cuantizacion de 4 bits. La model card lo etiqueta con el tag `qwen3_5`, lo que sugiere una arquitectura de la familia Qwen 3.5, aunque no se detallan mas especificaciones estructurales. Su relevancia actual radica en que propone un formato de salida estandarizado para tareas de decision y en que incluye mediciones de fidelidad frente al checkpoint Q8_0 original.

La licencia es Nace.AI Open RAIL-M (Modified) v1.1, que permite uso gratuito para investigacion, uso personal y competiciones de investigacion, asi como uso comercial por debajo de ciertos umbrales, requiriendo licencia comercial para usos mayores o alojamiento de pago. El checkpoint esta limitado a texto: las imagenes no se incluyen en este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 25.624.600.064 (aprox. 25,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (contexto usado en las mediciones; maximo no disponible) |
| Tipos de cuantizacion | Affine 4-bit, group-64 (este checkpoint); Q8_0 GGUF disponible en otro repositorio; Q4_K_M de llama.cpp no incluido |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (Modified) v1.1 (`license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 14.451.748.024 bytes) + `pointer.bin` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `qwen3_5`, que apunta a un transformer de la familia Qwen 3.5. El modelo se enmarca en el paradigma de "foundation decision models" descrito en el paper "Towards Foundation Decision Models: Drex" (arXiv:2611.07854), y se etiqueta como `decision-model` y `system-one`. Esto implica que su funcion principal no es la generacion libre de texto, sino la produccion de decisiones estructuradas: la model card indica que la salida es JSON "System One" con los campos `model`, `answers` y `usage`, y que las preguntas admiten los modos `choice`, `noul` y `score`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica documentada es la cuantizacion: el checkpoint se cuantizo desde los pesos bf16 en el commit `f0f69bfa` mediante cuantizacion affine de 4 bits con grupos de 64. La model card reporta una medicion de fidelidad en un Apple M5 Pro de 48 GB con macOS 26.5.2: a contexto 2.048, 21 campos de probabilidad difirieron como maximo 0,0329 respecto a las respuestas registradas de `drex-max-v1-Q8_0.gguf`, sin que ninguna eleccion cambiara; una vista MLX de los mismos bytes difirio como maximo 0,0356 en los mismos campos, tambien sin cambios de eleccion.

## Capacidades

- Produccion de decisiones estructuradas en JSON con campos `model`, `answers` y `usage`.
- Modos de pregunta `choice` (eleccion entre opciones), `noul` y `score` (puntuacion).
- Salida de campos de probabilidad asociados a las respuestas.
- Procesamiento exclusivamente de texto: las imagenes no estan incluidas en este fichero.
- Ejecucion en Apple silicon mediante Kapitsa (v0.2.25 o posterior) y MLX.
- Servidor HTTP local con endpoint `/v1/systemone` bajo Kapitsa.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; solo texto.

## Casos de uso

- Clasificacion y eleccion entre alternativas: usando el modo `choice`, el modelo devuelve la opcion seleccionada junto con probabilidades, adecuado para sistemas de enrutamiento o seleccion de respuestas candidatas en pipelines automatizados.
- Puntuacion de candidatos: con el modo `score`, permite ordenar respuestas, propuestas o variantes generadas por otros modelos, integrándose como componente de evaluacion en un sistema mayor.
- Decisiones locales en portatiles Apple: al caber en Macs con 24 GB o mas mediante Kapitsa o MLX, sirve para prototipado y pruebas de modelos de decision sin depender de GPU dedicada ni de la nube.
- Servicio local de decision via HTTP: el endpoint `/v1/systemone` de Kapitsa permite exponer el modelo como microservicio local para que otras aplicaciones consulten decisiones estructuradas.
- Investigacion en modelos de decision: el checkpoint cuantizado facilita experimentar con el paradigma "system one" y con el formato JSON de salida en entornos de investigacion, cubiertos por la licencia.
- Evaluacion comparativa de cuantizaciones: al existir version Q8_0 y esta affine Q4 con mediciones de divergencia documentadas, es util para estudiar el impacto de la cuantizacion en la estabilidad de las decisiones.
- Competiciones de investigacion: la licencia permite explicitamente el uso en competiciones de investigacion, incluso con premios, lo que habilita su uso en retos y benchmarks academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion reportada es de fidelidad de cuantizacion frente al checkpoint Q8_0:

| Medicion | Entorno | Contexto | Divergencia maxima | Cambios de eleccion |
|---|---|---|---|---|
| Affine Q4 vs Q8_0 GGUF | Apple M5 Pro, 48 GB, macOS 26.5.2 | 2.048 | 0,0329 en 21 campos de probabilidad | Ninguno |
| Vista MLX vs Q8_0 GGUF | Apple M5 Pro, 48 GB, macOS 26.5.2 | 2.048 | 0,0356 en los mismos campos | Ninguno |

## Requisitos de hardware

- VRAM/memoria unificada: la model card indica que el checkpoint funciona en Apple silicon con 24 GB de memoria o mas; el repositorio pesa 14,5 GB.
- GPU recomendadas: no se documentan GPU NVIDIA; el soporte documentado es Apple silicon mediante Kapitsa y MLX. Medicion realizada en Apple M5 Pro de 48 GB.
- Cabe en GPU de consumo: no hay datos para GPU de consumo tipo RTX 4090; si se confirma el soporte en Apple silicon de 24 GB o mas (Mac con memoria unificada).
- Opciones de despliegue: Kapitsa v0.2.25 o posterior (servidor con endpoint `/v1/systemone`) y MLX mediante `drex_max_mlx.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; de hecho, se indica que Q4_K_M de llama.cpp no esta en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Drex Max v1 affine Q4 (este) | 25,6 mil millones | 2.048 (medido) | safetensors 4-bit affine group-64 | Nace.AI Open RAIL-M (Modified) v1.1 | Solo texto; salida JSON de decision |
| Drex Max v1 (bf16, base) | 25,6 mil millones | no disponible | bf16 | Nace.AI Open RAIL-M (Modified) v1.1 | Modelo base sin cuantizar |
| Drex Max v1 Q8_0 GGUF | no disponible | no disponible | GGUF Q8_0 | Nace.AI Open RAIL-M (Modified) v1.1 | Referencia de fidelidad en las mediciones |

No se dispone de informacion sobre otros modelos de decision comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisiones estructuradas, no en generacion libre de texto; su uso como chatbot general no esta documentado.
- Solo texto: las imagenes no estan incluidas en este fichero.
- Contexto documentado de 2.048 tokens en las mediciones; el maximo real no se especifica.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; al producir probabilidades y elecciones, conviene validar las salidas en produccion.
- Licencia restrictiva: uso comercial solo por debajo de los umbrales de la licencia; el uso comercial mayor y el alojamiento de pago requieren licencia comercial (contacto: nischay@nace.ai).
- Dependencia de herramientas concretas: requiere Kapitsa v0.2.25+ o MLX; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- La fidelidad frente a Q8_0 se midio solo a contexto 2.048 y en un unico hardware; el comportamiento a contextos mayores no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-max-v1-affine-q4
- Modelo base: https://huggingface.co/nace-ai/drex-max-v1
- Checkpoint Q8_0 GGUF: https://huggingface.co/nace-ai/drex-max-v1-Q8_0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio de codigo: https://github.com/nace-ai/drex-decision-models
- Instrucciones de setup: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-max-v1#kapitsa
