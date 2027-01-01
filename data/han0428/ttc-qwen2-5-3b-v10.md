# Han0428/TTC-Qwen2.5-3B-v10

## Resumen

TTC-Qwen2.5-3B-v10 es un modelo de lenguaje de 3.085.938.688 parámetros derivado de Qwen/Qwen2.5-3B-Instruct mediante ajuste fino supervisado (SFT) y cuantización GGUF Q4_K_M. Lo publica el usuario Han0428 bajo el paraguas de TTC, una herramienta de escritorio ("adaptador local todo en uno", versión 0.1.0) orientada a la edición offline de archivos de guardado y a la asistencia en la configuración de modificadores.

Su función es actuar como complemento opcional de IA local para TTC: no realiza la detección, modificación ni escaneo de datos por sí mismo (eso lo cubre el "modelo cero" T0 de la aplicación), sino que ayuda a interpretar campos, filtrar candidatos y resolver dudas básicas. Se distribuye en un único GGUF de 1,80 GiB pensado para ejecutarse con Ollama en CPU (unos 2,02 GiB de RAM) o GPU (unos 2,01 GiB de VRAM).

Su relevancia es acotada: es un modelo de nicho, con 368 descargas y 1 like en el momento de la consulta, que hereda las capacidades de Qwen2.5-3B-Instruct pero las especializa en una tarea muy concreta mediante un dataset de ajuste no publicado. No es un modelo de propósito general ni compite con modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor cita pruebas con 4096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | chino (zh) e inglés (en), segun los tags |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | GGUF (archivo `cheatl-qwen25-3b-sftv100-q10-q4_K_M.gguf`, 1.929.902.624 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct, un transformer denso de 3,08 mil millones de parámetros con atención estándar y tokenización BPE de Qwen. Sobre la model card de Qwen2.5-3B-Instruct, el autor ha aplicado ajuste fino supervisado (SFT) y una cuantización Q4_K_M para producir un GGUF de 1,80 GiB. No se publican datos sobre el volumen de tokens de entrenamiento, la composición del dataset de SFT, ni si se empleó RLHF o DPO en la fase de ajuste.

La model card indica que el checkpoint está alineado con el runtime `v10.0-runtime-aligned` de TTC y que la salida esperada en las tareas de "dirección de descubrimiento" tiene formato de llaves (`{}`). En una prueba de 70 preguntas, el modelo pasó 41 (58,6%) con 0 errores de formato de llaves. No se mencionan técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto en chino e inglés, heredada de Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a preguntas de dominio acotado, según la prueba de 70 preguntas offline (58,6% de aprobación estricta).
- Formato de salida estructurado en llaves (`{}`) para tareas de "dirección de descubrimiento".
- Asistencia a la interpretación de campos, filtrado de candidatos y diagnóstico básico en la herramienta TTC.
- Conversación multi-turno (tag `conversational`), sujeta a un contexto no especificado.
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes ni modo de razonamiento explícito.
- Ejecución offline con Ollama en loopback (`127.0.0.1`).

## Casos de uso

- Descubrimiento de campos en archivos de guardado: el modelo propone interpretaciones a partir de las preguntas "de dirección de descubrimiento" del flujo de TTC, con un formato de llaves que simplifica el parseo y evita errores de estructura (0 errores en la batería de 70 preguntas).
- Filtrado y sugerencia de candidatos en la edición de guardados: dado un conjunto de campos y valores, el modelo ordena y explica candidatos plausibles, y el usuario confirma manualmente antes de escribir.
- Diagnóstico básico de la herramienta: responder preguntas frecuentes sobre configuración, instalación de Ollama o importación de modelos sin enviar datos a la red.
- Asistencia local sin conexión: despliegue en máquinas sin acceso a internet, con un consumo de unos 2,02 GiB de RAM en CPU o 2,01 GiB de VRAM en GPU, lo que permite usar portátiles modestos.
- Apoyo bilingüe chino-inglés en documentación y comentarios de la herramienta: traducción y aclaración de mensajes del runtime TTC durante la edición de archivos.
- Generación de explicaciones breves para la interfaz: descripciones de campos y advertencias sobre valores atípicos, con el usuario como validador final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato evaluativo es interno a TTC:

| Prueba | Resultado |
|---|---|
| Dirección de descubrimiento (70 preguntas, aprobación estricta offline) | 41 / 70 (58,6%) |
| Errores de formato de llaves | 0 |
| VRAM (GPU, contexto 4096, petición corta) | ~2,01 GiB |
| RAM (CPU, contexto 4096) | ~2,02 GiB |

No hay datos de MMLU, HumanEval, GSM8K ni de comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: ~2,01 GiB con GGUF Q4_K_M y contexto 4096 (peticiones cortas).
- RAM estimada en CPU: ~2,02 GiB con GGUF Q4_K_M y contexto 4096.
- GPU recomendadas: no se especifican; por huella de memoria, cualquier GPU con 3-4 GiB o más debe ser suficiente (GTX 1050 Ti, RTX 3060, etc.), así como A100/H100 aunque estén sobredimensionadas.
- Cabe en GPU de consumo: sí, incluso en iGPU con memoria unificada suficiente.
- Despliegue: Ollama (flujo documentado por el autor, importando el GGUF en `127.0.0.1`), o llama.cpp al ser GGUF Q4_K_M. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTC-Qwen2.5-3B-v10 | 3,09B | no disponible (pruebas a 4096) | TTC discovery: 58,6% (70 p.) | qwen-research | GGUF Q4_K_M; 368 descargas |
| Qwen2.5-3B-Instruct | 3,09B | no disponible en la información | base, con benchmarks publicados por Qwen fuera de esta ficha | qwen-research | safetensors y múltiples cuantizaciones |
| Otros afinados de Qwen2.5-3B-Instruct | ~3,09B | depende del autor | no disponible | suele heredar qwen-research | GGUF; cifras muy variables |

La comparación es limitada porque el único modelo del que se dispone de datos en esta búsqueda es el propio TTC-Qwen2.5-3B-v10; los demás modelos de la categoría no aparecen en la información proporcionada. Como referencia estructural, este modelo comparte base y licencia con Qwen2.5-3B-Instruct, pero su ajuste está acotado a la tarea de TTC y no se ha evaluado en benchmarks generales.

## Limitaciones y advertencias

- Licencia qwen-research heredada de Qwen2.5-3B-Instruct: sujeta a los umbrales de investigación y comercialización de la Qwen Research License Agreement; para uso comercial en producción conviene revisar los términos completos.
- El ajuste SFT se realizó sobre un dataset no publicado; no se puede auditar la distribución de datos ni el posible sobreajuste a las 70 preguntas de "dirección de descubrimiento", cuyos 41 aciertos no constituyen un benchmark general.
- Riesgo de alucinación: el modelo es de 3B parámetros y está afinado para sugerir interpretaciones; el autor indica que la IA solo ofrece sugerencias y que la escritura final depende de la verificación manual del usuario.
- Capaz de chino e inglés según los tags, pero la interfaz y las instrucciones de TTC están redactadas en chino, lo que puede penalizar el uso en castellano u otros idiomas.
- La longitud de contexto no está declarada y las pruebas se hicieron con 4096 tokens; las peticiones largas pueden degradar la calidad.
- El repositorio tiene 1 like y 368 descargas; el ecosistema de usuarios es mínimo, por lo que el soporte y el mantenimiento son inciertos.
- Depende de Ollama para el flujo de importación documentado, aunque el formato GGUF permite otros ejecutores compatibles.
- El nombre del archivo (`cheatl-qwen25-3b-sftv100-q10-q4_K_M.gguf`) y los mensajes de la model card sugieren que el modelo se orienta a la edición de guardados de juegos; conviene verificar que no se vaya a usar en contextos para los que no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Han0428/TTC-Qwen2.5-3B-v10
- Repositorio y página de releases de TTC: https://github.com/Hann428/TTC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Archivo GGUF (referenciado en la model card): `cheatl-qwen25-3b-sftv100-q10-q4_K_M.gguf`, SHA-256 `14613c73005033cb026a12194310502867cbf821f6b5dca73db8caf78d873fc8`
