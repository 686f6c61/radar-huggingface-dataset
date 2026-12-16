# jsaigou/Qwen3.6-35B-A3B-W4W5-GPTQ-radiance

## Resumen

Qwen3.6-35B-A3B-W4W5-GPTQ-radiance es una cuantización de terceros del modelo Qwen/Qwen3.6-35B-A3B, empaquetada en el formato `.rad` que consume el motor de inferencia Radiance sobre GPU AMD Strix Halo (gfx1151). No es un modelo nuevo ni un fine-tune: es el mismo modelo base, con pesos comprimidos y reorganizados para ejecutarse en hardware AMD integrado mediante un runtime específico.

El repositorio incluye dos contenedores del mismo modelo, cada uno destinado a una versión distinta del motor. La versión v1 usa tronco en FP8 por bloques y expertos enrutados cuantizados con GPTQ (gate/up a 4 bits, down a 5 bits), y requiere un fork no oficial de Radiance (etiqueta `strix-halo-r2`, basado en 1.17). La versión v2, actual, emplea tronco en IQ8R (int8 rotado), expertos enrutados a 4 bits mediante redondeo al más cercano (sin calibración) y caché KV en int8, y funciona sobre Radiance 2.x upstream con un parche pequeño incluido en `patches/`.

Su relevancia es acotada pero concreta: permite ejecutar un modelo MoE de 35B parámetros totales y unos 3B activos en un equipo con GPU AMD Strix Halo, un escenario donde las opciones habituales (GGUF/llama.cpp, vLLM) no cubren este formato o no aprovechan el hardware. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B, aproximadamente 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | v1: tronco FP8 por bloques, expertos GPTQ gate/up 4 bits y down 5 bits, KV FP8; v2: tronco IQ8R (int8 rotado), expertos 4 bits RTN, KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor Radiance); no compatible con transformers, GGUF ni llama.cpp |
| Tamano de los ficheros | v1: 22.564.196.352 bytes; v2: 21.203.038.208 bytes |
| Tamano del repositorio | 43,8 GB |
| Motor requerido | v1: fork no oficial de Radiance, etiqueta `strix-halo-r2` (basado en 1.17); v2: Radiance 2.x upstream en un commit fijado más el parche de `patches/` |
| Hardware objetivo | AMD Strix Halo, arquitectura gfx1151 |
| Libreria | radiance |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. Esta ficha no aporta información sobre la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, no a esta cuantización.

