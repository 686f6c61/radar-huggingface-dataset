# mradermacher/IteraCoder-2B-Adaptive-GGUF

## Resumen

IteraCoder-2B-Adaptive es un modelo de lenguaje especializado en programación y tareas de agente (SWE-agent, tool use) desarrollado por IteraCompute. Se distribuye aquí como repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo original en transformers. Con aproximadamente 1.940 millones de parámetros (1.942.653.248 según safetensors), se posiciona en la gama compacta, lo que permite su despliegue en hardware de consumo.

El modelo se construye sobre una arquitectura de la familia Qwen 3.5 (etiquetas qwen3.5 y qwen3_5), e incorpora rasgos declarados como razonamiento adaptativo (adaptive-reasoning), soporte multimodal (multimodal, con fichero mmproj en las cuantizaciones), predicción multi-token (mtp) y ajuste fino mediante LoRA y ORPO sobre un dataset propio de SFT y agentes (IteraCoder-Adaptive-Agent-SFT-ORPO). Está pensado para generación de código, function calling y flujos agénticos de varios pasos.

Su relevancia actual radica en ofrecer capacidades de agente y tool calling en un tamaño de 2B que cabe en GPUs de consumo y en CPU, con licencia Apache 2.0 y cuantizaciones que van desde 1,1 GB (Q2_K) hasta 4,0 GB (f16). Los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (qwen3_5), con rasgos declarados de razonamiento adaptativo y predicción multi-token (mtp); multimodal con proyector mmproj |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 para la parte multimodal |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es IteraCompute/IteraCoder-2B-Adaptive, un transformer de la familia Qwen 3.5 según las etiquetas del repositorio. La model card del repositorio de cuantizaciones no detalla la composición del dataset ni el número de tokens de entrenamiento. Sí se declara que el ajuste se realizó con LoRA y ORPO (Odd Ratio Preference Optimization) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a SFT y comportamiento agéntico. Las etiquetas indican además soporte multimodal (con fichero mmproj separado en GGUF) y predicción multi-token (mtp), aunque no se ofrecen detalles técnicos sobre su implementación.

Este repositorio concreto no entrena el modelo: solo contiene cuantizaciones estáticas generadas con llama.cpp a partir del modelo original. No se indica que existan cuantizaciones ponderadas/imatrix en el momento de la publicación.

## Capacidades

- Generación de código y asistencia a programación (etiquetas coding, swe-agent).
- Tool calling y function calling, con etiquetas explícitas tool-use y function-calling.
- Comportamiento agéntico multi-paso orientado a tareas de ingeniería de software (swe-agent).
- Razonamiento adaptativo (adaptive-reasoning): la etiqueta sugiere modos de razonamiento configurables o variables según la tarea, aunque no se detalla el mecanismo.
- Capacidades multimodales declaradas (etiqueta multimodal y ficheros mmproj en las cuantizaciones).
- Predicción multi-token (mtp) declarada como rasgo del modelo.
- Multilingüe limitado a inglés y chino (en, zh).
- Conversacional (etiqueta conversational).

## Casos de uso

- Asistente de código en IDE: el modelo puede completar y explicar fragmentos de código en inglés o chino, y su tamaño de ~2B permite ejecución local en portátiles con GPU modesta o CPU, reduciendo la latencia y evitando enviar código a servicios externos.
- Agente de resolución de issues (SWE-agent): gracias a sus etiquetas de tool-use y function-calling puede encadenar llamadas a herramientas (lectura de ficheros, ejecución de tests, parcheo) en flujos multi-paso dentro de pipelines de CI/CD.
- Automatización de revisiones de código: integrado en un bot de pull requests para detectar problemas, sugerir parches y comentar diffs, con cuantización Q4_K_M (1,4 GB) desplegable en un contenedor ligero.
- Enrutamiento y function calling en backends: usar el modelo como capa de decisión que transforma lenguaje natural en llamadas a APIs estructuradas, aprovechando su entrenamiento específico en tool use.
- Procesamiento de documentación técnica con imágenes: la variante multimodal (mmproj) permite extraer información de capturas, diagramas o fragmentos de pantalla junto con texto.
- Despliegue en entornos con recursos limitados: con cuantizaciones de 1,1 a 1,7 GB puede ejecutarse en Raspberry Pi, portátiles sin GPU dedicada o instancias CPU, útil para prototipos y demos.
- Generación de tests y documentación: el modelo puede producir casos de prueba y docstrings a partir de firmas de funciones, integrándose en tareas de mantenimiento de repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ~1,1 GB; Q4_K_M ~1,4 GB; Q8_0 ~2,2 GB; f16 ~4,0 GB. Añadir el proyector multimodal (~0,5-0,8 GB) si se usa la variante multimodal.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090 y A100/H100 quedan sobradamente dimensionadas. Para f16 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas con 6 GB o más; incluso en iGPU y CPU con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive | ~1,94 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en código y agentes, multimodal, en/zh |
| Qwen2.5-Coder-1.5B | ~1,5 B | 32 K (tipico) | Apache 2.0 | GGUF, safetensors | Referencia en código de tamano similar; contexto y datos no verificados aquí |
| Qwen2.5-Coder-3B | ~3 B | 32 K (tipico) | Apache 2.0 | GGUF, safetensors | Mas parametros y, en general, mejor rendimiento en código |
| DeepSeek-Coder-1.3B | ~1,3 B | 16 K (tipico) | DeepSeek License | safetensors, GGUF (comunitario) | Enfocado a código; licencia mas restrictiva |

Las cifras de contexto y rendimiento de los modelos comparados no se han verificado en la información proporcionada y deben contrastarse con sus model cards oficiales.

## Limitaciones y advertencias

- El repositorio es una colección de cuantizaciones; la calidad final depende de la cuantización elegida. Las cuantizaciones Q2_K y Q3 pueden degradar notablemente el rendimiento en código y tool calling.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Riesgo de alucinación inherente a modelos de ~2B, especialmente en razonamiento multi-paso y generación de APIs inexistentes.
- El comportamiento agéntico en producción requiere validación y sandboxing: las llamadas a herramientas generadas pueden ser incorrectas o inseguras.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha; pueden aparecer más adelante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Página de descargas del autor: https://hf.tst.eu/model#IteraCoder-2B-Adaptive-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
