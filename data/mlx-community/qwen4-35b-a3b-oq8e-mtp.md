# mlx-community/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantización de precisión mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, publicada por mlx-community. El modelo base es un vision-language mixture-of-experts de 35B parámetros totales con 3B activados por token, pensado para generación de texto e imagen a texto (pipeline image-text-to-text). La ficha incluye el backbone de lenguaje, el codificador de visión, un módulo de predicción multi-token (MTP) y una tabla n-grama de 20B parámetros que añade memoria de embeddings fuera de los pesos residentes habituales.

La variante oQ8e aplica cuantización de precisión mixta guiada por sensibilidad medida por capa, con matrices de importancia (1024 muestras x 512 tokens) y reajuste de escala y sesgo por mínimos cuadrados ponderados. El resultado es un checkpoint de 62,05 GB (57,79 GiB) con una media efectiva de 8,736 bits por peso, que permite ejecutar el modelo base en hardware Apple Silicon mediante la librería MLX y oMLX.

Es relevante ahora porque combina tres elementos poco frecuentes juntos: un MoE eficiente (3B activos), capacidades de visión y un cabezal MTP que acelera la decodificación especulativa. La actualización del 7 de diciembre de 2026 sustituyó el cabezal MTP por uno más rápido manteniendo las salidas, por lo que los 37.091 descargas y 66 likes del repositorio se concentran sobre un artefacto recién revisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (qwen4_moe) con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; multimodal (lenguaje + visión + MTP + tabla n-grama) |
| Parametros totales | 56,823B en el checkpoint cuantizado (35,038B backbone de lenguaje; 20,480B tabla n-grama; 0,447B codificador de visión; 0,859B cabezal MTP) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Precisión mixta oQ8e (media efectiva 8,736 bits/peso): affine 8-bit grupo 128, affine 8-bit grupo 64, n-gram affine 8-bit grupo 32, BF16; escalas, sesgos y tensores no cuantizados (incluido el codificador de visión) en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería mlx) |

Distribución de almacenamiento por componente (datos de la model card del autor):

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Backbone de lenguaje | 35,038B | 37,208 GB / 34,652 GiB |
| Tabla n-grama | 20,480B | 23,041 GB / 21,458 GiB |
| Codificador de visión | 0,447B | 0,893 GB / 0,832 GiB |
| Cabezal MTP | 0,859B | 0,912 GB / 0,849 GiB |
| **Total** | **56,823B** | **62,053 GB / 57,792 GiB** |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un mixture-of-experts multimodal de 35B parámetros con 3B activados por token. La model card menciona explícitamente que combina Gated DeltaNet (una capa de estado recurrente) con Qwen Sparse Attention (QSA) y con Gated Residual streams, lo que lo sitúa en la familia híbrida atención estacionaria / linear-state. El checkpoint añade dos módulos: un cabezal de predicción multi-token (MTP) y una tabla n-grama de 20B parámetros que funciona como memoria de embeddings de soporte. El pipeline declarado es image-text-to-text, por lo que el codificador de visión forma parte del paquete.

