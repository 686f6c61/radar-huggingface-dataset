# bertholomus/DeepSeek-V4.1-Flash-TensorFold-TP2-2xGB10

## Resumen
DeepSeek-V4.1-Flash-TensorFold-TP2-2xGB10 es un repositorio de artefactos de inferencia (no un modelo con pesos propios) publicado por el usuario bertholomus. Contiene el "kit" de kernels y tablas auxiliares necesario para servir el modelo DeepSeek-V4.1-Flash-1017 en configuracion tensor-parallel de dos nodos sobre NVIDIA DGX Spark (GB10), usando el motor TensorFold en su rama `deepseek-v41-zig-tp2`. El modelo base es un transformer de tipo MoE con capacidades de vision (pipeline image-text-to-text) desarrollado por DeepSeek.

La relevancia de este repositorio es practica: documenta una receta reproducible (version v0.7.5) para desplegar un modelo de gran tamano cuantizado en EXL3 a 2,5 bits por peso sobre hardware de consumo profesional (dos GB10), con decodificacion especulativa, procesamiento por lotes de multiples peticiones y una ventana de contexto que la receta situa en 7.340.032 posiciones. Incluye verificaciones de exactitud frente a la codificacion de referencia de DeepSeek y pruebas de agujas en prompts de mas de un millon de tokens.

El repositorio ocupa 0,8 GB y no aloja los pesos: solo el kit de kernels (incluidos los cubins `_rowmm_parts` RB 49..64 anadidos en v0.7.5), las cuatro tablas RoPE y el fichero `kit/vision/gate_bias_vl.safetensors`. Los pesos cuantizados se referencian en otro repositorio del mismo autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (modelo base DeepSeek-V4.1-Flash-1017); motor TensorFold en Zig |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el ratio) |
| Longitud de contexto | 7.340.032 posiciones segun la receta v0.7.5 (probado con prompts de 1.039.836 tokens) |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (pesos v0.7.0 en adelante); EXL3 a 2,9 bpw en versiones hasta v0.6.1 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (repositorio); pesos base MIT segun la model card |
| Formato de pesos | safetensors para el kit y las tablas; pesos EXL3 en repositorio separado |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) y torre de vision, segun las etiquetas del repositorio (`moe`, `vision`, `image-text-to-text`). No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La model card indica que las matematicas del modelo se reimplementaron en limpio a partir del codigo de inferencia MIT y el informe tecnico de DeepSeek, sin leer ni copiar otras recetas.

La innovacion tecnica de esta ficha no esta en el modelo sino en el motor de servicio. TensorFold implementa tensor-parallel sobre dos nodos GB10, decodificacion especulativa con un drafter, procesamiento por rondas de hasta 64 filas (`TF_DS_ROUND_ROWS`, acepta 16..64), pools de 32 streams y un esquema de estados conservados ("kept states") que permite reanudar la prefijacion de prompts largos: en la prueba de 1M, la segunda y tercera consulta reanudaron 1.038.336 tokens del estado guardado en 2,4 s cada una. Tambien incluye un "prompt shield" y soporte de tool calling forzado y automatico.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno, con verificacion de exactitud de 71/71 frente a la codificacion de referencia de DeepSeek.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text); las pruebas reportan 6/6, 9/9 y 18/18 en lotes concurrentes.
- Tool calling o function calling, tanto forzado (10/10) como automatico (6/6), con validacion contra el esquema de la herramienta ofrecida.
- Salida estructurada (structured output), con 11/11 en las pruebas y equivalencia entre ejecuciones en rafaga y escalonadas.
- Razonamiento multi-paso y agentes mediante tool calling y estados conservados entre peticiones.
- Contexto extremadamente largo: recuperacion de 3/3 agujas en un prompt de 1.039.836 tokens.
- Servicio concurrente: 32 peticiones simultaneas y 32 streams de decodificacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentacion extensa: con una ventana de mas de 7 millones de posiciones y reanudacion de estados, se pueden procesar expedientes, contratos o bases de codigo completas sin truncar, reutilizando la prefijacion entre consultas sucesivas.
- Atencion al cliente con historial largo: el modelo mantiene conversaciones multi-turno con contexto amplio y tool calling para consultar sistemas internos (pedidos, cuentas) validando la llamada contra el esquema ofrecido.
- Asistentes sobre imagenes: al ser image-text-to-text, sirve para extraer datos de capturas, facturas o diagramas y responder preguntas sobre ellos, con pruebas de lotes concurrentes de imagenes.
- Automatizacion de agentes: el soporte de tool calling forzado y automatico permite integrarlo en pipelines donde el modelo debe invocar funciones concretas de forma fiable.
- Despliegue en laboratorio con hardware modesto: la receta esta pensada para dos DGX Spark (GB10), lo que permite servir un modelo MoE grande cuantizado a 2,5 bpw sin un cluster de GPUs de datacenter.
- Investigacion sobre inferencia eficiente: el repositorio documenta gates de exactitud, memoria y latencia, util como referencia para reproducir tecnicas de tensor-parallel, decodificacion especulativa y gestion de estados en contextos de un millon de tokens.
- Generacion de codigo asistida: el modelo base y el soporte de salida estructurada permiten integrarlo en herramientas de desarrollo que necesitan respuestas con formato fijo y llamadas a herramientas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta resultados de las puertas de verificacion internas (43 comprobaciones aprobadas en `results/served-v075/gate/result.txt`): exactitud de chat 71/71, tool calling 10/10 y 6/6, salida estructurada 11/11, imagenes 6/6, 9/9 y 18/18, prompt shield 14/14, y 3/3 agujas en un prompt de 1.039.836 tokens. La memoria libre minima durante la prueba de 1M fue de 10,3 GiB en el nodo del rank 0 y 13,0 GiB en el del rank 1.

