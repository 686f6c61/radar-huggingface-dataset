# kat1002/embed-router-bge-small

## Resumen

`kat1002/embed-router-bge-small` (checkpoint interno `bge-small-setfit-v3-e3`) es un clasificador de texto pequeno orientado a enrutamiento de tareas para agentes de programacion. Lo publica el usuario `kat1002` y deriva del encoder `BAAI/bge-small-en-v1.5`, sobre el que se han anadido cabezas lineales de regresion ridge y logistica entrenadas con un enfoque tipo SetFit. El modelo recibe una descripcion de tarea en texto plano y predice su dificultad (1-5), su radio de impacto o `blast_radius` (1-5), si es mecanica, si requiere plan de arquitectura, si necesita memoria de proyecto y que servidores MCP (Unity, Blender, Obsidian) harian falta para ejecutarla.

Su relevancia es acotada pero concreta: resuelve el paso previo de despacho en flujos multi-agente, donde un orquestador local debe decidir que trabajador, que nivel de modelo y que herramientas habilitar antes de lanzar la tarea. Se distribuye como exportacion ONNX FP32 con pooling `[CLS]` y una matriz de 384 dimensiones, cabe en CPU y pesa 0,1 GB en el repositorio. Es un modelo muy niche: esta disenado para un flujo de trabajo personal del autor, entrenado en un conjunto de 150 ejemplos privados y declarado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (BGE-small-en-v1.5) con pooling `[CLS]` + cabezas lineales ridge y logisticas sobre NumPy |
| Parametros totales | No disponible (encoder BGE-small-en, aproximadamente 33 M; dato no declarado por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Truncado a 512 tokens; el encoder se entreno con un maximo de 128 tokens |
| Tipos de cuantizacion | FP32 ONNX (no se declaran otras variantes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), `tokenizer.json`, `heads.json` y `heads.npz` (matrices NumPy) |

## Arquitectura y entrenamiento

El modelo consta de dos piezas acopladas. La primera es el encoder `BAAI/bge-small-en-v1.5` exportado a ONNX en FP32, que tokeniza el texto (en minusculas y truncado a 512 tokens), devuelve el estado oculto de `[CLS]` y lo normaliza L2, generando un vector de 384 dimensiones. La segunda es un conjunto de cabezas entrenadas por separado y almacenadas como arrays NumPy: dos cabezas ridge para `difficulty` y `blast_radius` (salida continua recortada al rango [1,0, 5,0]) y cabezas logisticas con umbrales fijos para `is_mechanical` (0,66), `needs_architecture_plan` (0,71), `needs_memory` (0,90) y las etiquetas multiclase de MCP (`unity` 0,71, `blender` 0,47, `obsidian` 0,78). Una etiqueta se activa cuando `sigmoid(x·W + b)` supera el umbral; una salida ridge es `clip(x·W + b)`.

El entrenamiento sigue el esquema SetFit: se parte de un encoder preentrenado, se ajusta sobre pares o ejemplos etiquetados de tareas y luego se entrenan clasificadores lineales sobre las embeddings resultantes. El autor no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO, pero el set evaluado es privado y de 150 ejemplos. Una advertencia critica del repo es que las cabezas solo funcionan con el `model.onnx` publicado: usar el `BAAI/bge-small-en-v1.5` original da puntuaciones sin sentido. No se usa `sentence-transformers` porque el repo solo exporta ONNX con pooling `[CLS]`.

## Capacidades

- Enrutamiento de tareas: predicion de dificultad (`difficulty`, 1-5) y de radio de impacto (`blast_radius`, 1-5) como regresion acotada.
- Clasificacion booleana de tarea: `is_mechanical` (renombrado, copia, edicion de texto o configuracion sin diseno ni depuracion), `needs_architecture_plan` y `needs_memory`.
- Seleccion de servidores MCP: activacion de etiquetas para `unity`, `blender` y `obsidian` en funcion de si la tarea requiere editor Unity en vivo, operaciones Blender en vivo o lectura/escritura de notas en un vault de Obsidian.
- Inferencia en CPU con ONNX Runtime a partir de un vector de 384 dimensiones.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling generativo. Es puramente un clasificador.
- No soporta multilinguismo: solo ingles, y el autor marca el ingles no nativo como no probado.
- Sin modo thinking ni etiquetas think: la salida es un diccionario de escalares y booleanos.

## Casos de uso

- Despacho de tareas en orquestadores multi-agente: el router lee la descripcion de la tarea y decide que nivel de modelo y que trabajador usar antes de lanzarla, reduciendo coste de inferencia al no invocar modelos grandes para tareas mecanicas.
- Control de costes en flujos de programacion: `is_mechanical` permite enviar a un worker barato las tareas de renombrado o edicion de configuracion con un umbral de 0,66, en lugar de recurrir a un modelo grande.
- Politica de revision en pipelines de CI/CD: `blast_radius` permite exigir revision humana cuando la prediccion supera un umbral (por ejemplo, 4, que corresponde a configuracion compartida o contrato rompedor), con la salvedad de que el modelo solo da una pista, no una decision de seguridad.
- Activacion selectiva de herramientas MCP: las etiquetas de `unity`, `blender` y `obsidian` permiten cargar solo el servidor necesario (editor Unity en vivo, Blender en vivo, vault de notas), ahorrando recursos en agentes con muchos MCP registrados.
- Planificacion previa en tareas de arquitectura: `needs_architecture_plan` (umbral 0,71) sirve para forzar un paso de planificacion cuando la tarea cambia muchos sistemas o la estructura central del proyecto.
- Recuperacion de memoria de proyecto: `needs_memory` (umbral 0,90) indica que la tarea depende de decisiones o conversaciones previas, lo que permite la recuperacion de contexto antes de ejecutar en lugar de hacerlo a ciegas.
- Priorizacion de colas de trabajo: los valores continuos de `difficulty` y `blast_radius` permiten ordenar tareas por coste esperado y riesgo antes de asignar agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `Private router task set (test split, n=150)`:

| Metrica | Valor |
|---|---:|
| `difficulty` MAE | 0,5491 |
| `blast_radius` MAE | 0,6075 |
| `is_mechanical` accuracy | 0,8533 |
| `is_mechanical` F1 | 0,7442 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores no estan verificadas (`verified: false`) y proceden de un conjunto de test privado de 150 ejemplos, por lo que su generalizacion fuera del dominio del autor no esta establecida.

## Requisitos de hardware

- VRAM estimada: el modelo es una exportacion ONNX FP32 del encoder BGE-small, con un peso de repositorio de 0,1 GB; cabe holgadamente en CPU y en cualquier GPU con mas de 1 GB de memoria libre.
- GPU recomendadas: no requiere GPU. Si se ejecuta en GPU, cualquier modelo reciente (RTX 3090/4090, A100, H100) sobra; el cuello de botella sera la latencia de las cabezas lineales, no el encoder.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo y tambien en CPUs modestas.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` en el ejemplo oficial), descargando `model.onnx`, `tokenizer.json`, `heads.json` y `heads.npz` con `huggingface_hub`. No utiliza `sentence-transformers`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador ONNX de este tipo).
- Latencia y throughput estimados: no disponible; el autor no publica mediciones. Por el tamano (0,1 GB y encoder de ~33 M de parametros) se espera una inferencia en el orden de decenas de milisegundos en CPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

No hay alternativas directamente equivalentes publicadas, ya que el modelo resuelve un esquema de enrutamiento especifico de un flujo de trabajo personal. Como referencia del componente base y de clasificadores lineales sobre embeddings:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kat1002/embed-router-bge-small` | Encoder BGE-small (~33 M, no declarado) + cabezas NumPy | 512 tokens (entrenado a 128) | Reportado por el autor: acc 0,8533 / F1 0,7442 en `is_mechanical`, MAE 0,5491 y 0,6075 | MIT | Hugging Face |
| `BAAI/bge-small-en-v1.5` | Encoder BGE-small (~33 M, no declarado en la info) | 512 tokens | No disponible en la informacion | MIT | Hugging Face |
| Clasificadores SetFit genericos sobre BGE-small | Encoder + cabeza lineal | 512 tokens | Depende del dataset; no disponible en la informacion | MIT (el encoder) | Hugging Face |

No se identifican otros modelos de enrutamiento de tareas para agentes de programacion con etiquetas de `difficulty`, `blast_radius` y MCP en la informacion proporcionada.

## Limitaciones y advertencias

- Las cabezas solo funcionan con el `model.onnx` publicado; usar embeddings del `BAAI/bge-small-en-v1.5` original produce puntuaciones sin sentido.
- Entrenado y evaluado en un conjunto privado de 150 ejemplos; el autor no declara la composicion del dataset. El riesgo de sobreajuste al dominio del autor es alto y la generalizacion a otros proyectos no esta demostrada.
- Solo ingles; el autor indica que el ingles no nativo no esta probado.
- El encoder se entreno con un maximo de 128 tokens, por lo que el comportamiento en entradas largas (hasta el truncado a 512) es menos fiable.
- Fuera de alcance explicito: decisiones de seguridad, permisos o autenticacion; clasificacion de intenciones general; y cualquier flujo donde una lista de herramientas mal permitida o un plan omitido sea costoso y no se revise.
- Las etiquetas y umbrales MCP (`unity` 0,71, `blender` 0,47, `obsidian` 0,78) estan ajustados al contexto del autor; los umbrales son fijos y no se recomienda confiar en ellos sin validacion en produccion.
- Los resultados del model-index no estan verificados (`verified: false`) y la muestra de evaluacion es pequena (n=150).
- Licencia MIT: sin restricciones para uso comercial segun la licencia declarada, aunque el modelo base `BAAI/bge-small-en-v1.5` tambien es MIT.
- Riesgo de alucinacion no aplica en sentido generativo (el modelo no genera texto), pero si hay riesgo de clasificacion erronea en tareas ambiguas o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/kat1002/embed-router-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Articulo asociado (referenciado en los tags del repo): arXiv:2309.07597
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la informacion disponible.
