# kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF es una distribucion cuantizada en 4 bits de un modelo de tipo Mixture-of-Experts de aproximadamente 98.500 millones de parametros totales (unos 7.000 millones activos por token, segun la nomenclatura A7B), derivada de la variante experimental NemoChonk-Nano-95B-A7B de Mistral y del rebuild sin censura de AtomicChat. La publica el usuario kingjones777 en Hugging Face el 20 de diciembre de 2026 y su ultima actualizacion es del 28 de diciembre de 2026.

El valor diferencial del repositorio es el formato ROCmFP4: un esquema de cuantizacion de 4 bits (4,25 bits por peso) disenado para GPU AMD, que se combina con MXFP4 para los expertos, Q8_0 para el embedding y la cabeza de salida y FP32 para routers y capas recurrentes. El resultado son 53,35 GB de pesos (4,33 bits por peso de media) que caben en las placas Strix Halo de AMD con memoria unificada de 128 GiB, un escenario que historicamente no tenia oferta cuantizada especifica para estos chips.

La ficha incluye ademas instrucciones de despliegue con Super Roc (binario propio del autor), un recipe que fija 65.536 tokens de contexto y mediciones de rendimiento sobre un Ryzen AI Max+ 395. El modelo esta etiquetado como conversacional y sin censura, con soporte de razonamiento configurable mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas recurrentes y bloque de prediccion multi-token embebido |
| Parametros totales | 98.492.739.727 (aprox. 98,5 B) |
| Parametros activos | Aprox. 7 B (segun la nomenclatura A7B) |
| Longitud de contexto | 65.536 tokens (segun el recipe incluido en el repositorio) |
| Tipos de cuantizacion | MXFP4 (expertos), ROCmFP4 (atencion, expertos compartidos, capas feed-forward), Q8_0 (embedding y cabeza de salida), FP32 (routers y capas recurrentes) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF dividido en dos partes (`...00001-of-00002.gguf` y `...00002-of-00002.gguf`) |

Desglose de precision segun los encabezados de fichero reportados por el autor:

| Parte del modelo | Formato | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos | MXFP4 | 4,25 | 49,63 GB |
| Atencion, expertos compartidos y capas feed-forward | ROCmFP4 | 4,25 | 1,82 GB |
| Cabezal de salida y embedding de entrada | Q8_0 | 8,5 | 1,71 GB |
| Routers y capas recurrentes | FP32 | 32 | 0,19 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con capas recurrentes intercaladas y un bloque de multi-token prediction embebido en los propios pesos. Ese bloque permite decodificacion especulativa sin cargar un modelo draft independiente: el autor indica que la version de inferencia sin draft y con draft produjeron mensajes de asistente identicos en nueve comprobaciones cortas.

La cuantizacion es una mezcla calibrada por tipo de tensor: los expertos van en MXFP4, la atencion y las capas feed-forward en ROCmFP4 (formato de 4,25 bits por peso con una escala cada 32 pesos, pensado para GPU AMD), las matrices de embebido y salida se mantienen en Q8_0 y los routers, sensibles a la precision, permanecen en FP32. Esta combinacion explica la media final de 4,33 bits por peso frente a los 4,25 bits de las partes cuantizadas estandar.

No se detalla en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni la existencia de fases de RLHF, DPO u otro ajuste por preferencias. El calificativo "Uncensored" procede de la edicion de AtomicChat sobre el modelo base de Mistral, no de un procedimiento de entrenamiento descrito en esta ficha.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de razonamiento en profundidad configurable (`reasoning_effort`: `low`, `high` por defecto).
- Razonamiento de varios pasos con consumo intermedio de tokens antes de la respuesta final.
- Codigo: el autor reporta comprobaciones correctas en Python y en consultas a SQLite.
- Matematicas y calculo: las pruebas incluidas cubren aritmetica y calculo temporal.
- Formato estructurado: las comprobaciones incluyen generacion de JSON valido.
- Operaciones bit a bit, logica y traduccion, segun las nueve comprobaciones del registro de pruebas.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de Super Roc.
- Vacio editorial: no se documenta tool calling, function calling, soporte de agentes, vision, audio ni capacidades multimodales en la informacion disponible.

## Casos de uso

- **Asistente local de programacion en estacion de trabajo AMD**: ejecutado con Super Roc sobre Ryzen AI Max+ 395 y 128 GiB de memoria unificada, el modelo responde peticiones de codigo a unos 91 tok/s en el modo de generacion de Super Roc 0.27.1, lo que permite bucles de edicion iterativa sin salir del equipo.
- **Analisis de documentos extensos**: el recipe fija 65.536 tokens de contexto y el preprocesado alcanza 2.614 tok/s en prompts de 16.384 tokens, de modo que un repositorio mediano o un contrato completo se procesan en segundos antes de empezar a generar.
- **Servidor de chat interno con API compatible OpenAI**: el arranque con `superroc serve` expone `http://127.0.0.1:8080/v1` y permite conectar cualquier cliente compatible sin desarrollo de adaptadores.
- **Razonamiento con profundidad ajustable por peticion**: herramientas internas pueden solicitar `reasoning_effort: low` para consultas rutinarias (mayor velocidad) y dejar el valor por defecto `high` para tareas que exigen trazas de razonamiento largas.
- **Prototipado de agentes y automatizaciones con salida JSON**: al haber comprobado salida JSON valida y calculo aritmetico, es adecuado para pipelines que piden a la API estructuras de datos parseables en tareas de extraccion.
- **Decodificacion especulativa sin modelo draft**: el bloque de multi-token prediction embebido elimina la necesidad de cargar un segundo modelo, util en entornos con presupuesto de memoria ajustado donde cada GB adicional cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si documenta mediciones de rendimiento de inferencia propias sobre Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada):

