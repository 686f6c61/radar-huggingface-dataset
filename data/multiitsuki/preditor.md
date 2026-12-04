# multiitsuki/PREditor

## Resumen

PREditor es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario multiitsuki sobre el modelo base Qwen/Qwen3.5-9B. Forma parte de PRProducer, un sistema automatizado de creacion de video que compone un proyecto editable de Adobe Premiere Pro siguiendo el flujo de trabajo de un editor profesional. PREditor actua como el componente de edicion: dado el estado renderizado de la composicion, un asset con su caption y cinco campos de guia, predice la siguiente llamada a herramienta en forma de objeto JSON que un ejecutor aplica al estado del proyecto.

El adaptador no es un modelo autonomo: es un conjunto de pesos LoRA (unos 45 MB, r=8, alpha=32) que debe aplicarse sobre Qwen3.5-9B. Incluye ademas 243 tokens nuevos (ids 248077-248319) que codifican geometria y estructura de tool-calls de forma compacta, y que no existen en el tokenizer del modelo base. Por eso el repositorio exige cargar el tokenizer desde el propio adaptador, no desde Qwen.

La relevancia del modelo es acotada pero clara: demuestra un caso de uso concreto de modelos multimodales (image-text-to-text) como controladores de herramientas en dominios profesionales especializados, en este caso la edicion de video. El checkpoint publicado es el SFT checkpoint-6830, entrenado sobre CreativePR, un dataset de 10.504 proyectos de Premiere Pro que no se distribuye publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B con atencion lineal |
| Parametros totales | 9B en el modelo base; adaptador de ~45 MB (rango r=8, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors bfloat16; el base admite las cuantizaciones de Qwen3.5-9B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + tokenizer y processor propios |
| Modelo base | Qwen/Qwen3.5-9B |
| Tokens anadidos | 243 tokens (ids 248077-248319) con deltas de embedding y lm_head |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

PREditor es un adaptador LoRA aplicado sobre las proyecciones del modelo de lenguaje de Qwen3.5-9B: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `gate_proj`, `down_proj` y las proyecciones de atencion lineal. El resto del modelo base permanece congelado. El adaptador incorpora tambien los deltas de embedding y `lm_head` correspondientes a 243 tokens nuevos que codifican geometria y estructura de tool-calls, lo que permite representar llamadas a herramientas de forma mas compacta que con texto plano.

El entrenamiento es un SFT (supervised fine-tuning) sobre CreativePR, un dataset de 10.504 proyectos de Adobe Premiere Pro con trazas de operaciones anotadas. El dataset no se libera porque se construye a partir de proyectos y medios con licencia. El checkpoint publicado corresponde al paso 6830. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El adaptador se entrena con dropout 0.05 y se distribuye junto con el tokenizer, el processor, la plantilla de chat y la configuracion de generacion necesarios para su uso.

## Capacidades

- Prediccion de la siguiente llamada a herramienta (tool call) en formato JSON a partir del estado de una composicion de video, un asset y su caption, y cinco campos de guia: funcion, ubicacion temporal, layout espacial, relaciones entre clips y comportamiento de efectos.
- Comprension de imagenes y video: el pipeline es image-text-to-text y el modelo procesa frames muestreados de la composicion renderizada.
- Razonamiento multi-paso implicito: se invoca una vez por asset y la secuencia de tool calls se encadena a traves del ejecutor externo.
- Codificacion compacta de geometria y estructura de tool-calls mediante los 243 tokens anadidos.
- Integracion con vLLM tras fusionar el adaptador, mediante la variable de entorno `PRPRODUCER_EDITOR_BASE_URL`.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion automatica de video en Adobe Premiere Pro: PREditor predice las llamadas a herramienta que el ejecutor de PRProducer aplica sobre el proyecto, permitiendo componer secuencias editables sin intervencion manual.
- Composición de proyectos a partir de assets con guia: dado un conjunto de clips con captions y directrices de layout y timing, el modelo decide donde colocar cada clip, que efectos aplicar y como relacionarlo con los demas.
- Investigacion en agentes que controlan software profesional: sirve como referencia de como adaptar un LLM de 9B con LoRA para emitir tool calls estructuradas en un dominio concreto.
- Prototipado de pipelines de edicion asistida: al ser un adaptador ligero (45 MB), permite experimentar con el modelo base sin reentrenar el LLM completo.
- Generacion de trazas de operaciones para auditoria: el JSON de tool calls producido puede registrarse y revisarse para entender las decisiones del sistema.
- Integracion en herramientas de postproduccion: mediante el servidor vLLM y la variable de entorno de PRProducer, se puede conectar a flujos existentes de gestion de proyectos.
- Docencia y demostraciones de tool-use multimodal: el modelo ilustra el uso de tokens especiales para representar acciones estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa unos 45 MB, pero requiere cargar el modelo base Qwen3.5-9B completo en bfloat16, lo que implica aproximadamente 18 GB de VRAM solo para los pesos.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16; con cuantizacion del base podria caber en GPUs de 16 GB, aunque la model card no especifica cuantizaciones soportadas.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090) si se cuantiza el modelo base; en bfloat16 completo requiere VRAM profesional.
- Opciones de despliegue: transformers + PEFT para uso directo; vLLM tras fusionar el adaptador con `merge_and_unload()` y guardar junto al tokenizer y processor del repositorio. La model card menciona `scripts/serve_editor.sh` en el repositorio de codigo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PREditor (este) | 9B base + LoRA | no disponible | Tool-use para edicion de video | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-9B | 9B | no disponible | LLM multimodal general | no disponible en la informacion | Hugging Face |
| PRProducer (sistema completo) | no disponible | no disponible | Creacion automatica de video | no disponible | Codigo en GitHub, no es un modelo |

No se dispone de datos de rendimiento comparativo entre PREditor y alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador no funciona sin el tokenizer del propio repositorio: el tokenizer de Qwen3.5-9B no contiene los 243 tokens anadidos y el modelo no podria emitir tool calls validas.
- El dataset CreativePR no se libera, lo que impide reproducir el entrenamiento y evaluar la calidad de los datos.
- El modelo esta especializado en un unico dominio (edicion de video en Premiere Pro) y no es un LLM de proposito general.
- El sistema completo requiere componentes externos (recoleccion de assets, planificacion de secuencia y ejecutor de herramientas) que no forman parte del adaptador.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni rendimiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Al ser un adaptador con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion externa.
- El checkpoint publicado es un SFT intermedio (paso 6830); no se indica si existe una version final o evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/multiitsuki/PREditor
- Paper: https://arxiv.org/abs/2612.05608
- Codigo: https://github.com/mttry/PRProducer
- Pagina del proyecto: https://mttry.github.io/PRProducer/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
