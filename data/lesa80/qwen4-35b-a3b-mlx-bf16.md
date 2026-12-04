# lesa80/Qwen4-35B-A3B-MLX-BF16

## Resumen

Qwen4-35B-A3B-MLX-BF16 es una conversion a formato MLX de los pesos BF16 originales del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) multimodal desarrollado por el equipo Qwen de Alibaba. La conversion la publica el usuario lesa80 y su objetivo es permitir la inferencia del modelo en hardware Apple Silicon mediante las librerias MLX, MLX-VLM y vMLX, manteniendo intactos el codificador de vision, los expertos del MoE y los embeddings de n-gramas del modelo original.

El nombre comercial indica 35B de parametros totales y 3B activos por token, si bien el recuento real de los safetensors del repositorio asciende a 56.823.261.843 parametros (unos 56,8 mil millones), lo que sugiere que el checkpoint incluye componentes adicionales como la cabeza MTP (multi-token prediction) y el codificador de vision. El repo ocupa 115,4 GB y los pesos declarados suman 107,44 GiB en BF16, un tamano coherente con un modelo multimodal de esta escala sin cuantizar.

Su relevancia es practica: no existen muchas distribuciones de modelos MoE multimodales de esta magnitud listas para ejecutarse de forma nativa en Apple Silicon. Esta conversion elimina la necesidad de reconvertir pesos y ofrece metadatos de procesador compatibles con MLX, lo que simplifica el despliegue en equipos con memoria unificada grande. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de benchmarks propios y el caracter no oficial de la conversion obligan a validar su comportamiento antes de llevarla a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B |
| Parametros activos | 3B (nominal, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (BF16) |
| Tamano del repo | 115,4 GB (107,44 GiB de pesos) |
| Libreria | MLX (MLX-VLM 0.8.2, vMLX 1.6.88) |
| Modalidad | image-text-to-text |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento del modelo original. Por los tags y el nombre se trata de un transformer con capa de mezcla de expertos: un total nominal de 35B parametros con aproximadamente 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano. El checkpoint incluye ademas un codificador de vision (pipeline image-text-to-text), embeddings de n-gramas y una cabeza MTP (multi-token prediction) ubicada en el subdirectorio `mtp/`, componente que suele emplearse para decodificacion especulativa o prediccion de varios tokens por paso.

La conversion a MLX preserva todos estos componentes en BF16 y anade metadatos de procesador compatibles con MLX. Segun el autor, la decodificacion MTP requiere soporte de runtime para la arquitectura `qwen4_moe`, y la inferencia de texto e imagen se verifico en un Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88 usando el launcher de compatibilidad incluido. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo original paso por RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (image-text-to-text) gracias al codificador de vision conservado.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no verificado en esta conversion).
- Eficiencia de inferencia por su naturaleza MoE: solo ~3B parametros activos por token.
- Decodificacion MTP (multi-token prediction) si el runtime soporta `qwen4_moe`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado multimodal en Mac: un desarrollador con un Apple Silicon de memoria unificada alta puede cargar el modelo con MLX-VLM y probar tareas de imagen-texto sin infraestructura GPU, gracias a que los pesos ya estan en formato MLX con metadatos de procesador listos.
- Asistentes locales de escritorio: integracion en aplicaciones macOS que necesiten describir imagenes, responder preguntas sobre capturas o documentos escaneados, aprovechando la inferencia nativa en Apple Silicon y la licencia Apache 2.0.
- Investigacion sobre MoE y decodificacion especulativa: el checkpoint incluye la cabeza MTP en `mtp/`, lo que permite experimentar con prediccion multi-token y comparar latencias frente a decodificacion autoregresiva estandar.
- Evaluacion comparativa de conversiones: util como referencia BF16 para medir la perdida de calidad de futuras cuantizaciones (4-bit, 8-bit) del mismo modelo base en MLX.
- Generacion de codigo asistida en local: si el modelo base conserva sus capacidades de codigo, puede usarse en editores o scripts de automatizacion que requieran privacidad total al no salir de la maquina.
- Docencia y demos: al ser un modelo multimodal grande ejecutable en un solo equipo, sirve para talleres sobre inferencia eficiente, cuantizacion y arquitecturas MoE sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente confirma que la inferencia de texto e imagen fue verificada en un Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88, sin aportar cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos BF16 suman 107,44 GiB, por lo que se necesita un equipo con al menos ~110-120 GB de memoria disponible para cargar el modelo completo sin cuantizar.
- GPU recomendadas: Apple Silicon con memoria unificada grande (M5 Max verificado por el autor; previsiblemente M-Ultra de gama alta). En GPU NVIDIA no es el formato nativo, aunque podria reconvertirse.
- Cabe en consumer GPU: no en el sentido habitual; no cabe en una RTX 4090 (24 GB) ni en una RTX 5090. Solo es viable en equipos Apple con memoria unificada de 128 GB o superior.
- Opciones de despliegue: MLX-VLM 0.8.2 y vMLX 1.6.88 con el launcher de compatibilidad incluido; la decodificacion MTP exige soporte de runtime para `qwen4_moe`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-BF16 (este) | 56,8B reales / 35B nominales, 3B activos | no disponible | Imagen-texto | Apache 2.0 | MLX safetensors BF16 |
| Qwen4-35B-A3B (original) | 35B nominales, 3B activos | no disponible | Imagen-texto | Apache 2.0 | safetensors |
| Otras conversiones MLX del mismo base | no disponible | no disponible | no disponible | no disponible | MLX |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: la publica un usuario externo (lesa80), no el equipo Qwen; no hay garantia de equivalencia funcional exacta con el modelo original.
- Discrepancia de parametros: el nombre indica 35B pero los safetensors suman 56,8B, probablemente por incluir vision, MTP y embeddings; conviene verificar el desglose antes de planificar recursos.
- Requisito de memoria muy alto: 107,44 GiB en BF16 excluyen su uso en GPU de consumo y en la mayoria de portatiles.
- Dependencia de runtime: la decodificacion MTP solo funciona con soporte para `qwen4_moe`; versiones de MLX-VLM o vMLX distintas pueden fallar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, latencia ni throughput; el rendimiento debe medirse en el hardware objetivo.
- Idiomas y contexto no documentados: la model card no especifica cobertura linguistica ni longitud de contexto, lo que limita la planificacion de casos multilingues o de contexto largo.
- Riesgo de alucinacion y sesgos: inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni mitigaciones.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversion de terceros conviene revisar los terminos del modelo base upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lesa80/Qwen4-35B-A3B-MLX-BF16
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Modelo base (raiz): https://huggingface.co/Qwen/Qwen4-35B-A3B
