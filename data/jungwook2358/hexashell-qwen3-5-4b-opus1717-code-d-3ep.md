# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep es un ajuste fino supervisado de Qwen/Qwen3.5-4B, desarrollado por el usuario jungwook2358, especializado en la generacion de "plantillas de codigo" para tareas de robotica manipulativa. El modelo produce scripts Python en los que cada escalar espacial se sustituye por un marcador `<NUM>`, acompanado de etiquetas semanticas `<SEM>kind|intent|target|relation</SEM>` que describen la intencion de cada grupo de parametros. Se usa en tandem con el modelo companion Point-D-3ep, que es el encargado de rellenar los valores numericos.

El ajuste se realizo sobre 1.717 pares de tareas y semillas procedentes de la coleccion LIBERO (benchmark de manipulacion robotica), con 13.183 ejemplos por epoca y 1.236 actualizaciones de optimizador en 3 epocas, con batch global de 32. El repositorio contiene el modelo final en BF16 y el procesador, con el codificador visual y el merger congelados durante el entrenamiento. Por su naturaleza, es un modelo de investigacion muy especifico (descargas y likes nulos en el momento del analisis) cuyo interes radica en la descomposicion neuro-simbolica de acciones roboticas: separar la estructura semantica de la accion de los valores numericos concretos.

La relevancia actual es acotada pero tecnica: demuestra un patron de descomposicion de tareas donde un modelo genera plantillas con anotaciones semanticas y otro resuelve los valores, lo que facilita la validacion y el control en entornos simulados antes de llevar acciones a hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen3.5-4B, con codificador visual y merger |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye BF16; cuantizaciones GGUF/INT pueden derivarse, pero no se listan) |
| Idiomas soportados | no disponibles (instrucciones y anotaciones en ingles; idiomas formales del modelo no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), con procesador incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y se ajusta por supervisicion (SFT) manteniendo congelados el codificador visual y el merger, de modo que el entrenamiento afecta a la parte de lenguaje/razonamiento que decide la estructura de la plantilla y las etiquetas semanticas. El pipeline declarado es `image-text-to-text`, consistente con el uso de entradas visuales (imagenes de escena) combinadas con instrucciones textuales.

El corpus de entrenamiento consta de 1.717 pares de tareas y semillas exitosas de la coleccion LIBERO, con 13.183 ejemplos por epoca, 1.236 actualizaciones de optimizador en 3 epocas y batch global de 32 (con ultimo lote parcial). El corpus incluye 66 episodios con indices de estado inicial 25 o 26, detalle que el autor senala como relevante para interpretar cualquier comparacion en el contexto de las tareas y entornos evaluados. No se informa de RLHF ni DPO.

La innovacion tecnica es la representacion disenada: cada escalar espacial se sustituye por `<NUM>`, y antes del primer slot de cada grupo se inserta `<SEM>kind|intent|target|relation</SEM>` con campos separados por `|` y `?` para valores desconocidos. Los tipos (`kind`) son `pixel`, `region`, `range`, `position`, `offset` y `angle`; las intenciones (`intent`) incluyen `locate`, `inspect`, `probe`, `check`, `approach`, `align`, `grasp`, `lift`, `carry`, `place`, `retreat`, `contact`, `push`, `pull`, `rotate` o `move`.

## Capacidades

