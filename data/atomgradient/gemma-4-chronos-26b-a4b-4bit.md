# AtomGradient/Gemma-4-Chronos-26B-A4B-4bit

## Resumen

Gemma-4-Chronos-26B-A4B-4bit es un paquete de modelo de lenguaje cuantizado a 4 bits publicado por AtomGradient, presentado como un "lockless llm model package" y puente continuo de manifold de roles de 256 dimensiones ("signed 256d continuous role-manifold bridge") para el runtime Chronos v0.7.0. El nombre sugiere una variante de la familia Gemma 4 con 26 000 millones de parametros totales y 4 000 millones activos (esquema MoE), aunque la model card no detalla la arquitectura ni confirma esos datos.

El modelo se orienta a despliegue on-device y aprendizaje continuo ("continual-learning"), con enrutamiento automatico en menos de 2 ms sobre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, y arbitraje Tier-2 sin texto ("VSP1") junto con un mecanismo de relay Path B. La publicacion es muy reciente (diciembre de 2026), con 37 descargas y 0 likes, y el repositorio ocupa 14,3 GB en formato safetensors.

Es relevante porque propone un empaquetado especifico para inferencia local con cuantizacion de 4 bits y un runtime propio (Chronos), pero la informacion publica disponible es muy escasa: no hay ficha tecnica detallada, ni benchmarks, ni descripcion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere Gemma 4 con posible esquema MoE, sin confirmar) |
| Parametros totales | 26B segun el nombre del modelo (no verificado en la model card) |
| Parametros activos | 4B segun el nombre del modelo (no verificado; no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 14,3 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. El nombre "Gemma-4-Chronos-26B-A4B-4bit" indica que se trata de una variante cuantizada a 4 bits de un modelo denominado Gemma-4 con 26B de parametros totales y 4B activos, pero no se aporta confirmacion tecnica de si emplea mezcla de expertos, atencion estandar u otra variante.

El unico detalle tecnico explicito es el componente Chronos v0.7.0: un runtime con enrutamiento automatico `AUTO` en menos de 2 ms sobre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, arbitraje Tier-2 sin texto mediante `VSP1` y relay Path B. Tambien se menciona un "signed 256d continuous role-manifold bridge", sin especificar su funcion ni su implementacion. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto e inferencia de lenguaje general (segun la etiqueta `llm`).
- Despliegue on-device con enrutamiento automatico entre backends (Apple Metal, CUDA, OpenVINO, Vulkan, CPU SIMD).
- Aprendizaje continuo ("continual-learning") segun las etiquetas del repositorio, sin detalle de mecanismo.
- Arbitraje Tier-2 sin texto (`VSP1`) y relay Path B, funcionalidades propias del runtime Chronos.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles y estaciones de trabajo: el paquete de 14,3 GB en 4 bits y el runtime Chronos con backend CPU SIMD y Apple Metal permiten ejecutar el modelo sin GPU dedicada de datacenter, aunque no se publican requisitos minimos.
- Despliegue en dispositivos Apple Silicon: el soporte explicito de Apple Metal con enrutamiento `AUTO` en menos de 2 ms sugiere uso en Mac con chip M-series para asistentes locales.
- Integracion en pipelines con CUDA: el soporte de CUDA y Vulkan permite servir el modelo en GPUs NVIDIA o en entornos graficos multiplataforma mediante el runtime Chronos.
- Escenarios de aprendizaje continuo: la etiqueta `continual-learning` apunta a casos donde el modelo se adapta con datos nuevos en local, aunque no se documenta el procedimiento.
- Experimentacion con arbitraje sin texto (`VSP1`): util para investigacion sobre enrutamiento de roles o agentes que no dependen de texto intermedio.
- Evaluacion comparativa de cuantizacion 4-bit: el repositorio sirve como referencia para medir el impacto de la cuantizacion a 4 bits frente al modelo base, si se dispone de el.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 14,3 GB en safetensors a 4 bits, lo que da una referencia aproximada del espacio de pesos, pero no se confirma el pico de memoria en ejecucion.
- GPU recomendadas: no disponible. El runtime Chronos declara soporte de Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (14,3 GB) seria necesario al menos una GPU con 16 GB o mas de VRAM, pero es una estimacion no oficial.
- Opciones de despliegue: el autor indica `chronos-learn==0.7.0` y `chronos-infer==0.7.0` como runtime. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indica que el enrutamiento `AUTO` de Chronos es inferior a 2 ms.

## Comparativa con modelos similares

No disponible. La informacion publicada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa fiable. Por nombre y tamano podria situarse junto a modelos de la familia Gemma o variantes MoE de ~26B con ~4B activos, pero no hay datos verificables en la model card.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta arquitectura, contexto, idiomas, dataset ni proceso de entrenamiento.
- El nombre del modelo sugiere 26B totales y 4B activos, pero no se confirma que sea un modelo MoE ni que esos parametros correspondan al modelo base.
- No hay benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- Requiere un runtime propietario o especifico (Chronos v0.7.0) con dependencias `chronos-learn` y `chronos-infer`; no se documenta compatibilidad con ecosistemas estandar como transformers, vLLM o llama.cpp.
- El repositorio tiene muy poca traccion (37 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validacion comunitaria.
- Licencia Apache-2.0 declarada, pero el autor remite a `NOTICE.md` y `LICENSE-weights.txt` para atribucion y licencia de los pesos originales; conviene revisarlos antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion publicada.
- El "signed 256d continuous role-manifold bridge" y el arbitraje `VSP1` no estan documentados tecnicamente, lo que dificulta evaluar su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit
- NOTICE.md (referenciado en la model card): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit/blob/main/NOTICE.md
- LICENSE-weights.txt (referenciado en la model card): https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-4bit/blob/main/LICENSE-weights.txt
