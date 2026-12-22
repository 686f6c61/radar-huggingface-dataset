# InternScience/Sage-A1.5-27B

## Resumen
Sage-A1.5-27B es un modelo denso de 27 000 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience) para tareas cientificas que exigen varios pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y sobre el modelo previo Sage-A1.5, y se distribuye en formato Hugging Face Transformers con licencia Apache 2.0. El repositorio ocupa 55,6 GB y la model card lo etiqueta como VLM (image-text-to-text), con capacidades de agente, codigo y uso de herramientas.

Su rasgo diferencial es la orquestacion agentica: el modelo puede dividir una pregunta de investigacion en subtareas independientes, delegarlas a subagentes con su propia ventana de contexto, contrastar los hallazgos con la evidencia disponible y replantear el plan cuando los resultados entran en conflicto. Incluye ademas un modo de verificacion que revisa el progreso y la evidencia dentro del mismo turno.

Segun los datos publicados por el autor, Sage-A1.5-27B lidera entre modelos comparables en 10 de 18 benchmarks evaluados y supera a Qwen3.8-27B en 16 de 18, con mejoras especialmente marcadas en investigacion cientifica (CMT +64,0 puntos; FrontierScience-Research +33,4). La longitud de contexto, el numero de tokens de entrenamiento y los datos de cuantizacion no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capacidades de vision y orquestacion agentica (familia qwen3_5) |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Hugging Face Transformers) |

## Arquitectura y entrenamiento
Sage-A1.5-27B es un modelo denso de 27B parametros de la familia qwen3_5, especializado en tareas multimodales (image-text-to-text) y en flujos agenticos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esta informacion remite al informe tecnico (arXiv:2610.28578).

Las innovaciones destacadas en la documentacion son de caracter procedimental mas que arquitectonico: orquestacion agentica con subagentes en paralelo y ventanas de contexto independientes, modo de verificacion que obliga al modelo a revisar su progreso y la evidencia antes de cerrar un turno, razonamiento agentico con replanificacion adaptativa y uso de herramientas externas (buscadores, interpretes de codigo y APIs). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-paso orientado a investigacion cientifica.
- Procesamiento de imagenes y texto (pipeline image-text-to-text, etiqueta vlm).
- Orquestacion agentica: division de una pregunta en subtareas, delegacion a subagentes en paralelo y contraste de resultados.
- Modo de verificacion: revision de evidencia y replanificacion dentro del mismo turno.
- Uso de herramientas y function calling para conectar con motores de busqueda, interpretes de codigo y APIs.
- Capacidades de programacion y tareas de ingenieria (etiquetas code y tool-use).
- Seguimiento de instrucciones con multiples restricciones simultaneas de alcance y formato.
- Descubrimiento cientifico abierto: combinacion de conocimiento de dominio y herramientas para producir analisis inspeccionables.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion cientifica automatizada: el modelo descompone una pregunta de investigacion en subtareas, lanza subagentes en paralelo para explorar cada linea y contrasta los resultados antes de redactar una sintesis con evidencia trazable.
- Revision de literatura con verificacion: usando el modo de verificacion, el modelo comprueba cada afirmacion contra las fuentes recuperadas mediante herramientas de busqueda y corrige el plan si encuentra contradicciones.
- Analisis de datos experimentales con imagenes: al aceptar entrada image-text-to-text, puede interpretar figuras, graficos o capturas de resultados junto con el texto del experimento y generar informes.
- Agentes de codigo para ingenieria: las etiquetas code y tool-use y los resultados en tareas de ingenieria (MLE-Lite 77,3; DeepSWE) lo hacen adecuado para pipelines donde el modelo escribe, ejecuta y depura codigo mediante un interprete conectado por function calling.
- Asistentes de busqueda profunda: con 85,6 en BrowseComp y 93,2 en GAIA, puede gestionar sesiones largas de navegacion y extraccion de informacion con multiples saltos.
- Evaluacion y control de calidad de respuestas tecnicas: el modo de verificacion permite usarlo como revisor interno que audita afirmaciones y solicita evidencia adicional antes de publicar un resultado.
- Automatizacion de tareas administrativas con formato estricto: su rendimiento en IFBench (73,5) lo hace util en flujos que exigen cumplir restricciones de formato y alcance en la respuesta.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (18 benchmarks, seis categorias). Se comparan modelos comparables (Sage-A1.5, Qwen3.8-27B) y modelos de mayor escala (Kimi-K3, GLM-5.3, GPT-5.6-sol).

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | 84,0 | 90,0 |
| MLE-Lite | 77,3 | no disponible | no disponible | no disponible | no disponible | 77,3 |
| MatTools | 59,1 | no disponible | no disponible | no disponible | 53,2 | no disponible |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen de resultados declarado por el autor: primero entre modelos comparables en 10 de 18 benchmarks; por delante de los tres modelos de mayor escala en seis benchmarks (MatTools, GAIA, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT); y mejor que Qwen3.8-27B en 16 de 18, con las mayores ganancias en CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). El resto de valores de la tabla completa no esta disponible en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa de orden de magnitud para un modelo denso de 27B en bf16, el peso ronda los 54 GB, lo que exige al menos dos GPU de 40 GB o una de 80 GB; no obstante, el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles. El autor indica que el modelo se sirve con SGLang o vLLM, lo que en la practica apunta a GPU de centro de datos (A100, H100 o equivalentes) para precision completa.
- Cabe en GPU de consumo: no disponible. El repositorio de 55,6 GB no cabe en una GPU de consumo de 24 GB en precision nativa; no se han publicado pesos cuantizados.
- Opciones de despliegue: SGLang y vLLM (mencionados explicitamente en la model card); compatible con la libreria transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B | 27B denso | No disponible | Apache 2.0 | GAIA 93,2; BrowseComp 85,6; MLE-Lite 77,3; CMT 76,0 | Hugging Face, ModelScope, GitHub |
| Sage-A1.5 | No disponible | No disponible | No disponible | GAIA 95,2; BrowseComp 81,7; XBench-DS-2510 92,0 | Hugging Face |
| Qwen3.8-27B | 27B (base declarada) | No disponible | No disponible | GAIA 87,4; BrowseComp 80,3; XBench-DS-2510 80,0 | Hugging Face |
| Kimi-K3 | Mayor escala (no especificado) | No disponible | No disponible | BrowseComp 91,2; GAIA 92,2 | No disponible en la informacion |
| GLM-5.3 | Mayor escala (no especificado) | No disponible | No disponible | MatTools 53,2; GAIA 92,2 | No disponible en la informacion |
| GPT-5.6-sol | Mayor escala (no especificado) | No disponible | Propietaria (inferido por el nombre) | BrowseComp 90,4; MLE-Lite 77,3 | No disponible en la informacion |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: el modelo esta disenado para tareas de investigacion con verificacion, pero no se publican tasas de alucinacion ni evaluaciones de fiabilidad factual independientes.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Caveats para produccion: el modelo depende de infraestructura de servicio (SGLang o vLLM) y de herramientas externas para sus funciones agenticas; sin esas integraciones, su ventaja principal no se materializa. El recuento de parametros aparece marcado como no verificado en la ficha de Hugging Face.
- Los resultados de benchmarks son los declarados por el autor; no se han verificado de forma independiente en la informacion disponible.
- El modelo se publico en diciembre de 2026 y registra un numero muy bajo de descargas, por lo que la validacion de la comunidad es todavia limitada.

## Enlaces
- Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-27B
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo previo Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
