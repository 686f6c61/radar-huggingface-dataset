# mradermacher/Peridot-14B-GGUF

## Resumen

Peridot-14B-GGUF es la version cuantizada en formato GGUF del modelo Peridot-14B, desarrollado originalmente por el usuario hardlyworking y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) afinado mediante la libreria Axolotl sobre un modelo base no especificado en la informacion disponible, y entrenado con los datasets hardlyworking/HardlyRP y jeiku/Writing. Su orientacion principal es la generacion de texto conversacional y creativo, con especial enfasis en roleplay y escritura, segun se deduce del nombre de los datasets empleados.

La relevancia de esta publicacion radica en que ofrece el modelo original en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutarlo en hardware de consumo con llama.cpp u otros runners compatibles con GGUF. El repositorio ocupa 102 GB en total debido a la suma de todas las variantes de cuantizacion, aunque cada archivo individual pesa entre 5,9 GB y 15,8 GB.

El modelo esta publicado bajo licencia Apache 2.0 y declara soporte unicamente para ingles. No se dispone de informacion sobre la arquitectura interna, la longitud de contexto, el numero de tokens de entrenamiento ni los detalles del proceso de alineacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, afinado con Axolotl) |
| Parametros totales | 14.770.033.664 (aproximadamente 14,8 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors no se distribuye en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que fue afinado con Axolotl (tag `axolotl` y `generated_from_trainer`), lo que sugiere un fine-tuning supervisado sobre un modelo base de la familia transformers. El modelo original es hardlyworking/Peridot-14B, y esta publicacion es una conversion a GGUF realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`.

Los datasets de entrenamiento declarados son hardlyworking/HardlyRP y jeiku/Writing, lo que apunta a un enfoque en roleplay conversacional y escritura creativa. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Adicionalmente, existe una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Peridot-14B-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y escritura creativa segun los datasets de entrenamiento.
- Escritura creativa y narrativa: el dataset jeiku/Writing sugiere capacidad para generar prosa y continuaciones literarias.
- Conversacion en ingles: unico idioma declarado.
- No se ha documentado soporte de tool calling ni function calling en la informacion disponible.
- No se ha documentado soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se ha documentado capacidad de vision, audio ni modo thinking en la informacion disponible.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue en infraestructura de inferencia.

## Casos de uso

- Roleplay conversacional: el modelo fue afinado con el dataset HardlyRP, por lo que es adecuado para mantener personajes coherentes en conversaciones multi-turno. Se usaria con plantillas de chat y un contexto gestionado por el runner GGUF.
- Escritura creativa asistida: gracias al dataset jeiku/Writing, puede emplearse para generar borradores de relatos, continuaciones narrativas y ejercicios de estilo en ingles.
- Prototipado local de chatbots: al estar disponible en cuantizaciones Q4_K_M (9,1 GB) y Q5_K_M (10,6 GB), cabe en GPUs de consumo y permite iterar rapidamente en el diseno de asistentes conversacionales sin coste de API.
- Generacion de dialogos para videojuegos o narrativa interactiva: la orientacion a roleplay lo hace util para generar respuestas de personajes no jugadores en ingles, ejecutandose localmente con llama.cpp.
- Experimentacion en investigacion de alineacion y estilo: al ser un fine-tune sobre datasets especificos, sirve para estudiar como el ajuste con datos de roleplay y escritura modifica el comportamiento del modelo base.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con pesos GGUF, permite procesar texto sensible sin enviar datos a servicios externos, siempre que el caso de uso sea en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que facilita medir el impacto de la compresion en la calidad de generacion para este modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del archivo GGUF mas overhead de contexto):
  - Q2_K (5,9 GB): aproximadamente 6-7 GB de VRAM.
  - Q4_K_M (9,1 GB): aproximadamente 9-10 GB de VRAM.
  - Q5_K_M (10,6 GB): aproximadamente 11-12 GB de VRAM.
  - Q8_0 (15,8 GB): aproximadamente 16-17 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4070 Ti / RTX 4080 (16 GB) para Q5_K_M y Q6_K; RTX 4090 (24 GB) o A100/H100 para Q8_0 sin offloading.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q6_K caben en GPUs de 12-16 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runner compatible con GGUF (koboldcpp, text-generation-webui). El modelo base es compatible con transformers, pero esta publicacion concreta esta pensada para runners GGUF.
- Latencia y throughput estimados: no disponibles. Dependeran del hardware y de la cuantizacion elegida; las variantes Q4_K_S y Q4_K_M estan marcadas por el autor como "fast, recommended".

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria. Se indica "no disponible" para los campos de rendimiento. A modo orientativo estructural, se puede comparar con otros fine-tunes de 14B en GGUF, pero sin datos de rendimiento verificables no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Peridot-14B-GGUF | 14,8 B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de 14B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets de roleplay y escritura, puede reflejar sesgos de estilo y contenido de dichos corpus.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este modelo.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no documentada, lo que impide planificar casos de uso con contextos largos sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base hardlyworking/Peridot-14B y de los datasets empleados, ya que la informacion disponible no detalla sus licencias.
- Caveat para produccion: el modelo esta orientado a roleplay y escritura creativa; no hay evidencia de robustez en tareas de codigo, matematicas o tool calling, por lo que no se recomienda para esos fines sin evaluacion previa.
- El repositorio suma 102 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Peridot-14B-GGUF
- Modelo base: https://huggingface.co/hardlyworking/Peridot-14B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Peridot-14B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Peridot-14B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset HardlyRP: https://huggingface.co/datasets/hardlyworking/HardlyRP
- Dataset Writing: https://huggingface.co/datasets/jeiku/Writing
