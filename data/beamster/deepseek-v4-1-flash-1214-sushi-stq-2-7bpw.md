# beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen
DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek-AI) realizada por el usuario beamster para el motor de inferencia sushi, un runtime nativo para Apple Silicon. El objetivo es reducir el peso del modelo lo suficiente como para que quepa residente en memoria en un Mac con 256 GB de RAM unificada, manteniendo una calidad cercana al modelo original.

El modelo es de arquitectura MoE (mixture of experts) y soporta la modalidad image-text-to-text, es decir, entrada combinada de imagen y texto. La cuantizacion emplea STQ (sushi tensor quantization) con codewords bidimensionales `pair1` para los expertos enrutados y `spec1` para el tronco y `lm_head`, con un promedio de 2,72 bits por peso en los expertos. La ventana de contexto alcanza hasta 1.048.576 tokens, lo que lo hace relevante para tareas de contexto largo en hardware de consumo Apple.

La relevancia actual radica en que permite ejecutar un modelo de gran escala (repo de 400,1 GB, con 183,5 GiB de pesos y 189,1 GiB de tablas Engram) en un Mac Studio de 256 GB, un escenario impensable con los pesos originales en FP8. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; base deepseek_v41 |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ `pair1` (2,72 bits promedio en expertos enrutados), STQ `spec1` (5 bits tronco, 6 bits `lm_head`), embedding 4-bit affine, Engram tables FP8 E4M3 con escalas E8M0, vision tower bf16 |
| Idiomas soportados | no disponibles (la model card no los detalla) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 400,1 GB; 372,6 GiB en disco) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE. Esta ficha corresponde a una cuantizacion post-entrenamiento, no a un entrenamiento nuevo. La cuantizacion se calibro sobre 906.240 tokens del corpus `6pCorpus-1m` usando capturas de Hessian por capas (layer-major). Los expertos enrutados (40 capas x 384) se almacenan con STQ `pair1` (codewords 2-D, `pair1-w16-v1`) con grupos de 3,5 / 3 / 2,5 bits por capa, en orden de tile pair-major. El tronco usa STQ `spec1` (`spec1-w15`) a 5 bits y el `lm_head` a 6 bits. El embedding es 4-bit affine y las tablas Engram se mantienen en los pesos originales FP8 E4M3 con escalas E8M0, transmitidas desde SSD.

Incluye DSpark con 3 etapas especulativas: los expertos de etapa usan STQ `pair1` a 2,5 bits y el tronco de etapa STQ `spec1` a 5 bits. Tambien incluye la torre de vision en bf16. La decodificacion especulativa (DSpark) es la innovacion tecnica destacable para acelerar la generacion. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante la torre de vision incluida en bf16.
- Razonamiento y matematicas: la evaluacion por categorias muestra KLD bajo en `math` (0,01598) y `reasoning` (0,04274).
- Generacion de codigo: KLD de 0,00702 en `code`, la mejor categoria.
- Contexto largo de hasta 1.048.576 tokens.
- Decodificacion especulativa con DSpark (3 etapas) para reducir latencia.
- Capacidades multilingues: la evaluacion incluye la categoria `multilingual` (KLD 0,05831), aunque no se detallan los idiomas concretos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos en local: con hasta 1.048.576 tokens de contexto, el modelo puede procesar libros, expedientes o repositorios completos en un Mac Studio de 256 GB sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistente de codigo en Apple Silicon: la categoria `code` obtiene el KLD mas bajo (0,00702), por lo que la cuantizacion degrada muy poco la generacion de codigo; puede integrarse en editores o CLI locales para autocompletado y explicacion de codigo.
- Razonamiento matematico asistido: el KLD en `math` (0,01598) y `stem` (0,02615) es bajo, lo que permite usarlo en tutoria o resolucion de problemas paso a paso con calidad cercana al modelo original.
- Procesamiento de imagenes con descripcion textual: al ser image-text-to-text con torre de vision bf16, sirve para extraer informacion de capturas, graficos o documentos escaneados y generar resumenes o respuestas sobre ellos.
- Generacion de texto creativo y narrativa: aunque la categoria `story` tiene el KLD mas alto (0,10565), sigue siendo util para borradores y generacion asistida donde no se exige fidelidad exacta al modelo original.
- Evaluacion e investigacion de cuantizacion: el modelo sirve como caso de estudio de STQ `pair1`/`spec1` y de decodificacion especulativa DSpark en hardware Apple, con metricas KLD publicadas por categoria para comparar tecnicas.
- Despliegue offline en Mac Studio: al caber residente en 256 GB, permite ejecutar un MoE de gran escala sin GPU dedicada, util en laboratorios o estudios con equipos Apple.

## Benchmarks y rendimiento
La model card publica metricas de calidad de la cuantizacion frente al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, evaluadas en `8cat 16×512` (16 prompts, 8.192 tokens, 7.855 posiciones hasta el primer EOS):

| Metrica | Valor |
|---|---|
| to-first-EOS Mean KLD | 0,047768 |
| to-first-EOS top-1 | 94,22% |
| Full-window Mean KLD | 0,054110 |
| Full-window top-1 | 94,06% |

Desglose por categoria (to-first-EOS KLD):

| Categoria | KLD |
|---|---:|
| code | 0,00702 |
| math | 0,01598 |
| stem | 0,02615 |
| reasoning | 0,04274 |
| multilingual | 0,05831 |
| design | 0,06032 |
| wikitext | 0,06591 |
| story | 0,10565 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el modelo esta dimensionado para residir completamente en un Mac con 256 GB de memoria unificada; el repo ocupa 400,1 GB en disco (372,6 GiB), de los cuales 183,5 GiB son pesos y 189,1 GiB son tablas Engram transmitidas desde SSD.
- GPU recomendadas: Apple Silicon con macOS 26.2 o posterior; el motor sushi es nativo de Apple Silicon. No se indican modelos concretos de Mac, aunque la model card menciona Mac Studios en los creditos.
- Cabe en GPU de consumo: no en GPUs NVIDIA consumer; esta pensado para Apple Silicon de gama alta con 256 GB.
- Opciones de despliegue: exclusivamente el motor sushi (https://github.com/beamivalice/sushi); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible (MoE, repo 400,1 GB) | 1.048.576 | MIT | Hugging Face, solo motor sushi |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | MIT (heredada) | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion introduce una degradacion adicional medible (KLD medio 0,047768 to-first-EOS), especialmente en `story` (0,10565) y `wikitext` (0,06591).
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero no se detallan los idiomas soportados ni su calidad por idioma.
- Restricciones de licencia: licencia MIT, permite uso comercial; el modelo base tambien es MIT.
- Requiere exclusivamente Apple Silicon con macOS 26.2 o posterior y el motor sushi; no es desplegable en GPUs NVIDIA ni en otros runtimes.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Las tablas Engram (189,1 GiB) se transmiten desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-12-15) sin validacion comunitaria.
- La evaluacion de calidad se limita a 16 prompts y 8.192 tokens, una muestra reducida.

## Enlaces
- Hugging Face: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor sushi: https://github.com/beamivalice/sushi
- Uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Perfil de STRML: https://github.com/STRML
