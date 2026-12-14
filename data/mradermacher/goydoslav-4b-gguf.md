# mradermacher/Goydoslav-4B-GGUF

## Resumen

Goydoslav-4B-GGUF es la version cuantizada en formato GGUF del modelo FVLabs/Goydoslav-4B, publicada por el usuario mradermacher, conocido en la comunidad por generar cuantizaciones estaticas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base es un transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a razonamiento y conversacion, etiquetado con la arquitectura qwen3_5, lo que sugiere que deriva de la familia Qwen 3.5.

El modelo resuelve el problema de desplegar un modelo de razonamiento de tamano medio en hardware de consumo, ofreciendo cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16), lo que permite ejecutarlo en GPUs consumer con 4-8 GB de VRAM. Su relevancia actual radica en que combina capacidades de razonamiento (reasoning) con un tamano contenido y licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en produccion.

La model card del repositorio es minimalista: se limita a indicar que son cuantizaciones estaticas del modelo base, lista los ficheros GGUF disponibles y remite a la documentacion de TheBloke para el uso de GGUF. No se proporcionan detalles sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base FVLabs/Goydoslav-4B es un transformer de aproximadamente 4,2 mil millones de parametros. La etiqueta qwen3_5 en los metadatos del repositorio apunta a que se trata de un derivado o fine-tuning de la familia Qwen 3.5, aunque no se especifica en la informacion disponible si emplea atencion estandar o alguna variante (atencion lineal, decodificacion especulativa, etc.). Tampoco se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

El unico dato concreto sobre el entrenamiento o ajuste es el dataset referenciado en los metadatos: nohurry/Opus-4.6-Reasoning-3000x-filtered, un conjunto de datos orientado a razonamiento filtrado, lo que sugiere que el modelo fue ajustado para tareas de razonamiento multi-paso. La model card del repositorio GGUF no aporta informacion adicional sobre el proceso de entrenamiento; se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizado por mradermacher.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso (etiquetado como reasoning en los metadatos).
- Capacidades de razonamiento potenciadas por el ajuste sobre el dataset Opus-4.6-Reasoning-3000x-filtered.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible en la informacion proporcionada; la etiqueta reasoning sugiere modo de razonamiento pero no se detalla su implementacion.

## Casos de uso

- Razonamiento asistido en local: el modelo puede ejecutarse en una GPU consumer gracias a sus cuantizaciones de 2,1-3,2 GB, lo que permite desplegar un asistente de razonamiento en equipos con 4-8 GB de VRAM sin depender de la nube.
- Prototipado de agentes conversacionales: al ser un modelo de 4,2 B con etiqueta conversational y reasoning, es adecuado para construir prototipos de asistentes multi-turno en ingles antes de escalar a modelos mayores.
- Educacion y experimentacion: investigadores pueden estudiar el comportamiento de un modelo de razonamiento de tamano medio con licencia Apache 2.0, comparando cuantizaciones (Q4_K_M frente a Q8_0) para medir el impacto de la cuantizacion en tareas de razonamiento.
- Generacion de texto en entornos con recursos limitados: las cuantizaciones Q4_K_S (2,7 GB) y Q4_K_M (2,8 GB), marcadas como "fast, recommended" por el autor, permiten generar texto a velocidad interactiva en CPUs modernas o GPUs de gama baja.
- Integracion en pipelines de CI/CD para revision de codigo o generacion de documentacion: aunque no se confirma soporte de tool calling, el modelo puede usarse como generador de texto en scripts automatizados mediante llama.cpp.
- Despliegue en dispositivos edge: la cuantizacion Q2_K (2,1 GB) permite ejecutar el modelo en dispositivos con poca memoria, como mini-PCs o placas embebidas con suficiente RAM.
- Fine-tuning adicional: al estar disponible el modelo base en safetensors y con licencia Apache 2.0, se puede ajustar sobre dominios especificos y luego cuantizar de nuevo a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; Q4_K_S ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,1 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. A estas cifras hay que sumar la memoria para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; 8 GB o mas para Q8_0 o f16. Ejemplos: RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4090 (24 GB), A100/H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: si, practicamente en todas las GPU consumer modernas con 4 GB o mas de VRAM en cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base puede desplegarse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Goydoslav-4B-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de mradermacher; orientado a razonamiento en ingles |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | safetensors/GGUF | Familia de la que probablemente deriva; datos no confirmados |
| Modelos de razonamiento de ~4 B (genericos) | ~4 B | variable | variable | GGUF | No disponible una comparativa concreta con benchmarks en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente como ingles (en); su rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Sesgos conocidos: no disponible en la informacion proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de razonamiento de tamano medio pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base FVLabs/Goydoslav-4B y de la familia Qwen 3.5 subyacente, ya que podrian imponer restricciones adicionales.
- Cuantizaciones de baja calidad: el autor advierte que Q3_K_M es de "lower quality"; las cuantizaciones por debajo de Q4 pueden degradar notablemente las capacidades de razonamiento.
- Sin cuantizaciones ponderadas/imatrix: el autor indica que no estan disponibles en el momento de la publicacion, lo que puede afectar a la calidad relativa de las cuantizaciones pequenas.
- Model card escasa: no hay informacion sobre tool calling, agentes, contexto o benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Fecha de creacion inusual (2026-12-11): conviene verificar la procedencia y vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goydoslav-4B-GGUF
- Modelo base: https://huggingface.co/FVLabs/Goydoslav-4B
- Pagina de resumen del autor: https://hf.tst.eu/model#Goydoslav-4B-GGUF
- Dataset de referencia: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
