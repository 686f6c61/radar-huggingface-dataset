# MattBright/LFM3-1.7B-i5-CPU-recipe

## Resumen

LFM3-1.7B-i5-CPU-recipe no es un modelo de pesos, sino una receta de inferencia publicada por el usuario MattBright para ejecutar LiquidAI LFM3-1.7B en CPU x86-64 dentro de un portátil de cuatro núcleos (Intel Core i5-10210U, 31 GiB de RAM, Linux) junto al agente de programación Pi. El repositorio incluye un parche para llama.cpp, scripts de instalación y lanzamiento, configuración de afinidad de hilos, claves y valores Q8_0, flash attention, un servidor local sin autenticación en 127.0.0.1:8090 y pruebas automatizadas; los ficheros GGUF de modelo objetivo y draft se descargan desde LiquidAI durante la instalación y consumen aproximadamente 2,5 GiB.

El problema que resuelve es la puesta en marcha reproducible de decodificación especulativa (DSpark) sobre un modelo de 1,7B parámetros en hardware consumer sin GPU. El parche de llama.cpp reordena el cálculo de atención, manteniendo las queries en coma flotante en lugar de redondearlas a Q8_0, y añade una cabeza de salida Q4_0 generada localmente mediante conversión. Sobre tres prompts cortos de 128 tokens con decodificación voraz, el build parcheado con cabeza Q4_0 y DSpark alcanza 32,5 tokens/s en código, 26,2 en prosa y 28,2 en shell, frente a 17,2/17,2/17,4 del build stock sin draft.

La relevancia es acotada pero clara para desarrolladores que quieran un agente de programación local y aislado de red en máquinas modestas: demuestra que el cuello de botella principal en CPU de cuatro núcleos es el acceso a memoria y la atención de la cabeza de salida, no solo el tamaño del modelo. Se publica el 2026-12-27 bajo licencia MIT y tiene 0 descargas y 0 likes, por lo que es una receta experimental no validada de forma general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una receta de inferencia; el modelo objetivo es LFM3-1.7B, no se documenta su arquitectura en la informacion disponible) |
| Parametros totales | 1,7B (modelo objetivo LFM3-1.7B); el repositorio no contiene pesos |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens reservados por el servidor por configuración; solo se han medido hasta 64.893 tokens |
| Tipos de cuantizacion | KV en Q8_0; cabeza de salida Q4_0 generada en conversión local; GGUF de modelo objetivo y draft descargados de LiquidAI |
| Idiomas soportados | no disponibles |
| Licencia | MIT (el modelo base LFM3-1.7B aplica las condiciones de LiquidAI, que el autor remite a revisar antes de descargar) |
| Formato de pesos | GGUF (descargados externamente desde LiquidAI; el repositorio no incluye pesos) |

Otros datos técnicos del paquete:

| Parametro | Valor |
|---|---|
| Requisitos de CPU | x86-64 con AVX2, FMA y F16C; compilación con OpenMP |
| Hilos por defecto | 4 |
| Slots de servidor | 1 |
| Propuestas DSpark por paso | hasta 3 |
| Flash attention | activada por defecto en el parche |
| Espacio en disco | unos 2,5 GiB para los ficheros GGUF más el árbol de código y build |
| Servidor | llama.cpp escuchando en 127.0.0.1:8090 (sin autenticación) |
| Cliente de agente | Pi 1.11.0, alias requerido `lfm3-1.7b` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado: distribuye un parche sobre una revisión concreta de llama.cpp, scripts en Bash, configuración para Pi, lanzadores y una batería de pruebas. El modelo subyacente es LiquidAI LFM3-1.7B, con una cabeza de salida Q4_0 añadida mediante conversión local que conserva el embedding de entrada. La innovación técnica documentada es doble: por un lado, una ruta de atención que mantiene las queries en coma flotante (upstream las redondea a Q8_0), verificada con un error inferior a 6,8e-6 frente a una referencia en doble precisión en 3.168 casos de prueba; por otro, la decodificación especulativa con DSpark y un modelo draft GGUF, con el que se generan hasta tres propuestas por paso.

