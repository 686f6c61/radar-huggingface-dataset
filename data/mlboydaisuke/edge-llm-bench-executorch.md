# mlboydaisuke/edge-llm-bench-executorch

## Resumen

`edge-llm-bench-executorch` es una coleccion de artefactos de inferencia en formato ExecuTorch (`.pte`) que empaquetan seis modelos de la familia Qwen (Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B y Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B) en versiones cuantizadas para CPU mediante el backend XNNPACK. El repositorio lo publica el usuario `mlboydaisuke` y su proposito es servir de material reproducible para el proyecto `edge-llm-bench`, un banco de pruebas de LLMs en el borde que compara ejecuciones entre distintos runtimes.

El valor practico de esta publicacion es que entrega, para cada modelo, un conjunto homogeneo de cuantizaciones (8da4w con grupos de 32 o 128, y dyn8) de modo que el cuerpo, el embedding y la cabeza de salida tengan el mismo numero de bits que el fichero de otro runtime con el que se quiera comparar. Los tres modelos Qwen3 incluyen ademas una variante `8da4w-emb8` con los ajustes del ejemplo oficial de Qwen3 en ExecuTorch, que es la referenciada en las listas de resultados para Android, iPhone y Mac.

Es relevante ahora porque permite evaluar LLMs de 0,6B a 4B parametros en CPU y dispositivos moviles con ExecuTorch v1.5.1 sin tener que exportar ni cuantizar los modelos uno mismo. El repositorio ocupa 38,2 GB en total y sus ficheros van de 0,44 GB (Qwen3-0.6B en 4 bits) a 4,85 GB (Qwen3.5-4B en 8 bits). El autor advierte de que todos los ficheros se validaron con cuatro preguntas cortas en CPU x86-64 Linux y que solo las variantes `8da4w-emb8` de Qwen3 estan probadas en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 / Qwen3.5 (detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 0,6B / 1,7B / 4B (Qwen3) y 0,8B / 2B / 4B (Qwen3.5), segun el modelo base empaquetado |
| Parametros activos | no disponible (no son modelos MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (prompt + respuesta combinados, fijado en el nombre de fichero `ctx2048`) |
| Tipos de cuantizacion | 8da4w con grupos de 32 (cuerpo 4 bits, embedding 4 u 8 bits, cabeza 4 bits), 8da4w con grupos de 128 y embedding 8 bits, y dyn8 con cuerpo, embedding y cabeza a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK, CPU), acompanado de `tokenizer.json` por carpeta |

## Arquitectura y entrenamiento

El repositorio no contiene pesos entrenados desde cero, sino exportaciones cuantizadas de modelos base de Qwen: Qwen/Qwen3-0.6B, Qwen/Qwen3-1.7B, Qwen/Qwen3-4B, Qwen/Qwen3.5-0.8B, Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B, con relacion `quantized` respecto a ellos. El formato de ejecucion es ExecuTorch, compilado contra la etiqueta `v1.5.1`, y el backend de calculo es XNNPACK sobre CPU. Los binarios se ejecutan con la herramienta de ejemplo `llama_main` del arbol de ExecuTorch.

La cuantizacion se aplica de forma independiente a tres zonas del modelo (cuerpo, embedding y cabeza de salida) para poder emparejar exactamente el numero de bits con otras implementaciones. Las variantes disponibles son `8da4w-g32-emb4g32` (4 bits en todo con grupos de 32), `8da4w-g32-emb8` (cuerpo y cabeza a 4 bits por grupos de 32, embedding a 8 bits), `8da4w-emb8` (cuerpo y cabeza a 4 bits por grupos de 128, embedding a 8 bits) y `dyn8-emb8` (8 bits en las tres zonas). No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, tecnicas de RLHF o DPO, ni innovaciones de atencion en esta publicacion, ya que son datos del modelo base y no del paquete de exportacion.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt en texto plano, en un unico turno, con la plantilla de chat aplicada manualmente en el fichero de prompt.
- Soporte de modo de razonamiento mediante las etiquetas think del modelo base, que el autor recomienda desactivar dejando un bloque vacio en el prompt.
- Capacidad multilingue: no disponible como dato explicito del repositorio, aunque heredada del modelo base Qwen correspondiente.
- Inferencia solo en CPU con XNNPACK; el paquete no incluye soporte de vision, audio ni modalidades adicionales.
- Ejecucion mediante `llama_main` de ExecuTorch v1.5.1, con parametros de muestreo como temperatura y limite de tokens nuevos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes en esta publicacion.
- Ventana efectiva de 2048 tokens que cubre tanto el prompt como la respuesta generada.

## Casos de uso

- Banco de pruebas comparativo entre runtimes: el repositorio permite correr el mismo modelo base a identico numero de bits en ExecuTorch y contrastarlo con el fichero equivalente de otro runtime (llama.cpp, MLC, TFLite), aislando el efecto del motor de inferencia frente al de la cuantizacion.
- Evaluacion en movil de la familia Qwen3: las variantes `8da4w-emb8` de Qwen3-0.6B, 1.7B y 4B estan referenciadas en las listas de resultados para Android, iPhone y Mac, por lo que sirven como referencia reproducible de calidad y latencia en esos dispositivos.
- Inferencia offline en servidores y estaciones de trabajo sin GPU: con ficheros de 0,44 GB a 4,85 GB y backend CPU, es viable desplegar respuestas cortas en maquinas x86-64 sin acelerador dedicado.
- Prototipado de asistentes locales de bajo coste: un Qwen3-0.6B en 4 bits (0,44 GB) permite montar un asistente de preguntas y respuestas con prompt predefinido en equipos con poca memoria, aceptando el limite de 2048 tokens totales.
- Validacion de pipeline de exportacion ExecuTorch: los ficheros incluyen `tokenizer.json` y notas `HOW_MADE.md`, lo que permite reproducir el proceso de exportacion y usar estos artefactos como linea base al cambiar versiones de ExecuTorch o de XNNPACK.
- Pruebas de humo en CI: el autor verifico todos los ficheros con cuatro preguntas cortas en Linux x86-64, un patron directamente reutilizable como test de regresion de descarga e integridad de artefactos.
- Comparativa de calidad por nivel de cuantizacion: al existir tres o cuatro variantes por modelo, se puede medir la degradacion de calidad al pasar de 8 bits (`dyn8`) a 4 bits con grupos de 32 o de 128 en un mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona listas de ejecuciones de ExecuTorch en Android, iPhone y Mac vinculadas al repositorio `edge-llm-bench`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput en el contenido proporcionado.

## Requisitos de hardware

- Inferencia en CPU con XNNPACK; no se indica uso de GPU en el material disponible.
- Memoria necesaria aproximadamente igual al tamano del fichero `.pte` mas el estado de decodificacion: desde 0,44 GB (Qwen3-0.6B, `8da4w-g32-emb4g32`) hasta 4,85 GB (Qwen3.5-4B, `dyn8-emb8`).
- Rango por modelo en 4 bits: Qwen3-0.6B entre 0,44 y 0,50 GB; Qwen3-1.7B entre 1,17 y 1,28 GB; Qwen3-4B entre 2,47 y 2,66 GB; Qwen3.5-0.8B entre 0,59 y 0,68 GB; Qwen3.5-2B entre 1,38 y 1,57 GB; Qwen3.5-4B entre 2,77 y 3,01 GB.
- En 8 bits (`dyn8-emb8`): 0,76 GB, 2,04 GB, 4,42 GB, 1,01 GB, 2,40 GB y 4,85 GB respectivamente.
- Cabe en GPU de consumo en terminos de memoria, aunque el paquete esta orientado a CPU y no documenta rutas de ejecucion en GPU.
- Despliegue: unicamente `llama_main` compilado desde la etiqueta `v1.5.1` de ExecuTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: no disponibles.
- Probado en CPU x86-64 Linux para todos los ficheros; en movil solo las variantes `8da4w-emb8` de Qwen3.

## Comparativa con modelos similares

| Aspecto | edge-llm-bench-executorch (Qwen3-0.6B) | Qwen/Qwen3-0.6B (original) | edge-llm-bench-executorch (Qwen3-4B) | Qwen/Qwen3-4B (original) |
|---|---|---|---|---|
| Formato | ExecuTorch `.pte` cuantizado | safetensors en punto flotante | ExecuTorch `.pte` cuantizado | safetensors en punto flotante |
| Tamano | 0,44 a 0,76 GB | mayor, al no estar cuantizado (valor exacto no disponible) | 2,47 a 4,42 GB | mayor, al no estar cuantizado (valor exacto no disponible) |
| Contexto | 2048 tokens (prompt + respuesta) | no disponible en la informacion proporcionada | 2048 tokens (prompt + respuesta) | no disponible en la informacion proporcionada |
| Backend | CPU XNNPACK | multiplataforma segun runtime | CPU XNNPACK | multiplataforma segun runtime |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Rendimiento | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros paquetes ExecuTorch comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano y licencia frente a los modelos base.

## Limitaciones y advertencias

- Solo procesa texto y con un limite estricto de 2048 tokens entre prompt y respuesta; no apto para conversaciones largas ni documentos extensos.
- `llama_main` no aplica plantilla de chat: el prompt debe incluir manualmente los tokens de chat y, en su caso, el bloque vacio de etiquetas think.
- Variantes distintas de `8da4w-emb8` en Qwen3 no han sido probadas en telefono; no asumir su funcionamiento en moviles.
- La validacion realizada por el autor se limita a cuatro preguntas cortas en CPU x86-64 Linux, insuficiente como garantia de calidad para produccion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad; al tratarse de un paquete de cuantizacion, estos riesgos son los inherentes al modelo base Qwen3/Qwen3.5 correspondiente.
- Idiomas soportados no disponibles de forma explicita; no confirmar cobertura multilingue sin validarla.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de cada modelo base y las del ejemplo de ExecuTorch incluido.
- El repositorio pesa 38,2 GB en total: la descarga completa es muy costosa y conviene emplear `hf download` con patrones para bajar solo un modelo y una variante.
- Los nombres de fichero incorporan version y configuracion (`ET1.5.1`, `xnnpack`, `g32`, `ctx2048`); usar combinaciones incoherentes de ejecutable y artefacto puede dar lugar a fallos de carga.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-executorch
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Instrucciones de compilacion de `llama_main` en ExecuTorch v1.5.1: https://github.com/pytorch/executorch/tree/v1.5.1/examples/models/llama
- Modelos base en Hugging Face: https://huggingface.co/Qwen/Qwen3-0.6B , https://huggingface.co/Qwen/Qwen3-1.7B , https://huggingface.co/Qwen/Qwen3-4B , https://huggingface.co/Qwen/Qwen3.5-0.8B , https://huggingface.co/Qwen/Qwen3.5-2B , https://huggingface.co/Qwen/Qwen3.5-4B
