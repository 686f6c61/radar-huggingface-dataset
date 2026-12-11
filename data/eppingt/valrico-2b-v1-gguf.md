# eppingt/Valrico-2B-v1-GGUF

## Resumen

Valrico-2B-v1-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Valrico-2B-v1, publicado por Timothy Epping (usuario `eppingt` en Hugging Face). Se trata de un modelo derivado de `google/gemma-4-E2B-it`, con arquitectura multimodal y un total de 4.628.569.635 parametros segun los pesos en safetensors del modelo base, aunque el autor describe el modelo como de 5,10B parametros totales con aproximadamente 2,3B de parametros activos efectivos en texto. La discrepancia entre ambas cifras no queda explicada en la informacion disponible.

El repositorio no contiene pesos completos, sino conversiones optimizadas para `llama.cpp` y ecosistemas compatibles (LM Studio, Ollama). Incluye cinco cuantizaciones de texto con distintos niveles de compresion (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) y un proyector multimodal independiente en F16 que habilita la entrada de imagenes. Cuatro de las cuantizaciones emplean una importance matrix multidominio calibrada con texto, matematicas, codigo y turnos de decision estructurada.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de origen Gemma 4 con un consumo de VRAM muy reducido (a partir de 3,29 GB en IQ4_XS) en hardware de consumo, manteniendo licencia Apache 2.0. El modelo se distribuye unicamente con soporte declarado para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 (detalles no disponibles) |
| Parametros totales | 4.628.569.635 (safetensors del modelo base); el autor declara 5,10B totales |
| Parametros activos | Aproximadamente 2,3B efectivos en texto (cifra del autor) |
| Longitud de contexto | No disponible en la model card; los ejemplos de `llama.cpp` usan `-c 16384` |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; pesos completos en BF16 en el repositorio base |

## Arquitectura y entrenamiento

La informacion disponible indica que Valrico-2B-v1 deriva de `google/gemma-4-E2B-it`, lo que situa la familia arquitectonica en la linea Gemma 4 de Google con capacidades multimodales (texto e imagen). El sufijo "E2B" y la mencion a parametros activos efectivos sugieren un diseno con activacion dispersa o comparticion de parametros, aunque la model card no detalla el mecanismo concreto ni la proporcion de expertos o capas activas por token.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El autor menciona un "Decision Index" de benchmarks publicos en el repositorio del modelo base, y la calibracion imatrix cubre dominios de texto, matematicas, codigo y decisiones estructuradas, lo que sugiere un enfasis en tareas de razonamiento y salida estructurada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat.
- Entrada multimodal de imagenes mediante el proyector `mmproj-Valrico-2B-v1-F16.gguf` (0,99 GB), que se combina con cualquiera de las cuantizaciones de texto.
- Modo de razonamiento conmutable ("thinking toggle") soportado en LM Studio y en la familia Gemma 4; la model card menciona etiquetas think.
- Razonamiento matematico y generacion de codigo, dominios incluidos explicitamente en la calibracion imatrix.
- Salidas de decision estructurada, segun la descripcion de la calibracion multidominio.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documenta soporte explicito de tool calling, function calling ni de flujos de agente multi-paso en la informacion disponible.
- Cobertura multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Asistente conversacional local en ingles: con la cuantizacion Q4_K_M (3,42 GB) el modelo cabe en GPUs de consumo de 6-8 GB y permite desplegar un chatbot multi-turno sin conexion, usando `llama-server` con `-c 16384` para conversaciones de contexto moderado.
- Analisis de imagenes en local: combinando cualquier cuantizacion con el proyector F16 se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o extraer informacion, sin enviar datos a servicios externos.
- Generacion de codigo asistida en entornos con recursos limitados: la calibracion imatrix incluye codigo, lo que favorece la calidad en Q4_K_M y superiores para autocompletado o explicacion de fragmentos en editores integrados via `llama.cpp`.
- Clasificacion y extraccion de decisiones estructuradas: el entrenamiento de la importance matrix sobre turnos de decision sugiere utilidad en tareas de enrutamiento, etiquetado o salida JSON controlada en pipelines de datos.
- Prototipado rapido en LM Studio: la instalacion con `lms get` y el emparejamiento automatico del proyector facilitan pruebas de concepto multimodales por parte de desarrolladores sin infraestructura GPU dedicada.
- Educacion y tutoria en ingles: el modo de razonamiento conmutable permite alternar entre respuestas directas y explicaciones paso a paso, util para asistencia en matematicas o resolucion de problemas.
- Despliegue en edge o portatiles: la variante IQ4_XS (3,29 GB) permite ejecucion en CPU o GPU integrada mediante `llama.cpp` u Ollama, adecuada para herramientas de escritorio con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los "Decision Index benchmarks publicos" del repositorio base `eppingt/Valrico-2B-v1`, pero no incluye cifras concretas ni comparaciones numericas en este repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia de texto: aproximadamente 3,3 GB (IQ4_XS), 3,4 GB (Q4_K_M), 3,6 GB (Q5_K_M), 3,8 GB (Q6_K) y 5,0 GB (Q8_0), a los que se suman el contexto KV cache y, en multimodal, 0,99 GB adicionales del proyector F16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores permiten contextos amplios y margen para el proyector. Para Q8_0 con contexto largo, se recomienda 8-12 GB.
- Cabe en GPU de consumo: si, desde GPUs de 6 GB en cuantizaciones bajas; con vision activa se recomienda al menos 8 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), LM Studio, Ollama (con limitaciones para el proyector multimodal) y cualquier runtime compatible con GGUF. Los ejemplos oficiales usan `-fa on -ngl 99 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-2B-v1-GGUF | 4,63B totales / ~2,3B activos (autor) | No disponible (ejemplos con 16k) | Si (proyector F16) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | Si (modelo origen) | Terminos de Gemma (no confirmado) | Pesos originales en Hugging Face |
| Alternativas de ~2-5B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con el modelo origen `google/gemma-4-E2B-it`, del que Valrico-2B-v1 deriva y cuya licencia original no se detalla en la informacion proporcionada. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de tamano similar.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Alucinacion: al ser un modelo pequeno (aproximadamente 2,3B parametros activos), el riesgo de fabricacion de hechos es mayor que en modelos de mayor escala; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Discrepancia de parametros: el autor declara 5,10B totales frente a los 4,63B de los safetensors del modelo base; conviene verificar la configuracion exacta antes de dimensionar infraestructura.
- Contexto no documentado: la longitud maxima de contexto no figura en la model card; los 16.384 tokens de los ejemplos son una configuracion de servidor, no necesariamente el limite del modelo.
- Ollama: el cargador GGUF de Hugging Face en Ollama tiene soporte limitado para proyectores `mmproj` separados de Gemma 4; la vision puede fallar y requerir LM Studio o `llama.cpp`.
- Tool calling y agentes: no se documenta soporte nativo; no debe asumirse para pipelines de agentes sin validacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 conviene revisar los terminos de la licencia original de Google, no incluidos en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria y mayor riesgo de defectos no detectados en las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF
- Modelo base: https://huggingface.co/eppingt/Valrico-2B-v1
- Modelo origen de Google: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizacion IQ4_XS: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-IQ4_XS.gguf
- Cuantizacion Q4_K_M: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q4_K_M.gguf
- Cuantizacion Q5_K_M: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q5_K_M.gguf
- Cuantizacion Q6_K: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q6_K.gguf
- Cuantizacion Q8_0: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q8_0.gguf
- Proyector multimodal F16: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/mmproj-Valrico-2B-v1-F16.gguf
