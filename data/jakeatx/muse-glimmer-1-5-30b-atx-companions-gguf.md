# jakeatx/Muse-Glimmer-1.5-30B-ATX-Companions-GGUF

## Resumen

Muse Glimmer 1.5 30B ATX Companions es un paquete de ficheros auxiliares en formato GGUF publicado por el usuario jakeatx para la familia de cuantizaciones Muse-Glimmer-1.5-30B-ATX, derivada del modelo base meta-models/Muse-Glimmer-1.5-30B. No contiene pesos completos del modelo, sino los componentes compartidos entre las distintas variantes: un drafter de decodificación especulativa DFlash-2, un mapa de atención dispersa aprendida (LSA) y un proyector de visión INT4. El objetivo es reducir la VRAM necesaria para servido multimodal y de contexto largo en GPU de consumo.

El paquete se distribuye con licencia Apache 2.0 y en total ocupa unos 2,4 GB en el repositorio. Los ficheros se cargan con el motor llamAmpere (fork de llama.cpp) en versión v0.9.4 o superior, con soporte CUDA 12.4 en Linux y Windows, y se reutilizan entre los distintos niveles de cuantización del modelo base (24 GB a 5,0 bpw, 10 GB Compact y 10 GB Quality).

La relevancia actual reside en que permite ejecutar un modelo de 30B con arquitectura MoE, entrada de imagen y ventanas de contexto de hasta 262.144 tokens sobre tarjetas tan modestas como una RTX 3080 de 10 GB, combinando decodificación especulativa, proyección de visión y atención dispersa en una única configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio); el paquete incluye además drafter DFlash-2, mapa LSA y proyector de visión CLIP |
| Parametros totales | 30B según el nombre del modelo base; el recuento no está verificado por el autor |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens según los ejemplos de uso (131.072 en el ejemplo con RTX 3090); dependiente de la variante de pesos |
| Tipos de cuantizacion | drafter DFlash-2 a 2,0 bpw; proyector de visión INT4; mapa LSA PCA-64 (1,63 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B se etiqueta como MoE, aunque no se publican detalles sobre el número de expertos, los parámetros activos ni la longitud de contexto nativa en la información disponible. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Sobre ese base, el repositorio aporta tres componentes técnicos. El primero es un drafter de decodificación especulativa DFlash-2 cuantizado a 2,0 bpw (746,0 MiB) que se pasa con el flag `-md` de llama-server. El segundo es un mapa de atención dispersa aprendida (LSA, Learned Sparse Attention) entrenado con reducción PCA de 64 dimensiones y de 1,63 MiB, que se aplica con los flags `--attn-sparse lsa --attn-sparse-map`. El tercero es un proyector de visión INT4 (1,55 GiB) con un encoder CLIP de 1,9B de parámetros, que habilita la entrada de imágenes mediante `--mmproj`. Los tres ficheros son reutilizables entre los distintos niveles de cuantización del modelo base, y el repositorio incluye un fichero SHA256SUMS.txt con las sumas de verificación.

## Capacidades

- Generación de texto y razonamiento multimodal de entrada (image-text-to-text), cometido declarado en el pipeline del repositorio.
- Decodificación especulativa mediante el drafter DFlash-2 de 2,0 bpw, orientada a acelerar la generación en GPU de consumo.
- Atención dispersa de contexto largo con el mapa LSA PCA-64, que permite ventanas de hasta 262.144 tokens con menor huella de memoria KV.
- Entrada de imágenes mediante el proyector de visión INT4 con encoder CLIP de 1,9B.
- Compatible con llama-server y los flags `-ngl`, `--kv-tier`, `--attn-sparse` y `--mmproj` de llamAmpere v0.9.4 o superior.
- Funcionamiento en Linux y Windows con CUDA 12.4.

## Casos de uso

- Servido multimodal en GPU de 24 GB: con una RTX 3090 o 3090 Ti se puede combinar la variante AI5 a 5,0 bpw con el drafter DFlash-2 y el proyector de visión, ofreciendo chat con imágenes y contexto de 131.072 tokens.
- Procesamiento de documentos largos en 10 GB: usando la variante Compact con el mapa LSA PCA-64 y contexto de 262.144 tokens, se puede resumir o responder preguntas sobre bases documentales extensas en una RTX 3080.
- Aceleración de inferencia en producción: el drafter DFlash-2 reduce la latencia percibida en generaciones largas cuando la VRAM disponible no permite instalar la variante completa de mayor precisión.
- Análisis de capturas y documentos escaneados: el proyector de visión INT4 añade capacidad de lectura de imágenes sin cargar un modelo VL independiente.
- Evaluación comparativa de niveles de cuantización: al compartir los ficheros auxiliares, el mismo setup permite medir calidad frente a huella de memoria entre las variantes de 24 GB, Compact y Quality.
- Despliegue de un asistente con contexto muy largo en estaciones de trabajo de consumo: la combinación de LSA y cuantización reduce el coste de memoria KV para conversaciones multi-turno extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el paquete de ficheros auxiliares ocupa 2,4 GB (drafter 746,0 MiB, proyector INT4 1,55 GiB y mapa LSA 1,63 MiB). La huella total depende de la variante de pesos elegida: el autor cita variantes de 24 GB a 5,0 bpw y dos variantes Compact/Quality de 10 GB.
- GPU recomendadas: RTX 3090 o 3090 Ti para la variante de 24 GB con decodificación especulativa y visión; RTX 3080 de 10 GB para la variante Compact con LSA y contexto expandido.
- Cabe en GPU de consumo: sí, en tarjetas de 10 GB y 24 GB según la variante.
- Motor de despliegue: llamAmpere v0.9.4 o superior (Linux y Windows, CUDA 12.4); llama-server y el formato GGUF son compatibles con el ecosistema llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada. La alternativa natural dentro del propio ecosistema es la familia de cuantizaciones Muse-Glimmer-1.5-30B-ATX del mismo autor, de la que este paquete actúa como complemento compartido.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B ATX Companions (este repo) | ficheros auxiliares sobre modelo base de 30B | hasta 262.144 tokens con LSA | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-ATX AI5 5.0bpw | 30B (recuento no verificado) | según variante | Apache 2.0 | colección del autor |
| Muse-Glimmer-1.5-30B-ATX 10GB Compact / Quality | 30B (recuento no verificado) | hasta 262.144 tokens con LSA | Apache 2.0 | colección del autor |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo, sino solo ficheros auxiliares; es necesario descargar además la variante de pesos del modelo base.
- Requiere llamAmpere v0.9.4 o superior; los flags `--attn-sparse`, `--attn-sparse-map`, `-md` y `--kv-tier` no están disponibles en llama.cpp estándar.
- No se han publicado datos sobre sesgos, idiomas soportados, corpus de entrenamiento ni method de alineación del modelo base.
- No hay benchmarks publicados que permitan validar la degradación de calidad introducida por las cuantizaciones a 5,0 bpw, 10 GB Compact y 10 GB Quality.
- El recuento de parámetros del modelo base no está verificado por el autor; la VRAM real debe medirse por variante.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.
- La licencia Apache 2.0 aplica al paquete publicado; conviene verificar la licencia y las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-Companions-GGUF
- Colección Muse Glimmer 1.5 30B: https://huggingface.co/collections/jakeatx/muse-glimmer-15-30b-6b312ff351964d9b3ccd346e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor llamAmpere (release v0.9.4): https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
