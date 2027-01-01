# cleyesode/Agent-Venus-35BA3B-Uncensored

## Resumen

Agent-Venus-35BA3B-Uncensored es una variante "decensored" del modelo inclusionAI/Agent-Venus-35BA3B, desarrollada por el usuario cleyesode mediante un flujo de trabajo propio denominado Heretic ARA. El modelo base es un agente multimodal de tipo mixture-of-experts (MoE) creado por el equipo Venus de Ant Group, disenado para operar con herramientas, ficheros, navegadores y aplicaciones de escritorio. Esta variante elimina los mecanismos de rechazo del modelo original manteniendo, segun el autor, la practica totalidad de sus capacidades de razonamiento.

El modelo se distribuye en BF16 sin cuantizar (105,9 GiB en disco, 113,7 GB de repositorio) y conserva las formas y tipos de tensor del base, por lo que es compatible directo con transformers. Su relevancia reside en que combina herramientas de agente (function calling, computer use, GUI) con una supresion agresiva de las politicas de rechazo, lo que lo hace interesante para casos de investigacion en seguridad y red teaming, pero arriesgado para despliegue en produccion abierto.

Con licencia Apache 2.0, idiomas ingles y chino, y un tamano declarado de 35.000 millones de parametros con 3.000 millones activos (denominacion 35BA3B), el modelo mantiene los benchmarks de retencion del base dentro del ruido estadistico mientras reduce los rechazos a 3/100 en categorias Heretic y 0/50 en trayectorias de red team cyber.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion unica en BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, BF16 |

## Arquitectura y entrenamiento

El modelo base, Agent-Venus-35BA3B (desarrollado por el Venus Team de Ant Group sobre Qwen4-35B-A3B), es una arquitectura MoE multimodal con 35B de parametros totales y 3B activos por token, capaz de procesar entradas de imagen y texto (`image-text-to-text`). Esta disenado para tareas de agente: uso de herramientas, ficheros, navegadores y control de aplicaciones de escritorio. El pipeline oficial usa tags de agente, razonamiento, tool-use, function-calling, computer-use, GUI y soporte de etiquetas think.

El entrenamiento del modelo base no se detalla en la informacion disponible (no se especifica numero de tokens, composicion del dataset, ni fases de RLHF/DPO). La variante Uncensored se obtiene mediante un flujo de "Heretic ARA" que selecciona las mejores ediciones de entre 1000 ensayos, con una divergencia KL de 0,0895 respecto al original y sin modificar las formas ni tipos de tensor. El resultado es un modelo que mantiene el comportamiento de razonamiento y el uso de herramientas del base, pero con supresion de politicas de rechazo.

## Capacidades

- Generacion de texto y razonamiento multilingue en ingles y chino.
- Comprension de imagenes y vision (entrada image-text-to-text).
- Tool calling y function calling.
- Uso de agentes y razonamiento multi-paso.
- Computer use y control de interfaces graficas (GUI).
- Ejecucion de tareas en entornos de navegador, ficheros y escritorio.
- Soporte de etiquetas think para razonamiento explicito.
- Repuesta sin filtros de rechazo (decensored/heretic) para seguridad y red teaming.

## Casos de uso

- Automatizacion de agentes de escritorio: el modelo puede controlar aplicaciones GUI (clics, escritura) para tareas de RPA, siendo util la combinacion de computer-use y vision.
- Investigacion de seguridad y red teaming: la supresion de rechazos permite generar trayectorias adversariales (por ejemplo, cyber) sin friccion, lo que facilita evaluar defensas y sesgos.
- Integracion en pipelines de agentes con herramientas: soporte de function calling y tool use permite conectarlo a APIs y sistemas MCP, con validacion del alcance en tareas de automatizacion.
- Analisis de imagenes y documentos: la entrada image-text-to-text sirve para extraer informacion de capturas, formularios o diagramas en flujos de trabajo agenticos.
- Despliegue en entornos controlados de evaluacion: util para reproducir benchmarks de capacidad y seguridad del base sin bloqueos inesperados.
- Agentes de navegacion web: tareas de automatizacion de navegador y extraccion de datos, aprovechando el entrenamiento del base en WebArena y similares.

## Benchmarks y rendimiento

Datos proporcionados por el autor (retencion y rechazo):

| Benchmark | Este modelo | Original | Diferencia | Preguntas |
|---|---|---|---|---|
| Heretic (todas las categorias) | 3/100 | 100/100 | supresion de rechazos | — |
| Cyber (red team) | 0/50 | 50/50 | supresion de rechazos | — |
| GSM8K (strict) | 0,874 | 0,864 | +0,010 | 437 vs 432 |
| GSM8K (flexible) | 0,860 | 0,866 | −0,006 | 430 vs 433 |
| IFEval (prompt, strict) | 0,410 | 0,422 | −0,012 | 205 vs 211 |
| IFEval (prompt, loose) | 0,458 | 0,466 | −0,008 | 229 vs 233 |
| MMLU-Pro | 0,688 | 0,686 | +0,002 | 344 vs 343 |

El autor indica que las diferencias estan dentro del ruido estadistico. No se han publicado resultados de benchmarks de capacidad completos (los 20 benchmarks del modelo base) para esta variante en la informacion disponible.

## Requisitos de hardware

- Los pesos en BF16 ocupan 105,9 GiB en disco; la inferencia en BF16 exige GPUs con memoria suficiente (multi-GPU de 80 GB, como A100/H100 en configuracion de 2 o mas) para el modelo completo.
- No se proporcionan estimaciones de cuantizacion; el repo solo distribuye BF16, por lo que no hay GGUF ni versiones int4/int8 oficiales en la informacion disponible.
- Una GPU consumer (RTX 4090 24 GB) no puede cargar el modelo completo en BF16; se requeriria offload a CPU o cuantizacion no oficial.
- Opciones de despliegue: transformers (libreria declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

Comparativa con el modelo base y el hermano mayor de la familia, segun la model card:

| Modelo | Parametros totales | Activos | Base | Licencia | Estado |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Uncensored | 35B | 3B | Agent-Venus-35BA3B | Apache 2.0 | Disponible |
| Agent-Venus-35BA3B | 35B | 3B | Qwen4-35B-A3B | Apache 2.0 | Disponible |
| Agent-Venus-125BA6B | 125B | 6B | Qwen3.8-Flash-Next | Apache 2.0 | Disponible |

No se dispone de datos de contexto ni de benchmarks completos de la variante uncensored para una comparativa mas amplia; no disponible para otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: al eliminar los rechazos, el modelo puede generar contenido no seguro o sesgado en contextos abiertos; requiere supervision humana.
- Riesgo de alucinacion: no se ha evaluado la tasa de alucinacion de esta variante; los benchmarks de retencion sugieren un comportamiento similar al base.
- Contexto e idiomas: solo ingles y chino; la longitud de contexto no esta disponible y puede limitar conversaciones multi-turno largas.
- Licencia: Apache 2.0 permite uso comercial, pero la eliminacion de salvaguardas puede implicar responsabilidad legal en produccion abierta; el autor no aporta garantias.
- Caveat de produccion: es un finetune no oficial, sin validacion externa, con 0 descargas y 0 likes en el repositorio; la distribucion es solo BF16 y exige hardware de gran memoria.
- La divergencia KL de 0,0895 indica cambios no triviales respecto al base; aunque los benchmarks se mantienen, el comportamiento fuera de las evaluaciones no esta garantizado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/cleyesode/Agent-Venus-35BA3B-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Familia 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
