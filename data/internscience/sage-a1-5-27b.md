# InternScience/Sage-A1.5-27B

## Resumen
Sage-A1.5-27B es un modelo denso de 27.000 millones de parametros desarrollado por Shanghai AI Laboratory, disenado para tareas cientificas que requieren multiples pasos de investigacion, analisis y verificacion. Se construye sobre Qwen3.8-27B y la generacion anterior Sage-A1.5, y se distribuye en formato Hugging Face Transformers con soporte para servidores SGLang y vLLM.

El modelo destaca por su orquestacion agentica: puede dividir una pregunta de investigacion en tareas independientes, delegarlas a subagentes con ventanas de contexto propias y contrastar los hallazgos con la evidencia disponible. Incluye un modo de verificacion que revisa el progreso y corrige el plan dentro del mismo turno, ademas de capacidades de vision y uso de herramientas (buscadores, interpretes de codigo y APIs).

Su relevancia actual radica en que, segun la model card, supera a Qwen3.8-27B en 16 de 18 benchmarks y lidera 10 de 18 pruebas entre modelos comparables, con mejoras especialmente marcadas en investigacion cientifica (CMT +64,0 puntos; FrontierScience-Research +33,4; HLE con herramientas +26,2).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B, tag `qwen3_5`) |
| Parametros totales | 27B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Hugging Face Transformers); repo de 55,6 GB |

## Arquitectura y entrenamiento
Sage-A1.5-27B es un modelo denso de 27.000 millones de parametros construido sobre Qwen3.8-27B y refinado respecto a Sage-A1.5. La arquitectura es de tipo transformer con soporte multimodal image-text-to-text, lo que le permite procesar entradas de imagen y texto, y esta orientado a flujos agenticos con uso de herramientas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las innovaciones tecnicas destacadas son de tipo procedimental: orquestacion agentica con subagentes paralelos y contexto independiente, modo de verificacion dentro del mismo turno y razonamiento agentico que adapta el plan conforme llegan resultados. El informe tecnico asociado es arXiv:2610.28578.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-paso.
- Vision: procesamiento de entradas image-text-to-text (VLM).
- Uso de herramientas y function calling para conectar con buscadores, interpretes de codigo y APIs.
- Orquestacion agentica: division de tareas, delegacion a subagentes paralelos y contraste de evidencia.
- Modo de verificacion: revision del progreso y correccion del plan en el mismo turno.
- Razonamiento agentico adaptativo ante resultados conflictivos.
- Tareas de ingenieria y codigo, con enfasis en descubrimiento cientifico abierto.
- Seguimiento de instrucciones con multiples restricciones de formato y alcance.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion cientifica automatizada: el modelo divide una pregunta en subagentes que buscan y verifican evidencia en paralelo, contrastando hallazgos conflictivos antes de sintetizar una conclusion.
- Revision de literatura con herramientas de busqueda: integrado con buscadores y APIs para recuperar articulos y contrastar afirmaciones, con modo de verificacion para reducir conclusiones no respaldadas.
- Analisis de datos e ingenieria (MLE-Lite, ALE-CLI): ejecuta tareas de modelado y linea de comandos mediante interpretes de codigo, adecuado por su rendimiento lider en tareas de ingenieria.
- Asistencia a desarrolladores en pipelines de CI/CD: el soporte de tool calling y codigo permite integrarlo en flujos automatizados de generacion y revision de codigo.
- Extraccion de informacion de documentos con imagenes: su naturaleza VLM image-text-to-text permite procesar capturas, figuras y tablas junto con texto.
- Agentes de navegacion y busqueda de largo horizonte: su desempeno en BrowseComp (85,6) y GAIA (93,2) lo hace apto para tareas de recuperacion de informacion multi-paso.
- Cumplimiento de instrucciones complejas: util en generacion de informes con restricciones de formato y alcance, gracias a su resultado en IFBench (73,5).

## Benchmarks y rendimiento
Datos de la model card (18 benchmarks, seis modelos). Se muestran los resultados disponibles en la informacion proporcionada:

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | 84,0 | 90,0 |
| MLE-Lite | 77,3 | No disponible | No disponible | No disponible | No disponible | 77,3 |
| MatTools | 59,1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| IFBench | 73,5 | No disponible | No disponible | No disponible | No disponible | No disponible |
| FrontierScience-Olympiad | 80,0 | No disponible | No disponible | No disponible | No disponible | No disponible |
| FrontierScience-Research | 43,4 | No disponible | No disponible | No disponible | No disponible | No disponible |
| CMT | 76,0 | No disponible | No disponible | No disponible | No disponible | No disponible |

Segun la model card, Sage-A1.5-27B lidera 10 de 18 benchmarks entre modelos comparables, supera a Qwen3.8-27B en 16 de 18 y supera a los tres modelos mas grandes en seis pruebas. Los resultados completos de los 18 benchmarks no estan incluidos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El repo pesa 55,6 GB en safetensors, lo que orienta a un despliegue en precision completa o bf16 sobre hardware de servidor; no se infieren requisitos concretos de VRAM a partir del tamano del repo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: SGLang y vLLM (segun la model card); el formato Transformers permite carga con la libreria `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B | 27B denso | No disponible | Lidera GAIA? no; 93,2 en GAIA, 85,6 en BrowseComp, 77,3 en MLE-Lite | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Sage-A1.5 | No disponible | No disponible | 95,2 GAIA, 81,7 BrowseComp, 92,0 XBench-DS-2510 | No disponible | Hugging Face (InternScience/Sage-A1.5) |
| Qwen3.8-27B | 27B | No disponible | 87,4 GAIA, 80,3 BrowseComp, 80,0 XBench-DS-2510 | No disponible | Hugging Face (Qwen/Qwen3.8-27B) |
| Kimi-K3 | Mayor escala | No disponible | 91,2 BrowseComp, 92,2 GAIA | No disponible | No disponible |
| GLM-5.3 | Mayor escala | No disponible | 76,2 BrowseComp, 92,2 GAIA | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: el modelo incorpora modo de verificacion, pero no se aportan tasas de alucinacion ni garantias; en tareas cientificas conviene validar las conclusiones humanamente.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita planificar despliegues con contextos largos sin datos oficiales.
- Licencia Apache 2.0: permisiva para uso comercial, con las condiciones habituales de atribucion y aviso de licencia.
- Recuento de parametros sin verificar: el tamano se toma de la denominacion del modelo; no se infiere VRAM a partir del peso del repo.
- Los resultados de benchmarks son los reportados por el autor; no se han replicado de forma independiente en la informacion disponible.
- El acceso a pesos y configuracion esta en formato Transformers; el despliegue requiere infraestructura tipo SGLang o vLLM para rendimiento de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/InternScience/Sage-A1.5-27B
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Homepage: https://alpha-innovator.github.io/Sage-A1.5-27B/
- GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Generacion anterior Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
