# mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF

## Resumen

Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF es una coleccion de cuantizaciones en formato GGUF, generadas con el metodo de cuantizacion ponderada mediante matriz de importancia (imatrix), del modelo base petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16. El paquete lo publica mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp.

El modelo subyacente parte de la familia Gemma 4 de Google en su variante de 31B, con un ajuste fino comunitario de tematica "Dark Gemistry" y una modificacion de tipo "heretic", orientada a reducir los rechazos del modelo (abliteracion de comportamiento) en un checkpoint en precision bf16. Con 32.106.631.740 parametros segun los metadatos del Hub, el checkpoint ofrece una alternativa de despliegue local de gama alta, pensada para entornos con memoria de GPU amplia o con cuantizaciones agresivas.

Su relevancia practica reside en que permite ejecutar un modelo de alrededor de 32B en hardware de consumo o servidores modestos eligiendo el nivel de cuantizacion adecuado, desde Q2_K/IQ1_M hasta Q6_K, con distintos compromisos de calidad y tamano. El repositorio ocupa 183,4 GB porque agrupa todas las variantes en un unico espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), familia Gemma 4; arquitectura exacta no disponible |
| Parametros totales | 32.106.631.740 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small-IQ4_NL), Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de un checkpoint bf16 en formato Hugging Face safetensors) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del checkpoint base. La informacion disponible indica que la cuantizacion se realizo con `convert_type: hf` y `quantize_version: 2`, es decir, a partir de un checkpoint en formato Hugging Face convertido a GGUF y cuantizado despues con pesos ponderados por matriz de importancia (imatrix, con el etiquetado `nicoboss`). Se incluye tambien el indicador `skip_mmproj: 1`, que sugiere que las cuantizaciones omiten el proyector multimodal del modelo original, si lo tuviera.

El modelo base se presenta como una variante "heretic" de Gemma-4-Dark-Gemistry-31B, lo que en la practica comunitaria implica un ajuste fino sobre Gemma 4 que reduce la tendencia del modelo a rechazar peticiones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO o similares.

## Capacidades

- Generacion de texto conversacional en un modelo de aproximadamente 32B parametros.
- El repositorio esta etiquetado como `conversational`, lo que indica un uso previsto de chat multi-turno.
- Se ha generado un conjunto amplio de niveles de cuantizacion (de IQ1_M a Q6_K), lo que permite ajustar el equilibrio entre fidelidad y memoria.
- Capacidades especificas de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles; el flag `skip_mmproj` sugiere que la parte multimodal, si existe en el modelo original, no se incluye en estas cuantizaciones.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer de gama alta: usar una variante Q4_K_M o Q5_K_M para ejecutar un modelo de 32B en una RTX 4090 de 24 GB o en una RTX 5090, sacrificando algo de fidelidad frente a bf16.
- Prototipado de chatbots conversacionales autoalojados: el etiquetado `conversational` y la disponibilidad de GGUF facilitan servirlo con llama.cpp u Ollama sin depender de infraestructura en la nube.
- Evaluacion de comportamiento "sin rechazos": util para investigar la calibracion de seguridad y los modos de fallo de checkpoints heretic frente a las versiones alineadas de Gemma 4.
- Experimentacion academica con cuantizacion: la disponibilidad de 24 variantes (desde IQ1_M hasta Q6_K) permite estudiar la degradacion de calidad por nivel de cuantizacion en un mismo modelo.
- Ejecucion en servidores con VRAM limitada: variantes IQ2/IQ3 permiten cargar el modelo en GPUs de 12-16 GB, útil para pruebas de concepto o entornos con requisitos de latencia laxos.
- Pipelines de generacion de texto en lote: la compatibilidad con `endpoints_compatible` permite exponer el modelo через una API compatible con OpenAI y consumirlo desde aplicaciones existentes.
- Fine-tuning posterior o destilacion: aunque este repo contiene GGUF, la referencia al checkpoint bf16 del autor original permite partir de pesos no cuantizados para adaptaciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (orientativa, segun tamano de 32,1B parametros y nivel de cuantizacion):
  - bf16 (16 bits): aproximadamente 64 GB de pesos, mas overhead de contexto y KV cache.
  - Q6_K (~6,6 bits): aproximadamente 27-30 GB.
  - Q5_K_M (~5,7 bits): aproximadamente 23-25 GB.
  - Q4_K_M (~4,8 bits): aproximadamente 19-21 GB.
  - IQ3_M / Q3_K_M (~3,5-4 bits): aproximadamente 14-17 GB.
  - IQ2_M / Q2_K (~2,5-3 bits): aproximadamente 10-13 GB, con perdida de calidad notable.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16 y contextos largos; A6000 48 GB o L40S 48 GB para Q6_K; RTX 4090 24 GB o RTX 5090 32 GB para Q4_K_M o Q5_K_M.
- Cabe en GPU consumer: si, con variantes Q4_K_M o inferiores en tarjetas de 24 GB; con IQ3/IQ2 en tarjetas de 12-16 GB; en GPUs de 8 GB no es viable con calidad util.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, TGI (soporte GGUF limitado), vLLM (requiere cargar pesos en safetensors; no aplica directamente a este repo), servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion elegida, la longitud de contexto y la GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparativa se limita a caracteristicas estructurales disponibles.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-Dark-Gemistry-31B-heretic (bd16) | 32,1B | no disponible | safetensors (bf16) | no disponible | Checkpoint base del que derivan estas cuantizaciones; petra312 |
| Gemma-4-Dark-Gemistry-31B-heretic (i1-GGUF) | 32,1B | no disponible | GGUF (IQ1_M-Q6_K) | no disponible | Este repositorio; cuantizaciones ponderadas con imatrix; mradermacher |
| Gemma 4 31B oficial (referencia) | aproximadamente 31B | no disponible | safetensors | terms de Google Gemma | Modelo original de Google; licencia y especificaciones exactas no disponibles |
| Otros GGUF de 32B (por ejemplo, familias Qwen o Llama de tamano similar) | 30-33B | variable | GGUF | variable | No se dispone de datos suficientes para una comparacion cuantitativa |

## Limitaciones y advertencias

- Licencia desconocida: la informacion proporcionada no declara licencia; antes de usar en produccion conviene verificar la licencia del checkpoint base (Gemma 4 y el fine-tune de petra312) y sus restricciones de uso comercial.
- El ajuste "heretic" reduce los rechazos del modelo, lo que puede incrementar el riesgo de generar contenido inapropiado o de incumplir politicas de seguridad en entornos de produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de ~32B, puede inventar hechos; no hay evaluaciones publicadas que documenten su fiabilidad factual.
- Las cuantizaciones IQ1_M, IQ2_XXS y Q2_K degradan significativamente la calidad y pueden producir salidas inestables o incoherentes; no se recomiendan para uso serio.
- No se incluye el proyector multimodal (`skip_mmproj: 1`), por lo que la capacidad de vision del modelo original, si existe, no estara disponible en estas cuantizaciones.
- No hay informacion sobre idiomas soportados ni sobre la longitud de contexto efectiva; es arriesgado asumir ventanas largas sin verificar el modelo base.
- El repositorio ocupa 183,4 GB; es necesario descargar solo el archivo GGUF deseado, no el repo completo.
- No se dispone de pipeline ni de ejemplos de uso en la model card; la integracion requiere consultar la documentacion de llama.cpp u Ollama.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Gemma-4-Dark-Gemistry-31B-heretic-bf16-i1-GGUF
- Modelo base: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16
