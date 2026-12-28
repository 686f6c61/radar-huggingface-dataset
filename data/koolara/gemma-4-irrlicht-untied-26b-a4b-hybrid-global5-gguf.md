# koolara/Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF es una cuantización GGUF híbrida del modelo Irrlicht 26B-A4B, una variante de tipo Mixture of Experts (MoE) construida sobre la arquitectura Gemma 4 de Google DeepMind y afinada para rol, escritura creativa y conversación con bajo rechazo. El repositorio lo publica el usuario koolara aplicando el método Hybrid-Global5 de Sunny, que combina dos cuantizaciones del mismo modelo base sin volver a cuantizar pesos.

El problema que resuelve es de huella y velocidad en hardware modesto: el Q6_K completo ocupa 21,98 GiB y apenas cabe en una GPU de portátil de 8 GB, mientras que esta versión híbrida pesa 15,61 GiB y solo rebaja a 4 bits los expertos enrutados de las 25 capas de ventana deslizante, manteniendo en 6/8 bits atención, capas globales, FFN compartida, routers, cabecera de salida y embeddings. Según el autor, el resultado es un modelo que pasa de unos 22,9 tok/s a unos 52,6–53,2 tok/s en una RTX 3070 Laptop de 8 GB con contexto de 64K y caché KV en f16.

Es relevante ahora porque permite ejecutar un MoE de 26 mil millones de parámetros (4 mil millones activos) con contexto largo y etiquetas think en GPUs de consumo, con soporte de llama.cpp y sin pérdida por una segunda pasada de cuantización. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gemma 4), con 5 capas globales de atención completa y 25 capas de atención de ventana deslizante |
| Parametros totales | 25 971 339 550 (~26 B) |
| Parametros activos | A4B (unos 4 B en cada token, según el sufijo del nombre; cifra exacta no disponible) |
| Longitud de contexto | 64 000 tokens (64K), con caché KV en f16 recomendada |
| Tipos de cuantizacion | Híbrida atomizada (splicing binario exacto): Q6_K en embeddings y `output`; Q8_0 en atención y FFN compartida; Q6_K/Q8_0 en expertos enrutados de las capas globales; F32 en normas, routers, sesgos y escalas; IQ4_XS/IQ4_NL en expertos enrutados de las 25 capas de ventana deslizante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 659 tensores, alineación 32, fichero de 15,61 GiB (16 759 746 304 bytes) |

## Arquitectura y entrenamiento

