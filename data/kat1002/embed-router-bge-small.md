# kat1002/embed-router-bge-small

## Resumen
`embed-router-bge-small` (nombre interno `bge-small-setfit-v3-e3`) es un clasificador ligero para CPU creado por el usuario kat1002 que actúa como router de tareas dentro de un flujo de agentes de programación. A partir de una única descripción de tarea en inglés, predice la dificultad (escala 1-5), el radio de impacto o `blast_radius` (escala 1-5), si la tarea es mecánica, si requiere plan de arquitectura, si depende de memoria del proyecto y qué servidores MCP (Unity, Blender u Obsidian) son necesarios.

Técnicamente es un encoder `BAAI/bge-small-en-v1.5` afinado y exportado a ONNX FP32 con embeddings de 384 dimensiones, al que se superponen cabezales lineales (regresión ridge y logística) almacenados como matrices NumPy en `heads.npz`. No emplea SetFit como librería en tiempo de inferencia pese al tag: el repositorio solo distribuye el export ONNX con pooling `[CLS]` y los pesos de los cabezales en `heads.json`/`heads.npz`.

Su relevancia es práctica: permite decidir en milisegundos y sin GPU qué nivel de modelo usar, si convocar una fase de planificación o memoria, y qué herramientas habilitar, con un consumo de disco de unos 0,1 GB. El modelo está pensado para un despachador local concreto del autor, no como clasificador de intención genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BAAI/bge-small-en-v1.5) exportado a ONNX FP32 + cabezales lineales ridge y logísticos (regresión lineal y logística) en NumPy |
| Parametros totales | no disponible (el encoder base BAAI/bge-small-en-v1.5 ronda los 33M, dato no declarado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el tokenizador; encoder afinado como máximo con 128 tokens, por lo que el comportamiento en entradas largas es incierto |
| Tipos de cuantizacion | no disponible (se distribuye FP32 ONNX; el tag `base_model:quantized` indica que el base es una versión cuantizada, dato no detallado) |
| Idiomas soportados | inglés (en); entrada no inglesa sin probar |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), NumPy (`heads.npz`), configuración JSON (`heads.json`), tokenizador (`tokenizer.json`) |

## Arquitectura y entrenamiento
El componente de representación es un encoder tipo BERT de la familia BGE small (`BAAI/bge-small-en-v1.5`), afinado y exportado a ONNX en FP32 con dimensión de embedding de 384. La inferencia toma el estado oculto `[CLS]`, lo normaliza L2 y lo pasa a un conjunto de cabezales lineales: dos cabezales ridge que producen `difficulty` y `blast_radius` (recortados al intervalo [1,0; 5,0]) y varios cabezales logísticos con umbral fijo para `is_mechanical` (0,66), `needs_architecture_plan` (0,80), `needs_memory` (0,90) y las etiquetas MCP `unity` (0,71), `blender` (0,47) y `obsidian` (0,78). Una bandera se activa cuando `sigmoid(x · W + b) >= umbral` y un score ridge se obtiene como `clip(x · W + b)`.

La entrada es el texto crudo de la tarea en una sola cadena, sin prefijo de instrucción ni plantilla; los tokens se pasan a minúsculas y se truncan a 512. Los cabezales solo son válidos con el `model.onnx` del repositorio: alimentarlos con embeddings del `BAAI/bge-small-en-v1.5` original produce puntuaciones sin sentido. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del conjunto ni si se aplicaron técnicas de RLHF o DPO; el autor indica que el entrenamiento se hizo sobre un conjunto privado de tareas de router.

## Capacidades
- Clasificación multi-salida de tareas de programación: regresión de dificultad (1-5) y de radio de impacto (1-5), más banderas booleanas para tarea mecánica, necesidad de plan de arquitectura y necesidad de memoria del proyecto.
- Etiquetado de herramientas (MCP): indica si la tarea requiere un Unity Editor en vivo, operaciones en vivo de Blender (modelado, rigging, animación, blocking de mapas, render) u operaciones sobre un vault de Obsidian.
- Inferencia en CPU con ONNX Runtime, sin GPU y sin dependencia de `sentence-transformers`.
- Procesado por lotes implícito a través de las cabezales NumPy, con umbrales por defecto configurables mediante `heads.json`.
- No cubre clasificación de intención generalista, decisiones de seguridad o permisos, ni entrada en idiomas distintos del inglés.

