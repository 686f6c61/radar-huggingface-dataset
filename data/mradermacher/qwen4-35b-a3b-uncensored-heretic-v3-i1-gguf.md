# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix (i1) por el usuario mradermacher, del modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3. Se trata de una variante "uncensored" (abliterated/decensored) de un modelo Qwen4 de arquitectura Mixture-of-Experts (MoE), con 35B de parametros totales y 3B activos por token, segun indica la nomenclatura del nombre. El modelo base pertenece a la familia Qwen4 y ha sido modificado para eliminar los mecanismos de rechazo (refusal) tipicos de los modelos alineados.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde IQ1_S de 20,1 GB hasta Q5_K_M de 41,6 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o similares. Al ser un modelo MoE con solo 3B de parametros activos, el coste computacional por token es bajo en comparacion con un modelo denso de 35B, lo que lo hace atractivo para despliegues locales con VRAM limitada.

El repositorio tiene 8.352 descargas y 1 like en el momento de la consulta, con licencia Apache 2.0 y soporte declarado para ingles y japones. La model card indica que es un modelo de vision (mmproj disponible en el repositorio estatico). Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos, cifra que no coincide con los 35B del nombre y que probablemente incluye componentes adicionales (vision encoder, embeddings, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (familia Qwen4) |
| Parametros totales | 35B (segun nombre); 56.376.690.560 en metadatos del Hub |
| Parametros activos | 3B (segun nombre, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M (imatrix i1) |
| Idiomas soportados | ingles, japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix i1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos por token. Esta configuracion permite un rendimiento computacional cercano a un modelo denso de 3B en terminos de FLOPs por token, manteniendo la capacidad representacional de un modelo de 35B. La model card indica que el modelo es multimodal (vision), con archivos mmproj disponibles en el repositorio estatico del autor.

El modelo base ha sido sometido a un proceso de "abliteration" o "decensoring" (etiquetado como heretic, uncensored, decensored, abliterated), que consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento (RLHF/DPO). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento original. Las cuantizaciones i1 utilizan un archivo imatrix (0,5 GB) generado a partir de datos de calibracion para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no verificadas en la model card).
- Capacidades de vision (el autor indica que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico).
- Modo "uncensored": el modelo no aplica rechazos de contenido tipicos de modelos alineados.
- Soporte de cuantizacion GGUF para ejecucion local con llama.cpp y derivados.
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- No se menciona modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas con la version alineada del modelo base en tareas de evaluacion de sesgos y seguridad.
- Generacion de texto creativo sin restricciones: para proyectos de escritura creativa, guiones o narrativa donde se requiere un modelo que no aplique filtros de contenido, ejecutado localmente con llama.cpp.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 (22-31 GB), el modelo puede ejecutarse en GPUs de 24 GB (RTX 3090/4090) con cuantizaciones bajas, o en configuraciones con RAM del sistema mediante offloading.
- Procesamiento de documentos en japones: el soporte declarado de japones permite tareas de resumen, traduccion y generacion en ese idioma, aunque no hay benchmarks que lo verifiquen.
- Analisis de imagenes (si se usa con mmproj): el modelo base es de vision, por lo que puede emplearse para descripcion de imagenes o extraccion de informacion visual, aunque la model card no detalla las capacidades visuales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 22 niveles de cuantizacion, lo que permite estudiar el trade-off calidad/tamano en modelos MoE para investigacion de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,1 GB (IQ1_S) y 41,6 GB (Q5_K_M) solo para los pesos; hay que anadir el contexto KV cache y, si se usa vision, los archivos mmproj.
- Cuantizaciones recomendadas por el autor: Q4_K_M (36,7 GB, "fast, recommended") y Q4_K_S (35,3 GB, "optimal size/speed/quality").
- GPU recomendadas: para cuantizaciones Q4/Q5 se necesita una GPU de 48 GB (A6000, A100 40/80 GB, H100) o varias GPUs; para cuantizaciones IQ2/IQ3 (22-31 GB) puede usarse una RTX 3090/4090 de 24 GB con contexto reducido.
- Cabe en consumer GPU: si, con cuantizaciones IQ1/IQ2/IQ3 en GPUs de 24 GB, o mediante offloading a RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF i1 | Variante uncensored, vision, 22 cuantizaciones |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF (estatico) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas del mismo autor, incluye mmproj |
| Modelos Qwen4 oficiales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo (abliterated/uncensored), lo que implica que puede generar contenido inapropiado, peligroso o ilegal sin filtros. No es adecuado para despliegues en produccion orientados al publico sin moderacion adicional.
- Riesgo de alucinacion: no hay datos de benchmarks que permitan evaluar la fidelidad; los modelos abliterated suelen degradar ligeramente su capacidad de instruccion y razonamiento.
- La cuantizacion introduce perdida de calidad adicional, especialmente en niveles IQ1/IQ2/IQ3, que el propio autor describe como "for the desperate" o "very low quality".
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- El soporte de idiomas se limita a ingles y japones; no se declara soporte de espanol.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo uncensored puede incurrir en responsabilidades legales segun la jurisdiccion.
- Los metadatos del Hub (56.376.690.560 parametros) no coinciden con el nombre del modelo (35B), lo que sugiere que el conteo incluye componentes adicionales no especificados.
- El tamano del repositorio es de 687,6 GB, lo que refleja el conjunto completo de cuantizaciones; descargar solo el archivo GGUF deseado.
- No hay informacion sobre el proceso de entrenamiento, datos utilizados ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
