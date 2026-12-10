# Egzakta/Kvark-Sparkle-1.1-27B-FP8

## Resumen

Kvark-Sparkle-1.1-27B-FP8 es la version en precision FP8 del modelo Kvark-Sparkle-1.1-27B, publicado por Egzakta. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura qwen3_5, con 27.781.427.952 parametros totales y pesos en formato safetensors que ocupan 30,9 GB en el repositorio. Su proposito es servir inferencia eficiente en vLLM conservando la cabeza de prediccion multi-token (MTP), lo que permite decodificacion especulativa y reduce el tiempo de respuesta.

El modelo esta orientado a tareas de razonamiento, trabajo documental con RAG agentico y generacion de codigo, y declara soporte para ingles y serbio. La model card reporta resultados medidos con los pesos FP8 en pruebas como GPQA Diamond, AIME 2026, HMMT, LiveCodeBench, IFEval, MMLU-Pro y FRAMES, con una reduccion notable del numero mediano de tokens de razonamiento frente a un modelo de referencia denominado Qwen (entre un 7 % y un 48 % menos segun el benchmark), manteniendo una precision estadisticamente equivalente.

La relevancia actual del modelo reside en su equilibrio entre coste de inferencia y calidad: un unico H100 es capaz de servirlo con 128k de contexto, y la version FP8 con MTP logra un tiempo mediano por respuesta de 32,9 s frente a los 40,8 s del modelo de referencia en el mismo hardware. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (servido en 1 x H100 segun la model card) |
| Tipos de cuantizacion | FP8 (esta version); el modelo base se distribuye en otros formatos |
| Idiomas soportados | en, sr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Cabeza MTP | si (multi-token prediction, incluida en los pesos FP8) |
| Tamano del repositorio | 30,9 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Egzakta/Kvark-Sparkle-1.1-27B |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_5, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Esta version concreta es una cuantizacion a FP8 del modelo base Kvark-Sparkle-1.1-27B, e incorpora la cabeza de prediccion multi-token (MTP) que el autor conserva expresamente para habilitar decodificacion especulativa en vLLM. La model card indica que los benchmarks y las cifras de velocidad se midieron con estos pesos FP8, con el modo de razonamiento activado y un limite de 64k tokens.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card menciona que la version 1.1 mantiene una regla de prompt (`stop_system.txt`) que mejora el comportamiento en tareas documentales: segun la tabla de la model card, la precision en GroundedWork pasa de 86,2 a 89,5 con la regla y a 91,0 en la version 1.1 con la regla, y la tasa de rechazo correcto de preguntas cuya respuesta no esta en los documentos sube del 36 % al 74 % y al 91,5 %. La evaluacion se realizo con diferencias pareadas sobre los mismos items e intervalos bootstrap del 95 %.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y serbio.
- Razonamiento con modo thinking activable, medido en GPQA Diamond, AIME 2026 y HMMT.
- Generacion y resolucion de codigo, evaluada en LiveCodeBench.
- Seguimiento estricto de instrucciones (IFEval en modo strict).
- Conocimiento general y razonamiento experto (MMLU-Pro).
- Trabajo documental con RAG agentico: respuesta sobre documentos y rechazo explicito cuando la respuesta no esta en las fuentes (benchmark GroundedWork).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa mediante cabeza MTP, compatible con vLLM.
- Soporte de razonamiento multi-paso orientado a agentes (tag agentic-rag en el repositorio).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 128k tokens, lo que permite incluir historiales largos e informacion de producto sin truncar.
- Preguntas y respuestas sobre documentacion interna: con RAG agentico y la regla de prompt de la version 1.1, el modelo responde citando el documento y declina correctamente cuando la respuesta no aparece en las fuentes (91,5 % de rechazo correcto en GroundedWork).
- Generacion de codigo en produccion: su rendimiento en LiveCodeBench (86,0 %) y el soporte de vLLM con MTP lo hacen apto para asistentes de codigo con baja latencia por respuesta.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, formularios escaneados o graficos junto al texto asociado.
- Razonamiento matematico y cientifico asistido: util en herramientas educativas o de analisis tecnico que requieran cadenas de razonamiento, con un coste de tokens de razonamiento entre un 36 % y un 42 % inferior al modelo de referencia en AIME y HMMT.
- Despliegue en infraestructura limitada: un unico H100 sirve el modelo con 128k de contexto, lo que facilita entornos de produccion con una sola GPU por instancia.
- Evaluacion automatizada de instrucciones: su comportamiento en IFEval (91,1 % strict) lo hace util para pipelines que exigen cumplimiento estricto de formatos y restricciones.

## Benchmarks y rendimiento

