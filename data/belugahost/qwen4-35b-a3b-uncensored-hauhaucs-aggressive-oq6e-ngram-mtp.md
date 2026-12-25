# BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp

## Resumen

BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp es una cuantizacion comunitaria en formato MLX de un derivado "abliterated" (sin censura) del modelo MoE Qwen4-35B-A3B. Lo prepara BelugaHost, la rama social de la organizacion sin animo de lucro Giving Guitars, a partir del checkpoint BF16 publicado por HauHauCS. La cuantizacion se ha generado con el cuantizador mejorado oQ de la aplicacion oMLX y emplea un esquema mixto 6/8 bits afines con tamano de grupo 64.

El modelo conserva la arquitectura Mixture of Experts de Qwen4 (35.000 millones de parametros totales y 3.000 millones activos segun el nombre), la capacidad multimodal de imagen y texto, y los tensores n-gram y Multi-Token Prediction (MTP) heredados del checkpoint original. La longitud de contexto configurada es de 1.048.576 tokens, si bien el contexto util depende del runtime y de la memoria disponible.

Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano en Apple Silicon con memoria unificada: el autor informa de unos 29,15 GB de uso en pruebas locales con oMLX sobre un Apple M5 Max de 128 GB, frente a los aproximadamente 71,76 GB (66,83 GiB) que ocupan los ficheros de pesos en disco. Es un lanzamiento reciente (diciembre de 2026) con 234 descargas y 1 like, orientado a experimentacion local, no a produccion evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 mixture of experts (MoE) multimodal con vision, n-gram y MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (configurada; el contexto util depende del runtime y la memoria) |
| Tipos de cuantizacion | oQ6e, cuantizacion mixta 6/8 bits afines, tamano de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution (license:other, con atribucion comercial HauhauCS y addendum de checksum) |
| Formato de pesos | MLX Safetensors (15 shards, 3.004 tensores indexados) |

Datos adicionales de la model card: calibracion adaptativa sobre 384 muestras de 512 tokens con 99,94 % de cobertura de activacion de expertos (mide activacion, no precision); 131 entradas de tensor n-gram y 76 de MTP verificadas en el indice de pesos, sin benchmark de aceleracion en runtime; hardware de prueba Apple M5 Max con 128 GB de memoria unificada; uso de memoria observado en oMLX de aproximadamente 29,15 GB; tamano del repositorio 71,8 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de Qwen4 (tag `qwen4_moe`), con capacidades multimodales de `image-text-to-text`, componente de vision, y un pipeline de inferencia que incluye n-gram y Multi-Token Prediction (MTP). El checkpoint deriva de `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`, que a su vez es una modificacion "abliterated" (eliminacion de direcciones de rechazo) del Qwen4-35B-A3B original de Qwen. No hay informacion publicada en la model card sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta ficha es la cuantizacion: BelugaHost convirtio el BF16 a MLX y aplico el cuantizador oQ6e de oMLX, un esquema mixto 6/8 bits afines con tamano de grupo 64 y calibracion adaptativa basada en matriz de importancia sobre 384 muestras de 512 tokens. La calibracion logra el 99,94 % de cobertura de instancias de expertos activados. El informe completo de calibracion se distribuye como `oq_imatrix_report.json`. El autor indica que la calidad, el contexto y el rendimiento observados son sustancialmente similares al original de HauHauCS, pero no se ha realizado una evaluacion exhaustiva frente al BF16 ni contra el manifiesto firmado del upstream (la revision exacta del checkpoint de entrada no esta confirmada de forma independiente).

## Capacidades

- Generacion de texto multilingue (idiomas exactos no disponibles).
- Razonamiento generico y modelos de mezcla de expertos con activacion dispersa de aproximadamente 3B parametros.
- Inferencia multimodal de imagen a texto, con vision probada localmente por el autor.
- Soporte de n-gram y Multi-Token Prediction (MTP) a nivel de pesos para aceleracion de decodificacion (entradas verificadas en el indice; aceleracion en runtime no medida).
- Comportamiento "uncensored" o abliterated: se retiran direcciones de rechazo, lo que reduce el filtrado de seguridad del modelo base.
- No hay confirmacion en la model card sobre soporte de tool calling, function calling, agentes o modo de razonamiento explicito.
- Capacidades de audio no disponibles.

## Casos de uso

