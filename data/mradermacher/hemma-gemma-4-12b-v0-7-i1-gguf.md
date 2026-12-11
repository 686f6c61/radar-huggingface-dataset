# mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF

## Resumen

mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF es un conjunto de cuantizaciones GGUF generadas por mradermacher a partir del modelo base naiss-se/hemma-gemma-4-12b-v0.7. El modelo subyacente es un derivado de la familia Gemma de Google con aproximadamente 11.907 millones de parametros (unos 12B), orientado a uso conversacional. Esta publicacion no aporta pesos nuevos: su funcion es empaquetar el modelo original en formatos cuantizados listos para inferencia local con llama.cpp y herramientas compatibles.

El repositorio emplea cuantizacion con imatrix (importance matrix) y ofrece un abanico amplio de niveles de compresion, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y huella de memoria. El tamano total del repo es de 4,8 GB, coherente con un modelo de ~12B cuantizado a precisiones medias-bajas.

Es relevante para desarrolladores que quieran ejecutar un modelo conversacional de tamano medio en hardware de consumo, ya que los formatos GGUF con imatrix suelen preservar mejor la calidad en cuantizaciones agresivas que los GGUF clasicos. La informacion publica sobre el modelo base es escasa: no se detallan licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma; no confirmado en la informacion) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado, con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Por el nombre y el origen (Gemma 4) cabe esperar una arquitectura transformer decoder-only, pero este extremo no esta confirmado en los datos disponibles. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La aportacion tecnica de este repositorio es la cuantizacion: se han generado pesos GGUF de tipo "i1" (con importance matrix o imatrix), una tecnica que calcula la importancia de cada tensor sobre un corpus de calibracion y distribuye el error de cuantizacion de forma mas eficiente. Esto se traduce en una mejor conservacion de la calidad en niveles de compresion bajos (IQ1, IQ2, IQ3) en comparacion con cuantizaciones sin imatrix. El proceso se realizo con convert_type hf y quantize_version 2, segun los metadatos de la model card.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational", por lo que su uso previsto es el dialogo multi-turno.
- Razonamiento y generacion de texto general: capacidades heredadas del modelo base Gemma 4, aunque no se detallan en la informacion disponible.
- Codigo y matematicas: no confirmado en la documentacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Despliegue local: compatible con llama.cpp y el ecosistema GGUF, lo que permite inferencia en CPU y GPU.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo para mantener conversaciones multi-turno sin enviar datos a servicios externos, gracias a su formato GGUF y a su tamano manejable (~12B).
- Prototipado de chatbots en entornos con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs de 12-16 GB de VRAM, lo que facilita ciclos de desarrollo rapidos sin infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir empiricamente la degradacion de calidad frente a la huella de memoria en un caso real.
- Generacion de texto en pipelines offline: al ser un modelo conversacional de tamano medio, puede integrarse en herramientas de redaccion asistida o resumen que se ejecuten en local.
- Investigacion sobre cuantizacion con imatrix: util para estudiar el impacto de IQ1/IQ2/IQ3 frente a Q4/Q5 en tareas de dialogo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio, resulta adecuado para procesar texto sensible sin salir de la infraestructura del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun cuantizacion): IQ1_S/IQ2_XXS en torno a 4-5 GB; Q2_K/Q3_K_M en torno a 5-7 GB; Q4_K_M en torno a 7-8 GB; Q5_K_M en torno a 8-9 GB; Q6_K en torno a 10 GB. Estas cifras son estimaciones basadas en el numero de parametros y no proceden de la documentacion del autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas con contexto largo; A100/H100 para despliegues de produccion con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones medias (Q4_K_M) y en 12-16 GB para Q5/Q6 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.7 (este repo, GGUF) | ~11,9B | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 2 9B (referencia de familia) | 9B | 8K | Gemma Terms | safetensors, GGUF | Hugging Face |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5 14B Instruct | 14,7B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: los datos de contexto y licencia de este modelo no estan confirmados en la informacion disponible, y no se dispone de resultados de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base naiss-se/hemma-gemma-4-12b-v0.7 antes de usarlo en produccion.
- Informacion muy escasa: no hay datos sobre contexto, idiomas, dataset de entrenamiento ni evaluaciones, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; al derivar de Gemma, podria heredar sesgos del modelo original, pero no se confirma.
- Cuantizaciones agresivas (IQ1, IQ2, Q3): pueden degradar notablemente la coherencia y la calidad del dialogo; se recomienda Q4_K_M o superior para uso en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Sin garantias de soporte: el autor del repo es un cuantizador, no el desarrollador del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Perfil del autor: https://huggingface.co/mradermacher
