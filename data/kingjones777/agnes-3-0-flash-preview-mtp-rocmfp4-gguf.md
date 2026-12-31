# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF es una cuantizacion en GGUF del punto de control Agnes-3.0-Flash Preview, desarrollado por Agnes-AI, publicada por el usuario kingjones777 el 16 de septiembre de 2026. El modelo base es un modelo denso de 33B con arquitectura hibrida que combina capas de atencion global con capas recurrentes del tipo gated-delta-rule, ventana de contexto de 262.144 tokens y entrada multimodal de texto e imagen. Esta version concreta traduce los pesos a formatos ROCmFP4 y ROCmFPX, disenados para GPUs AMD, e incorpora la cabeza MTP (multi-token prediction) dentro de cada archivo para habilitar decodificacion especulativa sin un archivo aparte.

El repositorio resuelve un problema de despliegue muy concreto: ejecutar un modelo de 33B con contexto muy largo y vision sobre hardware AMD integrado de la familia Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) con 128 GB de memoria unificada. Los archivos van de 18,05 GB (4-bit STRIX_LEAN) a 34,25 GB (8-bit AGENT), lo que deja margen suficiente para el proyector de vision, la cabeza de borrador y una cache KV de 65.536 tokens.

Es relevante ahora porque el 16 de septiembre de 2026, segun el autor, no existia ninguna otra compilacion ROCm o Strix Halo de Agnes entre 21 repositorios revisados. El repositorio incluye el proyector de vision en BF16, un archivo MTP opcional en Q8_0 y un parche para `llama-server` que hace funcionar la cache de prompt con la cabeza MTP cargada. La licencia del modelo base y de la cuantizacion es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion global + capas recurrentes gated-delta-rule; MLP con rama paralela SwiGLU plegada a MLP `qwen35` estandar; cabeza MTP integrada |
| Parametros totales | 33B (denso, segun la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base; 65.536 tokens en la configuracion de ejemplo de Super ROC |
| Tipos de cuantizacion | 4-bit: ROCmFP4 a 4,42 bits/peso (Q4_0-STRIX_LEAN) y 4,67 bits/peso (Q4_0-COHERENT); 8-bit: ROCmFPX a 8,27 bits/peso (Q8_0) y 8,39 bits/peso (Q8_0-AGENT). Mezcla con Q8_0, Q6_K y Q5_K en cabezas y embeddings; normas y escalas en FP32 |
| Idiomas soportados | No disponible (la informacion proporcionada no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF BF16; cabeza MTP en GGUF Q8_0 |

Otros datos de los archivos:

| Archivo | Cuantizacion | Bits/peso medio | Tamano |
|---|---|---:|---:|
| `Agnes-3.0-Flash-Preview-MTP-Q4_0-ROCmFP4-STRIX_LEAN.gguf` | 4-bit | 4,42 | 18,05 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q4_0-ROCmFP4-COHERENT.gguf` | 4-bit | 4,67 | 19,06 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q8_0-ROCmFPX.gguf` | 8-bit | 8,27 | 33,77 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q8_0-ROCmFPX-AGENT.gguf` | 8-bit | 8,39 | 34,25 GB |
| `mmproj-Agnes-3.0-Flash-Preview-BF16.gguf` (proyector de vision) | BF16 | - | 0,93 GB |
| `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf` (cabeza MTP separada) | Q8_0 | - | 3,19 GB |

Disposicion por capas: en STRIX_LEAN, ROCmFP4 (entre 4,25 y 4,5 bits) en capas feed-forward, atencion, capas recurrentes y cabeza de borrador; Q6_K (6,56 bits) en la cabeza de salida; Q5_K (5,5 bits) en el embedding de entrada. En COHERENT, ROCmFP4 a 4,5 bits en feed-forward, atencion, recurrentes y borrador, y Q6_K en cabeza de salida y embedding de entrada. En las dos variantes de 8 bits, ROCmFPX a 8,25 bits en las capas principales y Q8_0 (8,5 bits) en cabeza de salida y embedding.

## Arquitectura y entrenamiento

El modelo base es Agnes-3.0-Flash Preview, un punto de control abierto de 33B densos con arquitectura hibrida: alterna atencion global con capas recurrentes gated-delta-rule. Esa combinacion permite sostener una ventana de 262.144 tokens con un coste de memoria y computo de atencion menor que el de un transformer puramente de atencion completa a esa longitud. El modelo es multimodal de entrada (texto e imagen), con un proyector de vision separado que en este repositorio se distribuye en BF16 (0,93 GB).

La cuantizacion anade varias piezas tecnicas. La rama paralela SwiGLU del MLP se pliega de forma exacta en un MLP `qwen35` estandar, lo que se verifico bit a bit y permite cargar los pesos sin parches especificos de Agnes en llama.cpp. Cada archivo principal incorpora la cabeza MTP en su interior, de modo que `--spec-type draft-mtp` la localiza sin archivo adicional: anade entre 258 y 270 MiB a un archivo de 4 bits, frente a los 1,91 GiB del archivo separado que sustituye. ROCmFP4 es un formato de 4 bits para GPUs AMD con una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso); ROCmFPX es su equivalente de 8 bits a 8,25 bits/peso. Normas y escalas permanecen en FP32.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: esa informacion no aparece en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional; la tarjeta expone un modo de razonamiento controlable con la opcion `--think off`.
- Comprension de imagen junto con texto (pipeline `image-text-to-text`), mediante el proyector de vision BF16 incluido en el repositorio.
- Generacion de codigo: se midio en 6 prompts de codigo hasta 256 tokens cada uno, con una media de 29,2 tok/s (rango 23,4 a 32,0).
- Tool calling / function calling: los resultados publicados señalan 7 de 7 llamadas correctas con `tool_choice` en modo required y 7 de 7 en modo auto.
- Decodificacion especulativa con prediccion multi-token (MTP), tanto con la cabeza integrada en el archivo como con el sidecar Q8_0 cargado mediante `--mtp-model`; con el sidecar se aceptaron 1086 tokens propuestos de 1514.
- Contexto largo de hasta 65.536 tokens en la configuracion medida, con un techo de 262.144 tokens en el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Cache de prompt compatible con la cabeza MTP activada, siempre que se aplique el parche a `llama-server` incluido en `recipe/patches/`.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con Ryzen AI Max+ 395: el modelo en 4 bits ocupa 18 a 19 GB y cabe con holgura en 128 GB de memoria unificada; la decodificacion especulativa sube la generacion de codigo a 29,2 tok/s de media frente a los 21,5 tok/s de generacion general, lo que lo hace util en bucles de sugerencia y revision dentro del editor.
- Atencion al cliente automatizada multi-turno: la ventana de 65.536 tokens permite mantener historicos largos con documentos de referencia adjuntos sin truncar. El tool calling verificado (7 de 7 en ambos modos de `tool_choice`) lo habilita para consultar sistemas internos de pedidos o CRM.
- Agentes que encadenan varias herramientas: los archivos Q8_0-AGENT mantienen video attention, recurrentes, feed-forward, cabeza de salida, embedding y borrador en formatos mas precisos (8,25 y 8,5 bits), lo que reduce el riesgo de degradacion en pasos intermedios de planificacion y ejecucion de herramientas.
- Analisis de documentos escaneados y graficos con extraccion estructurada: con el proyector BF16, el modelo admite imagenes junto a texto y puede convertir facturas, tablas o capturas en JSON o campos de formulario, tarea en la que conviene validar la salida antes de escribir en sistemas.
- Analisis de bases de codigo grandes: el contexto de 65.536 tokens y la mezcla de atencion global con capas recurrentes permiten cargar varios archivos fuente y seguir referencias cruzadas sin dividir el prompt en fragmentos independientes.
- Despliegue en portatiles o mini-PC con GPU AMD integrada: la compilacion STRIX_LEAN de 18,05 GB es la opcion mas ligera y esta pensada para no agotar la memoria del sistema; si una GPU tiene menos memoria que el modelo, parte de las capas puede residir en memoria del sistema a menor velocidad.
- Entornos sin NVIDIA: el repositorio da soporte a Strix Halo (gfx1151) y builds de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), util en laboratorios que ya han estandarizado hardware AMD.

## Benchmarks y rendimiento

Mediciones con `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf` como borrador, sobre Super ROC con AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de RAM y ROCm 7.2.4; una peticion simultanea, temperatura 0, cache de prompt en frio:

| Medicion | Resultado |
|---|---:|
| Procesamiento de prompt, prompt de 1566 tokens | 423,0 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 21,5 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens, media (rango) | 29,2 tok/s (23,4-32,0) |
| Tokens propuestos aceptados | 1086/1514 |
| Llamadas a herramientas correctas, `tool_choice` required / auto | 7/7 / 7/7 |

La model card indica que no hay medicion de calidad registrada para el archivo sidecar MTP. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 18,05 GB para Q4_0-STRIX_LEAN, 19,06 GB para Q4_0-COHERENT, 33,77 GB para Q8_0-ROCmFPX y 34,25 GB para Q8_0-ROCmFPX-AGENT. Hay que anadir el proyector de vision BF16 (0,93 GB) y la cache KV para la longitud de contexto configurada; el archivo MTP separado anade 3,19 GB, mientras que la cabeza integrada solo anade 258 a 270 MiB.
- Hardware de referencia: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB. Es el chip para el que se optimizo Super ROC.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para esos chips.
- Si la GPU tiene menos memoria que el modelo, se pueden mantener capas en memoria del sistema a costa de velocidad.
- Opciones de despliegue: Super ROC (https://github.com/kingjones30/superroc), que envuelve llama.cpp con soporte MTP; los archivos son GGUF compatibles con llama.cpp y `llama-server`, con el parche de cache de prompt incluido en `recipe/patches/`. No se mencionan otras herramientas como vLLM, Ollama o TGI.
- Latencia y rendimiento: 423,0 tok/s de procesamiento de prompt, 21,5 tok/s de generacion general y 29,2 tok/s de media en generacion de codigo en el hardware de referencia.

## Comparativa con modelos similares

No se proporcionan datos de otros modelos de la misma categoria, tamano o arquitectura en la informacion disponible, por lo que la comparativa con alternativas concretas no esta disponible. Como referencia interna, dentro de este mismo repositorio se pueden comparar las cuatro cuantizaciones entre si:

| Version | Bits/peso | Tamano | Precision de embedding y salida | Uso indicado |
|---|---:|---:|---|---|
| Q4_0-ROCmFP4-STRIX_LEAN | 4,42 | 18,05 GB | Q5_K embedding, Q6_K salida | Menor huella de memoria |
| Q4_0-ROCmFP4-COHERENT | 4,67 | 19,06 GB | Q6_K embedding y salida | Compromiso entre tamano y calidad |
| Q8_0-ROCmFPX | 8,27 | 33,77 GB | Q8_0 embedding y salida | Mayor fidelidad de pesos |
| Q8_0-ROCmFPX-AGENT | 8,39 | 34,25 GB | Q8_0 en todas las capas principales y borrador | Flujos de agente y tool calling |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdidas de precision; conviene validar la calidad de tareas sensibles antes de sustituir un modelo en produccion. La model card no registra mediciones de calidad para las versiones cuantizadas ni para el archivo sidecar MTP.
- La vista previa del modelo base y las etiquetas `region:us` indican que el punto de control puede cambiar; no hay garantia de estabilidad de pesos entre actualizaciones.
- No hay lista de idiomas documentada, por lo que el rendimiento fuera del ingles no esta verificado en la informacion disponible.
- Los tipos de tensor ROCmFP4 y ROCmFPX no son reconocidos por Hugging Face: la etiqueta de tamano o de cuantizacion que muestra la plataforma puede no coincidir con el contenido real de los archivos, que se detalla en la tabla de precision.
- La cache de prompt con MTP activado requiere el parche de `llama-server` incluido en el repositorio; sin el, las compilaciones de la linea ROCmFPX no reutilizan nada mientras la cabeza esta cargada.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- Solo se han publicado velocidades para Strix Halo; en otras GPU AMD el rendimiento es desconocido y en GPU con menos memoria que el modelo la velocidad cae al residir capas en memoria del sistema.
- En tareas de agente y tool calling conviene validar las llamadas antes de ejecutarlas: las 7 de 7 medidas corresponden a 7 casos, una muestra pequena.
- Licencia Apache 2.0 en el modelo base y en el repositorio: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se indica ninguna restriccion adicional.
- El recuento de parametros del repositorio es un alcance sin verificar y no debe usarse para inferir el tamano real de los pesos ni la memoria necesaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build alternativo con imatrix: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Super ROC: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de soporte en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
