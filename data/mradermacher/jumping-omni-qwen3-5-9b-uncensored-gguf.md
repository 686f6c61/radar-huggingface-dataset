# mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Jumping-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo multimodal (VLM) de aproximadamente 9.200 millones de parametros, derivado de la familia Qwen3.5, que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, dando lugar a una variante "uncensored" con comportamiento de cero rechazo y modo dual.

El modelo resuelve el problema de los filtros de seguridad que bloquean respuestas en tareas de investigacion, red teaming o generacion creativa sin restricciones. Su relevancia actual radica en que combina capacidades multimodales (procesamiento de imagen y texto) con una ventana de contexto propia de la familia Qwen3.5, todo ello bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha se centra en la version GGUF, que incluye un conjunto completo de cuantizaciones estaticas (desde Q2_K hasta f16) y un proyector multimodal (mmproj) en dos precisiones, pensadas para despliegue local con llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5, con abliteration |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza de transformer multimodal derivado de Qwen3.5. El modelo base es master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored, que a su vez parte de la familia Qwen3.5. El termino "omni" en el nombre sugiere capacidades multimodales, confirmadas por la presencia de un proyector mmproj en el repositorio GGUF, que actua como complemento para el procesamiento de imagenes junto con el modelo de lenguaje.

El rasgo tecnico mas destacable es el proceso de abliteration, que elimina direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "zero-refusal" con modo dual. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o mecanismos de atencion lineal. Esta version es una cuantizacion estatica del modelo original, generada con la herramienta de mradermacher, y existe una variante con cuantizacion ponderada/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal de imagenes y texto (VLM) mediante el proyector mmproj.
- Comportamiento "uncensored" con cero rechazo y modo dual, orientado a evitar bloqueos por politicas de seguridad.
- Razonamiento y generacion de codigo heredados de la base Qwen3.5 (no verificado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar el comportamiento de sistemas sin filtros de rechazo, comparando respuestas frente a la version original con alineamiento, gracias a su naturaleza abliterated.
- Red teaming y evaluacion de robustez: util para generar prompts adversariales y analizar como responde un VLM sin restricciones, apoyandose en el modo dual.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin bloqueos, en ingles o chino, con el modelo corriendo localmente en formato GGUF.
- Analisis de imagenes en entornos controlados: uso del proyector mmproj para tareas de descripcion o extraccion de informacion de imagenes en investigacion, con cuantizaciones Q4_K_M o Q5_K_M para equilibrio entre calidad y VRAM.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K a Q8_0 permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Experimentacion con cuantizacion: el repositorio ofrece un abanico amplio de tipos (incluidos IQ4_XS y Q3_K_L) para estudiar el impacto de la precision en la calidad de salida de un VLM.
- Prototipado de asistentes conversacionales bilingues (en/zh) en local: el modelo puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos del modelo, sin contar el proyector ni el contexto):
  - Q2_K: aproximadamente 4,1 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: entre 4,5 y 5,3 GB.
  - IQ4_XS: aproximadamente 5,5 GB.
  - Q4_K_S / Q4_K_M: entre 5,6 y 5,9 GB (recomendadas por el autor como rapidas).
  - Q5_K_S / Q5_K_M: entre 6,6 y 6,8 GB.
  - Q6_K: aproximadamente 7,7 GB.
  - Q8_0: aproximadamente 9,9 GB.
  - f16: aproximadamente 18,5 GB.
- Proyector multimodal adicional: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: para Q4_K_M o Q5_K_M basta con una GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080). Para Q8_0 se recomienda una RTX 4090 (24 GB) o superior. Para f16 con contexto amplio, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2 a Q6; Q8_0 requiere al menos 12-16 GB de VRAM para dejar margen al contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj (por ejemplo, servidores basados en llama.cpp). vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo multimodal.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,2 B | no disponible | Apache 2.0 | GGUF | VLM abliterated, zero-refusal, en/zh |
| Qwen3.5-9B (base) | aproximadamente 9 B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo original con alineamiento estandar |
| master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored | 9,2 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva esta ficha |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: no aplica filtros de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para produccion orientada al publico general sin capas de moderacion externas.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad; al tratarse de un modelo de 9 B y sin benchmarks, la fiabilidad factual no esta verificada.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: debe validarse empiricamente antes de disenar aplicaciones con contexto largo.
- La cuantizacion degrada la calidad respecto al modelo en safetensors; las variantes Q2_K y Q3_K_S son especialmente agresivas.
- El proyector multimodal (mmproj) debe descargarse por separado y su integracion depende del runtime; no todos los servidores GGUF lo soportan.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- La model card no documenta el proceso de entrenamiento ni los datos, lo que dificulta evaluar sesgos y procedencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Jumping-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
