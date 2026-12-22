# Balakrishnan003/Gemma-4-Queen-31B-it-uncensored-heretic-GGUF

## Resumen

Gemma-4-Queen-31B-it-uncensored-heretic-GGUF es una recopilacion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base llmfan46/Gemma-4-Queen-31B-it-uncensored-heretic, un derivado de la familia Gemma 4 de Google con las salvaguardas de seguridad eliminadas mediante tecnicas de abliteration ("heretic"). El repositorio, publicado por el usuario Balakrishnan003, ofrece los pesos en formato GGUF listos para su uso en llama.cpp y entornos compatibles, con un total de 30.697.345.596 parametros (~30,7 mil millones) y una licencia Apache 2.0.

El modelo esta orientado a generacion conversacional, roleplay y escenarios donde se requiere una menor restriccion de contenido, segun indican las etiquetas del repositorio (uncensored, abliterated, roleplay, sillytavern). Incluye soporte multimodal declarado en el pipeline (any-to-any) mediante ficheros mmproj, aunque la model card no detalla las modalidades concretas soportadas.

Su relevancia actual radica en que permite ejecutar un modelo de ~31B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con tamanos que van desde 12 GB (Q2_K) hasta 32,7 GB (Q8_0), facilitando el despliegue local de un modelo conversacional sin las restricciones de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Gemma 4, familia transformer; no confirmado en la informacion) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento. Por la nomenclatura (Gemma-4-Queen-31B-it) se trata de un derivado de la familia Gemma 4 de Google en su variante instruct, y por las etiquetas "heretic", "abliterated" y "decensored" se infiere que ha sido sometido a un proceso de abliteration para eliminar las capas o direcciones de activacion asociadas al rechazo de contenido. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es la disponibilidad de cuantizaciones GGUF en multiples niveles de precision, incluyendo variantes con imatrix (disponibles en el repositorio mradermacher/Gemma-4-Queen-31B-it-uncensored-heretic-i1-GGUF) y ficheros mmproj para el componente multimodal. El repositorio ocupa 213,9 GB en total, lo que corresponde a la suma de todas las cuantizaciones publicadas.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline declarado "any-to-any".
- Roleplay y conversaciones multi-turno, segun las etiquetas roleplay y sillytavern (orientado a frontends de chat como SillyTavern).
- Contenido sin filtros de seguridad del modelo original (uncensored, abliterated).
- Soporte multimodal declarado mediante ficheros mmproj (mmproj-Q8_0 y mmproj-f16), aunque las modalidades concretas no se detallan.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta etiquetado explicitamente para roleplay y SillyTavern, por lo que puede gestionar personajes y conversaciones largas en frontends de chat local sin las restricciones del modelo original.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (18,8 GB) y Q5_K_M (21,9 GB) permiten ejecutar un modelo de ~31B en GPUs de consumo con 24 GB de VRAM, como una RTX 4090, usando llama.cpp.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, resulta util como caso de estudio para evaluar como la eliminacion de direcciones de rechazo afecta a la utilidad y a la tasa de contenido nocivo.
- Generacion de contenido creativo sin restricciones tematicas: apropiado para proyectos de escritura donde el modelo original rechazaria ciertos temas, siempre que el usuario asuma la responsabilidad legal y etica del contenido generado.
- Prototipado de asistentes conversacionales en ingles: con cuantizaciones Q6_K (25,3 GB) o Q8_0 (32,7 GB) se obtiene calidad cercana al modelo original para pruebas de concepto en servidores con GPU de 40-48 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion distintos, lo que permite medir el impacto de la precision en la perplejidad y la calidad conversacional en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~12 GB de pesos, ~14-15 GB de VRAM con contexto moderado.
  - Q3_K_M: ~15,4 GB de pesos, ~17-18 GB de VRAM.
  - Q4_K_M: ~18,8 GB de pesos, ~21-22 GB de VRAM.
  - Q5_K_M: ~21,9 GB de pesos, ~24-25 GB de VRAM.
  - Q6_K: ~25,3 GB de pesos, ~28 GB de VRAM.
  - Q8_0: ~32,7 GB de pesos, ~35 GB de VRAM.
  - Los ficheros mmproj anaden 0,9 GB (Q8_0) o 1,3 GB (f16) si se usa el componente multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; A6000 (48 GB) o A100/H100 para Q6_K y Q8_0 con contexto amplio; RTX 3090 (24 GB) equivalente a la 4090 en capacidad.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q5_K_S en GPUs de 16-24 GB; Q4_K_M es la opcion recomendada por el autor para un equilibrio calidad/velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-Queen-31B-it-uncensored-heretic-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF | Abliterated, orientado a roleplay |
| llmfan46/Gemma-4-Queen-31B-it-uncensored-heretic | ~30,7B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Gemma-4-Queen-31B-it-uncensored-heretic-i1-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas de mayor calidad |
| Gemma 4 31B original (familia Google) | ~31B | no disponible | Licencia Gemma | safetensors/GGUF | Con salvaguardas de seguridad intactas |

La comparativa se limita a variantes del mismo modelo y a la familia original, ya que no se dispone de datos de rendimiento de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina las salvaguardas de seguridad del modelo original; puede generar contenido nocivo, ofensivo o ilegal sin rechazo.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la ausencia de benchmarks publicados.
- Solo soporta ingles segun el campo language; no hay evidencia de capacidades multilingues.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo deriva de Gemma 4 de Google, cuya licencia original (Gemma Terms of Use) puede imponer restricciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de despliegues con conversaciones largas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de las cuantizaciones.
- El autor del repositorio (Balakrishnan003) no es el autor de las cuantizaciones (mradermacher) ni del modelo base (llmfan46); se trata de una redistribucion.
- El pipeline "any-to-any" y las etiquetas multimodales no estan respaldados por documentacion detallada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Balakrishnan003/Gemma-4-Queen-31B-it-uncensored-heretic-GGUF
- Modelo base: https://huggingface.co/llmfan46/Gemma-4-Queen-31B-it-uncensored-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-Queen-31B-it-uncensored-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Gemma-4-Queen-31B-it-uncensored-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
