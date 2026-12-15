# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo MiniCPM5-15B-A2.5B, una arquitectura de mezcla de expertos (MoE) de 15.000 millones de parametros totales con aproximadamente 2.500 millones de parametros activos por token. El modelo base fue publicado por el usuario master-is-six, y esta ficha corresponde a la version cuantizada en GGUF realizada por mradermacher, orientada a inferencia local y despliegue en hardware de consumo.

La relevancia de esta variante reside en su enfoque "zero-refusal": mediante tecnicas de abliteration se eliminan las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a practicamente cualquier prompt sin filtros de seguridad. Esto lo hace interesante para investigacion sobre alineacion, red-teaming y aplicaciones donde los filtros estandar resultan restrictivos, aunque implica riesgos importantes en produccion.

Al tratarse de una cuantizacion GGUF de un modelo MoE de 15B, ofrece un equilibrio poco habitual entre calidad y requisitos de memoria: con cuantizaciones Q4_K_M (9,2 GB) o Q2_K (5,7 GB) puede ejecutarse en GPUs de consumo, manteniendo solo ~2,5B parametros activos por token, lo que reduce la latencia frente a modelos densos del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiquetado como minicpm5-15b-a2.5b |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones (A2.5B, segun nomenclatura del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (ademas de x-f16 listado en metadatos); quants ponderados/imatrix en repo i1-GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |
| Tamano del repo | 102,5 GB (incluye todas las cuantizaciones) |
| Pipeline | No disponible |
| Descargas | 1.948 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (Mixture of Experts) de tipo transformer, con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, segun la nomenclatura `15b-a2.5b`. Esta configuracion es caracteristica de modelos disenados para "edge AI": gran capacidad representacional almacenada en los expertos, pero coste computacional por token equivalente a un modelo denso de ~2,5B, lo que reduce el tiempo de generacion y la memoria activa necesaria durante la inferencia. Los tags del repositorio lo clasifican como `moe`, `edge-ai` y `conversational`.

El modelo base es `master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated`, que a su vez deriva del MiniCPM5-15B-A2.5B y ha sido sometido a un proceso de abliteration para eliminar el comportamiento de rechazo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia arquitectura MoE. La cuantizacion GGUF es una conversion estatica realizada con llama.cpp (quantize_version 2), sin quants ponderados en este repositorio (estos se ofrecen aparte en el repo i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con el modelo etiquetado como `conversational`.
- Razonamiento y generacion general de texto propio de un modelo de 15B con ~2,5B activos.
- Comportamiento "zero-refusal" / uncensored: al haber sido abliterated, no aplica los filtros de rechazo tipicos del modelo original.
- Capacidad de ejecucion en entornos de recursos limitados gracias a su diseno MoE y sus cuantizaciones GGUF (hasta Q2_K de 5,7 GB).
- Compatibilidad con endpoints (`endpoints_compatible` en tags), lo que facilita su despliegue en plataformas de inferencia.
- No se ha documentado en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio, modo de pensamiento ni razonamiento multi-paso. Se debe asumir "no disponible" para estas capacidades hasta verificacion.

## Casos de uso

- Investigacion sobre alineacion y red-teaming: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base alineado para analizar sesgos y fronteras de seguridad. Su naturaleza abliterated lo hace especialmente util en este contexto academico.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (9,2 GB) o Q4_K_S (8,7 GB) puede ejecutarse en GPUs con 12-16 GB de VRAM mediante llama.cpp u Ollama, sirviendo como asistente conversacional privado sin conexion a la nube.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros estandar resultan demasiado conservadores, aprovechando la ausencia de rechazo.
- Prototipado de aplicaciones conversacionales en ingles y chino: el soporte bilingue permite construir chatbots o asistentes para mercados angloparlantes y sinofonos con un unico modelo.
- Inferencia en servidores con VRAM limitada: al activar solo ~2,5B parametros por token, el modelo puede atender peticiones en entornos donde un denso de 15B no cabria o tendria latencias demasiado altas, usando vLLM o TGI con el formato GGUF convertido o el modelo base en safetensors.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece 11 tipos de cuantizacion (desde Q2_K hasta Q8_0), lo que permite medir el impacto de la precision en calidad y velocidad para un modelo MoE concreto, comparando tambien con los quants imatrix del repo i1-GGUF.
- Evaluacion comparativa de abliteration: permite medir hasta que punto la eliminacion del rechazo degrada capacidades generales (razonamiento, coherencia) frente al modelo original, un caso de uso frecuente en estudios de seguridad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente proporciona tamanos de archivo por cuantizacion y referencias a graficas externas de perplejidad (ikawrakow) y a un analisis de Artefact2 sobre tipos de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF, con overhead adicional de contexto y cache KV):
  - Q2_K: ~5,7 GB de pesos; ~7-8 GB de VRAM en total.
  - Q3_K_S / Q3_K_M / Q3_K_L: 6,7-7,9 GB de pesos; ~8-10 GB de VRAM.
  - IQ4_XS / Q4_K_S / Q4_K_M: 8,2-9,2 GB de pesos; ~10-12 GB de VRAM.
  - Q5_K_S / Q5_K_M: 10,5-10,8 GB de pesos; ~12-14 GB de VRAM.
  - Q6_K: 12,4 GB de pesos; ~14-16 GB de VRAM.
  - Q8_0: 16,1 GB de pesos; ~18-20 GB de VRAM.
- GPUs recomendadas: para cuantizaciones Q4 y superiores, RTX 4090 (24 GB) o RTX 3090 (24 GB) ofrecen margen comodo; A100 (40/80 GB) y H100 (80 GB) permiten Q8_0 con contexto amplio y mayor throughput. Para Q2_K-Q3_K, GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q2_K a Q4_K_S; en 12-16 GB con Q4_K_M a Q5_K_M; en 24 GB con Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (los 15B completos en BF16 requieren ~30 GB, o ~15 GB en FP8/INT8).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, al activar ~2,5B parametros por token, la velocidad de generacion sera mas cercana a la de un modelo denso de 2,5B que a la de un denso de 15B, pero no hay cifras publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (GGUF, este repo) | 15B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Variante abliterated, sin rechazo |
| MiniCPM5-15B-A2.5B (base, sin abliterar) | 15B | ~2,5B | No disponible | No disponible en la informacion | Referenciado como origen | Modelo original con filtros de seguridad |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated | 15B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (transformers) | Modelo base de esta cuantizacion |

No se dispone de datos de benchmarks ni de contexto para realizar una comparativa cuantitativa con alternativas de otros desarrolladores (por ejemplo, otros MoE de ~15B con ~2-3B activos). La informacion proporcionada solo permite comparar entre las tres variantes del propio MiniCPM5-15B-A2.5B listadas arriba.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: al ser una variante abliterated y uncensored, el modelo no aplica filtros de rechazo y puede generar contenido danino, ilegal o eticamente problematico. No es apto para despliegue en produccion orientado al publico sin una capa de moderacion externa.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible, pero la abliteration puede amplificar sesgos del modelo base y degradar la coherencia en dominios sensibles.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fiabilidad factual; como todo LLM, puede inventar informacion, y la ausencia de alineacion puede aumentar la confianza en respuestas incorrectas.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el propio caracter uncensored traslada al desplegador la responsabilidad legal sobre el contenido generado.
- Caveats para produccion: no hay informacion sobre longitud de contexto, soporte de tool calling ni benchmarks; antes de usar en produccion conviene validar el comportamiento con evaluaciones propias. Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"). El repo i1-GGUF con quants imatrix suele ofrecer mejor calidad por tamano.
- La model card no incluye guia de uso especifica del modelo mas alla de la referencia generica a los README de TheBloke para GGUF.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Modelo base (transformers): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Grafica de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de README de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
