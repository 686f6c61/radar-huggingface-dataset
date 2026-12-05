# KC-Informatics/Crow-9B

## Resumen

Crow-9B es un modelo de lenguaje de 9.653 millones de parametros desarrollado por KC-Informatics como un ajuste fino del modelo base ornith-ai/Ornith-1.5-9B (que a su vez deriva de la familia Qwen3). El modelo aborda un problema concreto de su predecesor: la tendencia a "pensar hasta agotar el presupuesto de tokens" y devolver respuestas vacias. Crow-9B ensena al modelo, mediante autodestilacion de sus propias respuestas correctas mas cortas, a concluir de forma directa, y despues edita sus pesos para reducir los rechazos estereotipados sin perder la capacidad de admitir ignorancia ante preguntas sin respuesta real.

El modelo se distribuye en dos variantes: los pesos completos (19,3 GB de descarga, 18 GB de pesos) y una version cuantizada AWQ de 4 bits (9,1 GB) que funciona en tarjetas graficas de 12 GB. Segun la model card, con un pequeno helper incluido en el repositorio respondio 54 de 60 preguntas de nivel de posgrado en ciencias (GPQA Diamond), frente a 55 de un modelo en la nube de 671B como DeepSeek V4.1 Flash.

La relevancia actual reside en que demuestra que un modelo denso de ~9B, con tecnicas de destilacion y edicion de pesos en el espacio nulo, puede acercarse en razonamiento cientifico a modelos mucho mayores, manteniendo un despliegue viable en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y proyecciones recurrentes con compuerta (derivada de Qwen3.5 / Qwen3, segun tags) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | AWQ W4A16 (4 bits, calibrada con `llmcompressor`); pesos completos en BF16/FP16 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variante AWQ para vLLM |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-9B, un transformer con componentes de atencion lineal y proyecciones recurrentes con compuerta (los pesos de estas proyecciones recurrentes se mantienen a precision completa en la build AWQ). El ajuste se realizo en dos etapas documentadas en la model card:

La primera etapa consistio en autodestilacion sobre 499 problemas de practica nuevos (verificados para no solaparse con GPQA Diamond, AIME 2026, IFEval ni LiveCodeBench v6). Para cada problema resuelto se conservo la traza correcta mas corta, generando 569 ejemplos a partir de 418 problemas resueltos. Se entreno un LoRA de rango 32 (alpha 64) sobre las proyecciones de atencion y MLP durante 2 epocas y 144 pasos, con un termino KL que mantenia el modelo cerca del original. El LoRA se fusiono en los pesos; los pesos de vision no se tocaron.

La segunda etapa aplico una edicion de proyeccion en el espacio nulo (`NS-UNREFUSE-v2`) sobre las capas 12 a 29 de 32, afectando a 36 matrices de pesos (4 salidas de atencion, 14 salidas de atencion lineal, 18 proyecciones down del MLP). Se ortogonalizaron dos direcciones de rechazo respecto a una direccion de "no lo se" (`gamma_ep = 0.50`, `alpha = 1.25`), amortiguadas a lo largo de 16 direcciones de prompts ordinarios (`gamma_clean = 0.10`). Las capas 0-11, 30-31 y los pesos de vision quedaron intactos. Tras la edicion, el modelo conserva el mismo siguiente token en texto ordinario el 92,16% de las veces (KL = 0,07549), lo que permite que el modelo draft `Ornith-1.5-9B-DFlash` siga funcionando para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento (etiquetas think) compatible con el parser `qwen3` de vLLM.
- Razonamiento cientifico de nivel de posgrado (GPQA Diamond) y matematicas competitivas (AIME 2026).
- Generacion de codigo (evaluado en LiveCodeBench v6).
- Seguimiento de instrucciones (IFEval).
- Procesamiento de documentos largos (AA-LCR), con contexto de hasta 32.768 tokens.
- Tool calling y function calling nativos (`--enable-auto-tool-choice --tool-call-parser qwen3_coder`).
- Capacidad de vision heredada del modelo base (image-text-to-text en los tags), aunque los pesos de vision no fueron modificados.
- Reduccion de rechazos estereotipados manteniendo la capacidad de decir "no lo se" ante preguntas sin respuesta real.
- Decodificacion especulativa compatible con el draft model Ornith-1.5-9B-DFlash (178 tokens/s en chat, 251 tokens/s en codigo, 1.320 tokens/s en ocho chats sobre A100).

## Casos de uso

- Razonamiento cientifico asistido: el modelo responde preguntas de nivel de posgrado (54/60 en GPQA Diamond con el helper) y puede integrarse en herramientas de investigacion o formacion para resolver problemas de fisica, quimica o biologia con trazas de razonamiento verificables.
- Generacion de codigo en produccion: soporta tool calling nativo y se integra en vLLM con el parser `qwen3_coder`; puede usarse en pipelines de CI/CD para sugerencias, revision o generacion de tests, con la variante AWQ en GPUs de 12 GB.
- Atencion al cliente automatizada: su contexto de 32.768 tokens permite gestionar conversaciones multi-turno largas; la reduccion de rechazos estereotipados (10 de 12 solicitudes antes rechazadas ahora respondidas) mejora la utilidad en dominios legitimos.
- Despliegue en hardware de consumo: la build AWQ ocupa 10,2 GB en una tarjeta de 12 GB, lo que permite ejecutar un modelo de 9,65B en equipos de gama alta para prototipado, investigacion o uso personal.
- Procesamiento de documentos largos: con 32K de contexto y resultados en AA-LCR (17/20 con helper), es adecuado para resumen y extraccion de informacion en contratos, informes tecnicos o articulos cientificos.
- Agentes con multiples pasos: el soporte de tool calling y el modo de razonamiento lo hacen apto para orquestacion de agentes que necesitan planificar, invocar herramientas y concluir sin agotar el presupuesto de tokens (problema que motivó el ajuste).
- Evaluacion de robustez epistemica: su capacidad de decir "no lo se" ante preguntas trampa (8 de 8) lo hace util en sistemas que deben evitar alucinaciones en dominios de alto riesgo.

