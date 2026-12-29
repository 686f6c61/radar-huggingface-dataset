# goodmai/Qwen3-0.6B-Q8_0-GGUF

## Resumen

`goodmai/Qwen3-0.6B-Q8_0-GGUF` es una cuantizacion en formato GGUF (celda `gguf:q8_0`) del modelo `Qwen/Qwen3-0.6B-FP8`, publicada por el usuario goodmai el 29 de diciembre de 2026. Se trata de un derivado de la familia Qwen3 de Alibaba, en su variante mas pequena, con 751.632.384 parametros de pesos completos y un repositorio de 1,2 GB. El pipeline declarado es `text-generation` y la libreria, `gguf`, por lo que el artefacto esta pensado para inferencia en entornos compatibles con GGUF.

La relevancia de esta publicacion no esta en el modelo base, sino en la metodologia de conversion y validacion: la model card documenta que la cuantizacion se ha verificado con la herramienta Basalt (commit `812d08b2`, binario de release con SHA-256 `34a2c7d952ba`) dentro de una matriz de pruebas identificada como `quant-matrix-1779-v026` (gate C). El autor reporta metricas concretas de rendimiento en Apple Silicon: 138,17 tok/s en decodificacion, 879,63 tok/s en prefill, un pico de GPU de 1,159 GB y 22.680 aciertos de kernels nativos sin ningun fallback.

La ficha se centra en lo que la informacion disponible permite afirmar: arquitectura heredada del modelo base, formato de distribucion y cifras de conversion. Los datos no publicados en la model card (licencia, idiomas, cuantizaciones adicionales, benchmarks) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen3-0.6B-FP8; no detallada en la model card |
| Parametros totales | 751.632.384 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (formato GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo unico documentado es la procedencia: la cuantizacion parte de `Qwen/Qwen3-0.6B-FP8` (referencia `e5be08033360`) y se convierte a GGUF en la celda `gguf:q8_0` en un tiempo de conversion de 5,68 s.

El proceso de conversion emplea Basalt (repositorio en GitHub, commit `812d08b2`, binario de release con SHA-256 `34a2c7d952ba`) y supera el gate C de la matriz `quant-matrix-1779-v026`. Durante la verificacion se registraron 22.680 aciertos de kernels nativos con 0 fallbacks, con la bandera `silent_fallback: false`, lo que indica que la ejecucion no recurrio a rutas alternativas no nativas en la prueba documentada. Las etiquetas del repositorio incluyen `apple-silicon` y `basalt`, lo que sitúa la validacion en hardware de Apple. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni tecnicas de atencion o decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Ejecucion mediante kernels nativos en el entorno Basalt/Apple Silicon, con 0 fallbacks en las pruebas reportadas.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y multilingueismo: no disponibles en la informacion proporcionada. Aunque el modelo base Qwen3 suele cubrir parte de estas areas, esta ficha no dispone de datos verificados para este artefacto concreto.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el artefacto esta etiquetado `apple-silicon` y validado con Basalt; su pico de GPU de 1,159 GB lo hace apto para portatiles con memoria unificada, por ejemplo para asistentes de texto embebidos en aplicaciones de escritorio.
- Pruebas de cuantizacion y benchmarking: el repositorio documenta un flujo reproducible (gate C, matriz `quant-matrix-1779-v026`, hash del binario y tiempos de conversion) que sirve como referencia para comparar celdas de cuantizacion dentro de pipelines de CI de modelos.
- Despliegue de bajo coste en CPU/GPU consumer: al estar en GGUF, puede cargarse con runtimes compatibles para tareas de generacion de texto en entornos sin aceleradores dedicados.
- Prototipado de chatbots conversacionales: el pipeline `text-generation` y la etiqueta `conversational` permiten integrarlo como base para demos de dialogo en local antes de escalar a modelos mayores.
- Evaluacion de compatibilidad de kernels: los contadores de aciertos y fallbacks reportados permiten comprobar si un backend (Basalt u otro runtime GGUF) ejecuta la celda Q8_0 sin rutas no nativas, util para decidir despliegues en produccion.
- Generacion de texto en pipelines de preprocesado o etiquetado: con 751,6 M de parametros y un repo de 1,2 GB, es viable cargarlo en procesos por lotes para tareas sencillas de completado o resumen cuando no se dispone de GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Si publica cifras de rendimiento de la conversion verificada:

| Metrica | Valor |
|---|---|
| Decode (generacion) | 138,17 tok/s |
| Prefill | 879,63 tok/s |
| Pico de GPU | 1,159 GB |
| Tiempo de conversion | 5,68 s |
| Aciertos de kernels nativos | 22.680 |
| Fallbacks | 0 |
| `silent_fallback` | false |

No se indica el hardware exacto ni la longitud de secuencia empleada en estas mediciones.

## Requisitos de hardware

- VRAM: el autor reporta un pico de GPU de 1,159 GB durante la prueba con Q8_0; el repositorio ocupa 1,2 GB en disco.
- Hardware validado: Apple Silicon (etiquetas `apple-silicon` y `basalt`); no se especifica el chip concreto.
- GPU consumer: por el tamano (751,6 M de parametros en Q8_0), cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre, aunque la validacion documentada es en Apple Silicon.
- Opciones de despliegue: Basalt (herramienta usada para la cuantizacion y validacion); al ser GGUF, deberia ser compatible con runtimes GGUF habituales, aunque no se confirma su compatibilidad en la informacion disponible.
- Latencia y throughput: 138,17 tok/s en decodificacion y 879,63 tok/s en prefill en el entorno de prueba del autor; sin datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/Qwen3-0.6B-Q8_0-GGUF` | 751.632.384 | No disponible | No disponible | GGUF (Q8_0) | Hub, 0 descargas |
| `Qwen/Qwen3-0.6B-FP8` (modelo base) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hub (referenciado) |
| Alternativas Qwen3-0.6B en otros formatos | No disponible | No disponible | No disponible | GGUF/varios | No disponible |

No se dispone de datos de rendimiento comparativos ni de otros artefactos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica licencia; no puede asumirse uso comercial sin consultar la licencia del modelo base `Qwen/Qwen3-0.6B-FP8`.
- No se documentan los idiomas soportados ni la longitud de contexto, por lo que no deben asumirse capacidades multilingues ni ventanas largas.
- No hay benchmarks de calidad: no existe evidencia publicada aqui del impacto de la cuantizacion Q8_0 frente al modelo FP8 original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni issues reportados.
- Las metricas de rendimiento (138,17 tok/s decode, 1,159 GB de pico) corresponden a un entorno Basalt/Apple Silicon concreto y no son extrapolables a otros backends.
- Al ser un derivado de un modelo de 0,6B, la cobertura de tareas complejas de razonamiento y codigo sera limitada; no se recomienda para produccion sin evaluacion propia.
- Riesgo de alucinacion, sesgos y restricciones de uso: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-FP8
- Herramienta Basalt: https://github.com/goodmai/basalt
