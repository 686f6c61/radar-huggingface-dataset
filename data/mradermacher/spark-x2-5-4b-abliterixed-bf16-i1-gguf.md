# mradermacher/Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16. El modelo original tiene 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y se distribuye bajo licencia Apache 2.0. La variante "Abliterixed" indica que el modelo base ha sido sometido a un proceso de abliteration, es decir, la eliminacion o reduccion de la direccion de rechazo en los pesos para disminuir las negativas del modelo a responder peticiones.

Este repositorio concreto no contiene el modelo en si, sino un conjunto de archivos GGUF cuantizados con el metodo imatrix (i1), disenados para ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye 27 variantes de cuantizacion que van desde 1,3 GB (IQ1_S) hasta 3,5 GB (Q6_K), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. El modelo esta etiquetado para ingles y tiene un pipeline conversacional.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en GPUs de consumo (por ejemplo, tarjetas con 4-8 GB de VRAM) y en CPU, algo especialmente util para experimentacion con modelos de 4B parametros sin necesidad de infraestructura de servidor. El proceso de cuantizacion con imatrix busca preservar mejor la calidad en cuantizaciones agresivas (2-4 bits) que las cuantizaciones estaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix i1) |
| Idiomas soportados | ingles (segun etiqueta de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Spark-X2.5-4B en la informacion proporcionada. Se trata de un modelo de 4,1 mil millones de parametros etiquetado con `transformers`, `vllm`, `bf16` y `conversational`, lo que indica que es un modelo de lenguaje de tipo transformer con pesos en bfloat16 en su version original. El nombre "Spark-X2.5" sugiere una familia de modelos de la organizacion GCSA-AiLab, pero no se detallan la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO.

El proceso de cuantizacion de este repositorio utiliza imatrix (matriz de importancia) para ponderar los tensores durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El sufijo "Abliterixed" del modelo base indica que se aplico una tecnica de abliteration para reducir la tendencia del modelo a rechazar peticiones. No se proporciona informacion sobre el metodo exacto de abliteration ni sobre el impacto en capacidades.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del modelo.
- Compatibilidad con `transformers` y `vllm` en el modelo base (segun etiquetas).
- Compatibilidad con llama.cpp y otros motores GGUF mediante las cuantizaciones publicadas.
- Soporte de cuantizacion con imatrix para optimizar calidad por bit.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: solo se declara ingles; no disponible informacion sobre otros idiomas.
- El modelo base ha sido modificado mediante abliteration, lo que puede alterar su comportamiento en tareas de seguridad y rechazo.

## Casos de uso

- Ejecucion local en portatil o PC de escritorio: las cuantizaciones Q4_K_M (2,7 GB) o Q4_K_S (2,5 GB) caben en GPUs de consumo con 4-6 GB de VRAM y permiten ejecutar un modelo de 4B parametros con calidad aceptable mediante llama.cpp.
- Experimentacion en CPU: las variantes de 1,3-2,0 GB (IQ1_S a Q3_K_S) permiten inferencia en CPU con poca RAM, utiles para pruebas de concepto y prototipado sin GPU.
- Chat conversacional local: el modelo esta etiquetado como conversacional y en ingles, por lo que puede usarse en interfaces tipo chat (por ejemplo, con llama.cpp server o Ollama) para asistencia basica en ingles.
- Evaluacion de tecnicas de abliteration: investigadores interesados en estudiar el efecto de la abliteration sobre el comportamiento del modelo pueden comparar esta version con el modelo base sin modificar.
- Despliegue en entornos con restricciones de memoria: las cuantizaciones IQ2/IQ3 permiten servir el modelo en dispositivos con 2-4 GB de RAM/VRAM, aunque con perdida de calidad.
- Integracion en pipelines de inferencia con vLLM: el modelo base (BF16) es compatible con vLLM segun las etiquetas, y las cuantizaciones GGUF pueden servir para entornos ligeros.
- Generacion de texto en ingles para tareas generales de asistencia: resumen, redaccion y respuesta a preguntas, siempre que el contexto y la calidad de la cuantizacion elegida sean adecuados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo GGUF mas overhead de contexto):
  - IQ1_S (1,3 GB): ~1,5-2 GB de VRAM o RAM.
  - IQ2_M (1,7 GB): ~2-2,5 GB.
  - Q3_K_M (2,3 GB): ~2,5-3 GB.
  - Q4_K_M (2,7 GB): ~3-3,5 GB.
  - Q5_K_M (3,1 GB): ~3,5-4 GB.
  - Q6_K (3,5 GB): ~4-4,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100, H100). Para cuantizaciones Q4 y superiores se recomienda al menos 6 GB para contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas para cuantizaciones Q4_K_S/Q4_K_M; en tarjetas con 2-3 GB solo cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base BF16 puede desplegarse con vLLM y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo tiene ~4,1B parametros y licencia Apache 2.0, lo que lo situa en la categoria de modelos pequenos de proposito general; sin embargo, no se han proporcionado benchmarks ni comparativas con alternativas como Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B, por lo que no es posible establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed (este) | ~4,1B | no disponible | Apache 2.0 | GGUF (i1) y BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que puede reducir los mecanismos de rechazo y aumentar la probabilidad de generar contenido inapropiado o inseguro; debe evaluarse antes de uso en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en tareas como codigo, matematicas o razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration puede implicar riesgos legales o de cumplimiento en aplicaciones sensibles.
- El repositorio tiene 50,4 GB en total debido a las 27 cuantizaciones; descargar solo la variante necesaria.
- No se documenta soporte de tool calling, agentes ni vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Spark-X2.5-4B-Abliterixed-BF16-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
