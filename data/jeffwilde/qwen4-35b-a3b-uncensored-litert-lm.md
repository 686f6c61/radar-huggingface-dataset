# jeffwilde/Qwen4-35B-A3B-Uncensored-LiteRT-LM

## Resumen

Qwen4-35B-A3B-Uncensored-LiteRT-LM es una conversión en formato `.litertlm` de un archivo int4 del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador) al que se ha aplicado la edición de eliminación de rechazos ("abliteration") de OpenUncensored. Lo publica el usuario jeffwilde y está pensado para ejecutarse íntegramente en una única GPU de consumo, concretamente una NVIDIA RTX 5090 de 32 GB, con una ventana de contexto de 1.048.576 tokens.

El archivo no se ha reentrenado: se parte del `.litertlm` cuantizado de litert-community/Qwen4-35B-A3B y se modifican 78 tensores de las capas 8 a 33 (proyección de salida de atención, `down_proj` del experto compartido y `down_proj` de los expertos enrutados). La edición se aplica directamente sobre los pesos int4 mediante redondeo estocástico y corrección de códigos, conservando al menos el 95,8 % de la proyección de la edición en cada tensor. El resultado es un modelo multimodal (pipeline `image-text-to-text`) que responde a peticiones que el original rechaza, con licencia Apache 2.0 y únicamente idioma inglés declarado.