El modelo es un MoE sobre la arquitectura Gemma 4 con 30 bloques de atención: 25 de ventana deslizante de 1 024 tokens y 5 capas globales de atención completa (`blk.5, 11, 17, 23, 29`) que dan cobertura de largo alcance más allá de la ventana. La variante Irrlicht-Untied tiene la cabecera de salida (`lm_head`/`output`) desacoplada de los embeddings, y la model card menciona ajuste de esa cabecera (`untied-lm_head`, `lm_head-tuning`). El repo base es `Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Gemma 4 proviene de Google DeepMind según los créditos.

La innovación técnica está en la mezcla de precisión, no en el entrenamiento. El fichero se compone copiando bloques verbatim de dos GGUF del mismo modelo: el `Q6_K` de QuantaPlanta (609 tensores, 5,99 GiB, con embeddings, cabecera, los 30 bloques de atención, FFN compartida, routers, normas y expertos enrutados de las 5 capas globales) y el `i1-IQ4_XS` de mradermacher (50 tensores, 9,60 GiB, con los expertos enrutados de las 25 capas deslizantes). No hay segunda pasada de cuantización. El autor verificó con SHA-256 los 64 KiB iniciales y finales de cada uno de los 659 tensores contra los bytes de origen, y publica el hash final del fichero (`799296d1...9869f`). El método Hybrid-Global5, el splicing de tensores y el toolkit son obra de Sunny (`Sunny6938/boulesis-gemma4-moe-hybrid`). La tokenización, plantilla de chat y metadatos se copian del `Q6_K` original.

## Capacidades

- Generación de texto conversacional y de largo formato, orientada a rol de personaje, escritura creativa y narración.
- Modo de razonamiento mediante etiquetas think, según los tags y la estructura del modelo Gemma 4.
- Estilo de baja tasa de rechazo y sin censura estricta, con contenido NSFW permitido por diseño del fine-tuning.
- Memoria de largo alcance gracias a las 5 capas globales de atención completa: recuperación de información más allá de la ventana de 1 024 tokens, con contexto de hasta 64K.
- Inferencia en CPU/GPU mixta mediante llama.cpp, con caché de expertos MoE configurable (`--moe-cache-mib`).
- Soporte de contexto largo sin cuantizar el KV (recomendado f16) para preservar calidad.
- Tool calling, capacidades de agente, visión, audio o capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Rol de personaje de sesión larga: usar contexto de 64K con KV en f16 para mantener el personaje, la trayectoria y los hechos acaecidos durante decenas de miles de tokens, con las 5 capas globales encargadas de recordar detalles fuera de la ventana deslizante.
- Escritura creativa y novelística asistida: genera capítulos de forma consistente con apuntes y capítulos previos porque el contexto largo cabe en el mismo proceso de inferencia sin trocear el documento.
- Asistente de conversación en portátil con GPU de 8 GB: el fichero de 15,61 GiB con `--moe-cache-mib` deja los expertos en RAM y mantiene los tensores calientes en VRAM, alcanzando alrededor de 52 tok/s en una RTX 3070 Laptop.
- Servidor personal de chat de bajo presupuesto: en una única GPU de consumo o en CPU con llama.cpp, sirve interacción conversacional sin depender de la nube, dada la licencia Apache 2.0.
- Generación de guiones y diálogos con tono característico: el ajuste de baja tasa de rechazo permite cubrir temáticas adultas en proyectos de ficción privados.
- Evaluación de calidad de cuantizaciones híbridas: sirve como referencia práctica para estudiar el compromiso entre precisión de expertos enrutados y calidad en tareas de recuperación de largo contexto.
- Prototipado de inferencia MoE con caché de expertos: útil para medir el impacto de `--moe-cache-mib` y de mantener el KV en f16 frente a q8_0 en equipos con menos de 16 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única cifra de rendimiento es de velocidad: en la build del autor con una RTX 3070 Laptop de 8 GB, la decodificación pasa de unos 22,9 tok/s (Q6_K completo) a unos 52,6–53,2 tok/s con esta cuantización, en generaciones de 512 tokens a 64K de contexto, aproximadamente 2,3× de mejora.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 15,61 GiB. Para inferencia completa en VRAM harían falta más de 16 GiB (por ejemplo, 24 GB), pero el modelo está pensado para cargar solo una parte en VRAM y dejar los expertos enfríos en RAM del sistema.
- GPU objetivo declarada: RTX 3070 Laptop de 8 GB configurada con `--moe-cache-mib`.
- GPU recomendadas: RTX 4090 (24 GB) para cargar el modelo completo y mayor caché de expertos; A100 40/80 GB o H100 para producción y mayor lote; GPUs de 8 GB para portátiles con caché reducida.
- Tamaño comparado en disco: 15,61 GiB frente a 21,98 GiB en Q6_K y 25,75 GiB en Q8_0.
- Opciones de despliegue: llama.cpp (formato GGUF v3, incluido `--cache-type-k f16 --cache-type-v f16` y `--moe-cache-mib`), Ollama y cualquier runtime compatible con GGUF. El repositorio indica `endpoints_compatible`.
- Rendimiento observado: unos 22,9 tok/s (Q6_K completo) y unos 52,6–53,2 tok/s (esta versión) en RTX 3070 Laptop de 8 GB, 512 tokens generados, 64K de contexto.
- Recomendación del autor: no cuantizar la caché KV a q8_0, porque reduce la ganancia de precisión de 6 bits casi sin ahorro apreciable de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koolara Hybrid-Global5 (este) | 25,97 B (A4B) | 64K | Híbrida Q6Dense + IQ4MoE, 15,61 GiB | Apache 2.0 | GGUF en Hugging Face |
| QuantaPlanta Gemma-4-Irrlicht-Untied-26B-A4B-GGUF | 25,97 B (A4B) | 64K | Q6_K completo, 21,98 GiB | Apache 2.0 | GGUF en Hugging Face |
| mradermacher Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF | 25,97 B (A4B) | 64K | i1-IQ4_XS, base de esta build | Apache 2.0 | GGUF en Hugging Face |
| Sunny6938 Boulesis-v2.1-26B-A4B-Hybrid-GGUF | 26 B (A4B) | no disponible | Hybrid-Global5, otro modelo | no disponible | GGUF en Hugging Face |

Los cuatro comparten familia Gemma 4 MoE y el método híbrido en el caso de Sunny. La diferencia clave entre esta build y el Q6_K es el tamaño (15,61 frente a 21,98 GiB) y, según el autor, unos 52 tok/s frente a 22,9 tok/s en la misma GPU de 8 GB.

## Limitaciones y advertencias

- Es una aplicación no oficial e independiente del método Hybrid-Global5; el autor no es Sunny ni el desarrollador del modelo base.
- Licencia Apache 2.0 en el repositorio, pero conviene verificar las condiciones de uso de Gemma 4 y del fine-tuning Irrlicht antes de un despliegue comercial.
- El modelo está ajustado para contenido adulto y de baja tasa de rechazo, por lo que puede generar material no apto para todos los públicos y no cuenta con las salvaguardas habituales de un modelo generalista.
- Riesgo de alucinación propio de un modelo de 26 B con 4 B activos: en tareas factuales de precisión debe verificarse la salida.
- Idiomas soportados no disponibles en la información del repositorio; el rendimiento fuera de los idiomas de entrenamiento no está documentado.
- El método requiere que los expertos enfríos vivan en RAM; con poca RAM del sistema o un `--moe-cache-mib` mal dimensionado, el rendimiento cae por paginación desde disco.
- Cuantizar el KV a q8_0 o inferior, o usar caché KV de menor precisión, degrada notablemente la calidad del modelo según la documentación del autor.
- Longitud de contexto de 64K depende del runtime y de la memoria disponible; en GPUs de 8 GB con KV en f16 puede requerir ajustar parámetros.
- El repositorio registra 0 descargas y 0 likes en el momento de publicarse: hay poca validación externa de la comunidad.
- Los bloques de expertos cuantizados a IQ4_XS/IQ4_NL introducen asimetría de precisión frente al Q6_K; las diferencias de calidad no están medidas con benchmarks públicos.

## Enlaces

- Ficha del modelo: https://huggingface.co/koolara/Gemma-4-Irrlicht-Untied-26B-A4B-Hybrid-Global5-GGUF
- Modelo base Irrlicht: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Cuantización Q6_K de QuantaPlanta: https://huggingface.co/QuantaPlanta/Gemma-4-Irrlicht-Untied-26B-A4B-GGUF
- Cuantización i1-IQ4_XS de mradermacher: https://huggingface.co/mradermacher/Gemma-4-Irrlicht-Untied-26B-A4B-i1-GGUF
- Método Hybrid-Global5 (GitHub de Sunny): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en Hugging Face: https://huggingface.co/Sunny6938
- Híbridos de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
