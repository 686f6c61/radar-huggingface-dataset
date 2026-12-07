# mradermacher/PrismSQL-35B-A3B-v2-GGUF

## Resumen

PrismSQL-35B-A3B-v2-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo PrismSQL-35B-A3B-v2, publicado por el usuario mradermacher. El modelo base, alojado en el repositorio flintglass/PrismSQL-35B-A3B-v2, esta orientado a tareas de generacion de SQL, tal y como sugiere el nombre "PrismSQL". La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token.

Este repositorio concreto no contiene el modelo original, sino las versiones cuantizadas estaticas generadas para facilitar su despliegue en hardware con recursos limitados. La informacion publica disponible es muy escasa: no se especifican licencia, idiomas soportados, pipeline ni resultados de benchmarks. El repositorio tiene un tamano de 1,5 GB, lo que resulta llamativamente pequeno para un modelo de 35B, y el dato de parametros reportado en safetensors (446.571.248, es decir, unos 447 millones) no concuerda con la nomenclatura del nombre, una discrepancia que conviene tener en cuenta.

La relevancia de este artefacto es practica: ofrece los mismos pesos del modelo base en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0 y f16), lo que permite elegir el equilibrio entre calidad y consumo de memoria segun el hardware disponible. Para cualquier evaluacion seria del modelo conviene remitirse al repositorio original del autor del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun nomenclatura "35B-A3B"; detalles no disponibles |
| Parametros totales | 35B segun nombre; 446.571.248 segun safetensors (dato discrepante) |
| Parametros activos | 3B segun nomenclatura "A3B"; confirmacion no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion. La unica indicacion estructural proviene del nombre del modelo, que apunta a una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos, un patron habitual en modelos orientados a eficiencia de inferencia. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas destacables.

El proceso aplicado en este repositorio es la cuantizacion estatica mediante herramientas de conversion a GGUF (los metadatos indican convert_type hf y quantize_version 2). Se generan variantes desde Q2_K hasta Q8_0 mas f16 e IQ4_XS, sin cuantizacion del proyector multimodal (skip_mmproj), lo que sugiere que el modelo base no incorpora vision o que esta no se ha preservado en la conversion.

## Capacidades

- Generacion de SQL: el nombre del modelo sugiere especializacion en consultas SQL, aunque no hay documentacion que lo confirme.
- Generacion de texto general: capacidad esperable de un modelo de lenguaje, sin confirmacion en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de consultas SQL en herramientas de analitica: si el modelo cumple su especializacion nominal, podria traducir preguntas en lenguaje natural a consultas SQL para integrarse en asistentes de BI; requiere validacion previa del modelo base.
- Despliegue en entornos con memoria limitada: las variantes Q4_K_M e IQ4_XS permiten ejecutar el modelo en equipos con menos VRAM que la version f16, usando llama.cpp u Ollama.
- Prototipado rapido en local: las cuantizaciones pequenas (Q2_K, Q3_K_S) permiten pruebas iniciales en portatiles o GPUs de gama media antes de escalar a produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, util para medir la degradacion de calidad segun el nivel de cuantizacion en tareas de generacion SQL.
- Pipelines de CI/CD para validacion de consultas: si el modelo funciona como generador de SQL, podria integrarse en pruebas automatizadas que verifiquen sintaxis y semantica de consultas.
- Investigacion sobre eficiencia de modelos MoE: la relacion 35B totales / 3B activos resulta interesante para estudiar el equilibrio entre capacidad y coste de inferencia, siempre que se confirme la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Una cuantizacion Q4_K_M de un modelo de 35B rondaria los 20-22 GB; la f16 requeriria aproximadamente 70 GB. No obstante, el tamano real del repo (1,5 GB) y el recuento de parametros en safetensors (447M) no concuerdan con estas estimaciones, por lo que las cifras deben tomarse como orientativas y no verificadas.
- GPU recomendadas: para f16, A100 80 GB o H100; para Q4_K_M, RTX 4090 (24 GB) o A6000 (48 GB); para Q2_K, GPUs de 8-12 GB.
- Cabe en GPU de consumo: probablemente si en RTX 3090/4090 con cuantizaciones Q3-Q4, sujeto a verificacion del tamano real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido; es imprescindible consultar el repositorio original flintglass/PrismSQL-35B-A3B-v2 antes de cualquier uso en produccion.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y el recuento de parametros en safetensors (447M); conviene verificar el modelo base antes de asumir capacidades o requisitos de hardware.
- El tamano del repositorio (1,5 GB) es inferior al esperado para un modelo de 35B en multiples cuantizaciones, lo que sugiere que el artefacto puede estar incompleto o que las cifras publicadas no son fiables.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en generacion SQL puede producir consultas sintacticamente validas pero semanticamente incorrectas.
- Sin informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validacion por parte de la comunidad.
- Al ser cuantizaciones, puede existir degradacion de calidad respecto al modelo original, especialmente en Q2_K y Q3_K_S.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismSQL-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
