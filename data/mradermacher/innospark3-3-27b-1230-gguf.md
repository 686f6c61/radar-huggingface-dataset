# mradermacher/InnoSpark3.3-27B-1230-GGUF

## Resumen

InnoSpark3.3-27B-1230 es un modelo de lenguaje de 26.895.998.464 parametros (aproximadamente 27B) desarrollado por sii-research y orientado a tareas de educacion y tutoria. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo deriva de la familia Qwen (segun las etiquetas de la model card) y ha sido entrenado con tecnicas de ajuste supervisado, aprendizaje por refuerzo y destilacion de conocimiento. Su relevancia actual radica en que ofrece una alternativa de codigo abierto bajo licencia Apache 2.0, con soporte multimodal (se distribuyen ficheros mmproj) y capacidad conversacional en chino e ingles, lo que facilita su adopcion en entornos educativos y de investigacion sin restricciones comerciales.

La cuantizacion GGUF reduce el modelo desde los 189,8 GB del repositorio completo hasta aproximadamente 11,2 GB en Q2_K o 16,9 GB en Q4_K_M, lo que hace viable su despliegue en GPU de consumo de gama alta o incluso en CPU con memoria suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas de la model card); detalles exactos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); mmproj-Q8_0 y mmproj-f16 para componentes multimodales |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, aunque las etiquetas indican que pertenece a la familia Qwen y que se ha entrenado mediante ajuste supervisado (supervised-fine-tuning), aprendizaje por refuerzo (reinforcement-learning) y destilacion de conocimiento (knowledge-distillation). El pipeline declarado en el Hub es reinforcement-learning, lo que sugiere que el aprendizaje por refuerzo ha tenido un peso relevante en el entrenamiento final.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La presencia de ficheros mmproj en la distribucion GGUF indica que el modelo incorpora un componente multimodal, presumiblemente para procesamiento de imagenes, aunque no se especifican los detalles del proyector ni los datos de entrenamiento multimodal.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Tutoria y asistencia educativa, segun las etiquetas de la model card (education, tutoring).
- Razonamiento y aprendizaje por refuerzo aplicado a tareas de instruccion.
- Procesamiento multimodal mediante los ficheros mmproj distribuidos (tipo de modalidad exacto no disponible).
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria personalizada en linea: el modelo puede gestionar interacciones conversacionales con estudiantes en chino o ingles, adaptando explicaciones a distintos niveles educativos gracias a su entrenamiento especifico en tareas de tutoria.
- Plataformas educativas de refuerzo escolar: integracion mediante endpoints compatibles para ofrecer respuestas a preguntas de asignaturas, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q4_K_M (16,9 GB) y Q3_K_M (13,6 GB) permiten ejecutar el modelo en una unica GPU de consumo de 24 GB o en configuraciones con memoria unificada.
- Investigacion en destilacion de conocimiento y RL aplicados a educacion: el modelo sirve como referencia para estudiar el efecto de estas tecnicas en tareas de tutoria.
- Asistentes conversacionales bilingues (chino-ingles) para atencion al usuario en contextos academicos o administrativos, aprovechando la ventana de contexto conversacional (longitud exacta no disponible).
- Analisis multimodal basico en entornos educativos (por ejemplo, interpretacion de imagenes de ejercicios o diagramas) mediante los ficheros mmproj, aunque el alcance exacto de la modalidad no esta documentado.
- Prototipado rapido con llama.cpp u Ollama para evaluar el modelo antes de escalar a despliegues en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; Q3_K_M ~13,6 GB; Q3_K_L ~14,9 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,8 GB; Q5_K_M ~19,5 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB (tamanos de fichero; el consumo real en memoria es ligeramente superior por el contexto y el overhead).
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 32-40 GB (A100 40GB, RTX A6000); para Q4_K_M y Q5_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A5000); para cuantizaciones menores (Q3, Q2), GPU de 16 GB o memoria unificada de 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o inferiores; tambien en Apple Silicon con 24-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Los ficheros mmproj permiten el uso multimodal en runtimes que lo soporten.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota de descarga: el repositorio ocupa 189,8 GB por incluir todas las cuantizaciones; descargar solo los ficheros necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InnoSpark3.3-27B-1230 (GGUF, mradermacher) | ~27B | No disponible | Apache 2.0 | GGUF | Multimodal (mmproj), chino/ingles, entrenado con RL y destilacion |
| sii-research/InnoSpark3.3-27B-1230 (base) | ~27B | No disponible | Apache 2.0 | Safetensors (presumible) | Version original sin cuantizar, mismo entrenamiento |
| Modelos Qwen de tamano similar (27B-32B) | ~27-32B | No disponible | Apache 2.0 (segun version) | Safetensors, GGUF | Familia de referencia segun etiquetas; comparativa detallada no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al tratarse de un modelo entrenado principalmente en chino e ingles, es previsible un sesgo hacia contenidos de esas culturas.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como modelo de lenguaje generativo debe verificarse la salida en contextos educativos o de produccion.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; otros idiomas pueden degradar. La longitud de contexto no esta disponible, lo que impide garantizar ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar los terminos exactos del modelo base por si hay condiciones adicionales.
- Cuantizaciones: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun notas del autor; se recomienda Q4_K_M o superior para aplicaciones sensibles.
- Componente multimodal: la modalidad exacta y el rendimiento del proyector mmproj no estan documentados.
- Ausencia de benchmarks publicados: imposible evaluar rendimiento comparado con otros modelos solo con la informacion disponible.
- Repositorio de gran tamano (189,8 GB): es necesario descargar selectivamente los ficheros deseados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/InnoSpark3.3-27B-1230-GGUF
- Modelo base: https://huggingface.co/sii-research/InnoSpark3.3-27B-1230
- Pagina de descarga conveniente del autor: https://hf.tst.eu/model#InnoSpark3.3-27B-1230-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH (entidad patrocinadora del autor): https://www.nethype.de/