## Casos de uso
- Enrutado de modelo por nivel de dificultad en un servidor local de agentes: con `difficulty` (1-5) y `is_mechanical`, el despachador puede asignar las tareas triviales (renombrados, ediciones de texto o configuración) a un modelo pequeño y reservar los niveles 4-5 (depuración multi-archivo, cambios de arquitectura) a un modelo superior, reduciendo coste por tarea.
- Activación selectiva de MCP: a partir de las salidas `mcps/unity`, `mcps/blender` y `mcps/obsidian` con sus umbrales (0,71; 0,47; 0,78), el servidor puede habilitar únicamente las herramientas pertinentes, evitando exponer al agente capacidades innecesarias y reduciendo el riesgo de acciones no deseadas.
- Disparo de fase de planificación previa: la bandera `needs_architecture_plan` (umbral 0,80) permite insertar un paso de diseño antes de la codificación cuando la tarea afecta a varios sistemas o a la estructura central.
- Recuperación de memoria del proyecto: `needs_memory` (umbral 0,90) indica si conviene consultar decisiones anteriores o contexto de la conversación antes de ejecutar, útil en flujos multi-sesión con un vault de notas o una base de conocimiento.
- Priorización de revisión de código: `blast_radius` (1-5) sirve para decidir el nivel de revisión humana requerido; tareas con impacto 4-5 (gestor compartido, configuración de build, bucle principal, datos persistidos) pueden exigir revisión obligatoria.
- Orquestación de un pipeline de tareas en CI local: al ejecutarse en CPU con ~0,1 GB de pesos, el router puede integrarse en un script de preprocesado que etiqueta las tareas de un backlog y las distribuye a distintos workers antes de enviarlas a un modelo generativo.
- Enrutado en despliegues en el borde o en entornos sin GPU: al ser un ONNX FP32 de pequeño tamaño y con tokenizador rápido, puede ejecutarse en contenedores ligeros con CPU para decidir dinámicamente el flujo posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en `model-index` sobre un conjunto privado de tareas de router (test, n=150), no verificados:

| Metrica | Valor | Dataset | Verificado |
|---|---:|---|---|
| difficulty MAE | 0,5491 | Private router task set (test split, n=150) | No |
| blast_radius MAE | 0,6075 | Private router task set (test split, n=150) | No |
| is_mechanical accuracy | 0,8533 | Private router task set (test split, n=150) | No |
| is_mechanical F1 | 0,7442 | Private router task set (test split, n=150) | No |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware
- Inferencia en CPU: el repositorio ocupa ~0,1 GB y se ejecuta con `onnxruntime` en `CPUExecutionProvider`; no se declara VRAM ni RAM mínima, aunque el tamaño de pesos sugiere menos de 0,5 GB de memoria en FP32.
- GPU: el modelo está diseñado para CPU; no se declara soporte ni GPU recomendada (A100, H100, RTX 4090 u otras).
- Cabe en cualquier GPU consumer e incluso en CPU de portátil; la inferencia es de una sola pasada de encoder de ~33M de parámetros (dato del base, no declarado aquí) seguida de operaciones matriciales de 384 dimensiones.
- Despliegue: se distribuye como export ONNX con tokenizador Hugging Face; se usa con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un encoder con cabezales externos).
- Latencia y throughput: no disponibles; al tratarse de un encoder pequeño en CPU, el autor lo describe como un router "pequeño para CPU", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kat1002/embed-router-bge-small | Encoder BGE-small afinado + cabezales ridge/logísticos ONNX | 512 tokens (afinado a 128) | MAE 0,5491 (dificultad); acc. 0,8533 / F1 0,7442 (`is_mechanical`) en conjunto privado n=150 | MIT | Hugging Face (pesos ONNX) |
| BAAI/bge-small-en-v1.5 | Encoder de embeddings generalista | 512 tokens | Benchmarks MTEB públicos del base; no aplicables directamente a la tarea de routing | MIT | Hugging Face |
| SetFit con sentence-transformers (referencia de método) | Encoder + cabezales SetFit | Depende del encoder base | No disponible | Depende del base | Librería `setfit` |

No se identifican en la información disponible otros routers de tareas de programación comparables con métricas públicas; la comparativa con `BAAI/bge-small-en-v1.5` es únicamente estructural, ya que el modelo del repositorio solo funciona con su propio `model.onnx`.

## Limitaciones y advertencias
- Los cabezales dependen del `model.onnx` del repositorio: usar embeddings del `BAAI/bge-small-en-v1.5` original produce puntuaciones sin sentido.
- Entrenado y afinado en inglés; la entrada en otros idiomas no está probada (non-English input untested).
- El encoder se afinó con un máximo de 128 tokens; el tokenizador trunca a 512, por lo que la calidad en entradas largas es incierta.
- El modelo está pensado para el flujo multi-agente personal del autor; fuera de ese contexto, las etiquetas MCP (Unity, Blender, Obsidian) y los umbrales pueden no ser apropiados.
- Fuera de alcance explícito: decisiones de seguridad, permisos o control de acceso, clasificación de intención generalista y cualquier flujo donde una allowlist de herramientas incorrecta o un plan omitido tenga coste alto sin supervisión.
- Los resultados de benchmarks son de un conjunto privado (n=150), no verificados, por lo que su generalización a otros conjuntos es desconocida.
- Riesgo de alucinación no aplica a un clasificador, pero sí de clasificación errónea en tareas ambiguas; los umbrales fijos (p. ej. 0,90 para `needs_memory`) pueden producir falsos negativos o positivos según el dominio.
- Licencia MIT, sin restricciones comerciales conocidas; se recomienda citar la atribución correspondiente al modelo base `BAAI/bge-small-en-v1.5`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kat1002/embed-router-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Referencia arXiv citada en tags: https://arxiv.org/abs/2309.07597
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos del autor.
