# GPTware/Qwen3.8-Flash-Next-FITQ-3.21bpw

## Resumen

Qwen3.8-Flash-Next-FITQ-3.21bpw es una version cuantizada del modelo Qwen3.8-Flash-Next, desarrollado por el equipo Qwen de Alibaba, publicada por GPTware. Se trata de un empaquetado FITQ en formato `tf2` que comprime el checkpoint original en BF16 hasta una media de 3,21 bits por peso en las capas lineales del decodificador, reduciendo el peso total del fichero a 105,79 GB. El objetivo es permitir el servicio del modelo completo en una unica GPU de 96 GB, concretamente una RTX PRO 6000 Blackwell (`sm_120`), mediante el motor TensorFold.

El modelo base es un transformer con arquitectura `qwen4_exp` (clase `Qwen4ExpForConditionalGeneration`), que combina mezcla de expertos enrutados con un componente de n-gramas de 51.200 millones de parametros que permanece en RAM del host. La cuantizacion emplea calibracion con hessianos de activacion y redondeo LDLQ con retroalimentacion de error por bloques de 16 columnas, con tasas diferenciadas por capa: 3,0 bpw en las capas centrales y 3,5 bpw en las cuatro primeras y cuatro ultimas.

Su relevancia es practica: demuestra que un modelo de gran tamano puede servirse en una sola tarjeta profesional de 96 GB con perdida de calidad medida y acotada (perplejidad de 3,9438 frente a 3,8556 en BF16 sobre wikitext-2). No obstante, el pack solo es cargable por TensorFold 1.3.7 con parches especificos; llama.cpp, vLLM, SGLang y exllamav3 no lo soportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen4_exp` (`Qwen4ExpForConditionalGeneration`), con expertos enrutados y tabla de n-gramas |
| Parametros totales | no disponible (la tabla de n-gramas sola tiene 51.200 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de servicio: `--context 131072`) |
| Tipos de cuantizacion | FITQ `tf2`: 3,0 bpw y 3,5 bpw en expertos enrutados (media 3,10 bpw), 3,21 bpw en capas lineales del decodificador, 8 bits en cabeza, atencion y expertos compartidos (`plain8`), 8 bits por fila en embeddings y torre de vision (`int8row`), BF16 exacto en router, normas y tensores pequenos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | FITQ `tf2` (fichero unico `.fitq` de 105.788.142.016 bytes) |
| Bits por peso globales en GPU | 3,35 bpw (53,9 GB) |
| SHA-256 | `49e60efb8e3e053c9e06f1e1a3f81bd7fe9ddd5a131e3152b3a25e66500a1254` |
| Libreria / motor | TensorFold 1.3.7 (`420bd93` mas parches de la receta) |
| Tamano del repositorio | 105,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de transformer con mezcla de expertos enrutados (routed experts) distribuidos en las capas 4 a 43, mas una capa MTP (multi-token prediction), y un bloque adicional de n-gramas de 51.200 millones de parametros que se mantiene en RAM del host en lugar de en VRAM. Incluye una torre de vision, segun los ficheros `preprocessor_config.json` y `video_preprocessor_config.json`, y un decodificador especulativo asociado (DFlash2) empaquetado por separado. Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y fases de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion principal de este repositorio es el proceso de cuantizacion, no el entrenamiento. GPTware realizo una conversion calibrada del checkpoint BF16 con su propio conversor FITQ, invirtiendo unas 30 horas de GPU. El procedimiento captura hessianos de activacion sobre texto de calibracion (segundo momento medio, amortiguado con `0,01 x` la diagonal media) y aplica redondeo LDLQ con retroalimentacion de error por bloques de 16 columnas en orden inverso. Los expertos enrutados de las capas 4 a 6 usan el codificador exacto `a3` y las capas 7 a 43 el codificador rapido `a3` (config 23) con escala unitaria 1,0x; las capas 0 a 3 y 44 a 47 usan el codificador planificado (config 3) con escala 1,02x. Las escalas se inicializan con RMS por fila en fp16. La tabla de n-gramas se cuantiza a 8 bits por fila sin paso de calibracion.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, con ventana de contexto de hasta 131.072 tokens.
- Procesamiento de vision, incluida entrada de video, gracias a la torre de vision incluida en el pack.
- Decodificacion especulativa mediante el drafter DFlash2 de Morrowmake, que acelera la generacion.
- Prediccion multi-token (capa MTP) integrada en la arquitectura del modelo base.
- Soporte de prompt caching: la configuracion de servicio reserva 128 GiB para cache de prompts.
- Servicio con 12 ranuras paralelas de 131.072 tokens cada una (`--parallel 12`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de un modelo grande en una sola GPU: el caso disenado explicitamente. Una RTX PRO 6000 Blackwell de 96 GB sirve el modelo completo con TensorFold, evitando la necesidad de un cluster multi-GPU y simplificando el despliegue en infraestructura de una sola maquina.
- Analisis de documentos largos en ingles o chino: con 131.072 tokens de contexto y cache de prompts de 128 GiB, resulta adecuado para resumir contratos, informes tecnicos o expedientes completos en una sola pasada sin truncar.
- Procesamiento de video e imagenes: la torre de vision incluida permite tareas de descripcion de contenido audiovisual, extraccion de informacion de fotogramas o moderacion de imagenes dentro de un pipeline multimodal.
- Generacion asistida con decodificacion especulativa: el drafter DFlash2 a 6,00 bpw acelera la inferencia en escenarios de alta concurrencia (12 ranuras paralelas) como atencion al cliente o generacion de contenido por lotes.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible (con harnesses en el repositorio de la receta) para estudiar el impacto de FITQ a ~3,2 bpw frente a BF16 y frente a EXL3, con metricas de perplejidad, KLD y MMLU publicadas.
- Despliegue bilingue en mercados hispanohablantes y chinos: aunque el modelo solo declara ingles y chino, puede usarse para tareas de traduccion o atencion bilingue en entornos donde el castellano no sea el idioma principal de generacion.
- Evaluacion comparativa de motores de inferencia: util para equipos que quieran medir el rendimiento de TensorFold frente a otras soluciones en hardware Blackwell de gama profesional.

## Benchmarks y rendimiento

Resultados medidos sobre el fichero publicado, segun la model card:

| Metrica | Referencia BF16 | Este pack (3,21 bpw) | EXL3 3,18bpw_h6_ng8 |
|---|---|---|---|
| Perplejidad wikitext-2 (40 x 2048) | 3,8556 | 3,9438 | 3,9047 |
| KLD media vs BF16 | – | 0,0972 | 0,0836 |
| KLD mediana vs BF16 | – | 0,0225 | 0,0195 |
| KLD p90 vs BF16 | – | 0,2304 | 0,1958 |
| MMLU, 1000 preguntas, 0-shot | 822 | 836 | 809 |
| Misma eleccion que BF16 (MMLU) | – | 902 / 1000 | 901 / 1000 |

Nota: la perplejidad y la KLD se midieron con el lector FITQ de exllamav3 (mismos pesos, kernels distintos a los de TensorFold); el MMLU se midio sobre la build servida con TensorFold. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 53,9 GB para los pesos en GPU a 3,35 bpw, mas cache KV en fp8 para 12 ranuras de 131.072 tokens. La tabla de n-gramas de 51,2B parametros (8 bits) reside en RAM del host, no en VRAM.
- GPU objetivo: una unica RTX PRO 6000 Blackwell de 96 GB (`sm_120`). Requiere los parches de una tarjeta `sm_120` del repositorio de la receta.
- GPU consumer: no cabe en tarjetas de 24 GB ni 48 GB por el tamano del fichero y la cache KV configurada; no hay soporte documentado para consumer.
- Opciones de despliegue: exclusivamente TensorFold 1.3.7 (`420bd93` mas parches). llama.cpp, vLLM, SGLang y exllamav3 no cargan este pack.
- Drafter opcional: `Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Prompt cache: 128 GiB configurados en el comando de servicio de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Calidad medida |
|---|---|---|---|---|---|
| Este pack (FITQ 3,21 bpw) | no disponible (n-gramas 51,2B aparte) | 131.072 | FITQ tf2, ~3,35 bpw en GPU | Qwen Community License 1.0 | PPL 3,9438; MMLU 836 |
| EXL3 3,18bpw_h6_ng8 (mismo base) | no disponible | no disponible | EXL3, 3,18 bpw | Qwen Community License 1.0 | PPL 3,9047; MMLU 809 |
| Qwen3.8-Flash-Next BF16 (referencia) | no disponible | 131.072 (segun config de servicio) | safetensors BF16 | Qwen Community License 1.0 | PPL 3,8556; MMLU 822 |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: solo TensorFold 1.3.7 con parches especificos carga este pack. No funciona en llama.cpp, vLLM, SGLang ni exllamav3, lo que limita la integracion en infraestructuras existentes.
- Perdida de calidad medible: la perplejidad sube de 3,8556 a 3,9438 y la KLD media frente a BF16 es de 0,0972, superior a la de la comparativa EXL3 (0,0836). En MMLU acierta 902 de 1000 elecciones identicas a BF16.
- Idiomas limitados: solo ingles y chino declarados; el rendimiento en castellano no esta documentado.
- Licencia: Qwen Community License 1.0, que impone condiciones adicionales al uso comercial. Es necesario revisar el fichero `LICENSE` antes de un despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay datos especificos de este pack en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada.
- Requisito de hardware muy concreto: una RTX PRO 6000 Blackwell de 96 GB con `sm_120`; no hay ruta de despliegue en GPU consumer ni en A100/H100 documentada.
- La tabla de n-gramas de 51,2B parametros necesita RAM del host adicional, lo que eleva los requisitos del servidor mas alla de la VRAM.
- Los campos de receta en la cabecera `.fitq` (`encoder`, `sweeps`, `effort`, etc.) son valores por defecto de las herramientas de empaquetado, no los ajustes reales de conversion; la model card advierte de que solo los codigos por tensor y `fitq_stats.json` son fiables.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GPTware/Qwen3.8-Flash-Next-FITQ-3.21bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de la receta (parches, build, serve, benchmarks): https://github.com/GPTwareAiTeam/Qwen3.8-Flash-Next-1RTX6000-FITQ-TensorFold
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Formato FITQ y decodificadores de referencia: https://github.com/Morrowmake/fitq
- Motor TensorFold: https://github.com/ashhart/TensorFold
