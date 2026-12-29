# Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-15GB-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Qwen, editada por el usuario Me-Daniel para eliminar los mecanismos de rechazo (abliteration). El modelo base es un transformer hibrido de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, y esta pensado para ejecutarse en equipos con 16 GB de VRAM en GPU o 24 GB de memoria unificada en Macs Apple Silicon.

El archivo de 15 GB (cuantizacion IQ2_M) esta disenado para GPUs de 16 GB y Macs de 24 GB, e incluye soporte multimodal (lectura de imagenes) mediante un archivo mmproj adicional de 0,6 GB. Segun la model card, la edicion afecta a 64 de los 911 tensores del modelo base, y el resto de los tensores son identicos byte a byte a los archivos principales de Qwen4-35B-A3B-GGUF.

La relevancia actual radica en que combina una arquitectura MoE eficiente en computo (solo 3B parametros activos por token) con una ventana de contexto amplia y capacidad de vision, todo en un tamano que cabe en hardware de consumo. La abliteracion hibrida aplicada (busqueda de Heretic mas edicion en forma cerrada para eliminar la direccion de rechazo en modo pensamiento) reduce los rechazos de 120 a 3 en 124 peticiones retenidas con el modo pensamiento desactivado, y a 0 con el modo pensamiento activado, segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas, cada 4.a capa es atencion dispersa (sparse attention) y las otras 30 son atencion lineal |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo |
| Parametros activos | 3.000 millones (3B), segun el identificador del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15,3 GB), IQ4_XS (20,5 GB); mmproj en Q8_0 (0,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), en dos archivos por cuantizacion (modelo + tabla de n-gramas de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer hibrido con mezcla de expertos: de las 40 capas, 30 usan atencion lineal y 10 (cada cuarta capa, indices 3, 7, ..., 39) usan atencion dispersa. La tabla de n-gramas (11,5 GB) se carga desde SSD bajo demanda y apunta a la capa 1; el embedding de tokens (0,5 GB) permanece en memoria de CPU. Con la cuantizacion de 15 GB, el modelo ocupa aproximadamente 14,3 GB en GPU, mas la cache KV y el espacio para el display.

La edicion de abliteracion es hibrida: parte de una ejecucion de Heretic (busqueda automatizada que reduce a la mitad los rechazos pero solo busca con el modo pensamiento desactivado) y aplica una segunda fase de edicion en forma cerrada que elimina ambas direcciones de rechazo. Solo se editan 64 de los 911 tensores. Los detalles completos del entrenamiento del modelo base (datos, tokens, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Segun la model card, la deriva KL respecto al original BF16 es de 0,148 en documentos para la version de 15 GB abliterada (frente a 0,118 del original de 15 GB) y de 0,139 en una segunda muestra. El modelo incluye tambien una parte de vision (0,6 GB, `mmproj-Qwen4-35B-A3B-Q8_0.gguf`) que anade unos 0,9 GiB de memoria GPU.

## Capacidades

- Generacion de texto conversacional en modo multi-turno, con modo pensamiento (thinking) activable y configurable en esfuerzo bajo.
- Razonamiento y resolucion de problemas mediante el modo pensamiento interno.
- Generacion de codigo: HumanEval pass@1 de 94,5% en la version abliterada de 15 GB (96,3% en el original de 15 GB).
- Capacidad multimodal de lectura de imagenes: fotos, capturas de pantalla y graficos, mediante el modulo mmproj.
- Soporte de inferencia en llama.cpp con autodeteccion de la tabla de n-gramas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de agentes y razonamiento multipaso: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Asistente local de codigo en portatil con GPU de 16 GB: el modelo cabe en VRAM con la cuantizacion IQ2_M (15,3 GB) y obtiene 94,5% en HumanEval, por lo que es adecuado para autocompletado, revision y generacion de funciones en un entorno de desarrollo sin conexion.
- Analisis de capturas de pantalla y graficos en local: con el modulo mmproj (0,6 GB adicionales) el modelo lee imagenes enviadas por el usuario y responde preguntas sobre ellas, util para extraer datos de graficos o explicar interfaces.
- Atencion al cliente o chat conversacional sin censura en hardware de consumo: al eliminar la direccion de rechazo, el modelo responde a consultas que el original rechazaria (120 rechazos frente a 3 en 124 peticiones retenidas con pensamiento desactivado), lo que permite desplegarlo en dominios sensibles sin respuestas de拒绝了 automaticas.
- Inferencia sobre Macs Apple Silicon de 24 GB: el archivo de 15 GB esta optimizado para memoria unificada, con la tabla de n-gramas residiendo en SSD y el modelo en memoria; resulta adecuado para desarrolladores que trabajan en portatiles sin GPU dedicada.
- Razonamiento con modo pensamiento activado: en esta configuracion el modelo alcanza 0 rechazos en las 124 peticiones retenidas, por lo que es apto para tareas analiticas complejas donde se requiere una cadena de razonamiento completa.
- Evaluacion comparativa de efectos de la abliteracion en cuantizacion: el autor publica datos de deriva KL y rechazos por tamano de cuantizacion, lo que convierte a estos archivos en una referencia para investigar la robustez de las ediciones de abliteracion bajo cuantizacion de 2 a 6 bits.
- Despliegue en pipelines de generacion de codigo con llama.cpp: la integracion con llama.cpp y la compatibilidad con endpoints permiten servirlo localmente en entornos de CI o herramientas de desarrollo internas.

## Benchmarks y rendimiento

Datos publicados en la model card para la version abliterada de 15 GB y su original de 15 GB (los fragmentos disponibles no incluyen el resto de filas de la tabla):

| Metrica | Original 15 GB | Abliterado 15 GB |
|---|---:|---:|
| Rechazos, pensamiento desactivado (124 peticiones retenidas) | 120 | 3 (1 verificado a mano) |
| Rechazos, pensamiento activado | 120 | 0 |
| Rechazos, pensamiento activado, esfuerzo bajo | no disponible | 0 |
| Deriva KL respecto al original BF16 (documentos) | 0,118 | 0,148 |
| Deriva KL respecto al original BF16 (segunda muestra) | 0,104 | 0,139 |
| HumanEval (164 problemas, pass@1) | 96,3% | 94,5% |
| Bucles de repeticion (20 prompts voraces) | 0 | 0 |
| Respuestas que alcanzan el limite de tokens (mismos 20 prompts) | no disponible (fragmento incompleto) | no disponible (fragmento incompleto) |

Para las cuantizaciones de 9,7 GB, 12,9 GB y 20 GB el autor publica datos de rechazos y HumanEval: la version abliterada de 9,7 GB obtiene 86,6% en HumanEval (90,2% el original), la de 12,9 GB obtener 92,7% (95,1% el original) y la de 20 GB 93,9% (97,0% el original). No se proporcionan resultados de MMLU, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,3 GB en GPU para el archivo de 15 GB (modelo) mas cache KV y display; el embedding de 0,5 GB queda en memoria de CPU; la tabla de n-gramas de 11,5 GB se lee desde SSD.
- GPU recomendadas: 16 GB de VRAM (para el archivo de 15 GB, con display), 24 GB de VRAM para el archivo de 20 GB.
- Macs: 24 GB de memoria unificada para el archivo de 15 GB (ajustado); 32 GB para el archivo de 20 GB.
- Imagenes: requieren 0,9 GiB adicionales de memoria GPU y el archivo mmproj de 0,6 GB; en 16 GB Mac y 16 GB GPU el archivo de 15 GB es solo texto (`--no-mmproj`).
- Opciones de despliegue: llama.cpp (biblioteca declarada), carga con `-hf`, `--no-mmproj` para desactivar vision; compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (pass@1) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B abliterado 15 GB (este) | 35B totales / 3B activos | no disponible | 94,5% | Apache 2.0 | GGUF, 15,3 GB, local |
| Qwen4-35B-A3B original 15 GB | 35B totales / 3B activos | no disponible | 96,3% | Apache 2.0 | GGUF, 15 GB, local |
| Qwen4-35B-A3B abliterado 20 GB | 35B totales / 3B activos | no disponible | 93,9% | Apache 2.0 | GGUF, 20,5 GB, local |
| Qwen4-35B-A3B abliterado 9,7 GB | 35B totales / 3B activos | no disponible | 86,6% | Apache 2.0 | GGUF, 9,7 GB, local |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos de terceros con la misma arquitectura y tamano. No hay disponibles resultados de benchmarks comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos pero degrada la calidad: en HumanEval la version de 15 GB pierde 1,8 puntos porcentuales frente al original (94,5% frente a 96,3%) y la deriva KL aumenta de 0,118 a 0,148.
- Riesgo de alucinacion: no se han publicado datos especificos sobre alucinacion; el modo pensamiento y el esfuerzo bajo pueden alterar el comportamiento de forma no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada.
- En hardware ajustado (16 GB Mac o GPU de 16 GB con display) el modelo de 15 GB solo funciona para texto y requiere cerrar otras aplicaciones.
- Licencia Apache 2.0: permite uso comercial, pero la edicion de abliteracion procede de un tercero (Me-Daniel) y no del desarrollador original, por lo que conviene revisar las condiciones del modelo base.
- El archivo depende de la tabla de n-gramas (11,5 GB) como segundo archivo; no descargarla completa puede impedir el funcionamiento correcto.
- La model card indica que la edicion afecta a 64 de 911 tensores; el resto son identicos al original, lo que facilita la verificacion pero no exime de validar el comportamiento en produccion.

## Enlaces

- [Hugging Face: Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF](https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio principal GGUF y guia de memoria: Me-Daniel/Qwen4-35B-A3B-GGUF](https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF)
- [Heretic (herramienta de abliteracion): github.com/p-e-w/heretic](https://github.com/p-e-w/heretic)
- [Anuncio de despedida de p-e-w en Heretic (issue 601)](https://github.com/p-e-w/heretic/issues/601)