## Requisitos de hardware
- Dos nodos NVIDIA DGX Spark con GB10, conectados para tensor-parallel de dos vias (TP2). Es el unico despliegue documentado.
- Pesos EXL3 a 2,5 bpw dimensionados para dos nodos; la version anterior a v0.7.0 usaba pesos a 2,9 bpw.
- Memoria: durante la prueba de 1M quedaron al menos 10,3 GiB libres en un nodo y 13,0 GiB en el otro, lo que da margen sobre la VRAM unificada de cada GB10.
- No se documenta compatibilidad con GPUs de consumo tipo RTX 4090 ni con A100/H100 en esta receta.
- Despliegue mediante el motor TensorFold (rama `deepseek-v41-zig-tp2`), con `scripts/serve.sh` y `config.env.example`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la reanudacion de 1.038.336 tokens desde estado conservado tarda 2,4 s en la version v0.7.5. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT segun la model card | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-EXL3-2.5bpw (bertholomus) | no disponible | no disponible | MIT | Hugging Face (bertholomus) |
| DeepSeek-V4.1-Flash-EXL3-2.9bpw (Mia-AiLab) | no disponible | no disponible | MIT | Hugging Face (Mia-AiLab) |
| Este repositorio (kit TP2) | no aplica (artefactos) | 7.340.032 posiciones segun la receta | apache-2.0 | Hugging Face (bertholomus) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos: es un kit de kernels y tablas; para servir el modelo hay que descargar los pesos EXL3 de otro repositorio.
- La receta esta acotada a dos DGX Spark (GB10); no hay evidencia de funcionamiento en otras GPUs.
- La ventana de 7.340.032 posiciones es una cifra de configuracion del motor, no una validacion exhaustiva de calidad en toda esa longitud; las pruebas de agujas se hicieron con prompts de aproximadamente 1,04 millones de tokens.
- La model card reconoce un elemento abierto: la traza de memoria muestreada cada segundo (`memtrace`) no se ha ejecutado y queda pendiente.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad en castellano.
- La licencia apache-2.0 del repositorio no cubre necesariamente los pesos del modelo base, cuya licencia se indica como MIT en la model card; conviene verificar terminos antes de uso comercial.
- El proyecto depende de una rama concreta y de una version del motor (TensorFold 1.0.12, rama `deepseek-v41-zig-tp2`), lo que puede complicar la reproducibilidad a medio plazo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-TensorFold-TP2-2xGB10
- Receta en GitHub: https://github.com/bertholomus/deepseek-v4.1-tensorfold-tp2-2xgb10
- Instrucciones de ejecucion: https://github.com/bertholomus/deepseek-v4.1-tensorfold-tp2-2xgb10/blob/v0.7.5/RUNNING.md
- Mediciones: https://github.com/bertholomus/deepseek-v4.1-tensorfold-tp2-2xgb10/blob/v0.7.5/results/README.md
- Motor TensorFold (rama TP2): https://github.com/bertholomus/TensorFold/tree/deepseek-v41-zig-tp2
- Atribucion del motor: https://github.com/bertholomus/TensorFold/blob/deepseek-v41-zig-tp2/ATTRIBUTION.md
- Receta de cuatro nodos: https://github.com/bertholomus/deepseek-v4.1-tensorfold-tp4-4xgb10
- Pesos EXL3 2,5 bpw: https://huggingface.co/bertholomus/DeepSeek-V4.1-Flash-1017-EXL3-2.5bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos EXL3 2,9 bpw de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw
- TensorFold original: https://github.com/ashhart/TensorFold
