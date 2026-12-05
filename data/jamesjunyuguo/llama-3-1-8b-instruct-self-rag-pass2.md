# jamesjunyuguo/Llama-3.1-8B-Instruct-Self-RAG-Pass2

## Resumen

Llama-3.1-8B-Instruct-Self-RAG-Pass2 es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct realizado por el usuario jamesjunyuguo para reproducir el comportamiento del sistema Self-RAG (retrieval-augmented generation auto-reflexivo) descrito en el trabajo original de Akari Asai y colaboradores. El modelo parte del checkpoint instructivo de Llama 3.1 con 8.000 millones de parametros y se entrena sobre los datos publicados del generador de Self-RAG durante dos pasadas completas, equivalentes a 2.276 actualizaciones de entrenamiento en precision BF16.

La particularidad del modelo es que su tokenizador incorpora los 15 tokens de reflexion propios de Self-RAG, que permiten al modelo emitir decisiones sobre si necesita recuperar informacion externa, evaluar la relevancia de los pasajes recuperados y criticar la fidelidad de su propia respuesta. Esto lo convierte en un componente de generacion para pipelines RAG con control explicito del proceso de recuperacion, no en un modelo autonomo de proposito general.

Se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, publicado bajo la licencia Llama 3.1. Su interes es acotado: sirve como referencia reproducible del baseline B8 del proyecto Special_token y requiere, para replicar las decisiones de recuperacion, el controlador de evaluacion y un recuperador de pasajes externos que no forman parte del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino supervisado |
| Parametros totales | 4.015.192.064 (pesos en safetensors; nominalmente 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 (uso comercial sujeto a la licencia y a USE_POLICY.md) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 8B Instruct, con atencion por cabezas agrupadas y RoPE, sin modificaciones estructurales documentadas. El ajuste fino se realizo en BF16 sobre el checkpoint instructivo original, utilizando los datos del generador de Self-RAG liberados por el proyecto original, durante dos pasadas completas que suman 2.276 actualizaciones. No se documenta en la model card el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, aunque por el origen de los datos cabe esperar tareas de generacion con pasajes de contexto y criticas de reflexion.

La innovacion principal es la extension del tokenizador con 15 tokens de reflexion de Self-RAG, que permiten al modelo emitir decisiones estructuradas sobre recuperacion (si el pasaje es necesario o no), relevancia del pasaje y utilidad de la respuesta. Estas senales se generan mediante las etiquetas think propias del esquema Self-RAG y se usan en tiempo de inferencia con un umbral de probabilidad de recuperacion de 0,2, siguiendo el protocolo del paper. El repositorio no incluye el controlador de evaluacion ni el recuperador de pasajes, por lo que la reproduccion completa requiere componentes externos.

## Capacidades

- Generacion de texto conversacional en el estilo instructivo de Llama 3.1.
- Emision de tokens de reflexion de Self-RAG para decidir si recuperar informacion externa.
- Evaluacion de la relevancia de pasajes recuperados mediante tokens dedicados.
- Critica de fidelidad y utilidad de sus propias respuestas dentro del esquema Self-RAG.
- Integracion en pipelines de retrieval-augmented generation con control explicito del recuperador.
- Razonamiento multi-paso siempre que se orqueste externamente con un recuperador y un controlador.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingues heredadas de Llama 3.1 (no verificadas ni documentadas en esta ficha).

## Casos de uso

- Reproduccion de experimentos Self-RAG: el checkpoint sirve como baseline B8 para comparar decisiones de recuperacion frente al paper original, usando el controlador de evaluacion y el recuperador de pasajes del proyecto Special_token.
- Investigacion sobre reflexion en LLMs: permite estudiar como el modelo decide recuperar o no informacion y como evalua la relevancia de los pasajes, gracias a los tokens de reflexion anadidos al tokenizador.
- Sistemas RAG con umbral configurable: el umbral de probabilidad de 0,2 permite ajustar la agresividad de la recuperacion en funcion del coste de latencia o de la precision requerida.
- Evaluacion de fidelidad en respuestas documentales: los tokens de critica permiten filtrar respuestas poco fundamentadas en el contexto recuperado antes de mostrarlas al usuario.
- Docencia y formacion tecnica: util para explicar el funcionamiento interno de un pipeline RAG con decisiones explicitas de recuperacion y critica.
- Benchmarking de tecnicas de retrieval: comparar estrategias de recuperacion (densa, dispersa, hibrida) midiendo como cambian las decisiones del modelo con cada una.
- Prototipado de asistentes documentales: sobre corpus cerrados donde se quiere controlar cuando el modelo consulta fuentes externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: en torno a 4-5 GB de pesos, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090 o 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Self-RAG-Pass2 | 8B (4.015.192.064 en safetensors) | No disponible | Ajuste fino Self-RAG con tokens de reflexion | Llama 3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (segun model card oficial) | Instruct generalista | Llama 3.1 | Hugging Face, ampliamente usado |
| Self-RAG original (Llama2-7B) | 7B | No disponible en esta ficha | Self-RAG con tokens de reflexion | Licencia del proyecto original | GitHub y Hugging Face del proyecto AkariAsai |

La comparativa se limita a estos tres porque no se dispone de datos de rendimiento del checkpoint evaluado ni de otros ajustes Self-RAG directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- Requiere componentes externos (controlador de evaluacion y recuperador de pasajes) para reproducir las decisiones de recuperacion; no funciona como RAG autonomo por si solo.
- No se documentan datos de sesgos, alucinacion ni evaluaciones de seguridad especificas de este ajuste fino.
- Los idiomas soportados no estan documentados; se heredan presumiblemente del modelo base, sin verificacion.
- La licencia Llama 3.1 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse USE_POLICY.md y NOTICE antes de cualquier despliegue.
- El numero de parametros reportado en safetensors (4.015.192.064) difiere del nominal de 8B; conviene verificar la integridad de los pesos antes de usarlo.
- El umbral de recuperacion de 0,2 esta calibrado para el protocolo del paper; cambiarlo altera el comportamiento y requiere reevaluacion.
- No hay garantias de soporte ni mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesjunyuguo/Llama-3.1-8B-Instruct-Self-RAG-Pass2
- Protocolo de entrenamiento y evaluacion: https://github.com/JamesJunyuGuo/Special_token/blob/main/experiments/baselines_main/SELF_RAG_REPRO.md
- Proyecto Self-RAG original: https://github.com/AkariAsai/self-rag
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
