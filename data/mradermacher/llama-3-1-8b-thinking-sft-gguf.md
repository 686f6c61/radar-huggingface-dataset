# mradermacher/Llama-3.1-8B-Thinking-SFT-GGUF

## Resumen

Llama-3.1-8B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF del modelo wesjos/Llama-3.1-8B-Thinking-SFT, un ajuste fino supervisado (SFT) sobre Meta Llama 3.1 8B orientado a razonamiento explicito con cadenas de pensamiento. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y esta pensado para su uso en llama.cpp y herramientas compatibles sin necesidad de GPU de datacenter.

El modelo base parte de la arquitectura transformer densa de Llama 3.1 con 8.030.261.312 parametros y una ventana de contexto de 128.000 tokens (heredada de la familia Llama 3.1). El ajuste SFT se ha realizado con el dataset saidutta69/qwen-glm-kimi-distillation-clean, una destilacion de razonamientos generados por modelos Qwen, GLM y Kimi, lo que orienta al modelo hacia la produccion de trazas de pensamiento antes de la respuesta final.

Su relevancia practica reside en que ofrece un modelo de 8B con comportamiento de razonamiento en un paquete GGUF de entre 3,3 GB y 16,2 GB segun cuantizacion, ejecutable en hardware de consumo. La licencia Llama 3.1 permite uso comercial bajo condiciones, y el idioma declarado es unicamente ingles. No se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no confirmada explicitamente en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint wesjos/Llama-3.1-8B-Thinking-SFT, que a su vez deriva de Meta Llama 3.1 8B. La arquitectura es la de Llama 3.1: transformer denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, sin componentes MoE ni atencion lineal. La model card no detalla hiperparametros de entrenamiento, numero de tokens de SFT ni si hubo fases de RLHF o DPO posteriores.

El dataset de entrenamiento declarado es saidutta69/qwen-glm-kimi-distillation-clean, una coleccion de trazas de razonamiento destiladas de modelos Qwen, GLM y Kimi. Este enfoque de destilacion de cadenas de pensamiento busca transferir patrones de razonamiento paso a paso a un modelo mas pequeno. La model card menciona "unsloth" en las etiquetas, lo que sugiere que el ajuste se realizo con la libreria Unsloth, aunque no se especifican detalles tecnicos adicionales. No se documentan innovaciones como decodificacion especulativa o modos de pensamiento con etiquetas think explicitas mas alla del nombre del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato de chat multi-turno.
- Razonamiento explicito mediante cadenas de pensamiento (chain-of-thought), orientado por el dataset de destilacion.
- Razonamiento matematico y logico basico, derivado de las trazas destiladas de Qwen, GLM y Kimi.
- Generacion de codigo, aunque no se documenta rendimiento especifico en esta tarea.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque la orientacion a thinking sugiere cierta capacidad.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento con cadenas de pensamiento; no se documenta vision ni audio.

## Casos de uso

- Razonamiento asistido en local: el modelo puede generar trazas de pensamiento antes de responder, util para depuracion de logicas complejas en entornos sin conexion gracias a su empaquetado GGUF.
- Prototipado de asistentes conversacionales en ingles: con cuantizaciones Q4_K_M de 5,0 GB cabe en GPUs de consumo y permite iterar rapidamente sobre prompts de sistema.
- Educacion y tutoria: el modelo puede explicar pasos intermedios de problemas matematicos o logicos, aprovechando su entrenamiento en cadenas de pensamiento destiladas.
- Generacion de codigo asistida en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q3_K_S (3,8 GB) permiten ejecucion en CPU con llama.cpp para tareas de autocompletado y explicacion de fragmentos.
- Analisis de documentos largos en ingles: la ventana de contexto de 128.000 tokens de Llama 3.1 permite procesar articulos o informes extensos, aunque la calidad en contextos muy largos no esta validada para este ajuste.
- Investigacion sobre destilacion de razonamiento: el modelo sirve como caso de estudio de como un SFT sobre trazas de Qwen, GLM y Kimi se comporta en un backbone Llama 3.1 8B, util para experimentos academicos.
- Despliegue en edge o embebido: las cuantizaciones Q2_K (3,3 GB) permiten ejecucion en dispositivos con poca memoria, a costa de degradacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,3 GB (Q2_K) y 16,2 GB (f16) solo para pesos; anadir 1-2 GB para cache KV segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 y f16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q2_K a Q4_K_S; Q4_K_M y Q5 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Thinking-SFT-GGUF | 8,03B | 128k (heredado) | llama3.1 | GGUF | Este modelo; SFT sobre destilacion Qwen/GLM/Kimi |
| Meta Llama 3.1 8B Instruct | 8,03B | 128k | llama3.1 | safetensors, GGUF | Base oficial; sin entrenamiento especifico de razonamiento |
| DeepSeek-R1-Distill-Llama-8B | 8,03B | 128k | llama3.1 | safetensors, GGUF | Destilacion de razonamiento de DeepSeek sobre Llama 3.1 8B; alternativa directa |
| Qwen2.5-7B-Instruct | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Licencia mas permisiva y multilingue; sin modo thinking nativo |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta validado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en cadenas de pensamiento largas donde el modelo puede divagar o inventar pasos intermedios.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al Llama 3.1 8B base en tareas de razonamiento.
- La licencia Llama 3.1 impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama" en productos derivados).
- El dataset de destilacion puede introducir sesgos de los modelos Qwen, GLM y Kimi, no documentados por el autor.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la coherencia del razonamiento; se recomienda Q4_K_M o superior para uso en produccion.
- No hay garantia de soporte de tool calling ni de comportamiento agentico, ya que no se documenta en la model card.
- El modelo tiene 0 likes y 953 descargas en el momento de la ficha, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- [Hugging Face: mradermacher/Llama-3.1-8B-Thinking-SFT-GGUF](https://huggingface.co/mradermacher/Llama-3.1-8B-Thinking-SFT-GGUF)
- [Modelo base: wesjos/Llama-3.1-8B-Thinking-SFT](https://huggingface.co/wesjos/Llama-3.1-8B-Thinking-SFT)
- [Cuantizaciones imatrix: mradermacher/Llama-3.1-8B-Thinking-SFT-i1-GGUF](https://huggingface.co/mradermacher/Llama-3.1-8B-Thinking-SFT-i1-GGUF)
- [Dataset: saidutta69/qwen-glm-kimi-distillation-clean](https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean)
- [Pagina de descargas del autor](https://hf.tst.eu/model#Llama-3.1-8B-Thinking-SFT-GGUF)
- [Guia de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Analisis de cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Solicitudes de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