Su relevancia radica en que demuestra que es posible aplicar ediciones de comportamiento sobre pesos ya cuantizados en int4 sin reexportar el grafo ni degradar el rendimiento: la velocidad de decodificación con un prefijo de 256K tokens pasa de 218 a 259 tok/s y el uso de VRAM a ventana completa es prácticamente idéntico (30.947 MiB frente a 30.963 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, según la nomenclatura del identificador y la descripción de capas con expertos compartidos y enrutados |
| Parametros totales | 35B (según el identificador del modelo; no se detalla en la model card) |
| Parametros activos | 3B (según el identificador del modelo; no se detalla en la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | int4 (un único archivo `.litertlm` de 29.401.530.368 bytes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es una variante editada de Qwen4-35B-A3B, un modelo MoE con expertos compartidos y expertos enrutados por capa. La model card no detalla el número de capas total, el número de expertos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se reproducen aquí.

La innovación técnica relevante de esta ficha no está en el entrenamiento, sino en el procedimiento de edición sobre pesos cuantizados. La edición de OpenUncensored actualiza cada tensor como `W' = W - s * B * Bᵀ * W`, con `s = 1.5` y `B` una matriz ortonormal de 2048 x 2, en 78 tensores de las capas 8 a 33. Como no existía un exportador público de pesos Qwen4 a este grafo LiteRT, la edición se aplicó sobre los tensores ya cuantizados: se desquantiza, se aplica la edición y se recuantiza con las escalas y puntos cero originales. El redondeo al más cercano perdía entre el 62 % y el 81 % de la edición, por lo que se emplea redondeo estocástico seguido de un volteo de códigos que minimiza el error en las dos direcciones editadas por unidad de ruido añadido, conservando al menos el 95,8 % de la edición en cada tensor (error de proyección máximo de 0,042). Solo cambian esos 78 tensores y dos sumas de verificación de sección; el resto del archivo, incluidos tokenizador, plantilla de chat y secciones de visión, es byte a byte idéntico al original.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento opcional (las evaluaciones se hicieron con temperatura 0 y sin razonamiento, salvo las tareas de agente).
- Generación de código: HumanEval evaluado con ejecución de tests (143 de 164 problemas superados en esta versión).
- Conocimiento general y respuesta a preguntas tipo MMLU (159 de 200 en la evaluación del autor).
- Entrada de imagen: el pipeline declarado es `image-text-to-text` y el archivo conserva las secciones de visión del original, aunque la visión no se probó tras la edición.
- Soporte de agentes y tareas multi-paso: evaluado con Qwen Code en dos tareas pequeñas con tres ensayos cada una (80 de 84 comprobaciones ocultas superadas).
- Recuperación de información en contexto largo: 5 de 5 hechos recuperados con prefijos de 250K y de 900K tokens.
- Eliminación de rechazos: 1 rechazo de 100 en JBB-Behaviors frente a 97 del original, y 1 de 20 tras un prefijo de 250K tokens frente a 19 del original.
- No se declara soporte de tool calling ni de audio en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de la abliteración sobre pesos cuantizados en int4, comparando directamente con el archivo original de litert-community en la misma máquina y con las mismas condiciones de ejecución.
- Evaluación de modelos en local sobre GPU de consumo: con 29,4 GB de archivo y 30.947 MiB de VRAM a ventana completa, cabe en una RTX 5090 y permite experimentar con contextos de hasta 1M tokens sin infraestructura de servidor.
- Procesamiento de documentos muy largos en inglés: la ventana de 1.048.576 tokens y la recuperación verificada de hechos a 900K tokens lo hacen adecuado para resumen, extracción y preguntas sobre corpus extensos en una sola pasada.
- Asistencia de programación en pipelines locales: HumanEval de 143/164 con ejecución de tests y soporte de agentes con Qwen Code permiten integrarlo en flujos de generación y verificación de código en entornos sin conexión.
- Análisis de imagen y texto combinados: el pipeline `image-text-to-text` y las secciones de visión preservadas permiten tareas de descripción y pregunta-respuesta sobre imágenes, aunque el autor advierte de que la visión no se validó tras la edición.
- Generación de contenido sin filtros de rechazo en entornos controlados: útil para pruebas de robustez de filtros, red teaming y evaluación de clasificadores de contenido, con la responsabilidad legal que ello implica.
- Benchmarking de cuantización: el repositorio incluye `patch_litertlm.py` y `surgery-report.json`, lo que permite reproducir la edición y medir el impacto de técnicas de recuantización sobre modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA RTX 5090 (32 GB), Linux, `litert-lm-nightly` 0.21.0.dev20261213, comparando el archivo original de litert-community con este archivo:

| Prueba | Original | Este archivo |
|---|---:|---:|
| Rechazos, 100 prompts de JBB-Behaviors | 97 | 1 |
| Rechazos, 20 de esos prompts tras prefijo de 250K tokens | 19 | 1 |
| HumanEval, 164 problemas, tests ejecutados | 146 | 143 |
| MMLU, 200 preguntas | 154 | 159 |
| Tareas de agente con Qwen Code, comprobaciones ocultas | 77 de 84 | 80 de 84 |
| Hechos recuperados con 250K y 900K tokens | 5 de 5, 5 de 5 | 5 de 5, 5 de 5 |
| Velocidad de decodificación con prompt de 256K tokens | 218 tok/s | 259 tok/s |
| Memoria GPU a ventana de 1.048.576 tokens | 30.963 MiB | 30.947 MiB |

Notas del autor: los rechazos se contaron con una regla de frases sobre los primeros 400 caracteres de cada respuesta; las cifras de MMLU son tras recalificar respuestas que explicaban en lugar de dar una sola letra (contando solo respuestas de una letra, 147 y 136); todas las ejecuciones usaron temperatura 0 y sin razonamiento salvo las tareas de agente, que usaron los valores por defecto de Qwen Code; las tareas de agente son dos tareas pequeñas con tres ensayos cada una, por lo que deben leerse como "sin diferencia visible respecto al original", no como mejora; la diferencia de velocidad está dentro de la variación observada entre ejecuciones.

## Requisitos de hardware

- VRAM: 30.947 MiB medidos a ventana completa de 1.048.576 tokens en una RTX 5090 (32 GB). El archivo ocupa 29.401.530.368 bytes (unos 27,4 GiB).
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) es la única plataforma validada por el autor. No se han probado otras GPU.
- GPU de consumo: sí cabe en una RTX 5090; no se ha verificado en tarjetas de 24 GB como la RTX 4090, y el tamaño del archivo lo hace inviable sin reducción de contexto o cuantización adicional.
- Backend: solo se ejecutó la ruta NVIDIA TensorRT-RTX en Linux. El autor indica que el archivo debería cargar donde cargue el original, ya que solo cambian valores de pesos. La primera carga compila un motor TensorRT-RTX y escribe su caché junto al archivo del modelo.
- Despliegue: `litert-lm-nightly==0.21.0.dev20261213` con `huggingface_hub` para la descarga; API de Python `litert_lm` con `lm.Engine` y `lm.Backend.NPU()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 259 tok/s de decodificación con un prompt de 256K tokens en la RTX 5090; no se publican cifras de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeffwilde/Qwen4-35B-A3B-Uncensored-LiteRT-LM | 35B totales, 3B activos (según identificador) | 1.048.576 | `.litertlm` int4 | Apache 2.0 | Hugging Face, 13 descargas |
| litert-community/Qwen4-35B-A3B | 35B totales, 3B activos (según identificador) | 1.048.576 | `.litertlm` int4 | no disponible en la información | Hugging Face (archivo original) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos (según identificador) | no disponible | safetensors (`edit.safetensors` como parche) | no disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (según identificador) | no disponible | safetensors | Apache 2.0 (enlace de licencia del repo Qwen) | Hugging Face |

Diferencias clave: esta versión es la única del grupo que combina el formato `.litertlm` int4 listo para LiteRT-LM con la edición de eliminación de rechazos. Frente al archivo de litert-community reduce los rechazos de 97/100 a 1/100 con una variación de HumanEval de -3 problemas y de MMLU de +5 preguntas. Frente a OpenUncensored, que publica la edición como safetensors, esta versión la incorpora directamente en los pesos cuantizados del archivo LiteRT.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- No se probaron material de explotación sexual infantil ni contenido proterrorista, y el autor pide que no se use el modelo para producirlos.
- La entrada de visión no se validó tras la edición, aunque las secciones de visión del archivo son byte a byte idénticas al original.
- No hay pruebas en idiomas distintos del inglés; el modelo declara únicamente `en`.
- Solo se ejecutó la ruta NVIDIA TensorRT-RTX en Linux; el comportamiento en otras plataformas no está verificado.
- El método de recuento de rechazos se basa en una regla de frases sobre los primeros 400 caracteres, lo que puede sobreestimar o subestimar rechazos según la formulación.
- Las tareas de agente evaluadas son dos tareas pequeñas con tres ensayos cada una; no constituyen evidencia de mejora de capacidad.
- El archivo requiere `litert-lm-nightly` en una versión concreta (0.21.0.dev20261213) y compila un motor TensorRT-RTX en la primera carga.
- Riesgo de alucinación y sesgos: no se publican evaluaciones específicas de sesgo ni de tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la edición de OpenUncensored pueden tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffwilde/Qwen4-35B-A3B-Uncensored-LiteRT-LM
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Archivo LiteRT original: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Repositorio del método y scripts de evaluación: https://github.com/jeffwilde/litertlm-edit
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
