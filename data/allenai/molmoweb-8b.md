# allenai/MolmoWeb-8B

## Resumen

MolmoWeb-8B es un agente web multimodal completamente abierto desarrollado por el Allen Institute for AI (Ai2). El modelo recibe capturas de pantalla de navegador junto con un objetivo en lenguaje natural y el historial de acciones previas, y genera el siguiente paso de interacción (clic, escritura, scroll, navegación) acompañado de un razonamiento explícito. Está construido sobre la arquitectura Molmo2, combinando el modelo de lenguaje Qwen3-8B con el codificador visual SigLIP 2 (siglip-so400m-patch14-384), lo que da un total de 8.661.703.120 parámetros.

El modelo resuelve el problema de la automatización de tareas web de extremo a extremo sin depender de APIs cerradas ni de representaciones DOM estructuradas: opera directamente sobre píxeles de la página renderizada. Según la model card, supera a modelos abiertos de escala similar como Fara-7B, UI-Tars-1.5-7B y Holo1-7B, y también a agentes basados en set-of-marks construidos sobre modelos frontera cerrados como GPT-4o. Con test-time scaling mediante rollouts paralelos y selección best-of-N alcanza 94,7% pass@4 en WebVoyager y 60,5% pass@4 en Online-Mind2Web.

Su relevancia actual radica en que Ai2 publica no solo los pesos (licencia Apache 2.0) sino también los datos de entrenamiento, el código de entrenamiento y las evaluaciones, lo que permite reproducibilidad completa en un ámbito, el de los agentes web, tradicionalmente dominado por sistemas propietarios. El modelo está pensado para investigación y uso educativo conforme a las guías de uso responsable de Ai2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Molmo2: LLM Qwen3-8B + vision encoder SigLIP 2 (siglip-so400m-patch14-384) |
| Parametros totales | 8.661.703.120 (8,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo oficial recomienda float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

MolmoWeb-8B sigue la arquitectura Molmo2 (arXiv:2601.10611), un diseno multimodal que acopla un modelo de lenguaje Qwen3-8B con el codificador visual SigLIP 2 de 400M de parametros y parche 14 a resolucion 384. La entrada combina la captura de pantalla de la pagina activa con un prompt estructurado que incluye el objetivo de la tarea, el historial de pasos previos (pensamiento y accion) y metadatos de la pagina (indice, titulo, URL). El modelo genera etiquetas think seguidas de la accion concreta. Un detalle tecnico relevante: el modelo fue entrenado solo con atencion causal, por lo que en la inferencia con transformers debe eliminarse el `token_type_ids` que HF usa para habilitar atencion bidireccional en tokens de imagen.

El entrenamiento se apoya en seis conjuntos de datos publicados por Ai2: MolmoWeb-SyntheticTraj, MolmoWeb-HumanTrajs, MolmoWeb-HumanSkills, MolmoWeb-SyntheticSkills, MolmoWeb-SyntheticQA y MolmoWeb-SyntheticGround. La model card no especifica el numero total de tokens ni la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Ai2 indica que publicara el codigo de entrenamiento, las evaluaciones y los checkpoints intermedios. El modelo admite test-time scaling mediante rollouts paralelos con seleccion best-of-N, lo que mejora sustancialmente las tasas de exito sin reentrenamiento.

## Capacidades

- Generacion de acciones de agente web a partir de capturas de pantalla: clics, escritura de texto, scroll y navegacion entre paginas.
- Razonamiento explicito en cada paso mediante etiquetas think, lo que facilita la depuracion y la trazabilidad del agente.
- Comprension visual de interfaces: interpretacion de paginas renderizadas sin necesidad de DOM ni de marcas de anotacion (set-of-marks).
- Seguimiento de instrucciones en lenguaje natural de multiples pasos con historial de acciones previas.
- Capacidades de grounding visual (dataset MolmoWeb-SyntheticGround) para localizar elementos en pantalla.
- Soporte de test-time scaling con rollouts paralelos y seleccion best-of-N.
- Capacidades de respuesta a preguntas visuales (dataset MolmoWeb-SyntheticQA).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Automatizacion de tareas web repetitivas: rellenar formularios, descargar informes o navegar flujos internos de empresa usando capturas de pantalla, sin integraciones fragiles basadas en selectores CSS.
- Testing end-to-end de aplicaciones web: el agente puede ejecutar guiones de usuario sobre la interfaz renderizada y verificar visualmente el resultado, complementando frameworks como Playwright o Selenium.
- Investigacion en agentes web: al publicarse datos, codigo y evaluaciones, sirve como base reproducible para estudiar planificacion, grounding y recuperacion de errores en entornos web.
- Extraccion de informacion de portales sin API: el modelo navega y localiza datos en sitios que solo ofrecen interfaz web, usando el razonamiento think para justificar cada paso.
- Asistencia a usuarios en tareas de navegacion: integrado en un copiloto, puede guiar a una persona paso a paso por un proceso administrativo o de compra mostrando la accion concreta.
- Benchmarking de agentes: con WebVoyager y Online-Mind2Web como referencia, permite comparar estrategias de prompting, rollouts y seleccion best-of-N sobre un modelo abierto de 8B.
- Automatizacion de QA visual: detectar regresiones de interfaz comparando la accion esperada con la pagina renderizada en cada paso.

## Benchmarks y rendimiento

| Benchmark | MolmoWeb-8B pass@1 | MolmoWeb-8B pass@4 (best-of-N) |
|---|---|---|
| WebVoyager | 78,2% | 94,7% |
| Online-Mind2Web | 35,3% | 60,5% |

Segun la model card, MolmoWeb-8B supera a Fara-7B, UI-Tars-1.5-7B y Holo1-7B, y a agentes set-of-marks construidos sobre GPT-4o. No se proporcionan en la informacion disponible las cifras concretas de esos modelos comparados ni resultados en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con pesos en float32 (recomendado por el autor) el modelo ocupa aproximadamente 34,7 GB, por lo que requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- En bfloat16 el peso seria de unos 17,3 GB, pero la model card recomienda float32 por defecto y no documenta cuantizaciones oficiales.
- GPU consumer: no cabe en RTX 4090 (24 GB) en float32; en bfloat16 podria ajustarse con margen limitado, aunque no es una configuracion validada por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True`, `attn_implementation="sdpa"` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Resultado declarado |
|---|---|---|---|---|
| MolmoWeb-8B | 8,66B | Agente web multimodal | Apache 2.0 | 78,2% pass@1 WebVoyager; 35,3% pass@1 Online-Mind2Web |
| Fara-7B | 7B (aprox.) | Agente web | No disponible | Superado por MolmoWeb-8B segun la model card |
| UI-Tars-1.5-7B | 7B (aprox.) | Agente web | No disponible | Superado por MolmoWeb-8B segun la model card |
| Holo1-7B | 7B (aprox.) | Agente web | No disponible | Superado por MolmoWeb-8B segun la model card |

No se dispone en la informacion proporcionada de las cifras exactas de los modelos comparados, ni de su contexto maximo, ni de sus condiciones de licencia.

## Limitaciones y advertencias

- El modelo solo soporta ingles; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz o en la generacion de acciones sobre paginas no vistas durante el entrenamiento.
- Entrenado exclusivamente con atencion causal; usar `token_type_ids` en la inferencia con transformers produce resultados incorrectos.
- El checkpoint compatible con HF se actualizo el 29 de marzo de 2026 para igualar las salidas del checkpoint nativo; las descargas anteriores deben renovarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 lo destina a investigacion y uso educativo conforme a sus guias de uso responsable.
- No se documentan tasas de exito en entornos web reales fuera de los benchmarks; el rendimiento en produccion puede degradarse por cambios de interfaz, CAPTCHAs o flujos de autenticacion.
- No hay informacion publica sobre sesgos especificos ni sobre el contexto maximo efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/MolmoWeb-8B
- Coleccion de modelos MolmoWeb: https://huggingface.co/collections/allenai/molmoweb
- Coleccion de datos MolmoWeb: https://huggingface.co/collections/allenai/molmoweb-data
- Demo: https://molmoweb.allen.ai/
- Blog de anuncio: https://allenai.org/blog/molmoweb
- Blog de MolmoWeb 2: https://allenai.org/blog/molmoweb2
- Coleccion MolmoWeb 2: https://huggingface.co/collections/allenai/molmoweb2
- Paper (tech report): https://allenai.org/papers/molmoweb
- arXiv del paper: https://arxiv.org/abs/2604.08516
- arXiv de la arquitectura Molmo2: https://arxiv.org/abs/2601.10611
- Repositorio de evaluaciones: https://github.com/allenai/molmoweb
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base vision: https://huggingface.co/google/siglip-so400m-patch14-384
- Guias de uso responsable de Ai2: https://allenai.org/responsible-use
