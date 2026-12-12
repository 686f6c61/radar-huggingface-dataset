# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ5e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ5e-mtp es una distribucion cuantizada y optimizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM para su ejecucion nativa en Apple Silicon mediante MLX y oMLX. Se trata de un modelo de arquitectura MoE (Mixture of Experts) y modalidad vision-lenguaje (image-text-to-text) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, derivado de la familia Qwen4-35B-A3B. Su proposito es ofrecer razonamiento token-eficiente, correccion permanente de fugas multilingues y decodificacion especulativa nativa en hardware de memoria unificada.

La relevancia de esta release radica en tres intervenciones tecnicas sobre el modelo base: primero, conserva el comportamiento de ThinkingCap, que reduce el numero de tokens de salida en trazas de razonamiento un 28,9% de media con una perdida de precision de solo 1,2 puntos porcentuales en la media macro de benchmarks; segundo, integra a nivel de pesos el parche de fuga multilingue de la LoRA de LPFchan, fusionado directamente en `lm_head` y en las capas de salida MTP; y tercero, preserva las cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa acelerada.

El resultado es un artefacto orientado a despliegue local en Mac con cuantizacion oQ5e guiada por imatrix, pensado para tareas agenticas, generacion de codigo, tool calling y comprension visual multilingue. La licencia es Apache 2.0 y el formato de pesos es MLX, lo que limita su uso fuera del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM) y cabezas MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (cuantizacion guiada por imatrix); el modelo base dispone de variantes oQ4e |
| Idiomas soportados | 58+ idiomas explicitos en 7 regiones (segun model card, tras el parche multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx, ecosistema oMLX) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, extendido con capacidades de vision (pipeline image-text-to-text) y con cabezas de Multi-Token Prediction (MTP). La release incorpora la version actualizada de la arquitectura MTP alineada con el upstream oficial, lo que permite decodificacion especulativa nativa con una media de aproximadamente 2,55 tokens draft aceptados por paso.

Sobre el modelo base ThinkingCap se aplican dos intervenciones adicionales. Por un lado, se fusiona a nivel de pesos la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.2) mediante regresion Ridge en forma cerrada sobre las activaciones ocultas, sin descenso de gradiente, integrándose directamente en `output.weight` y en las capas de salida compartidas por las cabezas MTP. Por otro lado, se aplica cuantizacion oQ5e guiada por una importance matrix calibrada sobre tool calling agentico, sintaxis de codigo y espacios de tokens multimodales. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion exacta del dataset original.

## Capacidades

- Generacion de texto y razonamiento profundo con trazas de pensamiento token-eficientes (etiquetas think), con reduccion media del 28,9% en tokens de salida.
- Razonamiento matematico y cientifico de nivel avanzado (GPQA-Diamond, ERQA en los benchmarks reportados).
- Generacion y edicion de codigo, incluyendo tareas de ingenieria de software (SWE-bench Pro, DeepSWE, Terminal-Bench 2.1).
- Comprension visual de imagenes (pipeline image-text-to-text, evaluado en RealWorldQA y ERQA).
- Tool calling y function calling para flujos agenticos (evaluado en tau2-bench).
- Razonamiento multi-paso y uso de agentes en entornos de terminal y herramientas.
- Soporte multilingue ampliado a 58+ idiomas en 7 regiones, con supresion de fugas de Hanzi, glifos Unicode rotos y palabras en ingles en prosa latina (reduccion del 38,5% al 0,0% en pruebas de latin europeo).
- Decodificacion especulativa nativa mediante cabezas MTP (~2,55 tokens draft aceptados por paso).
- Modo de pensamiento con esfuerzo configurable (xhigh, high, segun la tabla de comparacion de esfuerzo).

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar, revisar y refactorizar codigo en un entorno MLX sin conexion, aprovechando la cuantizacion oQ5e y la decodificacion especulativa MTP para reducir latencia en Apple Silicon.
- Automatizacion agentica de terminal: con resultados de 84,55% en Terminal-Bench 2.1 y soporte de tool calling, es adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos multi-herramienta.
- Atencion al cliente multilingue: el parche de fuga de scripts permite generar respuestas en mas de 58 idiomas sin contaminacion de caracteres Hanzi ni glifos rotos, algo critico en produccion para mercados europeos y latinoamericanos.
- Analisis de documentos con imagenes: al ser un VLM image-text-to-text, puede extraer informacion de capturas, diagramas y formularios, combinando vision con razonamiento token-eficiente.
- Ingenieria de software asistida en pipelines: con 84,31% en SWE-bench Pro, puede integrarse en flujos de revision de parches y resolucion de issues, aunque su formato MLX limita el despliegue a estaciones Apple.
- Razonamiento cientifico y educativo: con 84,22% en GPQA-Diamond y trazas de pensamiento mas concisas, es util para tutoria o asistencia en dominios de fisica, quimica y biologia a nivel graduado.
- Procesamiento por lotes en Mac Studio: la memoria unificada y la cuantizacion oQ5e permiten ejecutar tareas de generacion y analisis multimodal en lote sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando Qwen4-35B-A3B base frente a ThinkingCap-Qwen4-35B-A3B (modelo base de esta release):

