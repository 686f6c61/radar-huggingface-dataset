# constructelligence/keystone-4b-lite-gguf

## Resumen
Keystone 4B Lite (GGUF) es una familia de ajustes finos del modelo base Qwen/Qwen3.5-4B, desarrollada por Constructelligence y orientada al dominio de la construccion. Se distribuye unicamente en formato GGUF para su uso con llama.cpp y se compone de dos variantes de pesos fusionados: `v6` (busqueda documental y planificacion) y `wb` (libros de trabajo o workbooks). El modelo es solo texto y declara soporte exclusivo de ingles.

La relevancia de esta ficha es acotada: el propio autor lo describe como un modelo ligero y antiguo, superado por sus modelos actuales. No hay descargas ni interacciones en Hugging Face, y las puntuaciones publicadas proceden de un arnes de prueba interno de tool calling, no de benchmarks publicos, y fueron medidas sobre los adaptadores sin cuantizar en Transformers, no sobre los ficheros GGUF.

Con 4B parametros y cuantizaciones Q4_K_M (2,7 GB) y Q8_0 (4,5 GB), el interes practico esta en el despliegue local de bajo coste para tareas de extraccion y consulta documental en entornos de obra, asumiendo que la validacion de los GGUF es minima y que los numeros deben verificarse antes de usarlos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles no disponibles |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptadores originales en Transformers no distribuidos en este repositorio |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer de 4B parametros. Constructelligence indica que se trata de dos ajustes finos independientes, fusionados y convertidos a GGUF. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion declarada es la especializacion por tarea: la variante `v6` se orienta a busqueda documental y planificacion, y la variante `wb` a libros de trabajo. El entrenamiento parece centrado en tool calling dentro del dominio de la construccion, aunque no se detalla la metodologia.

## Capacidades
- Generacion de texto en ingles, con especializacion en dominio de construccion.
- Tool calling / function calling: es la capacidad central entrenada, medida con un arnes interno de tareas.
- Busqueda documental: la variante `v6` esta disenada para localizar informacion en documentos.
- Planificacion (scheduling): la variante `v6` cubre tareas de planificacion.
- Libros de trabajo (workbooks): la variante `wb` esta entrenada para este tipo de tareas.
- Sin vision, sin audio y sin modo de razonamiento extendido declarado.
- Multilingue: no, solo ingles.

## Casos de uso
- Busqueda documental en obra: usar `keystone-v6-Q4_K_M.gguf` con llama-server para consultar especificaciones tecnicas y pliegos en ingles, aprovechando el ajuste especifico sobre tareas de document search.
- Planificacion de tareas de proyecto: la variante `v6` esta entrenada para scheduling, por lo que puede asistir en la generacion de cronogramas a partir de entradas estructuradas.
- Relleno y consulta de libros de trabajo: la variante `wb` permite automatizar la extraccion y el volcado de datos en workbooks de obra.
- Despliegue en portatil de obra: con 2,7 GB en Q4_K_M, el modelo cabe en equipos sin GPU dedicada mediante llama.cpp, lo que facilita su uso en entornos con conectividad limitada.
- Integracion en pipelines de tool calling: al estar entrenado para function calling, puede conectarse a APIs internas de gestion de proyectos mediante el formato de herramientas de llama.cpp con `--jinja`.
- Prototipado rapido de asistentes de dominio: sirve como base para validar flujos de agente sobre documentos de construccion antes de migrar a modelos mayores del mismo autor.

## Benchmarks y rendimiento
Puntuaciones del arnes interno de tool calling del autor (no son benchmarks publicos). Medidas sobre adaptadores sin cuantizar en Transformers; los ficheros GGUF no fueron evaluados.

| Tipo de tarea | Tareas | Qwen3.5-4B | Keystone |
|---|---|---|---|
| Busqueda documental (`v6`) | 160 | 122 | 151 |
| Planificacion (`v6`) | 120 | 73 | 120 |
| Libros de trabajo (`wb`) | 240 | 112 | 183 |

En las 120 tareas de workbook no usadas para elegir entre modelos, `wb` supero 95 frente a 52 del base. El autor advierte que las puntuaciones de `v6` son ligeramente optimistas por haberse seleccionado el modelo sobre esas mismas tareas. No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3 GB para Q4_K_M y 5 GB para Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); en A100 o H100 el modelo esta muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 6 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server -m keystone-v6-Q4_K_M.gguf --jinja`; compatible con Ollama y otros frontends basados en llama.cpp. No se declara soporte de vLLM ni TGI para estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keystone 4B Lite (GGUF) | 4B | no disponible | Arnes interno: 151/160, 120/120, 183/240 | Apache-2.0 | GGUF en HF, 0 descargas |
| Qwen3.5-4B (base) | 4B | no disponible | Arnes interno: 122/160, 73/120, 112/240 | Apache-2.0 | HF |
| Alternativas de 4B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras familias de 4B en benchmarks publicos.

## Limitaciones y advertencias
- Solo ingles: no hay soporte multilingue declarado, lo que limita su uso en castellano.
- Calculadora: en tareas de calculo, el Qwen3.5-4B sin ajustar rinde mejor que estos fine-tunes; el autor recomienda usar el base para eso.
- `v6` es debil en preguntas hipoteticas de marcado (markup what-if) en workbooks: 3 aciertos frente a 16 del base.
- Los GGUF no han sido evaluados: la unica comprobacion es que cargan en llama.cpp y que los primeros 40 caracteres de salida coinciden con el modelo sin cuantizar en prompts cortos (3 de 3 para `v6`).
- Las puntuaciones de `v6` estan sesgadas al alza por seleccion sobre las mismas tareas.
- Riesgo de alucinacion en cifras: el autor recomienda verificar cualquier numero antes de usarlo en trabajo real.
- Modelo declarado como ligero y antiguo por su propio autor; sus modelos actuales rinden mejor.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/constructelligence/keystone-4b-lite-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
