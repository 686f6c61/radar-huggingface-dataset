# mradermacher/Qwen4-35B-A3B-i1-GGUF

## Resumen

Qwen4-35B-A3B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario mradermacher. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. Esta publicacion concreta no contiene los pesos originales, sino conversiones a distintos niveles de cuantizacion para su uso con llama.cpp y herramientas compatibles.

El repositorio se creo el 4 de diciembre de 2026 y en el momento de la consulta no registra descargas ni likes. El tamano del repo es de 0,4 GB, lo que resulta llamativamente bajo para un modelo de 35B incluso en cuantizaciones agresivas, y apunta a que la publicacion esta incompleta o a que solo se han subido algunos ficheros. El dato de parametros totales reportado por la plataforma (97.310.637) no concuerda con los 35B que indica el nombre del modelo, por lo que debe tratarse con cautela.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion GGUF de un modelo MoE de gran tamano pensada para inferencia local; por otro, advierte de las inconsistencias de metadatos detectadas, algo critico para quien pretenda desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; inferido del nombre A3B |
| Parametros totales | 35B segun el nombre del modelo; 97.310.637 segun metadatos de la plataforma (dato inconsistente) |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, por la nomenclatura empleada por el equipo Qwen, un transformer con capas de mezcla de expertos en las que se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. Este diseno permite obtener la calidad de un modelo grande con un coste computacional por token cercano al de un modelo de 3B, lo que lo hace atractivo para inferencia local y despliegues con VRAM limitada.

Las cuantizaciones publicadas por mradermacher emplean el metodo i1, que combina cuantizacion por bloques con una matriz de importancia (imatrix) calculada a partir de un corpus de calibracion. La model card indica explicitamente el uso de quants ponderados con imatrix y una version de cuantizacion 2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO, ya que la model card del repositorio solo contiene metadatos de la conversion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y modo thinking, si el modelo base lo incorpora (no confirmado en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas; los idiomas no estan listados en los metadatos.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Vision o audio: no disponible.
- Ejecucion local via llama.cpp y ecosistema GGUF (Ollama, LM Studio, koboldcpp).

## Casos de uso

- Inferencia local en estaciones de trabajo: al ser un MoE con unos 3B parametros activos, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, manteniendo un throughput alto por token generado.
- Despliegue en portatiles con GPU dedicada: las cuantizaciones Q2_K o IQ3 podrian caber en 8-12 GB de VRAM, a costa de una perdida notable de calidad; util para prototipado y pruebas offline.
- Servicios de generacion de texto en edge: el bajo numero de parametros activos reduce la latencia, adecuado para asistentes embebidos donde no se puede recurrir a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece una bateria amplia de niveles (desde IQ1_S hasta Q6_K), lo que permite medir la degradacion de calidad frente al modelo original en tareas concretas.
- Fine-tuning ligero sobre el modelo base y posterior cuantizacion: el formato GGUF y el ecosistema llama.cpp facilitan el ciclo de adaptacion y despliegue.
- Investigacion sobre eficiencia de MoE: util para estudiar como afecta la cuantizacion a la seleccion de expertos y a la calidad final en modelos con activacion dispersa.
- Integracion en pipelines de agentes locales: si el modelo base soporta tool calling, la version GGUF puede usarse con frameworks como LangChain o LlamaIndex en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 35B totales, 3B activos):
  - Q2_K / IQ2: aproximadamente 12-14 GB.
  - Q4_K_M: aproximadamente 20-22 GB.
  - Q5_K_M: aproximadamente 24-26 GB.
  - Q6_K: aproximadamente 28-30 GB.
  - IQ1_S / IQ1_M: aproximadamente 8-10 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; A100 40 GB o H100 para cuantizaciones altas y mayor contexto; GPUs de 12 GB (RTX 3060, RTX 4070) para Q2/IQ2.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y 4070 Ti Super para cuantizaciones medias; en 8-12 GB solo cuantizaciones muy agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion elegida. El bajo numero de parametros activos sugiere throughput superior al de un modelo denso de 35B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | safetensors |
| Qwen4-35B-A3B-i1-GGUF (este repo) | 35B (metadatos inconsistentes) | ~3B | no disponible | no disponible | GGUF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32k | MIT | safetensors, GGUF |

La comparativa con Mixtral y DeepSeek-V2-Lite es orientativa: no se dispone de datos de rendimiento del modelo Qwen4 en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Metadatos inconsistentes: el numero de parametros reportado por la plataforma (97 millones) no concuerda con el nombre del modelo (35B). Verificar antes de usar.
- Repositorio practicamente vacio en cuanto a descargas y likes, creado y actualizado con apenas segundos de diferencia: indica publicacion reciente o posiblemente incompleta.
- Tamano del repo de 0,4 GB, insuficiente para albergar cuantizaciones de un modelo de 35B; es probable que falten ficheros o que la publicacion sea parcial.
- Licencia no disponible: no se puede confirmar el uso comercial. Consultar la licencia del modelo base Qwen4-35B-A3B antes de desplegar.
- Idiomas no declarados: riesgo de comportamiento degradado en castellano u otros idiomas no confirmados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las cuantizaciones agresivas (IQ1, IQ2, Q2) incrementan la perdida de calidad y la tasa de errores.
- Las cuantizaciones de baja precision pueden alterar el enrutamiento de expertos y degradar tareas de razonamiento o codigo.
- No hay benchmarks publicados para esta version cuantizada; el rendimiento real es desconocido.
- La fecha de creacion (diciembre de 2026) es futura respecto a la mayoria de referencias del ecosistema; verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/mradermacher
