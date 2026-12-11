# jucee/GLM-5.3-Flash-GGUF

## Resumen

GLM-5.3-Flash-GGUF es una distribución de cuantizaciones GGUF del modelo GLM-5.3-Flash de Z.AI, publicada por el usuario jucee y orientada específicamente a la ejecución en Apple Silicon mediante la aplicación Jucee. El modelo base es un transformer de gran escala con 320.759.404.382 parámetros totales (unos 320,8 mil millones), lo que lo sitúa en la categoría de modelos frontier de pesos abiertos. La licencia del modelo base es MIT, lo que permite uso comercial sin restricciones adicionales.

El repositorio no contiene pesos en safetensors ni el checkpoint original, sino dos cuantizaciones GGUF de distinto compromiso tamaño/calidad (Q4_K-AttnQ8 de 173,23 GiB y Q2 de 89,88 GiB) más un codificador de visión separado de 1,05 GiB. La propuesta de valor es permitir ejecutar un modelo de 320B en hardware de consumo Apple (Mac Studio M5 Ultra de 256 GB o MacBook Pro M5 Max de 128 GB), incluso repartiendo la carga entre dos Macs mediante Thunderbolt 5 RDMA.

La relevancia actual radica en que demuestra que un modelo de esta escala puede correr localmente con velocidades de decodificación de 64-72 tok/s gracias a decodificación especulativa sin pérdida (DFly2) y al bloque MTP integrado del modelo. El repositorio acumula 2751 descargas y fue creado el 25 de noviembre de 2026, con última actualización el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención KDA y bloque MTP integrado (detalles completos del modelo base no disponibles) |
| Parametros totales | 320.759.404.382 (unos 320,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se han probado contextos de hasta 32K en los benchmarks del autor |
| Tipos de cuantizacion | Q4_K-AttnQ8 (173,23 GiB) y Q2 (89,88 GiB); codificador de visión en GGUF (1,05 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repo | 283,6 GB |
| Modelo base | zai-org/GLM-5.3-Flash |
| Capacidad multimodal | Sí, mediante codificador de visión separado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de varias pistas técnicas. La model card menciona proyecciones de atención KDA (probablemente una variante de atención con descomposición lineal o similar) y un bloque MTP (multi-token prediction) integrado que el autor conserva en ambas cuantizaciones. El modelo incorpora además un codificador de visión independiente, lo que confirma capacidades multimodales. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovación técnica más relevante en esta distribución es el trabajo de cuantización selectiva: en el fichero Q4_K-AttnQ8, el autor almacena 137 tensores correspondientes a las proyecciones de atención KDA y a la cabeza de salida en Q8_0 en lugar de BF16, reduciendo el tamaño en 4,54 GiB y manteniendo la fidelidad respecto al checkpoint oficial (que ya usa BF16 en esos tensores). La evaluación de calidad reportada por el autor muestra una NLL de 0,29965 frente a 0,30056 del Q4 upstream en 100 casos a 4096 de contexto, y de 0,51445 frente a 0,50915 en 8 casos de código largo a 8192 de contexto, diferencias dentro de la dispersión por caso. La decodificación especulativa se realiza con un drafter DFly2 de 5,47 GiB construido a partir de AngelSlim/GLM-5.3-Flash-DFly2-B6, con verificación por parte del modelo objetivo que garantiza salida idéntica a la decodificación sin drafter.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Procesamiento de imágenes mediante el codificador de visión separado (`GLM-5.3-Flash-Vision-Encoder.gguf`), que se carga junto a cualquiera de las dos cuantizaciones.
- Predicción multi-token (MTP) nativa, que acelera la decodificación aprovechando el bloque integrado en el modelo.
- Decodificación especulativa sin pérdida compatible mediante el drafter DFly2.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere soporte para servir el modelo mediante APIs compatibles.
- Capacidades de razonamiento, código y matemáticas: no confirmadas explícitamente en la información disponible, aunque esperables en un modelo de esta escala; se indican como no verificadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en Mac de gama alta: con la cuantización Q4_K-AttnQ8 en un Mac Studio M5 Ultra de 256 GB se obtienen 72,5 tok/s de decodificación y 2.084 tok/s de prefill a 16K de contexto, suficiente para interacción fluida en tiempo real sin depender de la nube.
- Procesamiento de documentos largos con contexto extendido: los benchmarks del autor verifican funcionamiento estable hasta 32K de contexto en modo Tensor sobre Thunderbolt 5, adecuado para resumir contratos, informes o bases de código extensas.
- Análisis de imágenes en local: cargando el codificador de visión de 1,05 GiB junto al modelo principal, se pueden describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas sin enviar datos a terceros.
- Despliegue en clúster doméstico de dos Macs: el modo TB5 Tensor reparte el modelo entre dos máquinas de 128 GB mediante Thunderbolt 5 RDMA, permitiendo ejecutar el Q4 completo donde una sola máquina no llegaría (exo falla con OOM a 4K en ese escenario).
- Generación de código asistida con verificación de calidad: el autor reporta NLL de 0,51445 en casos de código largo a 8192 de contexto, similar al modelo de referencia, lo que respalda su uso en tareas de autocompletado y refactorización.
- Investigación sobre cuantización e inferencia eficiente: el repositorio documenta recetas reproducibles (`recipes/glm53-flash-q4-q8attn.sh`), checksums SHA-256 y comparativas de NLL, lo que lo convierte en una referencia útil para estudiar el impacto de cuantizar selectivamente tensores de atención.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` permite integrar el modelo en infraestructuras que ya hablan APIs de tipo OpenAI, útil para prototipos internos que requieran confidencialidad de datos.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de velocidad de inferencia medidas por el autor con Jucee v0.1.0 sobre Mac Studio M5 Ultra (256 GB) y MacBook Pro M5 Max (128 GB), con caché KV fría, 128 tokens de salida y RDMA por Thunderbolt 5 verificado. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

| Modo / Prompt | Jucee v0.1.0 | Comparativa |
|---|---|---|
| TB5 Tensor · 32K | 71,0 tok/s dec · 2.025 PF | exo TB5 Tensor: fallo por OOM a 4K (reparto 50/50 deja 102 GB en un MBP de 128 GB) |
| TB5 Pipeline · 4K | 64,9 tok/s dec · 1.507 PF (2,6×) | exo TB5 Pipeline (30+15 capas): 25,0 tok/s dec · 576 PF |
| 1× Mac Studio · 16K | 72,5 tok/s dec · 2.084 PF (2,4×) | exo 1× Studio: 30,0 tok/s dec · 823 PF |
| 1× Mac Studio · 19.988 | 71,2 tok/s dec · 1.980 PF (2,4×) | DwarfStar (mismo GGUF, `--mtp`): 29,5 tok/s dec · 612 PF |

Calidad de la cuantización Q4_K-AttnQ8 frente al FP8 de Z.AI (NLL, menor es mejor):

| Conjunto | Upstream Q4 | Este fichero |
|---|---|---|
| 100 casos, contexto 4096 | 0,30056 | 0,29965 |
| 8 casos de código, contexto 8192 | 0,50915 | 0,51445 |

## Requisitos de hardware

- VRAM/memoria unificada para Q4_K-AttnQ8: aproximadamente 173 GiB solo de pesos; recomendado 256 GB, o 128 GB con streaming desde SSD, o dos Macs de 128 GB en modo Tensor.
- VRAM/memoria unificada para Q2: aproximadamente 90 GiB; encaja en 128 GB aunque el tamaño de contexto condiciona el margen disponible.
- Codificador de visión: 1,05 GiB adicionales cargados junto a cualquiera de las dos cuantizaciones.
- Drafter DFly2: 5,47 GiB adicionales para decodificación especulativa.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra con 256 GB, M5 Max con 128 GB). No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No en GPUs discretas convencionales por el tamaño; sí en Macs de gama alta con memoria unificada suficiente.
- Opciones de despliegue: aplicación Jucee (macOS 15 o superior) con descarga y verificación automática desde Models → Downloads; también mediante scripts `download_model.sh` desde el repositorio fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64,9-72,5 tok/s de decodificación y 1.507-2.084 tok/s de prefill según configuración, medidos en las máquinas indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash (este GGUF) | 320,8B | hasta 32K probados | MIT | GGUF en HF, app Jucee | Cuantizaciones Q4 y Q2, visión separada, MTP integrado |
| GLM-5.3-Flash (upstream Q4 de antirez) | 320,8B | no disponible | MIT | GGUF en HF | Misma base; este repo mejora atención en Q8_0 |
| exo 0.3.70 (runtime, no modelo) | no aplica | no aplica | no disponible | open source | Referencia comparativa de rendimiento en los benchmarks |
| DwarfStar (runtime, no modelo) | no aplica | no aplica | no disponible | open source | Referencia comparativa con `--mtp` |

No se dispone de información sobre otros modelos de parámetros comparables (por ejemplo, alternativas de 300B+ con licencia permisiva) en la documentación proporcionada, por lo que la comparativa se limita a variantes y runtimes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de gran escala entrenado con datos web, es esperable que herede sesgos, pero no se aportan evaluaciones.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de veracidad publicados.
- Idiomas soportados: no especificados; la calidad en castellano no está verificada.
- Longitud de contexto: no se declara un máximo oficial; los benchmarks solo prueban hasta 32K, por lo que no debe asumirse un contexto mayor sin validación.
- Licencia: MIT para el modelo base y las cuantizaciones, lo que permite uso comercial; Jucee y sus recetas son Apache 2.0 y la marca Jucee pertenece a Bitnaut, LLC.
- Dependencia de hardware Apple Silicon: la distribución está optimizada para Jucee y Metal; no se documenta funcionamiento en CUDA ni en otras plataformas.
- Requisitos de memoria muy elevados: incluso la cuantización Q2 exige unos 90 GiB, lo que excluye la mayoría de equipos de consumo.
- La cuantización Q2 puede degradar la calidad de forma notable frente a Q4; el autor no publica NLL para Q2.
- El rendimiento reportado depende de Thunderbolt 5 RDMA y de versiones concretas de Jucee; los resultados pueden variar con otras configuraciones.
- El repositorio tiene 0 likes y un único mantenedor (jucee), lo que reduce la garantía de soporte a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/GLM-5.3-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizaciones de referencia de antirez: https://huggingface.co/antirez/glm-5.3-flash-gguf
- Drafter DFly2: https://huggingface.co/jucee/GLM-5.3-Flash-DFly2
- Drafter base: https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Aplicación Jucee: https://jucee.ai
- Instalador: https://jucee.ai/install.sh
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Receta de cuantización: https://github.com/bitnautlabs/jucee/blob/main/recipes/glm53-flash-q4-q8attn.sh
