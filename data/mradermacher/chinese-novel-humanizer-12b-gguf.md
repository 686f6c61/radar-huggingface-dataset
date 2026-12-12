# mradermacher/Chinese-Novel-Humanizer-12B-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-GGUF es la versión cuantizada en formato GGUF del modelo STIAMO/Chinese-Novel-Humanizer-12B, un modelo de lenguaje de aproximadamente 11.900 millones de parámetros especializado en la reescritura y "humanización" de texto de ficción china. El trabajo de cuantización lo mantiene mradermacher, un autor habitual en Hugging Face que publica versiones estáticas en GGUF de modelos populares para su uso con llama.cpp y ecosistemas compatibles. El modelo está pensado para tomar prosa generada o excesivamente mecánica y reescribirla con un estilo más natural, humano y literario.

La relevancia de este modelo radica en su orientación específica: no es un modelo generalista, sino un ajuste fino orientado a una tarea concreta (humanización de novelas chinas) mediante técnicas de aprendizaje por refuerzo. La model card menciona explícitamente las siglas GSPO, DR-GRPO, DAPO y KL-COV, lo que indica que el ajuste se realizó con variantes de optimización por refuerzo. Está construido sobre una base de la familia Gemma 4, según las etiquetas del repositorio, y soporta los idiomas chino e inglés.

Esta ficha describe la versión GGUF, que es la que publica mradermacher. Los pesos originales en formato transformers se encuentran en el repositorio del modelo base. La licencia es la de Gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Gemma 4, según etiquetas del repo) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas; no hay quants ponderados/imatrix publicados en el momento de la ficha) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (los originales en safetensors están en el repo base) |

## Arquitectura y entrenamiento

El modelo base es STIAMO/Chinese-Novel-Humanizer-12B, un transformer de unos 11,9 mil millones de parámetros construido, según las etiquetas del repositorio, sobre una base de la familia Gemma 4. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, por lo que esos datos deben considerarse no disponibles.

El aspecto técnico más destacable es el uso de aprendizaje por refuerzo para el ajuste: la model card cita GSPO, DR-GRPO, DAPO y KL-COV como técnicas empleadas. Estas siglas corresponden a variantes de optimización de políticas con refuerzo (Group Sequence Policy Optimization, variantes de GRPO con recompensas directas, Decoupled Clip and Dynamic Sampling Policy Optimization y control de divergencia KL), habituales en el ajuste de modelos para tareas de generación con objetivos de estilo y calidad. No se documentan innovaciones de arquitectura propias más allá de las del modelo base, ni detalles sobre decodificación especulativa o atención lineal.

## Capacidades

- Reescritura y humanización de texto de ficción en chino: convierte prosa mecánica o generada en un estilo más natural y literario.
- Generación de texto narrativo en chino e inglés.
- Ajuste orientado a estilo mediante aprendizaje por refuerzo, lo que sugiere capacidad de seguir objetivos de calidad estilística.
- Soporte de los idiomas chino e inglés únicamente; no se documentan otras lenguas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- No se documentan capacidades de código o matemáticas como objetivo del ajuste.

## Casos de uso

- Humanización de novelas generadas por IA: el modelo toma capítulos producidos por otros modelos y los reescribe con un registro más natural, reduciendo el estilo repetitivo típico de la generación automática. Es su caso de uso principal declarado.
- Edición literaria asistida: un editor puede pasar borradores de ficción china por el modelo para obtener variantes con mejor fluidez antes de la revisión humana.
- Localización de ficción china al inglés: dado que soporta ambos idiomas, puede emplearse en flujos donde se reescribe el texto chino y se produce una versión inglesa con estilo consistente, aunque la calidad de traducción no está documentada.
- Preprocesado de corpus para publicación: normalizar y humanizar grandes volúmenes de texto narrativo antes de su publicación en plataformas de serialización.
- Experimentación con técnicas de RL aplicadas a estilo: investigadores pueden estudiar cómo se comportan los ajustes GSPO/GRPO en tareas de reescritura estilística usando este modelo como referencia.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF, puede ejecutarse en equipos con GPU de consumo para tareas de reescritura por lotes sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,9 GB; Q4_K_M ~7,5 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB (tamaños de fichero; la VRAM necesaria es algo superior por el contexto y el overhead de la KV cache).
- GPU recomendadas: para Q8_0, una GPU de 16 GB o más (RTX 4080/4090, A100, H100). Para Q4_K_M, una GPU de 8-12 GB puede ser suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o inferiores; en 12-16 GB con Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio original en transformers puede servirse con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Chinese-Novel-Humanizer-12B-GGUF | ~11,9 B | no disponible | Gemma | GGUF | Humanización de ficción china |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | ~30 B (MoE, ~3 B activos) | no disponible | no disponible | GGUF | Modelo generalista sin censura |
| Gemma 4 base | no disponible | no disponible | Gemma | safetensors/GGUF | Modelo generalista |

La comparación directa con alternativas especializadas en humanización de ficción no está disponible en la información consultada. Frente a modelos generalistas como la familia Qwen3 o Gemma, este modelo sacrifica amplitud de tareas a cambio de un ajuste específico de estilo narrativo en chino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre ficción china, puede reproducir sesgos culturales y de género presentes en ese corpus.
- Riesgo de alucinación: no evaluado; en tareas de reescritura puede introducir cambios de contenido no solicitados.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluida la política de uso aceptable de Google; el uso comercial está sujeto a dichos términos.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- No hay quants ponderados (imatrix) publicados por el autor en el momento de la ficha, lo que puede afectar a la calidad relativa de las cuantizaciones bajas.
- El repositorio GGUF no incluye datos de benchmarks ni evaluación de calidad, por lo que la idoneidad para producción debe validarse empíricamente.
- El modelo está pensado para reescritura estilística, no para tareas generales de razonamiento, código o matemáticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-GGUF
- Modelo base: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Página de descargas del autor: https://hf.tst.eu/model#Chinese-Novel-Humanizer-12B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
