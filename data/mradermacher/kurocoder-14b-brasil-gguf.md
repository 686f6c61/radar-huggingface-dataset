# mradermacher/KuroCoder-14B-Brasil-GGUF

## Resumen

KuroCoder-14B-Brasil-GGUF es la version cuantizada en formato GGUF del modelo engenho-ai/KuroCoder-14B-Brasil, un modelo de lenguaje de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) especializado en generacion de codigo, ciberseguridad y sistemas embebidos, desarrollado por Engenho AI dentro de su linea "Kuro". El modelo base esta afinado para los idiomas portugues e ingles, y esta cuantizacion la publica mradermacher, un conocido creador de versiones GGUF de modelos open source.

El interes de esta ficha reside en que ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K de 5,9 GB hasta Q8_0 de 15,8 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. Al estar bajo licencia Apache 2.0, es apto para uso comercial sin restricciones adicionales.

La relevancia actual es doble: por un lado, cubre un nicho poco frecuente (codigo en portugues, seguridad y embedded); por otro, su formato GGUF lo hace accesible a desarrolladores que no disponen de GPUs de datacenter, algo critico para la adopcion en entornos de investigacion y pequenos equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados en la informacion disponible) |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base engenho-ai/KuroCoder-14B-Brasil: la model card de la cuantizacion no describe el tipo de transformer, el numero de capas, las dimensiones ocultas ni si emplea atencion lineal u otras innovaciones. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de RLHF, DPO o similar. Lo unico verificable es el tamano: 14.770.033.664 parametros en el modelo original en safetensors.

La model card indica que la cuantizacion se genero con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, una conversion estandar desde pesos Hugging Face a GGUF con cuantizacion estatica de tensores. Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado (KuroCoder-14B-Brasil-i1-GGUF), que suelen preservar mejor la perplejidad en tamanos pequenos.

## Capacidades

- Generacion de codigo en portugues e ingles, orientada a tareas de programacion general.
- Enfoque declarado en ciberseguridad (analisis, generacion y revision de codigo relacionado con seguridad).
- Soporte para sistemas embebidos segun las etiquetas del modelo (`embedded`).
- Conversacion multi-turno (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues limitadas a portugues e ingles.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Asistencia a desarrolladores lusofonos: el modelo puede generar y explicar codigo en portugues, lo que resulta util para equipos de Brasil o Portugal que trabajan con documentacion y comentarios en su idioma nativo.
- Revision de codigo orientada a seguridad: dado su enfoque en ciberseguridad, puede emplearse para detectar patrones inseguros (inyeccion SQL, desbordamientos, uso de funciones peligrosas) en revisiones automatizadas dentro de pipelines de CI.
- Desarrollo de firmware y sistemas embebidos: las etiquetas del modelo indican especializacion en embedded, por lo que puede asistir en la generacion de codigo C/C++ para microcontroladores y en la interpretacion de hojas de datos tecnicas.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en un portatil con GPU de consumo, permitiendo asistencia de codigo sin enviar codigo propietario a la nube.
- Prototipado rapido de scripts de automatizacion: para tareas de scripting en Python o Bash en entornos donde no se permite usar APIs externas por politica de seguridad.
- Educacion y formacion: como tutor de programacion en portugues para estudiantes, con la ventaja de que el modelo puede ejecutarse en hardware asequible y sin dependencia de servicios externos.
- Generacion de documentacion tecnica bilingue: traduccion y redaccion de documentacion de codigo entre portugues e ingles manteniendo terminologia tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (el modelo completo ocupa aproximadamente el tamano del fichero GGUF mas overhead de contexto):
  - Q2_K (5,9 GB): ~6-7 GB de VRAM.
  - Q4_K_M (9,1 GB): ~10-11 GB de VRAM.
  - Q5_K_M (10,6 GB): ~11-12 GB de VRAM.
  - Q6_K (12,2 GB): ~13 GB de VRAM.
  - Q8_0 (15,8 GB): ~16-17 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4070 Ti / 4080 / 4090 para Q6_K y Q8_0; A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones. Q4_K_M es la opcion recomendada por el autor para GPUs de 12 GB; Q2_K y Q3_K_S pueden ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). No se indica soporte nativo en vLLM para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroCoder-14B-Brasil (esta ficha) | ~14,8 B | no disponible | Apache 2.0 | GGUF | Especializado en codigo, ciberseguridad y embedded; pt/en |
| Qwen2.5-Coder-14B | ~14,7 B | 128K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Referencia generalista en codigo; multilingue amplio |
| DeepSeek-Coder-V2-Lite | ~15,7 B (MoE, 2,4 B activos) | 128K (segun model card publica) | DeepSeek License | safetensors, GGUF | Mayor eficiencia por MoE; licencia mas restrictiva |
| CodeLlama-13B | ~13 B | 16K (segun model card publica) | Llama 2 License | safetensors, GGUF | Modelo previo, menor contexto y licencia restrictiva |

Nota: los datos de los modelos comparativos provienen de conocimiento publico general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card de la cuantizacion no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se recomienda validacion manual en produccion.
- El soporte de idiomas se limita a portugues e ingles; el rendimiento en castellano no esta garantizado.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas sin pruebas previas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podria tener condiciones adicionales no reflejadas en esta cuantizacion; conviene revisar la model card original de engenho-ai/KuroCoder-14B-Brasil.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun el propio autor (etiqueta "lower quality" en Q3_K_M); para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 102 GB, por lo que la descarga completa requiere planificacion de almacenamiento; conviene descargar solo la cuantizacion necesaria.
- No se documentan capacidades de tool calling ni function calling, lo que limita su uso en pipelines de agentes sin adaptaciones.
- El modelo tiene 0 likes y 760 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KuroCoder-14B-Brasil-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroCoder-14B-Brasil
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/KuroCoder-14B-Brasil-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#KuroCoder-14B-Brasil-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