Resultados reportados en la model card con pesos FP8, thinking activado, limite de 64k tokens y el mismo harness para ambos modelos. Las diferencias son pareadas con intervalos bootstrap del 95 % y ninguna resulta estadisticamente significativa.

| Benchmark | Precision Sparkle (%) | Precision Qwen (%) | Diferencia | Tokens razonamiento Sparkle | Tokens razonamiento Qwen | Reduccion |
|---|---|---|---|---|---|---|
| GPQA Diamond (198 items x 4 seeds) | 88,3 | 88,8 | -0,5 [-2,0, +1,0] | 4.471 | 7.670 | -42 % |
| AIME 2026 (30 problemas x 4 seeds) | 92,5 | 95,8 | -3,3 [-8,3, +1,7] | 8.732 | 14.822 | -41 % |
| HMMT (63 problemas x 4 seeds) | 88,1 | 86,1 | +2,0 [-2,8, +7,5] | 13.540 | 21.182 | -36 % |
| LiveCodeBench (150 problemas) | 86,0 | 82,0 | +4,0 [-1,3, +9,3] | 8.607 | 15.276 | -44 % |
| IFEval (541 prompts, strict) | 91,1 | 90,8 | +0,4 [-1,5, +2,4] | 646 | 695 | -7 % |
| MMLU-Pro (980 items) | 84,0 | 83,6 | +0,4 [-1,1, +1,9] | 518 | 708 | -27 % |
| FRAMES (821 preguntas, juez LLM) | 69,8 | 70,6 | -0,9 [-2,6, +0,9] | 644 | 1.228 | -48 % |

Velocidad reportada en un unico H100, un usuario, vLLM 0.32.0 con 1 token borrador MTP para ambos modelos, sobre 20 preguntas fijas:

| Metrica | Sparkle 1.1 con MTP | Qwen con MTP |
|---|---|---|
| Tiempo mediano por respuesta | 32,9 s | 40,8 s |
| Preguntas en las que fue mas rapido | 15 de 20 | 5 de 20 |

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 30,9 GB, por lo que se necesita al menos una GPU con 40 GB o mas para cargar el modelo completo con margen para cache KV.
- GPU recomendadas: H100 (referencia usada por el autor para servir 128k de contexto), A100 80 GB y GPUs con 48 GB o mas para contextos reducidos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin tecnicas adicionales de offload o cuantizacion mas agresiva, no documentadas en la informacion disponible.
- Opciones de despliegue: vLLM (soporte explicito en la model card, version 0.32.0 usada en las mediciones) y transformers como libreria declarada. No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 32,9 s de tiempo mediano por respuesta en 1 x H100 con MTP y 1 token borrador, frente a 40,8 s del modelo de referencia. No se publica throughput agregado por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Precision destacada | Tokens razonamiento (GPQA) | Disponibilidad |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-1.1-27B-FP8 | 27,78 B | 128k | Apache 2.0 | 88,3 % GPQA; 86,0 % LiveCodeBench | 4.471 | Hugging Face |
| Qwen (referencia de la model card) | no disponible | no disponible | no disponible | 88,8 % GPQA; 82,0 % LiveCodeBench | 7.670 | no disponible |
| Kvark-Sparkle-1.5-27B-FP8 | no disponible | no disponible | Apache 2.0 (segun repositorio) | no disponible | no disponible | Hugging Face |

El modelo de referencia denominado Qwen en la model card no se identifica con una version concreta, por lo que la comparativa se limita a los datos publicados por el autor. La version 1.5 se menciona como release posterior que elimina la regla de prompt `stop_system.txt`, amplia el RAG documental balcanico a 6 idiomas y mejora el rendimiento en agentes de codigo.

## Limitaciones y advertencias

- Solo declara soporte para ingles y serbio; el rendimiento en castellano u otros idiomas no esta documentado.
- Es una cuantizacion FP8 del modelo base; pueden existir degradaciones menores no cuantificadas respecto a los pesos originales.
- La model card advierte de que ninguna de las diferencias de precision frente al modelo de referencia es estadisticamente significativa, por lo que no debe interpretarse como una mejora consistente en todos los benchmarks.
- Riesgo de alucinacion inherente a los modelos generativos; el autor mitiga parte del problema en tareas documentales mediante la regla de prompt y el rechazo explicito, pero no se documenta su comportamiento fuera de ese dominio.
- La evaluacion de FRAMES usa dos jueces LLM con desempate por reglas, lo que introduce dependencia de esos jueces.
- No se detalla la composicion del dataset de entrenamiento, los sesgos conocidos ni las fases de alineacion, lo que dificulta auditar el modelo.
- El contexto maximo servido se documenta en 128k con un unico H100; no se especifica el comportamiento con contextos mayores ni el coste de cache KV.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B-FP8
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Version posterior 1.5: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-FP8
