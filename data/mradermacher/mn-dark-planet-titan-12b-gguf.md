# mradermacher/MN-Dark-Planet-TITAN-12B-GGUF

## Resumen

MN-Dark-Planet-TITAN-12B-GGUF es la version cuantizada en formato GGUF del modelo DavidAU/MN-Dark-Planet-TITAN-12B, un modelo de lenguaje de aproximadamente 12.250 millones de parametros creado mediante tecnicas de fusion de modelos (mergekit). La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF para su uso con llama.cpp y herramientas derivadas.

El modelo original es un merge de modelos de la familia Mistral/Mistral-Nemo (por su tamano de 12B y su origen en DavidAU), orientado a generacion de texto en ingles. Esta version cuantizada distribuye el modelo en 14 variantes de cuantizacion que van desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), lo que permite ejecutarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Su relevancia radica en que ofrece una alternativa cuantizada y lista para desplegar en local de un modelo fusionado de 12B, con licencia no especificada en los metadatos y disponible unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fusionado con mergekit; arquitectura base no detallada) |
| Parametros totales | 12.247.782.400 (12,25B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base DavidAU/MN-Dark-Planet-TITAN-12B es el resultado de un proceso de fusion (merge) realizado con mergekit, una herramienta que combina los pesos de varios modelos preentrenados o ajustados para obtener un modelo resultante con caracteristicas hibridas. No se dispone de informacion detallada sobre la arquitectura interna concreta (numero de capas, dimensiones de atencion, tipo de atencion, etc.) ni sobre los datos de entrenamiento originales, el numero de tokens utilizados o si hubo fases de RLHF o DPO.

La version GGUF aqui descrita es una cuantizacion estatica (static quants) realizada por mradermacher a partir del modelo base. El autor indica que existe tambien una version con cuantizaciones ponderadas/imatrix (i1-GGUF) disponible en un repositorio separado. No se documentan innovaciones tecnicas especificas del modelo mas alla del propio proceso de fusion.

## Capacidades

- Generacion de texto en ingles.
- Modelo de proposito general derivado de una fusion de modelos de 12B, sin capacidades especializadas documentadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de texto en local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando las cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB), lo que permite experimentar con un modelo de 12B sin depender de la nube.
- Prototipado de aplicaciones de chat en ingles: gracias a su tamano moderado y a las multiples cuantizaciones, es adecuado para probar pipelines de generacion de texto con llama.cpp u Ollama antes de pasar a modelos mayores.
- Experimentacion con modelos fusionados: investigadores interesados en el efecto de las tecnicas de merge pueden evaluar esta version cuantizada para comparar su comportamiento frente a los modelos originales que componen la fusion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (4,9 GB) e IQ3_XS (5,4 GB) permiten ejecutar el modelo en equipos con 6-8 GB de VRAM o incluso en CPU, aunque con perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 variantes que permiten medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Fines educativos y de investigacion: util para estudiar el comportamiento de modelos fusionados de 12B y el efecto de las tecnicas de cuantizacion GGUF en un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 5 GB para Q2_K, 7-8 GB para Q4_K_M, 9-10 GB para Q5_K_M, 10-11 GB para Q6_K y 13-14 GB para Q8_0 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 para despliegues de mayor concurrencia o precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4, y en 12 GB o mas para Q5-Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no verificado para este merge).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MN-Dark-Planet-TITAN-12B-GGUF | 12,25B | no disponible | no disponible | GGUF | Merge cuantizado, solo ingles |
| Mistral-Nemo-12B | 12,2B | 128K | Apache 2.0 | safetensors, GGUF | Modelo base de referencia de 12B, multilingue |
| Gemma-2-9B | 9,2B | 8K | Gemma Terms | safetensors, GGUF | Modelo de Google, multilingue |
| Qwen2.5-14B | 14,7B | 128K | Apache 2.0 | safetensors, GGUF | Mayor tamano, multilingue, buen rendimiento en codigo |

No se dispone de datos de rendimiento comparativo del modelo fusionado frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si se permite uso comercial.
- Solo ingles: el modelo no esta entrenado ni documentado para otros idiomas.
- Modelo fusionado sin documentacion de entrenamiento: al ser un merge, no hay garantia de calidad uniforme ni de comportamiento predecible en tareas especificas.
- Riesgo de alucinacion: como todo modelo de lenguaje de 12B sin ajuste documentado, puede generar contenido incorrecto o inventado.
- Longitud de contexto no documentada: no se puede asumir una ventana de contexto amplia sin verificacion.
- Calidad variable segun cuantizacion: las variantes Q2_K y Q3 pierden calidad de forma notable; se recomienda Q4_K_M o superior para uso real.
- Repositorio de 101,3 GB: el espacio en disco necesario para descargar todas las variantes es elevado; conviene descargar solo la cuantizacion deseada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MN-Dark-Planet-TITAN-12B-GGUF
- Modelo base: https://huggingface.co/DavidAU/MN-Dark-Planet-TITAN-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MN-Dark-Planet-TITAN-12B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#MN-Dark-Planet-TITAN-12B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