Los datos de entrenamiento de LFM3-1.7B no se describen en la información disponible (tamaño de corpus, composición, uso de RLHF o DPO). En el plano empírico, el autor documenta que la nueva ruta de atención reproduce exactamente los 128 tokens del build stock en un prompt de shell, pero diverge en el token 33 en un prompt de código y en el 74 en uno de prosa; al restaurar la atención upstream con `GGML_FA_STOCK=1`, los tres prompts vuelven a coincidir con stock. Los continuations voraces cambian dos de tres al cambiar de cabeza, y activar o desactivar DSpark preserva los 128 IDs de token dentro de cada build y cabeza. La perplejidad medida sobre 20 fragmentos de documentación y código fue 8,9955 con QAD original y 9,0593 con cabeza Q4_0.

## Capacidades

- Generación de texto y código con llama.cpp en CPU, con el modelo objetivo LFM3-1.7B, aunque el repositorio no documenta capacidades del propio modelo base.
- Decodificación especulativa con DSpark: hasta tres propuestas por paso con un GGUF draft, sin alteración de los tokens emitidos respecto a la decodificación sin draft en los prompts cortos probados.
- Atención con queries en float, que mejora el rendimiento en prompts largos aunque no aporte mejora apreciable en prompts cortos.
- Integración con el agente Pi mediante alias `lfm3-1.7b`, servidor persistente en 127.0.0.1:8090 y reutilización de prefijo de prompt desde la caché en memoria.
- Uso de tool calling/function calling a través del agente: la suite de smoke de llamadas a herramientas pasó 11 de 11 pruebas con un prompt propio más largo que el de Pi.
- Ejecución de tareas de agente de programación: edición de configuración, creación de scripts, corrección de bugs y automatización de copias de seguridad pasaron en Pi (5 de 6 tareas, entre 6 y 25 segundos cada una).
- Ejecución de comandos de shell y edición de archivos en el espacio de trabajo, sin confirmación interactiva.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modos especiales (visión, audio, razonamiento extendido o etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local sin GPU: ejecutar Pi con LFM3-1.7B en un portátil de cuatro núcleos permite iterar sobre edición de configuración, arreglos de bugs y generación de scripts con un servidor warm en memoria; la reutilización de prefijo (938 de 956 tokens en una sesión nueva sobre la misma carpeta) abarata las sesiones consecutivas.
- Automatización de copias de seguridad mediante comandos: el autor documenta una tarea de automatización de backup superada por el agente en menos de 25 segundos; el modelo soporta tool calling en la suite de smoke y puede ejecutar comandos que el entorno de Pi deja disponibles.
- Asistencia de codificación en entornos aislados: la arquitectura de servidor local en 127.0.0.1:8090 sin salida a red y con el directorio de estado en `~/.local/state` encaja en estaciones de desarrollo con requisitos de privacidad, siempre que se use un espacio de trabajo desechable.
- Experimentación con decodificación especulativa en CPU: la receta incluye builds comparables (stock y parcheado), dos cabezas y DSpark activado o desactivado, con digests de los arrays de tokens en `results/validation.json`, lo que la hace útil como banco de pruebas reproductible de draft verbal y kernels LLVM.
- Validación de cambios de kernel en llama.cpp: la ruta de atención nueva se contrasta contra referencia en doble precisión en 3.168 casos y contra stock en prompts de shell, código y prosa, lo que sirve como base para pruebas de regresión numéricas antes de upstream.
- Prompts de contexto medio en CPU: los tests miden 6.011 y 16.011 tokens de contexto, con throughput de prefill nuevo de 111 a 119 y de 85 a 87 tokens/s, útil para revisión de fragmentos de código de 8 a 16 mil tokens en portátiles.
- Evaluación de calidad de cuantización de cabeza: el autor mide perplejidad sobre 20 fragmentos y compara continuaciones voraces, un flujo replicable para validar reemplazos de cabeza Q4_0 frente a QAD antes de desplegar en producción.

## Benchmarks y rendimiento

Velocidad de decodificación del modelo, 128 tokens, greedy, cuatro hilos, KV en Q8_0, tiempos de prefill excluidos:

| Build y objetivo | Draft | Código (tok/s) | Prosa (tok/s) | Shell (tok/s) |
|---|---:|---:|---:|---:|
| Stock, QAD original | No | 17,2 | 17,2 | 17,4 |
| Stock, QAD original | DSpark, vocabulario completo | 14,8 | 11,9 | 11,7 |
| Parcheado, QAD original | No | 19,9 | 20,0 | 19,7 |
| Parcheado, QAD original | DSpark | 29,5 | 23,4 | 22,5 |
| Parcheado, cabeza Q4_0 | No | 21,2 | 21,1 | 21,1 |
| Parcheado, cabeza Q4_0 | DSpark | 32,5 | 26,2 | 28,2 |

La media de los tres prompts con la configuración por defecto (parcheado, cabeza Q4_0, DSpark) es de 29,0 tokens/s de decodificación en corriente alterna.

Prefill y decodificación con contexto de código:

| Tokens de contexto | Prefill de tokens nuevos (tok/s) | Decodificación sin draft (tok/s) | Decodificación con DSpark (tok/s) |
|---:|---:|---:|---:|
| 6.011 | 111 a 119 | 19,2 | 19,7 |
| 16.011 | 85 a 87 | 14,4 | 14,3 |

Otras mediciones:

| Métrica | Valor |
|---|---|
| llama-bench pp512, build stock QAD | 54,0 tok/s (media de 3 repeticiones) |
| llama-bench pp512, parcheado con cabeza Q4_0 | 126,7 tok/s (media de 3 repeticiones) |
| pp512 parcheado con cabeza Q4_0 en batería | 67,8 tok/s |
| Perplejidad, 20 fragmentos, QAD original | 8,9955 |
| Perplejidad, 20 fragmentos, cabeza Q4_0 | 9,0593 |
| Error máximo de la atención nueva frente a referencia en doble precisión (3.168 casos) | 6,8e-6 |
| Control con `GGML_FA_STOCK=1`, prompts cortos | 21,9 tok/s sin draft; 26,6 tok/s con DSpark |
| Suite de smoke de tool calling | 11/11 aprobadas |
| Tareas Pi (temperatura 0,1, un intento) | 5/6 aprobadas, entre 6 y 25 s cada una |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- CPU x86-64 con AVX2, FMA y F16C; compilación con GCC/G++ y OpenMP.
- Máquina de referencia del autor: Intel Core i5-10210U (cuatro núcleos físicos), 31 GiB de RAM, Linux, sin GPU.
- Espacio en disco: unos 2,5 GiB para los GGUF de objetivo y draft, más el árbol de código y el directorio de compilación.
- Configuración por defecto: cuatro hilos, un slot de servidor, KV Q8_0, flash attention, hasta tres propuestas DSpark por paso.
- VRAM: no aplica; la receta es solo CPU, por lo que no se definen requisitos de GPU.
- GPU recomendadas: no disponibles para esta receta; el paquete no documenta despliegue en GPU.
- Despliegue: llama.cpp parcheado con servidor HTTP local en 127.0.0.1:8090, alias `lfm3-1.7b`, cliente Pi 1.11.0; logs en `$XDG_STATE_HOME/lfm3-local-PORT.log`, datos de Pi en `~/.local/share/lfm3-pi`.
- Throughput observado en decodificación: 22,5 a 32,5 tok/s en los tres prompts de referencia; media por defecto de 29,0 tok/s en CA.
- Throughput de prefill (pp512): 54,0 tok/s en stock y 126,7 tok/s en parcheado con cabeza Q4_0; cae a 67,8 tok/s en batería.
- Latencia de tareas de agente Pi: 6 a 25 segundos por tarea en las pruebas registradas.
- Advertencia de rendimiento: en batería, DSpark fue más lento que la decodificación sin draft en el prompt de shell; la frecuencia y la refrigeración de la CPU influyen en la medición.

## Comparativa con modelos similares

| Aspecto | LFM3-1.7B-i5-CPU-recipe | LFM3-1.7B (LiquidAI, pesos base) | llama.cpp stock (misma revisión) | Build parcheado Q4_0 sin DSpark |
|---|---|---|---|---|
| Tipo | Receta + parche + scripts | Modelo GGUF y pesos | Motor de inferencia | Motor de inferencia modificado |
| Parámetros | 1,7B (del modelo base) | 1,7B | no aplica | no aplica |
| Contexto | 262.144 reservados; medido hasta 64.893 | no disponible | 262.144 con la misma asignación | 262.144 con la misma asignación |
| Decodificación (código) | 32,5 tok/s con DSpark | no disponible | 17,2 tok/s | 21,2 tok/s |
| Decodificación (prosa) | 26,2 tok/s con DSpark | no disponible | 17,2 tok/s | 21,1 tok/s |
| Decodificación (shell) | 28,2 tok/s con DSpark | no disponible | 17,4 tok/s | 21,1 tok/s |
| pp512 | 126,7 tok/s | no disponible | 54,0 tok/s | 126,7 tok/s |
| Perplejidad (20 fragmentos) | 9,0593 | 8,9955 con QAD original | 8,9955 con QAD original | 9,0593 |
| Licencia | MIT | condiciones de LiquidAI | MIT (llama.cpp) | MIT (llama.cpp) |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face (LiquidAI) | GitHub de llama.cpp | Hugging Face |

No se han identificado en la información disponible otros paquetes equivalentes de recetas de decodificación especulativa en CPU para modelos de 1,7B, por lo que la comparativa se limita a las variantes construidas y medidas por el propio autor.

## Limitaciones y advertencias

- El repositorio no contiene pesos: puede quedar inutilizable si el modelo o el draft dejan de estar disponibles en LiquidAI; las condiciones de uso del modelo base son las de LiquidAI y hay que revisarlas antes de la descarga.
- El parche cambia la salida del modelo: con los pesos originales diverge del build stock en el token 33 (código) y el 74 (prosa); la divergencia es atribuible a la ruta de atención nueva y se anula con `GGML_FA_STOCK=1`.
- La perplejidad empeora ligeramente con la cabeza Q4_0 (8,9955 a 9,0593 en 20 fragmentos) y el autor señala que la muestra no permite establecer equivalencia de calidad.
- El servidor local no tiene autenticación y Pi puede ejecutar comandos y editar archivos sin confirmación; su directorio de configuración no aísla comandos. Se recomienda un espacio de trabajo desechable sin secretos y revisar instrucciones y extensiones antes de abrir repositorios no confiables.
- El autor recomienda volver a usar el servidor warm y reutilizar prefijos, porque un reinicio pierde el estado en memoria; el rendimiento decae al llenar el contexto y ningún valor por encima de 64.893 tokens ha sido medido.
- El rendimiento cae en batería y depende de frecuencia y refrigeración; DSpark puede ser más lento que la decodificación directa.
- Es un modelo de 1,7B: en las pruebas de agente falló una tarea (archivo creado con el texto correcto pero sin salto de línea final, reportado como éxito) y las suite son demasiado pequeñas para inferir fiabilidad general.
- Los datos de idiomas, sesgos, tasas de alucinación y benchmark estándar del modelo base no están en la información disponible.
- No hay documentación de despliegue en GPU ni de integración con vLLM o TGI en esta receta.
- Riesgo de licencia: la receta es MIT, pero los pesos descargados y los GGUF draft se rigen por las condiciones de su origen y no por la licencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MattBright/LFM3-1.7B-i5-CPU-recipe
- Modelo base LiquidAI LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Agente Pi: https://pi.dev/
- Documentación del CLI de Hugging Face (hf): https://huggingface.co/docs/huggingface_hub/guides/cli
- Mediciones registradas (`results/validation.json`): https://huggingface.co/MattBright/LFM3-1.7B-i5-CPU-recipe/blob/main/results/validation.json
- Metodología de pruebas (`docs/VALIDATION.md`): https://huggingface.co/MattBright/LFM3-1.7B-i5-CPU-recipe/blob/main/docs/VALIDATION.md
