# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit es una cuantizacion no oficial en 4 bits, en formato MLX, de un modelo Qwen3.8-Flash-Next que ha sido "abliterado" (decensurado) mediante la herramienta Heretic. Lo publica el usuario darrellbest y deriva de trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez parte del modelo original Qwen/Qwen3.8-Flash-Next de Alibaba. El modelo base emplea un esquema de mezcla de expertos (MoE) con un cabezal de prediccion multi-token (MTP) y una tabla n-gram (PLE) de gran tamano que se distribuye por separado.

El interes de esta ficha es doble: por un lado documenta un modelo de 128.799.735.699 parametros totales (unos 128,8 mil millones) cuantizado uniformemente a 4 bits con grupo 64 y ponderacion por imatrix, orientado a codigo y uso con agentes; por otro, ilustra el ecosistema de variantes "abliterated" que eliminan los mecanismos de rechazo del modelo original, con las implicaciones eticas y de seguridad que ello conlleva.

Es relevante ahora porque combina tres tendencias: cuantizacion agresiva para ejecucion en Apple Silicon, modificacion de alineamiento (abliteration) y distribucion fragmentada del modelo (pesos y tabla n-gram separados). El autor advierte explicitamente de que los modelos abliterados obedecen peticiones daninas con mucha mas frecuencia que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal y completa), cabezal MTP y tabla n-gram (PLE) |
| Parametros totales | 128.799.735.699 (aprox. 128,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits uniforme, grupo 64, ponderacion imatrix (formato MLX); tabla n-gram en 8, 6 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en layout MLX (qwen4_exp); tabla n-gram en ngram_table.bin |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion hibrida: combina capas de atencion lineal y capas de atencion completa, segun se deduce de las proyecciones de salida de atencion (o_proj y out_proj de atencion lineal) modificadas por Heretic en las capas 32-47. Incorpora un cabezal de prediccion multi-token (MTP) y una tabla n-gram (PLE) de aproximadamente 102 GB y 51 mil millones de parametros, que en este repositorio se distribuye aparte como ngram_table.bin en packs de 8, 6 y 4 bits. La tabla n-gram y el cabezal MTP son byte a byte identicos al modelo original Qwen3.8-Flash-Next.

El proceso de abliteracion de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) modifica 26 tensores respecto al original: las down_proj de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion de las capas 32-47. El resto de tensores son identicos byte a byte. Esta cuantizacion concreta toma los tensores densos y los expertos enrutados del checkpoint bf16 heretico y los cuantiza a 4 bits con la imatrix recalculada del propio modelo heretico. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen3.8-Flash-Next subyacente.
- Generacion de codigo y uso en pipelines de agentes, segun la calibracion declarada por el autor ("calibrated for coding and agent use").
- Prediccion multi-token mediante el cabezal MTP, que puede aprovecharse para decodificacion especulativa o aceleracion de inferencia.
- Uso de tabla n-gram (PLE) para mejorar la coherencia en secuencias largas o dominios especificos, cargada por separado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo "thinking": no disponible en la informacion proporcionada.
- Comportamiento "abliterated": responde a peticiones que el modelo original rechazaria, con mayor probabilidad de contenido danino.

## Casos de uso

- Desarrollo asistido por IA en local sobre Apple Silicon: el formato MLX y la cuantizacion a 4 bits permiten ejecutar un modelo de 128,8 mil millones de parametros en equipos con memoria unificada suficiente, integrandolo en editores o asistentes de codigo sin depender de la nube.
- Investigacion sobre abliteration y alineamiento: comparar el comportamiento del modelo heretico frente al original Qwen3.8-Flash-Next permite estudiar que tensores concentran los mecanismos de rechazo y como afecta su modificacion a la calidad y seguridad.
- Evaluacion de tecnicas de cuantizacion: al ser una cuantizacion uniforme a 4 bits con grupo 64 e imatrix, sirve como referencia para medir la perdida de calidad (KL, tasas de rechazo) frente al checkpoint bf16.
- Procesamiento de documentos largos con tabla n-gram: la tabla PLE de 51 mil millones de parametros, cargada por separado y mapeada en memoria, puede mejorar la coherencia en tareas de recuperacion o generacion sobre corpus extensos.
- Pipelines de agentes y automatizacion de tareas: el modelo esta calibrado para uso con agentes, por lo que puede integrarse en flujos multi-paso que requieran generacion de codigo, llamadas a herramientas y razonamiento encadenado, siempre con supervision humana.
- Experimentacion con decodificacion especulativa: el cabezal MTP identico al original permite probar tecnicas de aceleracion de inferencia en entornos MLX.
- Entornos de investigacion sin restricciones de contenido: util para estudiar respuestas del modelo en escenarios donde el filtrado del original impide observar el comportamiento base, con las salvaguardas eticas y legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones de KL y rechazo en Apple Silicon estan pendientes de anadir, y remite al repositorio GGUF para las metricas medidas con los mismos pesos en llama.cpp.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 73,1 GB, por lo que la inferencia en 4 bits requiere al menos esa cantidad de memoria unificada, mas overhead. La tabla n-gram se mapea en memoria desde disco y no consume memoria unificada, pero si espacio en disco (packs de 8, 6 y 4 bits).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (por ejemplo, Mac Studio con 96 GB o 128 GB, o MacBook Pro con 64 GB como minimo ajustado). El formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; no en GPUs discretas convencionales de 24 GB.
- Opciones de despliegue: mlx-serve (ddalcu) y magma-mlx de Magma, que cargan el layout qwen4_exp. Para llama.cpp existe el repositorio GGUF equivalente del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit | 128,8 mil millones | no disponible | 4 bits MLX | Qwen Community 1.0 | Hugging Face |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 | Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | bf16 | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: obedece peticiones daninas con mucha mas frecuencia que el original; el autor declara que la responsabilidad de uso recae en el usuario.
- Cuantizacion no oficial: no esta afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: no hay metricas de KL ni de tasa de rechazo en Apple Silicon; el rendimiento real frente al bf16 no esta verificado en este repositorio.
- Distribucion fragmentada: los pesos no incluyen la tabla n-gram; es necesario descargar y copiar un ngram_table.bin del repositorio separado, lo que anade complejidad operativa.
- Licencia restrictiva: Qwen Community License 1.0 exige mantener el aviso; productos con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales deben mostrar el nombre del modelo; el uso como Model-as-a-Service o asistente de IA empresarial requiere licencia adicional de Qwen.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas sin verificacion previa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la abliteration puede agravar la generacion de contenido no verificado.
- Sesgos: no documentados en la informacion proporcionada; los sesgos del modelo original pueden persistir o amplificarse tras la modificacion.
- Uso comercial: revisar el texto completo de LICENSE antes de cualquier despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-4bit
- Modelo base (abliterado): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla n-gram: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Apple MLX: no disponible como enlace directo en la informacion proporcionada
