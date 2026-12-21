# mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated. Por el nombre se infiere que se trata de una variante "abliterated" (con las capas de rechazo suprimidas) de un modelo Qwen de cuarta generacion con arquitectura MoE de 35B de parametros totales y aproximadamente 3B activos por token. El repositorio contiene unicamente los pesos cuantizados en formato GGUF, pensados para su uso con llama.cpp y derivados.

La relevancia de esta publicacion es practica: ofrece versiones cuantizadas de un modelo MoE grande (el repo ocupa 89,3 GB) en un amplio rango de precisiones, desde IQ1_S hasta Q6_K, ademas de Q4_0 y Q4_1. Las cuantizaciones i1 (weighted/imatrix) suelen preservar mejor la calidad en bits bajos que las cuantizaciones estandar, lo que permite desplegar el modelo en hardware mas modesto.

No se dispone de model card detallada ni de informacion sobre entrenamiento, licencia o idiomas; los datos disponibles se limitan a metadatos del Hub y a la lista de cuantizaciones incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B; detalles no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos Hub) |
| Parametros activos | Aproximadamente 3B (inferido del nombre "A3B"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mixture of Experts con 35B de parametros totales y aproximadamente 3B activos por token, aunque no se proporcionan detalles sobre numero de expertos, dimensiones de capas, atencion o mecanismos de enrutamiento. El sufijo "abliterated" hace referencia a una tecnica de edicion de pesos que suprime las direcciones de activacion asociadas al rechazo, lo que modifica el comportamiento del modelo respecto al original.

Las cuantizaciones se han generado con el metodo i1 (weighted/imatrix) de llama.cpp, que utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar bits de forma no uniforme entre tensores. No hay informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Razonamiento y generacion de codigo: no confirmado por la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Al ser una variante abliterated, previsiblemente presenta una tasa reducida de rechazos ante solicitudes que el modelo original rechazaria; no hay evaluaciones publicadas que lo confirmen.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones IQ4_XS o Q4_K_M permiten ejecutar un modelo MoE de 35B totales en GPUs consumer con 24 GB de VRAM, aprovechando que solo se activan aproximadamente 3B parametros por token.
- Despliegue en servidores con llama.cpp: el formato GGUF es directamente compatible con llama.cpp, llama-server y Ollama, lo que facilita la integracion en entornos sin soporte nativo para safetensors.
- Experimentacion con modelos sin filtros de rechazo: la variante abliterated es adecuada para investigacion sobre comportamiento, seguridad y alineacion en entornos controlados.
- Chat conversacional de proposito general: el tag "conversational" sugiere uso en dialogos multi-turno, aunque no se especifica la longitud de contexto soportada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantizacion, lo que permite estudiar el impacto de la precision en la calidad de salida sobre un mismo modelo base.
- Prototipado de aplicaciones con API compatible con OpenAI: el tag "endpoints_compatible" indica que puede servirse a traves de endpoints compatibles con el formato de OpenAI.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado en GGUF; seria necesario partir del modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y tamano del repo de 89,3 GB en total):
  - IQ1_S / IQ2_XXS: aproximadamente 10-14 GB.
  - Q3_K_M / IQ3_M: aproximadamente 17-20 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 21-25 GB.
  - Q5_K_M: aproximadamente 26-30 GB.
  - Q6_K: aproximadamente 30-35 GB.
  - Las estimaciones son orientativas; no se proporcionan cifras oficiales.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100 40/80 GB o H100 para Q5/Q6 y contextos largos.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No es compatible con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3B activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF | 56,4B totales (aprox. 3B activos) | No disponible | No disponible | GGUF | Hugging Face |
| Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated | No disponible | No disponible | No disponible | safetensors (presumible) | Hugging Face |
| Modelos Qwen MoE de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado; no es adecuada para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no evaluado; los modelos cuantizados en bits bajos (IQ1, IQ2) degradan notablemente la calidad y aumentan la incoherencia.
- Las cuantizaciones IQ1_S e IQ2_XXS pueden producir salidas degeneradas; se recomienda Q4_K_M o superior para uso en produccion.
- No se especifica la licencia del modelo base ni de las cuantizaciones; antes de un uso comercial es imprescindible verificar la licencia del modelo original Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated y de la familia Qwen subyacente.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; el comportamiento multilingue no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de la calidad de las cuantizaciones.
- El modelo base no ha sido publicado por el equipo de Qwen; se trata de un derivado de terceros sin garantias de fidelidad respecto al original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Catalyst-Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
