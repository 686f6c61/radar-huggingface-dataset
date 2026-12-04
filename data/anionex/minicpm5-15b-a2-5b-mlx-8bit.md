# anionex/MiniCPM5-15B-A2.5B-MLX-8bit

## Resumen

MiniCPM5-15B-A2.5B-MLX-8bit es una conversion comunitaria del checkpoint post-entrenado MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario anionex. Se trata de un modelo de generacion de texto con arquitectura de mezcla de expertos (MoE) que combina aproximadamente 15.000 millones de parametros totales con unos 2.500 millones de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano.

La relevancia de esta version concreta es su formato: los pesos han sido cuantizados a 8 bits con cuantizacion afin de grupo 128 mediante MLX, el framework de Apple para silicio propio. Esto permite ejecutar el modelo en equipos con chips de la serie M de Apple, un escenario donde las alternativas en BF16 resultan inviables por requisitos de memoria. El repositorio ocupa 16,00 GB distribuidos en 944 tensores.

El modelo esta publicado bajo licencia Apache 2.0, soporta chino e ingles, y su tokenizador, plantilla de chat y ajustes de generacion provienen directamente del checkpoint original. Es una opcion orientada a desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan un MoE de tamano medio con contexto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo minicpm5_moe |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin con grupo 128 (MLX); embeddings, cabeza de salida, router y normalizaciones en su dtype original |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (944 tensores, 16,00 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos, identificada en los metadatos como minicpm5_moe. La configuracion MoE activa aproximadamente 2,5B de los 15B parametros totales por token, lo que reduce el coste de computo en inferencia manteniendo la capacidad representacional de un modelo mucho mayor. La model card no detalla el numero de expertos, el numero de expertos activados por token ni la composicion del dataset de entrenamiento.

La conversion a MLX 8 bits se realizo directamente desde el checkpoint BF16 original de OpenBMB. Se cuantizaron los pesos de atencion y de las proyecciones MLP, incluidas las proyecciones de expertos apiladas, mientras que los tensores de embedding, cabeza de salida, router y normalizacion conservan sus dtypes originales. La disposicion de los modulos cuantizados sigue la publicacion MLX de 4 bits de OpenBMB. El modelo admite decodificacion especulativa opcional mediante DSpark, con un modelo borrador distribuido por separado por OpenBMB.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Razonamiento y respuesta a instrucciones derivados del post-entrenamiento del checkpoint original.
- Decodificacion especulativa opcional mediante el modelo borrador DSpark, que acelera la generacion.
- Inferencia nativa en Apple Silicon a traves de MLX-VLM.
- Servidor de inferencia integrado en MLX-VLM con soporte para modelo principal y modelo borrador.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse integramente en un equipo Apple Silicon con 16 GB de pesos cuantizados, permitiendo conversaciones multi-turno sin conexion a servicios externos.
- Generacion de texto en chino e ingles: util para aplicaciones bilingues de redaccion, traduccion asistida o resumen donde se requiera un modelo que domine ambos idiomas.
- Prototipado de agentes conversacionales: el servidor de MLX-VLM permite desplegar el modelo como endpoint local para probar flujos de dialogo antes de migrar a infraestructura de produccion.
- Desarrollo y evaluacion de tecnicas de decodificacion especulativa: al disponer del modelo borrador DSpark, sirve como banco de pruebas para medir ganancias de latencia en silicio Apple.
- Investigacion sobre modelos MoE en hardware de consumo: permite estudiar el comportamiento de un MoE de 15B/2,5B activos en un entorno de escritorio sin GPU dedicada.
- Aplicaciones de privacidad estricta: al ejecutarse localmente, los datos no salen del equipo, adecuado para procesamiento de texto sensible en entornos regulados.
- Educacion y experimentacion: coste de entrada bajo para quienes quieran estudiar la cuantizacion MLX y la inferencia de modelos grandes en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 16 GB solo para los pesos; se necesita margen adicional para el contexto y el estado de inferencia, por lo que se recomienda un equipo con al menos 24-32 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple con memoria suficiente; no es ejecutable en GPUs de consumo tipo RTX por el formato MLX.
- Opciones de despliegue: MLX-VLM (version con soporte para MiniCPM5 MoE, revision concreta indicada en la model card), servidor `mlx_vlm.server` con soporte opcional de modelo borrador DSpark, y descarga via ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DSpark puede reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX-8bit | 15B | 2,5B | no disponible | Apache 2.0 | MLX 8 bits |
| MiniCPM5-15B-A2.5B (original OpenBMB) | 15B | 2,5B | no disponible | Apache 2.0 | BF16 |
| Publicacion MLX 4 bits de OpenBMB | 15B | 2,5B | no disponible | Apache 2.0 | MLX 4 bits |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son las variantes del mismo modelo base.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad.
- La longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con ventanas largas.
- Exclusividad de plataforma: el formato MLX solo funciona en Apple Silicon, lo que limita el despliegue en servidores convencionales.
- Requiere una revision concreta de MLX-VLM con soporte para la arquitectura; versiones estandar pueden no cargar el modelo.
- La cuantizacion a 8 bits puede introducir una perdida de calidad respecto al checkpoint BF16 original, no cuantificada en la informacion disponible.
- Repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la conversion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de OpenBMB y del modelo borrador DSpark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anionex/MiniCPM5-15B-A2.5B-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Checkpoint original referenciado: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Modelo borrador DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- DSpark en ModelScope: https://modelscope.cn/models/OpenBMB/MiniCPM5-15B-A2.5B-DSpark
- Guia de despliegue MLX de OpenBMB: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/mlx.md
- MLX-VLM (fork con soporte MiniCPM5 MoE): https://github.com/Neywa-Labs/mlx-vlm/tree/3c1d8394e5f7726d52d9024cd917e8909f8530aa
- Licencia: https://huggingface.co/anionex/MiniCPM5-15B-A2.5B-MLX-8bit/blob/main/LICENSE