- Despliegue local en Apple Silicon para experimentacion de modelos MoE grandes: el formato MLX y el uso aproximado de 29,15 GB de memoria unificada permiten ejecutar un MoE de 35B en un M5 Max de 128 GB, donde un BF16 completo no cabria con comodidad.
- Investigacion sobre modelos "uncensored": permite estudiar el efecto de la abliteracion en un modelo multimodal de gran tamano sin las limitaciones de rechazo del checkpoint original.
- Analisis de imagenes en local con privacidad: al ejecutarse totalmente en el equipo, se pueden procesar imagenes sensibles sin enviarlas a APIs externas, usando el pipeline image-text-to-text.
- Generacion de descripciones y anotaciones de imagenes en lote: un modelo de 35B con vision y contexto de hasta 1.048.576 tokens es adecuado para etiquetar y resumir conjuntos de imagenes con contexto amplio.
- Aceleracion de decodificacion en pruebas comparativas: los tensores n-gram y MTP permiten medir experimentalmente el impacto de MTP y n-gram en el throughput de generacion respecto a una decodificacion autoregresiva estandar.
- Prototipado de asistentes conversacionales con contexto largo: el contexto configurado de mas de un millon de tokens facilita pruebas de compresion, recuperacion y resumen de documentos extensos, aunque el contexto util dependa de la memoria.
- Conjunto de validacion para pipelines de cuantizacion: el reporte de calibracion (`oq_imatrix_report.json`) sirve como caso de estudio de cuantizacion mixta 6/8 bits con cobertura de expertos del 99,94 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la calidad, el contexto y el rendimiento observados son sustancialmente similares al checkpoint BF16 de HauHauCS, sin cifras concretas ni comparacion exhaustiva.

## Requisitos de hardware

- Memoria unificada observada en oMLX: aproximadamente 29,15 GB para el modelo en pruebas con un Apple M5 Max de 128 GB.
- Espacio en disco: aproximadamente 71,76 GB (66,83 GiB) para los 15 shards safetensors; no es un requisito de RAM.
- Hardware recomendado: Apple Silicon (en concreto, M5 Max con 128 GB de memoria unificada fue la plataforma de prueba). El formato MLX no esta previsto para GPUs NVIDIA en su biblioteca nativa, aunque podria convertirse a GGUF con herramientas externas (no documentado por el autor).
- Cabe en consumer GPU: no aplica para MLX; en Apple Silicon con 32 GB de memoria unificada no cabria, y con 64 GB seria el minimo practico para el modelo en este formato, segun el uso observado de 29,15 GB.
- Opciones de despliegue: aplicacion oMLX y runtimes MLX compatibles con Qwen4 multimodal y el formato de cuantizacion. vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; el efecto de MTP y n-gram no se ha benchmarkeado en runtime.
- La longitud de contexto configurada (1.048.576 tokens) y el KV cache afectaran el consumo de memoria adicional; el contexto util depende de la configuracion del runtime y de la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp | 35B totales, 3B activos (no verificado) | 1.048.576 tokens configurados | oQ6e (6/8 bits), MLX Safetensors | apache-2.0-with-hauhaucs-attribution | HF, 234 descargas, 1 like |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales, 3B activos (no verificado) | 1.048.576 tokens (heredado) | BF16 | licencia upstream con atribucion HauhauCS | HF (checkpoint base) |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos (no verificado) | 1.048.576 tokens (heredado) | full precision / no disponible | licencia Qwen (no disponible) | HF (modelo original) |

No hay resultados de rendimiento publicados para comparar calidad entre estos modelos. La diferencia principal es el formato (MLX cuantizado frente a BF16) y el nivel de modificacion (abliteration).

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: se han eliminado direcciones de rechazo, por lo que el filtrado de seguridad es reducido. El propio autor advierte "USE AT YOUR OWN RISK".
- Licencia no estandar: `apache-2.0-with-hauhaucs-attribution` exige atribucion comercial a HauhauCS y cumple un addendum de checksum. Es necesario revisar `LICENSE` y `NOTICE` antes del uso comercial.
- Revision exacta del checkpoint de entrada no confirmada de forma independiente contra el manifiesto upstream; el manifiesto de origen (`upstream/HauhauCS-RELEASE-MANIFEST.json`) recoge SHA-256 de los artefactos de origen, no de los pesos MLX convertidos.
- No se ha evaluado la cuantizacion de forma exhaustiva frente al BF16: la perdida de calidad por la cuantizacion mixta 6/8 bits no queda cuantificada.
- La cobertura del 99,94 % mide activacion de expertos, no precision del modelo.
- Contexto efectivo potencialmente menor que 1.048.576 tokens segun runtime, KV cache y memoria; no hay datos de consumo de memoria por longitud de contexto.
- Idiomas soportados no documentados; no hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad.
- Riesgo de alucinacion en generacion y multimodalidad no cuantificado; el componente n-gram/MTP no tiene benchmark de runtime.
- Esta ficha se basa en informacion de una model card reciente, con una sola interaccion social (1 like) y sin revisiones independientes disponibles.
- El uso de la vision no esta documentado en terminos de resolucion, numero de imagenes por peticion ni evaluacion de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp
- Modelo base (BF16 abliterated): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original de la arquitectura: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mision del desarrollador: https://belugahost.com/mission
- Donaciones (Giving Guitars): https://givingguitars.org
- Contacto de soporte: support@belugahost.com
- Informe de calibracion en el repositorio: oq_imatrix_report.json
- Manifiesto de origen en el repositorio: upstream/HauhauCS-RELEASE-MANIFEST.json
