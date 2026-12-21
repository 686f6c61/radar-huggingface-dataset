# mradermacher/Carangas-26B-i1-GGUF

## Resumen

Carangas-26B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Carangas-26B, generada por el usuario mradermacher mediante el sistema de cuantizacion con imatrix (importance matrix) de llama.cpp. El modelo base, publicado por Carangueijo-Labs, cuenta con 26.070.385.152 parametros (aproximadamente 26B) y esta orientado a uso conversacional, segun las etiquetas del repositorio.

Este repositorio no contiene pesos originales en safetensors, sino versiones cuantizadas en precision reducida (desde Q2 hasta Q6_K, pasando por familias IQ y Q) pensadas para ejecucion local en hardware con VRAM limitada mediante llama.cpp, Ollama o motores compatibles con GGUF. El tamano total del repositorio es de 82,9 GB, lo que refleja la suma de todas las variantes publicadas.

La relevancia de esta ficha radica en que permite evaluar rapidamente una familia de cuantizaciones de un modelo de 26B para despliegue en local, aunque la informacion disponible sobre el modelo base (arquitectura, entrenamiento, licencia y benchmarks) es muy limitada en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (aproximadamente 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL (small-IQ4_NL), IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Carangas-26B en los metadatos proporcionados. El repositorio indica que las cuantizaciones se han generado con el metodo de importance matrix (imatrix) de llama.cpp, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que el modelo original estaba en formato Hugging Face antes de la conversion a GGUF.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. Tampoco se especifica si se trata de un transformer denso o de una arquitectura MoE, aunque el recuento de parametros totales (26B) sin parametros activos declarados sugiere un modelo denso, sin que esto pueda confirmarse con la informacion disponible.

## Capacidades

- Generacion de texto y uso conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Ejecucion local en equipos de sobremesa: las variantes Q4_K_M y Q5_K_M permiten ejecutar un modelo de 26B en GPUs de consumo con 16-24 GB de VRAM, usando llama.cpp u Ollama como runtime, lo que facilita prototipado sin depender de la nube.
- Despliegue en servidores con VRAM limitada: las cuantizaciones IQ3_M o Q3_K_M reducen el peso a aproximadamente 10-12 GB, permitiendo servir el modelo en GPUs como RTX 3090 o A10 con margen para el contexto.
- Evaluacion comparativa de cuantizaciones: el repositorio publica mas de 20 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de las respuestas y en la latencia para elegir el punto de equilibrio adecuado.
- Chat conversacional autoalojado: la orientacion conversacional del modelo base y su empaquetado en GGUF lo hacen adecuado para asistentes de chat privados donde los datos no deben salir de la infraestructura propia.
- Integracion en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de APIs compatibles con OpenAI, facilitando su integracion en aplicaciones existentes.
- Inferencia en CPU con cuantizaciones agresivas: variantes como Q2_K o IQ1_S permiten ejecutar el modelo en CPU con RAM abundante, aunque con perdida de calidad, util para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Aproximadamente 9-11 GB para Q2_K/IQ2, 12-14 GB para Q3_K_M/IQ3_M, 16-18 GB para Q4_K_M, 19-21 GB para Q5_K_M y 22-24 GB para Q6_K, sin contar el espacio adicional para la ventana de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; A10G (24 GB) o L4 (24 GB) en entornos cloud; A100 (40/80 GB) o H100 para cuantizaciones altas con contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4_K_M o inferiores; en tarjetas de 16 GB solo con cuantizaciones Q3 o menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre el modelo base (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el repositorio se posiciona en la categoria de cuantizaciones GGUF de modelos de aproximadamente 26B, comparable en formato a otros repositorios de cuantizacion de mradermacher para modelos de tamano similar, pero sin datos de rendimiento que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-26B-i1-GGUF | 26B | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en los metadatos proporcionados, por lo que no puede confirmarse si se permite uso comercial; es imprescindible consultar el repositorio del modelo base (Carangueijo-Labs/Carangas-26B) antes de desplegarlo en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- Las cuantizaciones agresivas (Q2, IQ1, IQ2) degradan notablemente la calidad de generacion; se recomienda Q4_K_M o superior para uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser una cuantizacion de terceros (mradermacher) y no del autor original, la fidelidad respecto al modelo base depende del proceso de conversion e imatrix aplicado.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-26B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-26B
