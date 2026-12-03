# gergei/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR (Frontier Model Research), orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos de frontera disenado para tareas complejas y de larga duracion, manteniendo a la vez velocidad y eficiencia de coste. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo habilita para razonamiento sobre repositorios completos y sesiones agenticas prolongadas.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La version de esta ficha (gergei/Ergo) es una cuantizacion de 8 bits en formato MXFP4 derivada del checkpoint BF16 `Amazon-FMR/Ergo-bf16`.

Su relevancia actual radica en que compite directamente con otros modelos de pesos abiertos de gran escala en benchmarks de ingenieria de software (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0) y en tareas de horizonte ultralargo, un terreno tradicionalmente dominado por modelos propietarios. La licencia es la Amazon Ergo Open Weight License, que no es de codigo abierto en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (626 GB), MXFP8 (1,17 TB), BF16 (2,22 TB); esta ficha es 8-bit MXFP4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Amazon Ergo Open Weight License (`amazon-ergo-open-weight-license`) |
| Formato de pesos | safetensors; libreria transformers; compatible con endpoints |

Parametros de muestreo recomendados por el autor: `temperature` 1.0, `top_p` 0.99, `max_tokens` hasta 131.072 (128K) por generacion.

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que implica un ratio de activacion de aproximadamente el 5 % y permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La ventana de contexto de 1M tokens sugiere el uso de mecanismos de atencion eficiente o alternativas de attention lineal, aunque la model card no detalla la composicion exacta de capas ni las innovaciones de atencion empleadas; ese dato figura como no disponible.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. El modelo ha sido evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad anunciado pero no incluido en la informacion disponible. La model card menciona soporte de decodificacion de alto rendimiento en Bedrock (mas de 400 tokens de salida por segundo, y hasta 2.200 en modo Turbo en vista previa limitada), lo que apunta a optimizaciones de serving tipo decodificacion especulativa o batching avanzado, sin confirmacion explicita.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Ingenieria de software: resolucion de tareas de codigo reales, con resultados destacados en DeepSWE (74,2 %), FrontierSWE v2 (31,5 %) y Terminal-Bench 4.0 (46,2 %).
- Flujos agenticos de larga duracion: la ventana de 1M tokens y su rendimiento en Ultra Long Horizon (20,5 %) lo orientan a tareas sostenidas con muchas iteraciones.
- Uso en terminal y entornos de linea de comandos (Terminal-Bench).
- Generacion de codigo de calidad evaluada mediante rubrica (Code Quality, 32,1).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Compatibilidad con endpoints y con los motores SGLang y vLLM desde el primer dia.
- No se documentan en la informacion disponible capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: Ergo puede operar sobre repositorios completos dentro de su contexto de 1M tokens, planificar cambios multi-archivo y ejecutar bucles de correccion de errores, apoyado en su rendimiento en Terminal-Bench y FrontierSWE.
- Refactorizacion de codebases grandes: la ventana de contexto permite cargar modulos extensos y dependencias cruzadas sin truncar, reduciendo la perdida de coherencia en tareas de reescritura a gran escala.
- Automatizacion de CI/CD con agentes: su soporte en vLLM y SGLang y su velocidad de salida (mas de 400 tokens/s en Bedrock) lo hacen adecuado para pipelines que requieren muchas generaciones por minuto.
- Asistencia en terminal y DevOps: interpretacion de salidas de comandos, diagnostico de fallos y generacion de scripts, alineado con su evaluacion en Terminal-Bench 4.0.
- Revision de codigo y control de calidad: la metrica Code Quality (rubrica) indica uso en revisiones automatizadas y aplicacion de estandares de estilo.
- Tareas de investigacion de horizonte largo: su resultado en Ultra Long Horizon (20,5 %) lo situa para experimentos agenticos que requieren decenas de pasos encadenados con memoria persistente.
- Despliegue en Bedrock con retencion cero de datos: para organizaciones que necesitan no almacenar prompts ni salidas y ejecutar sobre AWS Nitro System.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de comparacion provienen de la model card del autor; las celdas marcadas como no disponibles no aparecen en la informacion proporcionada. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere al menos ese orden de memoria agregada; el BF16 necesita 2,22 TB y el MXFP8 1,17 TB.
- No cabe en ninguna GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de gama alta convencionales; requiere nodos multi-GPU de clase servidor.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se orienta a clusters con A100/H100 o equivalentes en configuracion multi-nodo.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; transformers con el checkpoint BF16 para inferencia o fine-tuning; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo hasta 2.200 tokens/s en vista previa limitada. No se documentan cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | Amazon Ergo Open Weight License | Bedrock, HF (MXFP4/8, BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | 0,0 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no figuran en la informacion proporcionada; solo se dispone de sus puntuaciones en los benchmarks FMR-Bench.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia: la Amazon Ergo Open Weight License no es una licencia de codigo abierto aprobada por OSI; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de veracidad en la informacion disponible.
- Sesgos: no se publican analisis de sesgo en la informacion proporcionada; el informe de seguridad (Frontier Model Safety Report) esta anunciado pero no disponible.
- Coste de infraestructura: el checkpoint MXFP4 de 626 GB exige despliegues multi-GPU de clase servidor, lo que limita su uso a organizaciones con infraestructura dedicada.
- Benchmarks internos: FMR-Bench es una evaluacion interna de Amazon, lo que limita la comparabilidad independiente con otros modelos.
- Datos de entrenamiento: no se detallan tokens, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de contaminacion o comportamiento en dominios especificos.
- Esta ficha corresponde a una cuantizacion de 8 bits (MXFP4) de un tercero (gergei); puede presentar diferencias de calidad frente al checkpoint BF16 oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gergei/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