La contribución técnica de este repositorio está en la cuantización y el empaquetado, no en el entrenamiento. En v1, el tronco (atención, delta-net, experto compartido y cabeza de salida) se almacena en FP8 por bloques y los expertos enrutados se calibran con GPTQ, con precisión desigual entre proyecciones (4 bits en gate/up, 5 bits en down). En v2, el tronco pasa a IQ8R, un formato int8 con rotación que sustituye al FP8 por bloques en Radiance 2.x, y los expertos se cuantizan a 4 bits con redondeo al más cercano, sin calibración. La caché KV también cambia de FP8 a int8. La model card advierte explícitamente de que v2 no ha sido calibrado en los expertos, lo que implica una degradación potencialmente mayor que en v1, aunque el autor no publica mediciones comparativas en la información disponible.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.6-35B-A3B.
- Ejecución eficiente en hardware AMD Strix Halo (gfx1151) mediante el motor Radiance, con expertos enrutados cuantizados a 4-5 bits.
- Dos variantes de cuantización seleccionables según la versión del motor: v1 para el fork `strix-halo-r2`, v2 para Radiance 2.x upstream con parche.
- Caché KV cuantizada (FP8 en v1, int8 en v2) para reducir el consumo de memoria en contexto largo.
- Soporte de tool calling, agentes, modo thinking o capacidades multimodales: no disponible en la información proporcionada (depende del modelo base y no se documenta aquí).
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo: el caso de uso principal es ejecutar un MoE de 35B parámetros en un APU con memoria unificada, usando Radiance como motor y el contenedor `.rad` correspondiente a la versión instalada. Es el escenario para el que el autor construyó y probó estos ficheros.
- Prototipado de agentes en local sin GPU NVIDIA: al ser un MoE con unos 3B parámetros activos, el coste por token es bajo comparado con un modelo denso de 35B, lo que permite iterar en flujos de razonamiento multi-paso sobre hardware AMD.
- Evaluación de cuantizaciones en producción: comparar v1 (GPTQ calibrado, 5 bits en down) frente a v2 (RTN sin calibrar, 4 bits) sobre las mismas tareas permite medir el impacto real de la calibración y de la precisión en los expertos enrutados.
- Despliegue de asistentes de código en estaciones de trabajo AMD: el modelo base Qwen3.6-35B-A3B está orientado a generación de código y razonamiento; el contenedor permite servirlo en un equipo con gfx1151 sin depender de CUDA.
- Servicio de chat con contexto largo: la caché KV cuantizada (FP8 o int8) reduce la huella de memoria, lo que facilita mantener conversaciones multi-turno en un APU con memoria compartida.
- Integración en pipelines internos de inferencia: al requerir un motor y un commit concretos de Radiance, encaja en entornos donde el runtime está fijado por versión y se necesita un artefacto reproducible con SHA-256 documentado (v2 en `README-v2.md`, v1 en `CHANGELOG.md`).
- Banco de pruebas para formato `.rad`: útil para desarrolladores que quieran validar el soporte de IQ8R, GPTQ y caché KV int8 en Radiance antes de adoptarlo en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el listado de cambios entre versiones y lo que se ha medido y lo que no está en `CHANGELOG.md` y `README-v2.md`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: los contenedores ocupan 22,56 GB (v1) y 21,20 GB (v2) en disco; en ejecución hay que sumar la caché KV (FP8 en v1, int8 en v2) y los buffers del motor. El repositorio completo ocupa 43,8 GB.
- GPU objetivo: AMD Strix Halo, arquitectura gfx1151 (APU con memoria unificada). No se documenta soporte para otras GPU.
- GPU NVIDIA (A100, H100, RTX 4090): no compatible; el formato `.rad` no carga en transformers, GGUF ni llama.cpp según la propia model card.
- Despliegue: exclusivamente mediante el motor Radiance. v1 requiere el fork no oficial con etiqueta `strix-halo-r2` (basado en 1.17); v2 requiere Radiance 2.x upstream en un commit fijado más el parche de `patches/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-W4W5-GPTQ-radiance (v1/v2) | 35B totales, ~3B activos | no disponible | `.rad` (Radiance) | Apache 2.0 | AMD Strix Halo (gfx1151) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors (formato original) | Apache 2.0 | GPU con suficiente memoria; motor estándar |
| Cuantizaciones GGUF de Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama; CPU/GPU variadas |
| Cuantizaciones GPTQ/AWQ para transformers | 35B totales, ~3B activos | no disponible | safetensors cuantizado | Apache 2.0 | vLLM, TGI, transformers |

La diferencia clave frente a las alternativas es el formato y el motor: este repositorio no es intercambiable con GGUF ni con safetensors estándar, y está atado a Radiance y a gfx1151. A cambio, ofrece un artefacto listo para ejecutar el modelo base en hardware AMD Strix Halo. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: construido y probado por un tercero (jsaigou), no por el equipo de Qwen ni por el proyecto Radiance. La model card lo declara explícitamente.
- Formato cerrado al motor: los ficheros `.rad` no cargan en transformers, GGUF ni llama.cpp; cualquier cambio de runtime implica reconstruir la cuantización.
- Dependencia de versión: v1 solo funciona con el fork `strix-halo-r2` (1.17-based) y v2 solo con Radiance 2.x en un commit fijado más un parche. Un cambio de versión del motor puede invalidar el contenedor.
- v2 sin calibración: los expertos enrutados de v2 usan redondeo al más cercano a 4 bits, sin GPTQ; es esperable mayor pérdida de calidad que en v1, aunque el autor no publica mediciones en la información disponible.
- Sin datos de evaluación: no hay benchmarks publicados que permitan cuantificar la degradación frente al modelo base.
- Sesgos y alucinaciones: no documentados en esta ficha; dependen del modelo base Qwen3.6-35B-A3B y de la cuantización aplicada.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto efectiva tras la cuantización.
- Licencia: Apache 2.0, igual que el modelo base, lo que permite uso comercial; el repositorio incluye `LICENSE` y `NOTICE` con créditos. Sin garantía, uso bajo responsabilidad del usuario.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o de validación independiente.
- Huella en disco elevada: 43,8 GB para el repositorio completo, con dos contenedores de más de 21 GB cada uno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jsaigou/Qwen3.6-35B-A3B-W4W5-GPTQ-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Documentación v1: README-v1.md (en el repositorio)
- Documentación v2: README-v2.md (en el repositorio)
- Registro de cambios y SHA-256 de v1: CHANGELOG.md (en el repositorio)
- Parche para Radiance 2.x: directorio `patches/` (en el repositorio)
- Licencia: LICENSE (en el repositorio); créditos: NOTICE (en el repositorio)