- Generacion de plantillas Python con marcadores `<NUM>` para escalares espaciales e indices, controles y operadores intactos.
- Anotacion semantica estructurada mediante etiquetas `<SEM>kind|intent|target|relation</SEM>` agrupadas por punto, vector o accion.
- Razonamiento multimodal imagen-texto orientado a escenas de manipulacion robotica.
- Planificacion de acciones de brazo robotico: localizar, inspeccionar, probar, aproximar, alinear, agarrar, levantar, transportar, colocar, retirar, empujar, tirar, rotar y mover.
- Distincion entre levantar un objeto sujeto y retirarse con la pinza, y uso de `probe` para muestreos exploratorios.
- Soporte de campos desconocidos mediante `?` para delegar su resolucion en el modelo companion Point-D-3ep.
- Salida orientada a validacion y ejecucion en simulador (no en hardware directo).
- No se documentan tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Generacion de plantillas de accion para agentes roboticos en simulacion: el modelo produce el script Python con ` <NUM>` y etiquetas semanticas; el companion Point-D-3ep rellena los valores y, tras eliminar las etiquetas y validar el codigo sustituido, se ejecuta en el simulador.
- Investigacion en descomposicion neuro-simbolica: permite estudiar por separado la estructura semantica de la accion (que se hace, sobre que objetivo y con que relacion) y la estimacion numerica de parametros espaciales.
- Benchmarking en LIBERO: al haber sido entrenado sobre 1.717 pares de tareas/semillas de LIBERO, sirve para experimentos controlados en ese entorno, teniendo en cuenta los 66 episodios con indices de estado inicial 25 o 26.
- Validacion de factibilidad de acciones: el uso de `intent=check` facilita pruebas de viabilidad antes de generar la trayectoria completa, reduciendo ejecuciones fallidas en simulacion.
- Prototipado de pipelines de control para manipulacion de objetos (agarrar, levantar, colocar): el modelo estructura acciones como `carry` (con payload y destino en `relation`) y `place`, lo que ayuda a mantener consistencia en las instrucciones.
- Generacion asistida de codigo de control en Python: al mantener intactos indices, controles y operadores, la plantilla resultante es inspeccionable y auditable antes de su sustitucion numerica.
- Evaluacion de modelos de lenguaje como planificadores de acciones con entrada visual: util como linea base cualitativa frente a modelos generalistas en la misma tarea de plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros del modelo: 4.539.265.536 (aprox. 4,54 B), distribuidos en un repo de 9,1 GB (principalmente pesos safetensors en BF16).
- VRAM estimada para inferencia en BF16: aproximadamente 9 a 10 GB solo para pesos, mas memoria de activaciones y cache KV; en practica, se necesitan del orden de 12 a 16 GB para margen en contextos moderados (estimacion, no dato del autor).
- Si se generan cuantizaciones derivadas (FP8/INT8/INT4), la huella puede reducirse por debajo de 8 GB, pero no se distribuyen cuantizaciones en el repositorio ni se documentan.
- GPU recomendadas: no disponibles por parte del autor; por tamano, cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB en BF16) y en GPUs de datacenter (A100, H100) para mayor margen.
- Opciones de despliegue: el repo declara compatibilidad con `transformers` y `endpoints_compatible`. No se documentan despliegues especificos con vLLM, llama.cpp, Ollama ni TGI; al no haber GGUF distribuido, llama.cpp/Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep | 4,54 B | no disponible | Plantillas de codigo roboticas con etiquetas semanticas | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | no disponible | Modelo multimodal generalista | segun su repo base | Hugging Face |
| HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep | no disponible en la informacion | no disponible | Relleno de valores numericos en las plantillas | no disponible | Hugging Face (companion) |
| Alternativas generalistas de 4B tipo Llama/Qwen/Gemma | ~4 B | variable | Generacion de texto y codigo general | variable | Hugging Face |

La comparativa relevante se centra en su pareja Point-D-3ep (mismo autor y base) y en su Qwen3.5-4B de origen: el modelo evaluado no es generalista, sino una pieza de un protocolo de dos roles.

## Limitaciones y advertencias

- Es un modelo muy especializado: no se documentan capacidades generalistas, tool calling ni un rendimiento de proposito general.
- La salida contiene etiquetas `<SEM>` y marcadores `<NUM>` que deben eliminarse/sustituirse antes de ejecutar el codigo; su uso sin validacion en simulador y sin el modelo companion invalida el protocolo previsto.
- El autor advierte explicitamente de validar las acciones generadas en simulacion antes de cualquier uso en hardware real.
- El corpus incluye 66 episodios con indices de estado inicial 25 o 26; las comparaciones deben interpretarse en el contexto de las tareas y entornos evaluados, lo que limita generalizacion fuera de LIBERO.
- Sesgos conocidos: no disponibles; al entrenarse sobre 1.717 pares de LIBERO, cabe esperar sesgo hacia las distribuciones y objetos de ese benchmark.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al generar plantillas y etiquetas semanticas, las etiquetas podrian no corresponder fielmente a la instruccion si el modelo extrapola fuera de distribucion.
- Idiomas: no declarados; las instrucciones de rol y las etiquetas semanticas se ofrecen en ingles, y no se garantiza soporte multilingue.
- Licencia: apache-2.0, que permite uso comercial con atribucion; no se detallan restricciones adicionales ni herencia de la licencia del modelo base.
- Metadatos: 0 descargas y 0 likes en el momento del analisis, lo que indica ausencia de validacion comunitaria.
- No se documentan requisitos de hardware oficiales, benchmarks ni cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Code-D-3ep
- Modelo companion Point-D-3ep: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-D-3ep
- Modelo base Qwen/Qwen3.5-4B (revision señalada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper o blog de LIBERO: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