| Carga de trabajo | Mediana tok/s |
|---|---:|
| 16.384 tokens de prompt sin cache (Super Roc 0.26.6, ROCm 10.2) | 2.614 |
| 32.768 tokens de prompt sin cache (Super Roc 0.26.6, ROCm 10.2) | 2.601 |
| Razonamiento greedy en dos prompts de programacion | 79,0 |
| Razonamiento con muestreo en los mismos prompts | 74,2 |
| Prompt processing en prompts de 14.000 a 20.000 tokens (Super Roc 0.27.1) | 2.546 |
| Generacion en tres peticiones cortas de codigo (Super Roc 0.27.1) | 91,1 (rango 87,9-94,3) |

Las cifras son medianas de tres primeras ejecuciones en perfil de energia de rendimiento y sesion unica. El registro de correccion funcional se limita a nueve comprobaciones cortas, que no acreditan precision general.

## Requisitos de hardware

- **VRAM / memoria**: los pesos ocupan 49,70 GiB, mas el runtime y la memoria de contexto. En memoria unificada de un Ryzen AI Max+ 395 (128 GiB) entra con holgura.
- **GPU recomendadas**: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el chip objetivo y el unico con cifras medidas. Hay un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- **GPU consumer**: no cabe en tarjetas de 24 o 32 GB; el requisito minimo de memoria es de unos 50 GiB solo para pesos. Si la GPU tiene menos memoria, Super Roc puede mantener algunas capas en memoria del sistema a costa de velocidad.
- **Arquitecturas no AMD**: no se documenta soporte. El formato ROCmFP4 no es reconocido por lectores GGUF genericos, y el propio autor advierte de que pueden rechazar estos pesos.
- **Software de despliegue**: requiere Super Roc 0.26.6 o superior (el autor cita Super Roc 0.27.1 en las mediciones), con soporte de GGUF divididos y del tipo 101 ROCmFP4. Lanzamiento tipico: `superroc serve -i 127.0.0.1 -p 8080 -j 1 llm -m <parte 1> --cache-disk off --recipe auto`, ademas de `superroc-recipe.json`, `SHA256SUMS` y `LICENSE.md`.
- **Rendimiento estimado**: ver la tabla de benchmarks anterior; en Strix Halo, entre 74 y 91 tok/s de generacion y unos 2.600 tok/s de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF | 98,5 B totales, ~7 B activos | GGUF, ROCmFP4/MXFP4/Q8_0/FP32 | 65.536 (recipe) | AMD Strix Halo (128 GiB) | mistral-5-ecosystem-open-weight-license |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 98,5 B totales, ~7 B activos | GGUF estandar | No disponible | Generico | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 98,5 B totales, ~7 B activos | No disponible | No disponible | Generico | mistral-5-ecosystem-open-weight-license |

El repositorio evaluado es el mismo modelo base que las otras dos entradas, diferenciado por el formateo ROCmFP4, el embebido del bloque de prediccion multi-token y las mediciones sobre Strix Halo. No se dispone de comparaciones de rendimiento frente a modelos de otros fabricantes con el mismo tamano.

## Limitaciones y advertencias

- **Compatibilidad restringida**: los pesos solo funcionan con Super Roc 0.26.6 o superior. El tipo ROCmFP4 (type 101) no es reconocido por el Hub ni por lectores GGUF genericos, que pueden rechazar el archivo.
- **Dependencia de AMD**: las cifras publicadas corresponden en exclusiva a una Ryzen AI Max+ 395 con 128 GiB de memoria unificada. Para RDNA 3, RDNA 3.5 y RDNA 4 se ofrece una vista previa sin velocidades publicadas.
- **Vacio de benchmarks academicos**: no hay resultados de MMLU, HumanEval ni similares. La correccion declarada se apoya en nueve pruebas cortas, que el propio autor subraya que no establecen precision general ni comportamiento de rechazo.
- **Ausencia de evaluacion de sesgos e idiomas**: no se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion. Conviene asumir riesgo de alucinacion como en cualquier modelo de este tamano.
- **Etiqueta "Uncensored"**: la supresion de filtros incrementa el riesgo de contenido sensible o inadecuado en produccion sin moderacion adicional.
- **Consumo de tokens por razonamiento**: el modo `high` es el valor por defecto y puede agotar el presupuesto de `max_tokens` antes de emitir la respuesta final, por lo que hay que dimensionar el presupuesto.
- **Licencia**: las condiciones concretas estan en `mistral-5-ecosystem-open-weight-license`; hay que revisar el fichero `LICENSE.md` antes de un uso comercial.
- **Memoria de contexto**: los 49,70 GiB citados son solo pesos; el contexto de 65.536 tokens anade memoria adicional dependiente de la implementacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF
- Modelo base (edicion sin censura de AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/tree/2d97c7fa3125be8cd9be881d815518bfcdbe8d71
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/blob/2d97c7fa3125be8cd9be881d815518bfcdbe8d71/LICENSE.md
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Video de rendimiento: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFP4-GGUF/resolve/main/media/nemochonk-nano-95b-a7b-uncensored.mp4
