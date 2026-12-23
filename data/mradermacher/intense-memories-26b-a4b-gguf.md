# mradermacher/Intense-Memories-26B-A4B-GGUF

## Resumen

Intense-Memories-26B-A4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Intense-Memories-26B-A4B, publicada por el usuario mradermacher. El modelo base, alojado en el repositorio Sorihon/Intense-Memories-26B-A4B, es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun se deduce de la nomenclatura "26B-A4B" y de los metadatos del Hub (25.971.339.550 parametros).

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas listas para usar en entornos con recursos limitados: al activar solo una fraccion de los parametros por token, el modelo puede ejecutarse en GPUs de consumo con cuantizaciones de 4 bits o inferiores, manteniendo un coste computacional por token mucho menor que el de un modelo denso de 26B.

El repositorio ocupa 15,9 GB e incluye 13 variantes de cuantizacion que abarcan desde Q2_K hasta Q8_0, pasando por x-f16 e IQ4_XS, lo que permite elegir el equilibrio entre calidad y huella de memoria. No se dispone de informacion sobre el pipeline, la licencia, los idiomas soportados ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun nomenclatura del modelo |
| Parametros totales | 25.971.339.550 (aprox. 26B) |
| Parametros activos | Aprox. 4B (segun sufijo "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de tipo Mixture of Experts con aproximadamente 26.000 millones de parametros totales y alrededor de 4.000 millones activos por token. Esta configuracion reduce el coste de inferencia frente a un modelo denso del mismo tamano, ya que solo se ejecuta una parte de la red por cada token generado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas. La model card del repositorio GGUF unicamente indica que se trata de cuantizaciones estaticas del modelo Sorihon/Intense-Memories-26B-A4B, generadas con un proceso de conversion desde formato Hugging Face (convert_type: hf) y quantize_version: 2.

## Capacidades

- Generacion de texto autoregresiva en el modelo base.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de este tipo, aunque no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPUs de consumo: gracias a las cuantizaciones Q4_K_M y Q3_K_M, el modelo puede cargarse en tarjetas con 16-24 GB de VRAM, permitiendo ejecutar un modelo de 26B totales en equipos de sobremesa con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales: la variante IQ4_XS o Q4_K_S ofrece un equilibrio razonable entre calidad y memoria para desplegar chatbots locales en entornos de desarrollo sin acceso a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 13 variantes, lo que facilita medir la degradacion de calidad entre Q2_K y Q8_0 en tareas concretas de generacion de texto.
- Despliegue en servidores con VRAM limitada: al activar solo unos 4B parametros por token, el modelo puede servir peticiones concurrentes con menor presion de memoria que un denso de 26B, usando vLLM o llama.cpp con backend GGUF.
- Generacion de codigo en pipelines internos: si el modelo base mantiene capacidades de codigo, las cuantizaciones Q5_K_M o Q6_K permiten integrarlo en herramientas de autocompletado o revision local sin enviar datos a servicios externos.
- Experimentacion academica con MoE cuantizados: el repositorio sirve como material para estudiar el impacto de la cuantizacion en modelos MoE de ~26B con ~4B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - x-f16: aproximadamente 52 GB.
  - Q8_0: aproximadamente 28 GB.
  - Q6_K: aproximadamente 21-22 GB.
  - Q5_K_M: aproximadamente 18-19 GB.
  - Q4_K_M: aproximadamente 15-16 GB.
  - Q3_K_M: aproximadamente 12-13 GB.
  - Q2_K: aproximadamente 9-10 GB.
  - IQ4_XS: aproximadamente 14-15 GB.
- GPU recomendadas: A100 40/80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M e IQ4_XS; RTX 3090 (24 GB) para las mismas variantes; GPUs de 12-16 GB para Q3_K_M y Q2_K con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con Q4_K_M o inferiores, y en GPUs de 12 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM con backend GGUF en versiones que lo soporten.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Intense-Memories-26B-A4B-GGUF | ~26B | ~4B | no disponible | no disponible | GGUF |
| Modelos MoE de ~26B-A4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion proporcionada; antes de un uso comercial es necesario consultar el repositorio del modelo base (Sorihon/Intense-Memories-26B-A4B).
- No se documentan los idiomas soportados; el rendimiento en castellano no puede garantizarse.
- No se dispone de datos de entrenamiento, alineacion ni evaluaciones de sesgo, por lo que el riesgo de alucinacion y los sesgos conocidos son desconocidos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable en modelos MoE; se recomienda Q4_K_M o superior para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Al ser una cuantizacion de terceros (mradermacher) y no del autor original, no hay garantia de que el proceso de conversion preserve todas las capacidades del modelo base.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta sin verificarla en el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Intense-Memories-26B-A4B