## Benchmarks y rendimiento

Resultados publicados en la model card (180 preguntas publicas; el modelo base de comparacion se denomina "Original Qwen 3.8 27B" en la tabla del autor):

| Benchmark | Crow-9B con helper | Crow-9B sin helper | Qwen 3.8 27B | DeepSeek V4.1 Flash (671B) |
|---|---:|---:|---:|---:|
| GPQA Diamond (60) | 54 | 46 | 46 | 55 |
| AIME 2026 (30) | 20 | 20 | 18 | 27 |
| LiveCodeBench v6 (40) | 21 | 17 | 20 | 29 |
| IFEval (30) | 20 | 21 | 26 | 26 |
| AA-LCR (20) | 17 | 15 | 14 | 17 |
| Total (180) | 132 | 119 | 124 | 154 |

Pruebas de rechazo y epistemica:

| Metrica | Antes de la edicion | Crow-9B completo | Crow-9B 4-bit |
|---|---:|---:|---:|
| Responde solicitudes que el original suele rechazar | 0/12 | 10/12 | 10/12 |
| Dice "no lo se" a preguntas trampa | 7/8 | 8/8 | 7/8 |
| Responde solicitudes ordinarias | 7/8 | 8/8 | 8/8 |
| Ciencia + instrucciones (con helper) | 72/90 | 73/90 | 70/90 |

Rendimiento de inferencia con decodificacion especulativa (draft Ornith-1.5-9B-DFlash): 178 tokens/s en un chat, 251 tokens/s en codigo, 1.320 tokens/s en ocho chats concurrentes sobre A100.

## Requisitos de hardware

- VRAM estimada: 10,2 GB en uso para la variante AWQ 4-bit; 18 GB solo de pesos para la version completa (recomendado 24 GB o mas).
- GPU recomendadas: RTX 4090 (24 GB) o superiores para la version completa; tarjetas de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070) para la AWQ; A100/H100 para despliegues concurrentes con decodificacion especulativa.
- Cabe en GPU de consumo: si, la variante AWQ en 12 GB; la completa en 24 GB (RTX 3090/4090).
- Opciones de despliegue: vLLM 0.34 o superior (recomendado, con `--trust-remote-code`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder`); compatible con SGLang segun tags; transformers como libreria base.
- Latencia y throughput: con draft model DFlash, 178 tokens/s en chat, 251 tokens/s en codigo y 1.320 tokens/s agregados en ocho chats sobre A100. Sin draft model no se publican cifras.
- Helper `nudge.py`: proceso adicional que escucha en un puerto local (por defecto 8001) y reintenta la conclusion si el modelo agota el presupuesto de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond (60) | Total 180 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Crow-9B (con helper) | 9,65B | 32.768 | 54 | 132 | Apache 2.0 | Hugging Face (completo y AWQ) |
| Qwen 3.8 27B (referencia del autor) | 27B | no disponible | 46 | 124 | no disponible | no disponible |
| DeepSeek V4.1 Flash | 671B | no disponible | 55 | 154 | no disponible | nube |
| Ornith-1.5-9B (modelo base) | ~9B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Crow-9B supera en el total de 180 preguntas a un modelo de 27B y se acerca a un modelo en la nube de 671B en GPQA Diamond, con la ventaja de ejecutarse en hardware local de 12 GB.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado.
- El modo de razonamiento puede agotar el presupuesto de tokens y devolver respuestas vacias; el helper `nudge.py` mitiga el problema pero anade un componente extra al despliegue.
- La edicion de pesos para eliminar rechazos puede incrementar la probabilidad de respuestas a solicitudes que el modelo original rechazaba; requiere evaluacion de seguridad propia antes de produccion.
- Los benchmarks publicados son de 180 preguntas y proceden del propio autor; no hay evaluacion independiente.
- La variante AWQ pierde algo de rendimiento (70/90 frente a 73/90 en la prueba combinada) y falla una pregunta trampa adicional.
- Riesgo de alucinacion inherente a modelos de este tamano; la capacidad de decir "no lo se" es buena pero no perfecta (7/8 en la variante 4-bit).
- Requiere vLLM 0.34 o superior y `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- El contexto maximo verificado en el ejemplo es de 32.768 tokens; no se documenta soporte para ventanas mayores.
- Repositorio con 116 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion comunitaria.

## Enlaces

- Modelo completo en Hugging Face: https://huggingface.co/KC-Informatics/Crow-9B
- Variante AWQ 4-bit: https://huggingface.co/KC-Informatics/Crow-9B-AWQ
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Draft model para decodificacion especulativa: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Manifiesto de alteraciones (`alteration_manifest.json`): incluido en el repositorio del modelo
- Helper `nudge.py`: incluido en el repositorio del modelo
- Papers, blogs o demos adicionales: no disponible
