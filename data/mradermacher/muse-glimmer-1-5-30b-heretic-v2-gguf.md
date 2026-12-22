# mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-heretic-v2, un finetune "abliterated" (sin censura) del modelo base Muse-Glimmer-1.5-30B de meta-models. La cuantizacion la publica mradermacher, un autor habitual de quants GGUF para llama.cpp, y el modelo original lo firma meepen. El resultado es un modelo conversacional de aproximadamente 27.850 millones de parametros, con licencia Apache 2.0 y soporte declarado para seis idiomas (ingles, frances, italiano, japones, coreano y ruso).

La relevancia de esta ficha radica en que combina tres cosas poco frecuentes a la vez: un modelo de ~28B de parametros con capacidad multimodal (el repo incluye ficheros mmproj para el proyector de vision), una variante "abliterated" que elimina los mecanismos de rechazo del modelo original, y un catalogo completo de cuantizaciones que va desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), lo que permite desplegarlo desde GPUs de consumo hasta servidores con aceleradores profesionales. El repo ocupa 197,5 GB e incluye tambien quants con imatrix en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer conversacional; el repo incluye proyector multimodal mmproj) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16; versiones con imatrix en repositorio separado (i1-GGUF) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors para transformers/vLLM |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se puede afirmar a partir de los metadatos es que se trata de un modelo conversacional de aproximadamente 27,85B de parametros, con soporte multimodal (los ficheros mmproj indican que existe un proyector de vision que acompana al modelo de lenguaje) y que la variante heretic-v2 se obtiene mediante tecnicas de abliteration, un procedimiento de edicion de pesos que elimina direcciones de activacion asociadas al rechazo de peticiones, produciendo un modelo "decensored" o "uncensored".

La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). El repositorio incluye tanto quants estaticos como un repositorio hermano con quants ponderados por imatrix (i1-GGUF), que suelen ofrecer mejor calidad por bit que los quants estaticos de tamano equivalente. No se han publicado detalles sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (en, fr, it, ja, ko, ru).
- Capacidad multimodal: el repo incluye ficheros mmproj (Q8_0 y f16) que permiten procesar imagenes junto con texto en llama.cpp y derivados.
- Modelo "abliterated" o "decensored": no aplica los filtros de rechazo tipicos del modelo original, lo que amplia el rango de respuestas generadas.
- Compatible con transformers y vLLM segun los tags del repositorio, ademas de llama.cpp por el formato GGUF.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades especificas de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,0 GB) caben en GPUs de 24 GB como la RTX 4090 o la RTX 3090, permitiendo ejecutar un modelo de ~28B con calidad razonable en local sin depender de la nube.
- Servidor de inferencia con vLLM: el modelo base en safetensors es compatible con vLLM, lo que permite servir peticiones concurrentes con batching continuo en GPUs A100/H100 para aplicaciones de chat o generacion de texto a escala.
- Procesamiento de imagenes y texto combinados: gracias a los ficheros mmproj, se puede usar en llama.cpp para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados acompanados de preguntas en texto.
- Generacion de contenido creativo sin restricciones: la naturaleza abliterated del modelo lo hace adecuado para proyectos de escritura creativa, roleplay o generacion de ficcion donde los filtros de seguridad del modelo original resultan limitantes.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para evaluar el efecto de la abliteration en el comportamiento, la calidad de las respuestas y la tendencia a la alucinacion en comparacion con el modelo base no modificado.
- Atencion multilingue en mercados europeos y asiaticos: el soporte declarado de frances, italiano, japones, coreano y ruso permite prototipar asistentes conversacionales en esos idiomas con un unico modelo.
- Experimentacion con cuantizaciones: el catalogo de 11 tipos de quant (desde Q2_K hasta Q8_0) permite comparar calidad y rendimiento en funcion del presupuesto de memoria, util para decidir el punto de equilibrio en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar cache KV):
  - Q2_K: 10,8 GB
  - Q3_K_S: 12,6 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 14,8 GB
  - IQ4_XS: 15,4 GB
  - Q4_K_S: 16,2 GB
  - Q4_K_M: 17,0 GB
  - Q5_K_S: 19,4 GB
  - Q5_K_M: 19,9 GB
  - Q6_K: 23,0 GB
  - Q8_0: 29,7 GB
  - Proyector multimodal: mmproj-Q8_0 2,2 GB, mmproj-f16 3,9 GB
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K y Q8_0 con contexto largo; GPUs de 12-16 GB solo admiten cuantizaciones Q2_K a Q3_K_L con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_L o IQ4_XS; en GPUs de 12 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y derivados de llama.cpp, vLLM y transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-heretic-v2-GGUF (este) | ~27,85B | no disponible | Apache 2.0 | GGUF | Variante abliterated con soporte multimodal via mmproj |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~27,85B | no disponible | no disponible | safetensors | Modelo original sin abliteration |
| Muse-Glimmer-1.5-30B-heretic-v2 (meepen) | ~27,85B | no disponible | Apache 2.0 | safetensors | Modelo fuente del que derivan estos GGUF |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo original, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtros; no es apto para aplicaciones orientadas al publico general sin una capa de moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo abliterated, la edicion de pesos puede degradar la coherencia en tareas de razonamiento y aumentar las respuestas inventadas.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El soporte de idiomas se limita a en, fr, it, ja, ko y ru; no se declara soporte de espanol.
- Aunque la licencia es Apache 2.0, el modelo base y el finetune intermedio tienen condiciones no detalladas en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El tamano del repositorio (197,5 GB) y la multiplicidad de quants pueden complicar la gestion de descargas y almacenamiento.
- No se documentan capacidades de tool calling ni de agentes, por lo que no se recomienda asumirlas en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-GGUF
- Modelo fuente (meepen): https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
- Modelo base original (meta-models): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Quants con imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-heretic-v2-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