| Benchmark | Precision base | Precision ThinkingCap | Tokens salida base | Tokens salida ThinkingCap | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| tau2-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparacion de esfuerzo de pensamiento (parcial, la model card esta truncada):

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens salida medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |

No se han publicado en la informacion disponible resultados de benchmarks especificos de la version cuantizada oQ5e-mtp ni del parche multilingue fusionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma explicita; con 35.000 millones de parametros en oQ5e (aproximadamente 5-6 bits por peso) se situaria en el entorno de 25-30 GB, aunque esta cifra es una estimacion y no un dato publicado.
- GPU recomendadas: exclusivamente Apple Silicon con memoria unificada (series M1/M2/M3/M4 y variantes Pro, Max y Ultra), dado que la libreria es MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente; no es compatible con GPUs NVIDIA o AMD en su formato actual.
- Opciones de despliegue: MLX, oMLX y MLX-VLM; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de pesos.
- Latencia y throughput: la model card reporta aproximadamente 2,55 tokens draft aceptados por paso gracias a MTP, pero no se ofrecen cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ5e-mtp | 35B | ~3B | no disponible | Apache 2.0 | MLX | Vision, MTP, parche multilingue, solo Apple Silicon |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | safetensors y otros | Modelo original sin ThinkingCap ni parche multilingue |
| ThinkingCap-Qwen4-35B-A3B | 35B | ~3B | no disponible | no disponible | safetensors | Razonamiento token-eficiente sin parche multilingue ni MTP optimizado |
| Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | 35B | ~3B | no disponible | no disponible | MLX | Variante oQ4e con parche multilingue, sin ThinkingCap |

No se dispone de datos de benchmarks de las variantes comparadas mas alla de los ya recogidos en la tabla de rendimiento.

## Limitaciones y advertencias

- La cuantizacion oQ5e introduce perdida de precision respecto al modelo en precision completa; no se han publicado benchmarks de esta variante concreta.
- El parche multilingue se valido principalmente en pruebas de latin europeo y aleman; su eficacia en otros scripts (arabe, devanagari, cirilico) no esta cuantificada en la informacion disponible.
- DeepSWE cae 6,86 puntos porcentuales respecto al base (59,07 a 52,21), lo que sugiere degradacion en tareas de ingenieria de software de alta complejidad.
- El modelo esta empaquetado exclusivamente en formato MLX, por lo que no es desplegable en infraestructura NVIDIA, AMD ni en la mayoria de plataformas cloud estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas agenticas donde el modelo ejecuta acciones.
- No se dispone de informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y los artefactos intermedios pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- La model card esta truncada en la seccion de comparacion de esfuerzo de pensamiento, por lo que faltan datos de configuraciones intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ5e-mtp
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Parche multilingue de referencia: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Demo interactiva e investigacion de Yeowool Suh: https://lost.plus/qwen4-lora?lang=en
