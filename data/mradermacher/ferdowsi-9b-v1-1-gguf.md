# mradermacher/ferdowsi-9b-v1.1-GGUF

## Resumen

Ferdowsi-9b-v1.1-GGUF es la version cuantizada en formato GGUF del modelo ClueyLabs/ferdowsi-9b-v1.1, un modelo bilingue persa-ingles de aproximadamente 9.200 millones de parametros orientado a conversacion, razonamiento con modo thinking y tool calling. La cuantizacion la ha realizado mradermacher, un autor habitual en el ecosistema GGUF, y ofrece un abanico amplio de niveles de compresion (desde Q2_K hasta f16) para facilitar el despliegue en hardware heterogeneo.

El modelo base esta construido sobre la familia Qwen3.5, segun las etiquetas del repositorio, y esta pensado para cubrir el hueco de modelos competentes en persa (farsi) con buen rendimiento tambien en ingles. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que resulta relevante en un panorama donde muchos modelos multilingues con foco en idiomas minoritarios tienen licencias mas restrictivas.

La relevancia actual radica en la combinacion de un tamano manejable (9B), soporte explicito de tool calling y thinking, y una distribucion en GGUF que permite ejecutarlo en GPUs de consumo y en CPU mediante llama.cpp, Ollama o vLLM, sin necesidad de infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del repositorio) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | fa (persa/farsi), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la referencia a Qwen3.5 en las etiquetas del repositorio y el pipeline transformers del modelo base. No se especifica si emplea atencion completa, atencion lineal, decodificacion especulativa u otras innovaciones tecnicas. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se deduce de las etiquetas y del modelo base es que se trata de un modelo bilingue persa-ingles con soporte nativo de tool calling y modo thinking (etiquetas think), orientado a conversacion multi-turno. La cuantizacion GGUF realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1) y se ofrece tambien una variante con quants ponderados/imatrix en un repositorio separado (i1-GGUF), que suele ofrecer mejor calidad por bit en niveles bajos de compresion.

## Capacidades

- Generacion de texto conversacional en persa y en ingles.
- Razonamiento con modo thinking (etiquetas think) para tareas que requieren pasos intermedios.
- Tool calling / function calling, segun las etiquetas del repositorio.
- Capacidad multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada visual a traves de un proyector multimodal.
- Conversacion multi-turno con contexto conversacional (pipeline conversational en tags).
- Integracion con vLLM y transformers, segun las etiquetas del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno en farsi con calidad nativa, adecuado para mercados iranies o comunidades persa-hablantes donde los modelos genericos tienen un rendimiento pobre en ese idioma.
- Asistentes bilingues persa-ingles: util en entornos de soporte tecnico o documentacion donde el usuario alterna entre ambos idiomas en una misma sesion.
- Agentes con tool calling: la combinacion de tool calling y modo thinking permite construir agentes que planifican y ejecutan llamadas a APIs en produccion, por ejemplo para consultas a bases de datos o automatizacion de tareas.
- Despliegue en hardware de consumo: al existir cuants Q4_K_M de ~5,9 GB, el modelo cabe en GPUs de 8 GB de VRAM (RTX 3060, RTX 4060) y puede ejecutarse en CPU via llama.cpp u Ollama para prototipado local.
- Procesamiento de documentos con componente visual: gracias a los ficheros mmproj, puede emplearse en tareas de extraccion de informacion de imagenes o documentos escaneados en persa.
- Generacion de codigo y asistencia tecnica en ingles: el modelo hereda capacidades de la familia Qwen3.5, por lo que es util como asistente de programacion en ingles con la ventaja adicional de responder en persa si se requiere.
- Investigacion en NLP persa: como modelo abierto con licencia Apache 2.0, sirve de base para fine-tuning en tareas especificas del idioma persa (clasificacion, resumen, traduccion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,1 GB
  - Q3_K_S: ~4,5 GB
  - Q3_K_M: ~4,9 GB
  - Q3_K_L: ~5,3 GB
  - IQ4_XS: ~5,5 GB
  - Q4_K_S: ~5,6 GB
  - Q4_K_M: ~5,9 GB (recomendado por el autor por velocidad y calidad)
  - Q5_K_S: ~6,6 GB
  - Q5_K_M: ~6,8 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
  - Proyector multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: para Q4_K_M, una RTX 3060/4060 de 8 GB es suficiente; para Q8_0 se recomienda RTX 4080/4090 (16-24 GB) o GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en cuants Q4_K_M o inferiores en GPUs de 8 GB o mas; en Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta vllm en el repositorio), transformers, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ferdowsi-9b-v1.1-GGUF | ~9,2B | no disponible | fa, en | Apache 2.0 | GGUF | Base Qwen3.5, tool calling, thinking, multimodal via mmproj |
| Qwen3.5 (familia base) | variable (segun version) | no disponible | multilingue | Apache 2.0 (segun familia) | safetensors, GGUF | Modelo origen; ferdowsi es un derivado con foco en persa |
| Modelos persa-ingles de 7-9B | ~7-9B | no disponible | fa, en | variable | variable | No se dispone de datos concretos de comparacion en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas concretas; los datos de rendimiento de los modelos comparables no estan en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado con foco en persa e ingles, es probable que su rendimiento en otros idiomas sea limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de 9B, puede generar contenido incorrecto con aparente seguridad, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a persa e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones conocidas para produccion.
- Caveats para produccion: la cuantizacion Q2_K y Q3_K_M tienen calidad reducida segun el propio autor (notas "lower quality" en la tabla); para produccion se recomienda Q4_K_M o superior. El modelo multimodal requiere cargar el fichero mmproj adicional. No hay datos de benchmarks publicados, por lo que se recomienda evaluar en el caso de uso concreto antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#ferdowsi-9b-v1.1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quants (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
