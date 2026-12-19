# bottlecapai/ThinkingCap-Qwen4-35B-A3B

## Resumen

ThinkingCap-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B del equipo Qwen, desarrollado por BottleCap AI. Su objetivo no es superar al modelo base en capacidad bruta, sino reducir de forma sustancial la verbosidad del razonamiento (thinking) manteniendo el rendimiento en tareas complejas y agenticas. Segun la model card, recorta los tokens de salida un 29 % de media (entre un 19 % y un 47 % segun el benchmark) con una precision media de 76,7 % frente al 77,9 % del modelo base.

El modelo parte de una arquitectura MoE de Qwen4 con 35B de parametros nominales y unos 3B activos por token (de ahi el sufijo A3B), y conserva la naturaleza multimodal image-text-to-text del base. El checkpoint completo en el Hub ocupa 56.823.261.843 parametros (incluyendo componentes vision y embeddings) y el repositorio pesa 123,4 GB en safetensors. Se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de agentes donde el coste por token de razonamiento es un cuello de botella real.

Su relevancia actual radica en que los modelos con modo de razonamiento extendido disparan el consumo de tokens en produccion; un finetune que recorta casi un tercio de la salida con una perdida de precision inferior a 1,2 puntos porcentuales permite reducir coste y latencia sin cambiar el stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub; nominal 35B-A3B) |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, con unos 3B de parametros activos por token sobre un total nominal de 35B. El checkpoint publicado incluye los componentes adicionales (vision encoder y embeddings), lo que explica que el recuento real de parametros en el Hub (56,8B) supere la cifra nominal de 35B.

El entrenamiento de ThinkingCap consiste en un finetune del base orientado a eficiencia de tokens en el modo de razonamiento, etiquetado por el autor como "token-efficient" y "efficient-thinking". La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal. El resultado reportado es una curva de precision frente a tokens de salida evaluada en distintos niveles de esfuerzo de razonamiento, donde ThinkingCap se situa por debajo del base en tokens para niveles de precision comparables.

## Capacidades

- Generacion de texto y razonamiento en modo extendido (thinking), con control del esfuerzo de razonamiento.
- Razonamiento cientifico y de conocimiento avanzado (evaluado en GPQA-Diamond).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text, evaluado en RealWorldQA).
- Reduccion de tokens de salida en tareas de razonamiento y agenticas, con un recorte medio del 29 %.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada, aunque el autor menciona tareas agenticas como objetivo de evaluacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes autonomos con multiples pasos: el recorte del 29 % en tokens de razonamiento reduce el coste acumulado de cadenas largas de tool calling y planificacion, donde cada paso genera un bloque de thinking.
- Atencion al cliente con razonamiento: permite mantener respuestas meditadas sin disparar la factura de tokens en conversaciones multi-turno, siempre que el contexto disponible lo permita.
- Analisis de imagenes con razonamiento (RealWorldQA): el modelo puede responder preguntas sobre escenas del mundo real combinando vision y pensamiento acotado, util en inspeccion visual o soporte tecnico con capturas.
- Asistentes de investigacion cientifica: el rendimiento en GPQA-Diamond (84,22 % frente a 86,99 % del base) lo hace apto para preguntas de nivel experto con menor coste por consulta.
- Pipelines de CI/CD con agentes de codigo: al ser compatible con endpoints y transformers, puede desplegarse como servicio de razonamiento para revisiones o generacion de parches donde la latencia importa.
- Evaluacion comparativa de eficiencia: util como referencia para medir el impacto de tecnicas de compresion de thinking frente al base Qwen4-35B-A3B en un mismo banco de pruebas.

## Benchmarks y rendimiento

| Benchmark | Precision base | Precision ThinkingCap | Tokens base (media) | Tokens ThinkingCap (media) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ± 1,10 | 84,22 ± 1,59 | 7.617 | 4.009 | 47,4 % |
| RealWorldQA | 82,88 ± 0,63 | 82,14 ± 0,53 | 826 | no disponible en el extracto | no disponible en el extracto |

La model card reporta ademas una precision media global de 76,7 % frente al 77,9 % del base y una reduccion media de tokens del 29 % (rango 19 %-47 % segun benchmark). El extracto disponible solo incluye cifras completas para GPQA-Diamond y parciales para RealWorldQA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de ~35B nominales con ~3B activos en safetensors bf16 requiere del orden de 70 GB de pesos, pero el checkpoint del Hub (56,8B parametros) eleva esa cifra.
- GPU recomendadas: no disponible. Por tamano, encajan A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con cuantizacion agresiva.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion a 4 bits podria aproximarse a una RTX 4090 de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B | 56,8B en Hub (nominal 35B-A3B) | no disponible | 76,7 % (media propia) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | 77,9 % (media propia) | no disponible en la ficha | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida es frente al modelo base, del que es finetune: pierde 1,2 puntos de precision media a cambio de un 29 % menos de tokens de salida. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al heredar del base Qwen4, arrastra los sesgos del modelo original, no documentados en la ficha.
- Riesgo de alucinacion: no cuantificado; la reduccion de tokens de razonamiento puede aumentar el riesgo en tareas que requieren verificacion extensa, aunque la caida de precision reportada es moderada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base Qwen4.
- Caveats para produccion: el checkpoint pesa 123,4 GB en el repositorio, lo que exige infraestructura de almacenamiento y carga considerable; no hay datos publicados de cuantizacion ni de despliegue con vLLM/llama.cpp; la model card no detalla el dataset de entrenamiento ni el proceso de alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del autor: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web del autor: https://www.bottlecapai.com/
