# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ5e-MLX-MTP

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ5e-MLX-MTP es una distribucion cuantizada y optimizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM. Se trata de un modelo de lenguaje multimodal (image-text-to-text) con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones (56.800 millones contando cabezas y modulos auxiliares segun los safetensors). La distribucion esta pensada especificamente para Apple Silicon mediante el framework MLX y el runtime oMLX.

El modelo base ThinkingCap, desarrollado por BottleCap AI, parte de Qwen4-35B-A3B y lo afina para reducir la verbosidad de las trazas de razonamiento (etiquetas think) sin perder precision en tareas complejas y agenticas. Esta version concreta aplica cuantizacion oQ5e (5 bits) guiada por una importance matrix (imatrix) calibrada sobre tool calling, sintaxis de codigo y espacios de tokens multimodales, y preserva los modulos nativos de Multi-Token Prediction (MTP) para decodificacion especulativa.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible recortar cerca del 29% de tokens de salida manteniendo una precision macro-media del 76,7% frente al 77,9% del modelo base; por otro, ofrece inferencia con memoria unificada de Apple Silicon a partir de 24 GB, con aceleracion nativa de decodificacion especulativa (unas 2,55 fichas aceptadas por paso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con Multi-Token Prediction (MTP), formato MLX |
| Parametros totales | 56.823.261.843 (safetensors); ~35B segun la model card del modelo base |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (5 bits) con importance matrix (imatrix) |
| Idiomas soportados | no disponible (la model card advierte sobre generacion multilingue y el bug de presence_penalty) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capacidades de vision (pipeline image-text-to-text) que activa aproximadamente 3.000 millones de parametros por token sobre 35.000 millones totales. ThinkingCap anade un proceso de ajuste orientado a la eficiencia de razonamiento: en lugar de generar trazas think exhaustivas, produce trazas mas concisas manteniendo el rendimiento en matematicas, codigo y comprension visual. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica principal de esta distribucion es la preservacion de los modulos nativos de Multi-Token Prediction (MTP), que habilitan decodificacion especulativa dentro de MLX y oMLX sin sobrecarga de fallback, con una media de aproximadamente 2,55 fichas borrador aceptadas por paso. Sobre esa base, KeyAI-LLM aplica cuantizacion oQ5e de 5 bits guiada por imatrix, calibrada especificamente sobre tool calling agentico, sintaxis de codigo y tokens multimodales para proteger la precision en esos dominios. El resultado es un peso de aproximadamente 41,9 GB en el repositorio, disenado para inferencia zero-copy sobre memoria unificada de Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (reasoning_effort xhigh, high, low).
- Razonamiento eficiente en tokens: reduccion media del 28,9% en tokens de salida frente al modelo base, con picos del 47,4% en GPQA-Diamond.
- Vision y comprension de imagenes: pipeline image-text-to-text, con soporte de procesamiento multi-imagen.
- Codigo y tareas de ingenieria de software: evaluado en SWE-bench Pro, Terminal-Bench 2.1 y DeepSWE.
- Tool calling y function calling: calibracion de cuantizacion orientada a tool calling agentico y evaluacion en τ²-bench.
- Razonamiento agentico multi-paso y ejecucion en terminal.
- Matematicas y razonamiento cientifico de nivel avanzado (GPQA-Diamond, ERQA).
- Decodificacion especulativa nativa mediante MTP para mayor throughput en Apple Silicon.
- Capacidades multilingues: no documentadas en detalle; la model card solo advierte sobre el comportamiento con presence_penalty en idiomas distintos del ingles.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede integrarse en editores o CLIs mediante MLX, aprovechando el tool calling y la reduccion de tokens de razonamiento para acelerar iteraciones en un portatil con 32 GB de memoria unificada.
- Agente de terminal automatizado: con resultados en Terminal-Bench 2.1 del 84,55%, es adecuado para pipelines que ejecutan comandos, interpretan salidas y corrigen errores en multiples pasos.
- Revision de pull requests y parches: sus resultados en SWE-bench Pro (84,31%) permiten usarlo para analizar diffs, proponer correcciones y verificar cambios en repositorios reales.
- Atencion al cliente multimodal: al aceptar image-text-to-text, puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno; conviene fijar presence_penalty=0.0 si la conversacion no es en ingles.
- Analisis de documentos e imagenes tecnicas: la ventana de contexto no esta documentada, pero el modelo esta recomendado para procesamiento multi-imagen con 32-36 GB de memoria unificada, lo que encaja en tareas de extraccion de datos de diagramas o capturas.
- Prototipado de agentes con tool calling en estaciones de trabajo Apple: la calibracion imatrix sobre tool calling y la decodificacion especulativa MTP reducen la latencia en bucles agenticos que invocan APIs repetidamente.
- Evaluacion de razonamiento cientifico en local: con un 84,22% en GPQA-Diamond y trazas de razonamiento mas cortas, sirve para experimentos de investigacion que requieren ejecucion privada sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando Qwen4-35B-A3B base frente a ThinkingCap-Qwen4-35B-A3B (el modelo base de esta distribucion cuantizada):

| Benchmark | Precision (base) | Precision (ThinkingCap) | Tokens salida (base) | Tokens salida (ThinkingCap) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| τ²-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparativa por esfuerzo de razonamiento:

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens salida medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |
| Base · low | 73,75% | -4,20 pp | 30.369 | 51,4% |
| ThinkingCap · xhigh | 76,70% | -1,25 pp | 35.161 | 28,9% |
| ThinkingCap · high | 74,08% | -3,87 pp | 26.095 | 56,6% |
| ThinkingCap · low | 69,99% | -7,96 pp | 19.446 | 69,0% |

No se han publicado en la informacion disponible resultados de benchmarks especificos de esta distribucion oQ5e-MLX-MTP frente al modelo base sin cuantizar.

## Requisitos de hardware

- Memoria unificada minima: 24 GB en Apple Silicon, suficiente para contextos estandar y resoluciones moderadas.
- Memoria unificada recomendada: 32-36 GB o mas para contexto largo, procesamiento multi-imagen y throughput concurrente alto.
- Plataforma: exclusivamente Apple Silicon con memoria unificada; no esta pensado para GPU NVIDIA ni AMD.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato MLX.
- Despliegue: mlx-vlm, mlx, omlx y la aplicacion oMLX Desktop; instalacion con pip install -U mlx-vlm mlx omlx.
- Throughput: la model card cita aproximadamente 2,55 fichas borrador aceptadas por paso gracias a MTP, sin cifras absolutas de tokens por segundo.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ5e-MLX-MTP (este) | ~35B (56,8B en safetensors) | ~3B | no disponible | Apache 2.0 | MLX safetensors 5 bits | Orientado a Apple Silicon, MTP nativo |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | ~35B | ~3B | no disponible | Apache 2.0 | safetensors sin cuantizar | Modelo base; mayor huella de memoria, sin optimizacion MLX |
| Qwen/Qwen4-35B-A3B | ~35B | ~3B | no disponible | no disponible en la informacion | no disponible | Modelo original; mas verboso en razonamiento (49.547 tokens medios frente a 35.161) |

No se dispone de datos de benchmarks de esta distribucion cuantizada que permitan una comparacion directa con alternativas de 5 bits en otros formatos.

## Limitaciones y advertencias

- Bug critico con presence_penalty: con el valor recomendado por Qwen (1.5) en idiomas distintos del ingles se produce corrupcion de tokens entre idiomas; en aleman y frances las fugas de caracteres extranjeros pasan del 25% al 70%, y en japones la densidad de fugas (chino o hangul) se multiplica por 13,8. Es obligatorio usar presence_penalty=0.0 en generacion no inglesa.
- Perdida de precision por cuantizacion: la model card no publica benchmarks de esta variante oQ5e, por lo que la degradacion real frente al modelo sin cuantizar es desconocida.
- Caida notable en DeepSWE: 52,21% frente al 59,07% del base, la mayor perdida entre los benchmarks reportados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue esta explicitamente marcado como problematico.
- Longitud de contexto no disponible, lo que dificulta planificar cargas de contexto largo.
- Dependencia de plataforma: solo ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con vLLM o TGI.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del modelo original Qwen4.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-oQ5e-MLX-MTP
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Analisis comunitario citado sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