La cuantización se realizó con oQ (oMLX v0.8.5), incluyendo la mejora oQe (PR jundot/omlx#4930) y su refinamiento de redondeo (PR jundot/omlx#5292). oQ8e asigna bits según la sensibilidad medida por capa y después redondea cada grupo con una matriz de importancia basada en 1024 muestras x 512 tokens y un reajuste de escala y sesgo por mínimos cuadrados ponderados. La tabla n-grama se cuantiza con su propia política, nunca por debajo de 4 bits, y queda fuera del presupuesto de bits de los pesos residentes. No se detallan en la información proporcionada el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto a texto, con codificador de visión incluido en el checkpoint.
- Razonamiento y decodificación especulativa mediante el cabezal MTP (multi-token prediction), actualizado el 7 de diciembre de 2026 para decodificación más rápida sin cambios en las salidas.
- Eficiencia computacional de tipo MoE: 3B parámetros activos por token sobre 35B totales en el backbone.
- Memoria n-grama opcional de 20B parámetros, con modo de carga en memoria o con descarga a SSD por filas.
- Ejecución nativa en entornos MLX / oMLX sobre Apple Silicon.
- Soporte de tool calling, function calling, capacidades de agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está distribuido en formato MLX y la model card documenta el consumo de memoria en modo residente (62,1 GB / 57,8 GiB) y con SSD N-gram Offload activado (39,0 GB / 36,3 GiB), lo que permite ejecutar un MoE multimodal de 35B en un Mac Studio o Mac Pro de memoria unificada grande sin infraestructura en la nube.
- Lotes de tareas de imagen a texto en local: el pipeline image-text-to-text y el codificador de visión de 447M parámetros permiten descripción de imágenes, extracción de información de capturas y generación de texto condicionada por imagen, todo en el mismo proceso MLX.
- Ahorro de VRAM mediante descarga de la tabla n-grama: activando SSD N-gram Offload en oMLX se liberan 23,0 GB de los 62,1 GB residentes, leyendo solo las filas que necesita cada token, útil para entornos de memoria unificada limitada.
- Generación acelerada con MTP: el cabezal de predicción multi-token acelera la decodificación en modo especulativo sin recalibrar el resto del modelo; para pipelines de generación de texto repetitivos supone reducción de latencia sin cambiar la salida.
- Cuantización y evaluación de precisión mixta: el checkpoint sirve de referencia reproducible para estudiar el compromiso bits/peso, pues la model card publica la distribución exacta por formato (8-bit grupo 128, 8-bit grupo 64, n-gram 8-bit grupo 32 y BF16) y la media efectiva de 8,736 bits/peso.
- Despliegue con código remoto en versiones antiguas de oMLX: en versiones anteriores a 0.8.6 hay que activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio; relevante para auditar el pipeline de despliegue antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son de memoria y latencia estructural: 62,1 GB / 57,8 GiB residentes en el modo por defecto y 39,0 GB / 36,3 GiB con SSD N-gram Offload activado (la tabla n-grama de 23,0 GB permanece en SSD), sin contar caché KV ni búferes de ejecución. La actualización del cabezal MTP se describe como «más rápida» en decodificación MTP, sin cifras medidas publicadas.

## Requisitos de hardware

- Memoria para pesos residentes: 62,1 GB / 57,8 GiB en el modo por defecto; 39,0 GB / 36,3 GiB con SSD N-gram Offload activado. Añadir a estas cifras la caché KV y los búferes de ejecución.
- Espacio en disco: el repositorio ocupa 73,2 GB, por encima del almacenamiento de pesos final (62,05 GB) por archivos adicionales y metadatos.
- GPU compatibles: no disponible en la información proporcionada; el formato es MLX y la ruta de ejecución documentada es oMLX, orientada a hardware Apple Silicon. No se confirman GPU NVIDIA (A100, H100, RTX 4090) ni inferencia en CUDA.
- ¿Cabe en GPU de consumo? El requisito mínimo de 39,0 GB con descarga en SSD y el nivel de 62,1 GB residente implican memoria unificada de al menos 64 GB en la práctica; no encaja en tarjetas de 24 GB convencionales ni en la configuración descrita por la model card.
- Opciones de despliegue: oMLX (v0.8.5 o posterior para este formato), librería MLX; en versiones de oMLX anteriores a 0.8.6 hay que activar Trust Remote Code por el tokenizador y el renderizado de chat que ejecutan Python del repositorio, y la versión 0.8.6 o posterior lo carga sin ese ajuste. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles más allá de la mejora cualitativa de velocidad en decodificación MTP tras el 7 de diciembre de 2026 y de la lectura por filas de la tabla n-grama en SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Activados | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp | 56,823B en checkpoint (35,038B backbone + 20,480B n-grama + 0,447B visión + 0,859B MTP) | 3B | No disponible | Apache 2.0 | MLX safetensors, oQ8e 8,736 bits/peso | 37.091 descargas, 66 likes; MLX / oMLX |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B en backbone, con n-grama y MTP según la model card del checkpoint | 3B | No disponible | Apache 2.0 | No disponible | Modelo de referencia; pesos no cuantizados |
| Alternativa de otro MoE multimodal del mismo rango | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos para comparar el rendimiento de este checkpoint con alternativas mediante benchmarks; la única comparación cuantitativa publicada es con su modelo base en términos de bits por peso (8,736 bits/peso efectivos en el checkpoint completo, 8,495 bits/peso en el backbone de lenguaje) y de memoria de almacenamiento por componente.

## Limitaciones y advertencias

- Riesgo de alucinación y sesgos: no hay documentación disponible en la información proporcionada; al ser un derivado cuantizado, hereda el comportamiento del modelo base sin evaluación independiente publicada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe concreta en producción.
- Contexto: la longitud de contexto del checkpoint no está documentada, lo que impide dimensionar cachés KV y límites de truncado.
- Cuantización: la precisión mixta de 8,736 bits/peso introduce un error no nulo frente al modelo base; la tabla n-grama se cuantiza con política propia y puede bajar hasta 4 bits en grupos concretos, con impacto potencial en coincidencias de n-grama de baja frecuencia.
- Gestión de memoria: el modo por defecto exige 62,1 GB residentes; sin SSD N-gram Offload el despliegue queda limitado a máquinas de gran memoria unificada, y con la descarga en SSD la latencia depende de la lectura por filas desde disco.
- Seguridad en versión de runtime: con oMLX anterior a 0.8.6 es obligatorio activar Trust Remote Code porque el repositorio incluye código Python de tokenizador y renderizado de chat; auditar ese código antes de ejecutarlo en entornos de producción.
- Restricciones de licencia: Apache 2.0, la misma del modelo base, por lo que el uso comercial está permitido; deben conservarse las atribuciones de licencia.
- Soporte de tool calling, función calling y agentes: no documentado; no debe asumirse en diseñor de pipelines hasta verificarlo con pruebas propias.
- Compatibilidad de runtime: formato MLX, sin garantías de ejecución en vLLM, llama.cpp, Ollama o TGI en la información proporcionada.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Mejora oQe (PR): https://github.com/jundot/omlx/pull/4930
- Refinamiento de redondeo oQe (PR): https://github.com/jundot/omlx/pull/5292
