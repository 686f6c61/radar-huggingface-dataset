# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ8e-MLX-MTP

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ8e-MLX-MTP es una distribucion cuantizada y optimizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM. Se trata de un modelo de lenguaje y vision (VLM) de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales, de los que unos 3.000 millones se activan por token. Esta version concreta aplica cuantizacion de 8 bits (esquema oQ8e guiado por importance matrix) y conserva los modulos nativos de Multi-Token Prediction (MTP) para acelerar la decodificacion especulativa en Apple Silicon mediante MLX y oMLX.

El modelo base ThinkingCap, desarrollado por BottleCap AI sobre Qwen4-35B-A3B, esta disenado para reducir la verbosidad de las trazas de razonamiento manteniendo la precision en tareas complejas y agenticas. Segun los datos del autor, consigue una reduccion media del 29% en tokens de salida (hasta un 47% en GPQA-Diamond) con una precision media macro del 76,7% frente al 77,9% del modelo base.

Su relevancia actual radica en dos factores: la eficiencia de tokens en modos de razonamiento (con niveles de esfuerzo configurables: low, high y xhigh) y la optimizacion especifica para hardware Apple con memoria unificada, lo que permite ejecutar un modelo MoE de ~57.000 millones de parametros reales (segun safetensors) en equipos de sobremesa con 36-64 GB de memoria unificada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM), modulos MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); ~35B nominales en el nombre del modelo |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e con importance matrix / imatrix) |
| Idiomas soportados | no disponible (la model card advierte sobre corrupcion de tokens en aleman, frances, checo y japones con presencia_penalty por defecto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 62,1 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon con memoria unificada |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capacidad de vision (procesa imagen y texto, pipeline image-text-to-text), derivado de Qwen4-35B-A3B. La variante ThinkingCap de BottleCap AI se entrena o ajusta para producir trazas de razonamiento mas concisas: en lugar de generar cadenas de pensamiento largas, comprime el numero de tokens de salida manteniendo el rendimiento en tareas de matematicas, codigo y comprension visual. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de esta distribucion es la conservacion de los modulos nativos de Multi-Token Prediction (MTP) actualizados, que habilitan decodificacion especulativa nativa con una media de aproximadamente 2,55 tokens borrador aceptados por paso en Apple Silicon. La cuantizacion oQ8e se calibra con una importance matrix sobre espacios de tool calling agentico, sintaxis de codigo y tokens multimodales, con el objetivo de preservar la precision en esas areas criticas. La ejecucion se apoya en MLX con inferencia de memoria unificada de copia cero y kernels nativos para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (low, high, xhigh).
- Razonamiento matematico y resolucion de problemas complejos (evaluado en GPQA-Diamond).
- Generacion y edicion de codigo (evaluado en SWE-bench Pro, DeepSWE y Terminal-Bench 2.1).
- Comprension visual: procesamiento de imagenes junto con texto (pipeline image-text-to-text, evaluado en RealWorldQA y ERQA).
- Tool calling y function calling para flujos agenticos (evaluado en tau2-bench).
- Razonamiento multi-paso y uso de agentes en entornos de terminal y desarrollo.
- Modo de pensamiento conciso (ThinkingCap) con etiquetas think y reduccion de tokens de salida.
- Decodificacion especulativa nativa mediante modulos MTP.
- Capacidades multilingues: no confirmadas; la model card advierte de corrupcion de tokens en varios idiomas con los parametros por defecto.

## Casos de uso

- Razonamiento cientifico y tecnico de alta exigencia: el modelo mantiene un 84,22% en GPQA-Diamond con un 47,4% menos de tokens de salida, lo que lo hace adecuado para pipelines de preguntas y respuestas expertas donde el coste por token importa.
- Agentes de terminal y automatizacion de DevOps: con 84,55% en Terminal-Bench 2.1 y soporte de tool calling, puede integrarse en flujos que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Ingenieria de software asistida: con 84,31% en SWE-bench Pro, es util para resolver issues reales de repositorios, generar parches y ejecutar tareas de refactorizacion guiadas por tests.
- Analisis de documentos e imagenes en local: al ser un VLM con 82,14% en RealWorldQA, permite describir capturas, extraer informacion de diagramas y responder preguntas sobre imagenes sin enviar datos a la nube, ejecutandose en Apple Silicon.
- Atencion al cliente agentica multi-turno: con soporte de function calling y 82,40% en tau2-bench, puede gestionar conversaciones que requieren consultar APIs, reservar recursos o escalar a humanos.
- Inferencia local en estaciones de trabajo Mac: gracias a la cuantizacion de 8 bits y a la memoria unificada, permite desplegar un MoE de gran tamano en un Mac Studio con 64 GB para prototipado y desarrollo sin GPU dedicada.
- Evaluacion y experimentacion con razonamiento eficiente: los modos de esfuerzo permiten ajustar el equilibrio entre precision y coste (por ejemplo, ThinkingCap en high reduce un 56,6% los tokens con una perdida de 3,87 puntos porcentuales).

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando Qwen4-35B-A3B base frente a ThinkingCap-Qwen4-35B-A3B:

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

Comparativa de esfuerzo de razonamiento:

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base xhigh | 77,94% | — | 49.547 | — |
| Base high | 75,27% | -2,68 pp | 38.945 | 36,9% |
| Base low | 73,75% | -4,20 pp | 30.369 | 51,4% |
| ThinkingCap xhigh | 76,70% | -1,25 pp | 35.161 | 28,9% |
| ThinkingCap high | 74,08% | -3,87 pp | 26.095 | 56,6% |
| ThinkingCap low | 69,99% | -7,96 pp | 19.446 | 69,0% |

No se han publicado en la informacion disponible benchmarks especificos de esta variante cuantizada oQ8e-MLX-MTP frente a los pesos sin cuantizar.

## Requisitos de hardware

- VRAM/memoria: al ser un modelo MLX para Apple Silicon, requiere memoria unificada, no VRAM de GPU dedicada. Minimo 36 GB de memoria unificada para contextos estandar y resoluciones moderadas; recomendado 48-64 GB o mas para contexto largo, multiples imagenes y concurrencia alta.
- GPU recomendadas: Apple Silicon (series M con memoria unificada). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en consumer: si, en equipos Apple con 36 GB o mas de memoria unificada (por ejemplo Mac Studio o MacBook Pro de gama alta).
- Opciones de despliegue: MLX, mlx-vlm, oMLX (aplicacion de escritorio con interfaz grafica y aceleracion nativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: la model card indica aceleracion sustancial en tokens por segundo gracias a MTP (~2,55 tokens borrador aceptados por paso), pero no se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ8e-MLX-MTP | ~56,8B (safetensors) | ~3B | no disponible | Apache 2.0 | Cuantizado 8 bits, MLX, MTP, VLM |
| Qwen4-35B-A3B (base) | ~35B nominales | ~3B | no disponible | no disponible | Referencia de benchmarks; mayor verbosidad |
| ThinkingCap-Qwen4-35B-A3B (sin cuantizar) | ~35B nominales | ~3B | no disponible | Apache 2.0 | Precision de referencia (77,9% macro) |
| Modelos MoE de ~30-40B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos adicionales en la informacion |

La comparativa con alternativas de otros fabricantes no puede completarse con rigor porque la informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Bug critico de presencia_penalty en idiomas distintos del ingles: con el valor recomendado por defecto (1,5) se produce corrupcion de tokens entre idiomas; en aleman y frances las tasas de fuga de caracteres extranjeros pasan del 25% al 70%, y en japones la densidad de fugas (chino o hangul) se multiplica por 13,8. Es obligatorio usar presencia_penalty=0,0 para generacion no inglesa.
- Idiomas soportados no documentados oficialmente; el comportamiento multilingue es fragil segun la propia model card.
- Perdida de precision respecto al base: 76,7% frente a 77,9% de media macro; en DeepSWE la caida es notable (59,07 a 52,21).
- La cuantizacion de 8 bits puede introducir degradaciones adicionales no medidas en los benchmarks publicados (que corresponden al modelo sin cuantizar).
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con documentos largos.
- Dependencia de hardware Apple Silicon: no es desplegable en GPU NVIDIA/AMD con las herramientas indicadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B antes de produccion.
- El modelo es muy reciente (publicado el 2026-12-10) y cuenta con 2 descargas y 0 likes, por lo que la validacion de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ8e-MLX-MTP
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Analisis de la comunidad sobre el bug de presencia_penalty: https://x.com/bebuu_ai/status/2129860661790527731
