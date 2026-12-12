# mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

Oathbreaker-qwen4-35b-a3b-abliterated es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4 y distribuido por Oathbreaker-AI, del que mradermacher publica esta version cuantizada en formato GGUF. El modelo parte de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones, lo que da lugar a un modelo sin censura alineada (uncensored). Esta ficha describe la publicacion GGUF de mradermacher, que es la que se puede desplegar localmente con llama.cpp y derivados.

El modelo declara 55.518.065.792 parametros totales (unos 55,5 mil millones) segun los pesos safetensors del repositorio base, mientras que el nombre comercial indica 35B-A3B, lo que sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token en un esquema MoE. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el hardware.

La relevancia de esta publicacion es practica: mradermacher ofrece una bateria completa de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS) junto con los ficheros mmproj para el proyector multimodal, lo que permite ejecutar un modelo MoE de gran tamano en hardware de consumo con perdida de calidad controlada. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" exige controles de seguridad adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura A3B del nombre |
| Parametros totales | 55.518.065.792 (55,5 mil millones, dato de safetensors del modelo base) |
| Parametros activos | aproximadamente 3 mil millones (inferido de la etiqueta A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que identifican el modelo como MoE y lo vinculan a la familia Qwen4. El nombre "35b-a3b" sigue la convencion de Qwen para modelos MoE con parametros totales y activos, de modo que se espera un transformer con capas de mezcla de expertos y enrutamiento por token, con unos 3 mil millones de parametros activados por token. El recuento real de safetensors (55,5 mil millones) supera el valor nominal de 35B, probablemente porque incluye el proyector multimodal y posibles componentes adicionales; no se dispone de desglose oficial.

La variante "abliterated" implica un post-entrenamiento de tipo abliteration: se identifican las direcciones de activacion asociadas al rechazo de peticiones y se proyectan fuera de los pesos, de manera que el modelo deja de rehusar tareas que el modelo original rechazaria. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La publicacion de mradermacher es exclusivamente una conversion y cuantizacion estatica (convert_type hf, quantize_version 2) del modelo Oathbreaker-AI, sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo de la familia Qwen4.
- Razonamiento y respuesta a instrucciones sin las restricciones de rechazo del modelo alineado original (uncensored).
- Capacidades multimodales: el repositorio incluye ficheros mmproj Q8_0 y f16, lo que indica soporte de entrada de imagenes mediante un proyector visual.
- Soporte de conversaciones multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible), pensada para su uso con servidores de inferencia compatibles con la API de OpenAI.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles en un modelo Qwen4.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (36,1 GB) el modelo cabe en una GPU de 48 GB o en configuraciones multi-GPU de consumo, lo que permite ejecutar un MoE de gran tamano sin infraestructura cloud.
- Experimentacion en investigacion sobre alineacion: la variante abliterated permite estudiar el comportamiento de un modelo sin las direcciones de rechazo, comparandolo con el modelo original en tareas de seguridad y evaluacion de sesgos.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o narrativa que requiera contenido adulto o temas sensibles, con la advertencia de que el operador asume la responsabilidad del contenido generado.
- Prototipado de asistentes conversacionales en ingles: la etiqueta conversational y el formato GGUF permiten integrarlo rapidamente en llama.cpp u Ollama para pruebas de producto.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, se puede usar como modelo vision-lenguaje para describir o extraer informacion de capturas y diagramas en pipelines internos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que facilita medir el impacto de Q2_K frente a Q8_0 en perplejidad y calidad para un mismo modelo.
- Servicio interno compatible con la API de OpenAI: la etiqueta endpoints_compatible permite montarlo detras de servidores como llama.cpp server o vLLM (si soporta el formato) para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, mas overhead de contexto y cache KV): Q2_K ~25,3 GB; Q3_K_M ~29,1 GB; IQ4_XS ~31,3 GB; Q4_K_S ~34,8 GB; Q4_K_M ~36,1 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB; Q8_0 ~59,5 GB. Los ficheros mmproj anaden 0,7-1,0 GB si se usa la modalidad visual.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0 con contexto amplio; A100 40 GB o dos RTX 4090 para Q4_K_M; RTX 4090 (24 GB) solo alcanza Q2_K y con contexto reducido, por lo que se recomienda repartir capas en CPU.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU (por ejemplo, dos RTX 4090 de 24 GB para Q4_K_M) o con offload parcial a RAM del sistema en una unica RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el servidor de llama.cpp ofrece endpoints compatibles con la API de OpenAI. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3 mil millones de parametros activos, se espera un throughput por token notablemente superior al de un modelo denso de 55 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated (este) | 55,5 B totales, ~3 B activos | no disponible | Apache 2.0 | GGUF, safetensors | Variante uncensored con soporte multimodal |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B totales, ~3 B activos | no disponible | no disponible | GGUF | Misma familia de cuantizacion, generacion anterior |
| Qwen4 base (Oathbreaker-AI) | 35 B nominales, ~3 B activos | no disponible | Apache 2.0 | safetensors | Version alineada con rechazos, sin abliteration |

La comparacion con alternativas de la misma categoria (MoE de 30-55 B con unos 3 B activos) es limitada porque no se dispone de datos de rendimiento publicados para este modelo ni para las variantes citadas. La principal diferencia frente a Qwen3-30B-A3B-abliterated es el salto de generacion (Qwen4) y el mayor recuento de parametros totales.

## Limitaciones y advertencias

- Modelo uncensored: la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sexual sin filtro. En produccion es imprescindible anadir capas de moderacion propias.
- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen4 y entrenarse principalmente en ingles, es probable que herede sesgos culturales y linguisticos del modelo base, no cuantificados.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no se puede estimar la fiabilidad factual.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar cargas de contexto largo con seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado por un modelo sin alineacion de seguridad.
- Discrepancia de parametros: el nombre indica 35B pero safetensors suma 55,5 B; conviene verificar el desglose antes de dimensionar infraestructura.
- Formato GGUF: no es directamente compatible con pipelines que esperan safetensors y transformers sin conversion; para entrenamiento o fine-tuning hay que usar el modelo base.
- Fecha de publicacion futura (diciembre de 2026) y ausencia de likes: la adopcion y validacion por la comunidad son aun muy limitadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Modelo comparable Qwen3-30B-A3B-abliterated: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
