# Carbon04/qwen3.8-shadows

## Resumen

Carbon04/qwen3.8-shadows es el repositorio de resultados del estudio Shadow MoE sobre el modelo objetivo Qwen3.8-Flash-Next. No contiene pesos de un modelo generativo utilizable: contiene checkpoints de "sombras", modelos pequenos entrenados desde inicializacion aleatoria para predecir, capa por capa, que expertos eligira el router del modelo objetivo. Con esas predicciones, un motor de inferencia puede precargar los expertos antes de que el router los seleccione, reduciendo la latencia de acceso a memoria en modelos MoE.

El repositorio ocupa 33,2 GB y agrupa 16 carpetas de trabajos de entrenamiento (`q38r1-*`) con checkpoints en float16 (`.pt`), registros de entrenamiento y tablas de puntuacion, ademas de un shard reservado de rutas reales del modelo objetivo (`q38r1-tr`) y tablas de puntuacion sobre distintos tipos de texto (`q38g1-gev0`). Se publica como salida de investigacion "tal cual" (as is) y la version para motores de inferencia (GGUF) y el informe completo quedan para la publicacion final del proyecto.

Su relevancia es metodologica: explora si una red auxiliar ligera puede anticipar el enrutamiento de un MoE grande con suficiente precision como para justificar expert-prefetching, y libera rutas y estadisticas de estado oculto para que otros grupos reproduzcan o extiendan el experimento. NO es un modelo desplegable para generacion: no hay tokenizer, config de arquitectura generativa ni inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes predictoras auxiliares ("sombras") para enrutamiento MoE del modelo objetivo Qwen3.8-Flash-Next; las sombras son modelos pequenos, algunas "anchored" que leen estado oculto o cache K/V del objetivo |
| Parametros totales | No disponible de forma agregada; el sufijo de carpeta indica anchura (p. ej. `u64`, `u128`, `f128`, `t128`, `u360`, `f360`, `m360`, `t360`, `c360`, `uag128`, `uag360`). No se publican recuentos exactos de parametros por sombra |
| Parametros activos | No aplica (no es un MoE desplegable; predicen rutas de un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Checkpoints en float16 (`shadow_f16.pt`, `anchored_f16.pt`); la version GGUF para motores esta anunciada pero no incluida |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para los checkpoints de sombra, y Qwen Community License 1.0 en la medida en que sean obras derivadas de Qwen3.8-Flash-Next; ficheros derivados de FineWeb-Edu bajo ODC Attribution v1.0 con terminos de Common Crawl; etiqueta de licencia en Hugging Face: `shadow-moe-multi` (otra) |
| Formato de pesos | PyTorch `.pt` (float16); `.npy` para shards de tokens y rutas; `.npz` para estadisticas (grams.npz) |

## Arquitectura y entrenamiento

Cada sombra es una red pequena entrenada desde inicializacion aleatoria cuya tarea es predecir, en cada capa del MoE objetivo, el conjunto de expertos que el router de Qwen3.8-Flash-Next seleccionara para el token actual. Las variantes "anchored" (`anchored_f16.pt`, sufijos `ua`, `uag`, `ta`) reciben ademas informacion del estado oculto del objetivo en unas pocas capas mientras este se ejecuta, sin almacenar nada persistente de ese estado; las no ancladas operan unicamente con los tokens. Las recetas identificadas por prefijo de carpeta son `u`, `f`, `m`, `t` y `c` (control), con anchuras de 64, 128 y 360, y variantes de entrenamiento mas largo (`f128long`, `t128long`, `ta128long`).

Los datos de entrenamiento son rutas trazadas al ejecutar Qwen3.8-Flash-Next (en el GGUF publicado por Unsloth) sobre texto de FineWeb-Edu. El conjunto `q38r1-tr` incluye un shard reservado (`shard_0225_tokens.npy` y `shard_0225_ids.npy`) con IDs de token y rutas del objetivo, y estadisticas resumen de estados ocultos (`dense/dense/m_energy/grams.npz`) y sondas. `q38g1-gev0` contiene tablas de puntuacion de las sombras sobre varios tipos de texto, sin los textos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de rutas, ni el uso de RLHF/DPO (no aplica, al no ser un modelo generativo).

## Capacidades

- Prediccion de rutas MoE capa por capa para habilitar expert-prefetching en un motor de inferencia.
- Clasificacion de expertos seleccionados por token y por capa (salida tabular/vectorial, no texto).
- Variantes ancladas que condicionan la prediccion con el estado oculto del modelo objetivo en ciertas capas.
- Evaluacion por lotes mediante las tablas de puntuacion incluidas (`q38g1-gev0`) sobre distintos tipos de texto.
- Reproduccion de rutas con el shard reservado de tokens y rutas del objetivo.
- No soporta generacion de texto, tool calling, agentes, razonamiento lingüistico, vision ni audio: no es un LLM.
- No se declara soporte multilingue; los datos proceden de FineWeb-Edu (principalmente ingles).

## Casos de uso

- Prototipado de expert-prefetching en motores MoE: integrar una sombra `u*/f*/t*` en un motor que ejecute Qwen3.8-Flash-Next para solicitar por adelantado los expertos predichos y medir el acierto frente a las rutas reales con el shard reservado.
- Investigacion sobre predictibilidad del enrutamiento: comparar recetas (`u`, `f`, `m`, `t`) y controles (`c360`, `c128`) para determinar cuanto del enrutamiento de un MoE grande es predecible solo con tokens y cuanto requiere el estado oculto (variantes `anchored`).
- Analisis de costes de precarga: estimar a partir de las tablas de puntuacion de `q38g1-gev0` en que regimenes de anchura (64/128/360) y tipo de texto el prefetch reduce transferencias de memoria respecto a la lectura bajo demanda.
- Reproduccion academica: usar `q38r1-tr/heldout` y `dense/grams.npz` como entorno controlado de evaluacion de calibracion de rutas, sin necesidad de redistribuir pesos del objetivo.
- Estudio de escalado de modelos auxiliares: entrenar o reentrenar sombras con los logs de entrenamiento incluidos como linea base para medir el efecto de la anchura y de un entrenamiento mas largo (`f128long`, `t128long`).
- Formacion y docencia sobre MoE: ejemplo abierto de trazado de rutas, analisis de energia/estadisticas de estados ocultos y evaluacion de un predictor auxiliar frente a controles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Existen tablas de puntuacion de las sombras en `q38g1-gev0`, pero los valores no se recogen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para las sombras: no disponible un recuento exacto de parametros; los checkpoints son float16 y el repositorio completo suma 33,2 GB, por lo que el conjunto de sombras cabe en una GPU consumer de 24 GB si se carga una sombra a la vez.
- Requisito dominante: ejecutar Qwen3.8-Flash-Next (modelo objetivo) para trazar rutas o servir inferencia, lo que exige el hardware propio del objetivo; no se facilita en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion; por tamano, el entrenamiento y la evaluacion de sombras de anchuras 64-360 son viables en una unica GPU consumer o de datacenter, mientras que el modelo objetivo requiere GPU de datacenter.
- Opciones de despliegue: no se distribuyen GGUF; para usar las sombras hay que cargar los `.pt` con PyTorch o portar la red a un motor. El anuncio menciona ficheros GGUF en la version publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon04/qwen3.8-shadows | Predictores auxiliares de enrutamiento MoE (salida de investigacion) | No disponible (anchuras 64-360) | No disponible | Apache 2.0 + Qwen Community License 1.0 (derivados) | Repo publico HF, 33,2 GB, sin GGUF |
| Qwen3.8-Flash-Next | MoE generativo (modelo objetivo) | No disponible en la informacion | No disponible en la informacion | Qwen Community License 1.0 | Disponible en HF y en GGUF de Unsloth |
| Metodos de expert-prefetching en MoE (linea generica de investigacion) | Predictores de enrutamiento | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; no debe seleccionarse para ese fin.
- Los checkpoints son salidas de investigacion "as is", sin garantia de exactitud de prediccion; no se publican metricas de acierto en la informacion disponible.
- Mezcla de licencias: Apache 2.0 y Qwen Community License 1.0 por herencia del modelo objetivo. Un producto comercial con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales debe mostrar el nombre del modelo en la interfaz, y un negocio de "Model as a Service" o "AI Work Assistant" requiere licencia separada de Qwen.
- Ficheros derivados de FineWeb-Edu (`q38r1-tr/heldout/*`, `grams.npz`) bajo ODC Attribution v1.0 y sujetos a los terminos de uso de Common Crawl.
- Los datos son principalmente ingleses; comportamiento en castellano u otros idiomas no documentado.
- Dependencia del modelo objetivo y de su ejeccion concreta: las sombras solo tienen sentido con Qwen3.8-Flash-Next, y las variantes ancladas requieren acceso al estado oculto durante la ejecucion.
- Proyecto independiente, sin afiliacion ni respaldo de Alibaba/Qwen, Unsloth ni Hugging Face.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero una prediccion de rutas incorrecta degrada el rendimiento del prefetch y puede consumir ancho de banda de memoria innecesariamente.

## Enlaces

- Modelo: https://huggingface.co/Carbon04/qwen3.8-shadows
- Licencia de sombras (Apache 2.0): `LICENSE` en el repositorio
- Licencia del objetivo: `LICENSE-QWEN` en el repositorio (revision `812d96e10a0dd82b69d749e68693698cf6c36daa`)
- Modelo objetivo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del objetivo (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia ODC Attribution v1.0: https://opendatacommons.org/licenses/by/1-0/
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
