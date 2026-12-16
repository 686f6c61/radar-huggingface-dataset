# mradermacher/StreamDuo-4B-GGUF

## Resumen

StreamDuo-4B-GGUF es la version cuantizada en formato GGUF del modelo StreamDuo-4B, publicada por el usuario mradermacher a partir de los pesos originales del repositorio VCLab-PolyU/StreamDuo-4B. Se trata de una conversion estatica de pesos a GGUF destinada a la inferencia en CPU y GPU consumer mediante herramientas compatibles con llama.cpp, Ollama o similares.

El repositorio contiene unicamente los archivos cuantizados (el autor indica que son "static quants" del modelo base) y no incluye informacion adicional sobre arquitectura, datos de entrenamiento, licencia o idiomas. El tamano total del repositorio es de 1,3 GB, lo que resulta coherente con un modelo de aproximadamente 4.000 millones de parametros cuantizado en varios niveles de precision.

La relevancia de esta ficha radica en que permite localizar rapidamente los artefactos GGUF de StreamDuo-4B y conocer los niveles de cuantizacion disponibles, aunque la documentacion tecnica del modelo base no esta incluida en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 4.000 millones (segun el nombre del modelo, no verificado) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el repositorio base VCLab-PolyU/StreamDuo-4B, no confirmado) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. La model card de esta conversion unicamente indica que se trata de cuantizaciones estaticas de VCLab-PolyU/StreamDuo-4B, generadas con una herramienta de conversion cuyo encabezado de metadatos muestra `convert_type: hf` y `quantize_version: 2`, lo que sugiere que los pesos originales estaban en formato Hugging Face.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica si el modelo emplea una arquitectura transformer estandar, MoE o hibrida. Cualquier afirmacion al respecto seria especulativa y no se incluye.

## Capacidades

No disponible. La informacion proporcionada no describe las capacidades del modelo base ni de la conversion GGUF. No se puede confirmar si soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues o modos de razonamiento extendido. Se recomienda consultar la model card del repositorio original VCLab-PolyU/StreamDuo-4B para obtener esta informacion.

## Casos de uso

Dado que no se dispone de informacion sobre las capacidades del modelo, los casos de uso que se enumeran a continuacion son genericos para un modelo de aproximadamente 4.000 millones de parametros en formato GGUF y deben validarse contra la documentacion del modelo base:

- Inferencia local en equipos sin GPU dedicada: los archivos GGUF permiten ejecutar el modelo con llama.cpp en CPU, usando cuantizaciones como Q4_K_M o Q4_K_S para reducir el consumo de memoria a unos pocos gigabytes.
- Despliegue en portatiles con GPU consumer: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs con 6-8 GB de VRAM, lo que facilita prototipos y demos locales.
- Integracion en aplicaciones de escritorio: mediante Ollama o bindings de llama.cpp se puede incrustar el modelo en herramientas ofimaticas o asistentes locales sin dependencia de la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes (desde Q2_K hasta x-f16), lo que permite medir el impacto de la precision en calidad y velocidad para un mismo modelo.
- Servidores de bajo coste: en entornos con CPU y memoria limitada, las variantes Q3_K_M o IQ4_XS permiten servir el modelo con un consumo de RAM reducido.
- Filtrado y clasificacion de texto en pipelines locales: si el modelo base demuestra capacidades de clasificacion o generacion, las cuantizaciones Q4_K_M ofrecen un equilibrio razonable entre calidad y rendimiento para tareas de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de aproximadamente 4.000 millones de parametros, las cuantizaciones Q4_K_M suelen ocupar entre 2,5 y 3 GB de memoria, Q8_0 alrededor de 4,5 GB y x-f16 en torno a 8 GB. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Para las variantes Q4 y Q5 son habituales GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4070; para x-f16 se recomienda una GPU con al menos 8-10 GB de VRAM.
- Cabe en GPU consumer: previsiblemente si en cuantizaciones Q4_K_M y Q5_K_M, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se indica compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base VCLab-PolyU/StreamDuo-4B.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de generacion respecto a los pesos originales en fp16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la conversion no ha sido ampliamente validada por la comunidad.
- El recuento de parametros no esta verificado; el tamano de 4B procede unicamente del nombre del modelo.
- No se incluye informacion sobre el proceso de cuantizacion (herramienta, calibracion, parametros), mas alla de los metadatos basicos del encabezado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamDuo-4B-GGUF
- Modelo base: https://huggingface.co/VCLab-PolyU/StreamDuo-4B
