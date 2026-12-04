# anionex/MiniCPM5-15B-A2.5B-MLX-BF16

## Resumen

MiniCPM5-15B-A2.5B-MLX-BF16 es una conversion comunitaria, publicada por el usuario anionex, del checkpoint final post-entrenado MiniCPM5-15B-A2.5B de OpenBMB, adaptada al formato MLX para su ejecucion nativa en Apple Silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) con aproximadamente 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

Esta version concreta no introduce cambios en los pesos: conserva los dtypes originales de los tensores y reorganiza los 160 expertos enrutados de cada capa MoE en orden numerico para que MLX pueda ejecutarlos de forma nativa. El repositorio ocupa 30,01 GB repartidos en 390 tensores, con licencia Apache 2.0 heredada del modelo base.

Su relevancia radica en que facilita el uso de un modelo MoE de 15B en equipos con chip de Apple, un ecosistema donde las opciones de inferencia de modelos grandes siguen siendo limitadas. Ademas, el soporte opcional de decodificacion especulativa mediante el modelo draft DSpark de OpenBMB reduce la latencia en generacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (minicpm5_moe), 160 expertos enrutados por capa MoE |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | Aproximadamente 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos en dtypes originales del checkpoint fuente); no se documentan otras cuantizaciones en esta conversion |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (390 tensores, 30,01 GB), index de pesos y tokenizer incluidos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos, en la que cada capa MoE contiene 160 expertos enrutados. Con 15B parametros totales y 2,5B activos, el coste de computo por token se aproxima al de un modelo denso de 2,5B, mientras que la capacidad representacional corresponde a un modelo de 15B. Esta conversion MLX apila los expertos en orden numerico para que el backend pueda ejecutarlos de forma nativa en Apple Silicon.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el post-entrenamiento incluyo RLHF, DPO u otras tecnicas de alineacion. El checkpoint convertido es el resultado final post-entrenado publicado por OpenBMB, e incluye el tokenizer, la plantilla de chat y los ajustes de generacion de ese checkpoint. La innovacion tecnica documentada en esta ficha es el soporte de decodificacion especulativa mediante el modelo draft DSpark, distribuido por separado.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y generacion de codigo, heredados del modelo base de OpenBMB (no verificado con benchmarks en esta ficha).
- Soporte de decodificacion especulativa opcional con el draft model DSpark, que acelera la generacion.
- Integracion con MLX-VLM para inferencia nativa en Apple Silicon, tanto en CLI como en servidor.
- Compatibilidad con la plantilla de chat y los ajustes de generacion del checkpoint original.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada (el pipeline declarado es text-generation).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse integramente en un equipo con Apple Silicon mediante MLX-VLM, sin depender de servicios en la nube, lo que resulta adecuado para prototipos y uso personal con requisitos de privacidad.
- Generacion de texto en chino e ingles: util para tareas de redaccion, resumen y traduccion bidireccional entre ambos idiomas, aprovechando que son los idiomas declarados por el modelo.
- Servidor de inferencia local: con `mlx_vlm.server` se puede exponer el modelo como API local para integrarlo en aplicaciones de escritorio o scripts de automatizacion en macOS.
- Aceleracion de generacion con decodificacion especulativa: en escenarios interactivos donde la latencia importa, el uso conjunto con el draft model DSpark reduce el tiempo por token a costa de memoria adicional.
- Experimentacion e investigacion: sirve como banco de pruebas para estudiar el comportamiento de arquitecturas MoE de 15B con 2,5B activos en hardware de consumo de Apple.
- Evaluacion de modelos open source: al ser una conversion fiel del checkpoint de OpenBMB, permite comparar resultados con la version original en otros backends sin modificar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el repositorio en BF16 ocupa 30,01 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible, mas overhead del runtime y del contexto.
- GPU recomendadas: chips de Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o superiores); no aplica a GPU NVIDIA en esta conversion, que es especifica de MLX.
- Cabe en consumer hardware de Apple: si, en equipos con memoria unificada igual o superior a 32 GB; en configuraciones de 24 GB o menos no cabria en BF16.
- Opciones de despliegue: MLX-VLM (CLI `mlx_vlm.generate` y servidor `mlx_vlm.server`), con la revision concreta del repositorio de Neywa-Labs que incluye soporte para la arquitectura MiniCPM5 MoE y DSpark. Descarga alternativa via ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DSpark puede reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX-BF16 (esta ficha) | 15B / 2,5B | no disponible | Apache 2.0 | Hugging Face y ModelScope, formato MLX |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B / 2,5B | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| Otros modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en esta ficha.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenBMB y de cualquier dependencia del runtime MLX-VLM.
- Es una conversion comunitaria no oficial: el autor es anionex, no OpenBMB, por lo que la integridad y el mantenimiento dependen de terceros.
- Requiere una revision especifica de MLX-VLM (commit concreto del repositorio de Neywa-Labs); versiones estandar pueden no cargar la arquitectura.
- El uso de decodificacion especulativa exige descargar y mantener un segundo modelo (DSpark), con el consiguiente aumento de memoria.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de cargas con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/anionex/MiniCPM5-15B-A2.5B-MLX-BF16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Checkpoint fuente (revision): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Draft model DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- DSpark en ModelScope: https://modelscope.cn/models/OpenBMB/MiniCPM5-15B-A2.5B-DSpark
- Repositorio MLX-VLM con soporte MiniCPM5 MoE: https://github.com/Neywa-Labs/mlx-vlm
- Guia de despliegue de OpenBMB (MLX): https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/mlx.md
