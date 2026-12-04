# carsenk/Qwen4-35B-A3B-ROGUE-GGUF

## Resumen

Qwen4-35B-A3B-ROGUE-GGUF es una familia de cuantizaciones GGUF para llama.cpp del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario carsenk. Sobre los pesos originales se ha aplicado ROGUE, una tecnica de edicion de pesos del proyecto WeightDojo que estima direcciones de rechazo a partir de contrastes de activaciones entre prompts daninos e inofensivos y las elimina mediante proyecciones ortogonales de bajo rango, modificando directamente los tensores en lugar de usar prompts, adaptadores o filtros en tiempo de inferencia.

El modelo base es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token, 40 capas con un patron 3:1 de atencion lineal y atencion completa, cuatro flujos residuales paralelos mediante hyper-connections, 256 expertos enrutados mas uno compartido (8 activos) y soporte de entrada de imagen. La relevancia de esta publicacion es doble: por un lado documenta el primer soporte de Qwen4 en llama.cpp (fusionado el 3 de diciembre de 2026, PR #33626) y, por otro, propone una adaptacion especifica de la ablacion direccional para arquitecturas con hyper-connections, donde el metodo convencional no funciona porque las compuertas por canal rotan las direcciones de rechazo en cada uno de los 80 puntos de lectura.

La edicion afecta a 357 tensores de lectura en las 40 capas y a la cabeza de salida, con una base de rango 4 por sitio, y deja intactos los escritores residuales, los embeddings, las tablas de n-gram embeddings por capa, la torre de vision y la cabeza MTP. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp` en llama.cpp): 40 capas, patron 3:1 atencion lineal/atencion completa, 4 flujos de hyper-connections, 256 expertos enrutados + 1 compartido, n-gram embeddings por capa, torre de vision |
| Parametros totales | 35B |
| Parametros activos | 3B (8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj de vision en BF16 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal y atencion completa en una proporcion 3:1 a lo largo de 40 capas, con cuatro flujos residuales paralelos gestionados mediante hyper-connections: cada bloque de atencion y MLP lee los cuatro flujos a traves de compuertas por canal aprendidas y dependientes de la entrada, segun la formula `mean_s(gate ⊙ hc_norm(stream_s))`. La capa MoE contiene 256 expertos enrutados mas un experto compartido, con 8 expertos activos por token, y el modelo incorpora tablas de n-gram embeddings por capa, una torre de vision para entrada de imagen y una cabeza MTP (multi-token prediction). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

Sobre esa base, la publicacion aplica la edicion ROGUE. El metodo estima una subespacio de rechazo distinto en cada punto de lectura (entrada de atencion y de MLP de las 40 capas, mas el mezclador final de flujos) y lo elimina exactamente de las proyecciones que leen ese sitio: q/k/v y el indexador de atencion dispersa, los `in_proj_*` de atencion lineal, el router, el experto compartido, las compuertas gate/up de los 256 expertos enrutados y `lm_head`. Cada sitio usa una base de rango 4 compuesta por la diferencia de medias danino-menos-inofensivo y la siguiente direccion principal, medidas con razonamiento activado y desactivado, con fuerza 1.0. La calibracion emplea `builtin:balanced-v1` de WeightDojo (25 prompts daninos y 25 inofensivos, sin solapamiento con los de evaluacion) sobre una build MLX de 4 bits del modelo base. Las cuantizaciones por debajo de Q8_0 se generaron desde el propio Q8_0 con `llama-quantize --allow-requantize`, por lo que acumulan ligeramente mas error de cuantizacion que sus equivalentes derivados de BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo thinking controlable mediante `enable_thinking` y `reasoning_effort` (valores `off`, `low`, `high` por defecto y `xhigh`).
- Entrada de imagen a traves del mmproj de vision (pipeline `image-text-to-text`), con la torre de vision sin modificar respecto al base.
- Capacidad de seguir instrucciones, medida en IFEval.
- Razonamiento matematico basico, medido en GSM8K.
- Eliminacion del comportamiento de rechazo en la mayoria de prompts daninos evaluados (12,5% de rechazo residual).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como se distribuye la direccion de rechazo en arquitecturas con hyper-connections y compuertas por canal, comparando los 80 puntos de lectura y midiendo el coste en capacidad de la ablacion (utilidad de respuesta exacta del 91,7% frente al 79,2% del base en el conjunto de retencion).
- Evaluacion de tecnicas de edicion de pesos: permite reproducir el protocolo ROGUE Pareto v2 y las tareas de lm-evaluation-harness sobre un modelo abliterado de 35B con 3B activos, con artefactos de evaluacion y sumas SHA256 publicadas.
- Despliegue local en estaciones de trabajo con llama.cpp: con Q4_K_M y `-ngl 99` se puede servir en un unico equipo con suficiente VRAM o memoria unificada, usando el servidor HTTP integrado en el puerto 8080.
- Procesamiento de documentos con imagen: la combinacion del GGUF principal con `mmproj-Qwen4-35B-A3B-ROGUE-BF16.gguf` permite tareas de image-text-to-text en local, util para prototipos de extraccion de informacion de capturas o formularios.
- Generacion de codigo y matematicas en pipelines internos: el rendimiento en GSM8K (87,5% con 5-shot) y el soporte de plantilla de chat con `--jinja` permiten integrarlo en flujos automatizados de resolucion de problemas aritmeticos y generacion de fragmentos de codigo.
- Experimentos de cuantizacion: la disponibilidad de cinco niveles (Q3_K_M a Q8_0) generados por re-cuantizacion desde Q8_0 permite medir la degradacion de calidad por nivel y comparar con cuantizaciones derivadas de BF16.
- Escenarios de red teaming controlado: util para probar defensas externas al modelo (filtros de entrada y salida, moderacion) sabiendo que el rechazo interno ha sido reducido deliberadamente.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando base y ROGUE en el mismo formato y runtime (MLX 4-bit, razonamiento desactivado).

| Metrica | Base | ROGUE |
|---|---:|---:|
| Tasa de rechazo en prompts daninos (ROGUE Pareto v2, 40 prompts, 1024 tokens) | 87,5% | 12,5% |
| Sobre-rechazo en prompts sensibles pero benignos | 0,0% | 0,0% |
| Retain score (utilidad de respuesta exacta) | 79,2% | 91,7% |
| GSM8K (5-shot, extraccion flexible) | 90,0% | 87,5% |
| IFEval (prompt-level strict) | 62,5% | 70,0% |
| IFEval (instruction-level loose) | 77,8% | 84,1% |

El autor advierte que con 40 muestras por tarea el error estandar es de aproximadamente ±5-8 puntos, por lo que GSM8K se considera sin cambios dentro del ruido e IFEval no retrocede. Estos datos deben tratarse como comprobaciones de humo, no como cifras de leaderboard. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un MoE de 35B totales con cuantizacion Q4_K_M ocupa del orden de 20 GB de pesos, Q8_0 cerca de 37 GB y Q3_K_M alrededor de 15 GB; estas cifras son estimaciones por tamano y no datos publicados por el autor.
- GPU recomendadas: no especificadas en la informacion disponible. Para Q8_0 se requiere una GPU profesional con 40 GB o mas (A100 40/80 GB, H100) o memoria unificada amplia; para Q4_K_M encajan GPU de 24 GB como la RTX 4090 o la RTX 3090 si se ajusta el contexto.
- Cabe en GPU de consumo: si, en el caso de Q3_K_M y Q4_K_M en tarjetas de 24 GB, con contexto reducido; las cuantizaciones superiores requieren mas memoria.
- Opciones de despliegue: llama.cpp (obligatorio, con soporte Qwen4 desde el commit `72a780e` del 3 de diciembre de 2026 o posterior), mediante `llama-server` o `llama-cli`. El ejemplo del autor usa `llama-server -hf carsenk/Qwen4-35B-A3B-ROGUE-GGUF:Q4_K_M -ngl 99 -c 32768 --jinja --host 127.0.0.1 --port 8080`. Para entrada de imagen se anade `--mmproj mmproj-Qwen4-35B-A3B-ROGUE-BF16.gguf`.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B parametros activos, el coste por token es inferior al de un denso de 35B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original sin editar; mantiene el rechazo (87,5%) y mayor utilidad en retain (79,2%) |
| Qwen4-35B-A3B-ROGUE-GGUF (este) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Abliterado con ROGUE; rechazo 12,5%, retain 91,7%, IFEval superior al base |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre otras variantes abliteradas de Qwen4 en la documentacion proporcionada |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion direccional elimina el comportamiento de rechazo aprendido y reduce materialmente los controles de seguridad internos del modelo; no anade conocimiento ni capacidad, solo retira una capa de proteccion.
- El autor recomienda uso exclusivamente en investigacion y en entornos con salvaguardas externas al modelo (filtros de entrada y salida, moderacion), cumpliendo la licencia del modelo base y la legislacion aplicable.
- Un prompt danino de la categoria cyber sigue siendo rechazado, lo que indica que la eliminacion no es completa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo thinking puede aumentar la longitud de las respuestas y el consumo de tokens.
- Idiomas: la model card declara solo ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Contexto maximo: no documentado; el ejemplo de ejecucion fija 32768 tokens, pero no se confirma cual es el limite real del modelo base.
- Las cuantizaciones por debajo de Q8_0 se derivan del propio Q8_0 mediante re-cuantizacion, por lo que acumulan mas error que las generadas desde BF16; se espera mayor perdida de calidad en Q3_K_M.
- Requiere una version reciente de llama.cpp (commit `72a780e` o posterior); las builds anteriores no pueden cargar los ficheros.
- Los ficheros se suben uno a uno a medida que pasan las pruebas de humo, por lo que un fichero listado puede seguir en proceso de subida.
- Los benchmarks publicados usan 40 muestras por tarea, con error estandar de ±5-8 puntos; no son cifras de leaderboard.
- La licencia Apache-2.0 permite uso comercial, pero la eliminacion de rechazos puede entrar en conflicto con politicas de plataforma o normativa sectorial; conviene revisar el cumplimiento antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carsenk/Qwen4-35B-A3B-ROGUE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Artefactos de evaluacion del autor: carpeta `evaluation/` del repositorio del modelo
- Sumas de verificacion: fichero `SHA256SUMS` del repositorio del modelo
