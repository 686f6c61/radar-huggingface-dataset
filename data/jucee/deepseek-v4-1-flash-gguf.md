# jucee/DeepSeek-V4.1-Flash-GGUF

## Resumen

DeepSeek V4.1 Flash es un modelo de lenguaje de gran escala desarrollado por DeepSeek, distribuido originalmente en formato safetensors bajo el identificador `deepseek-ai/DeepSeek-V4.1-Flash`. Esta ficha describe la versión cuantizada en GGUF publicada por el usuario jucee, orientada específicamente a la ejecución en Apple Silicon mediante la aplicación Jucee, que permite repartir la inferencia entre varios Macs conectados por Thunderbolt 5 RDMA.

El repositorio incluye dos niveles de cuantización (Pure en MXFP4 y Squeezed en IQ2_XXS-Q2_K con imatrix), un codificador de visión independiente de 0,90 GiB y un drafter especulativo DFly2 de 7,53 GiB. El modelo base es de tipo MoE con tablas Engram de 189 GiB que el motor lee desde disco bajo demanda, lo que explica que cada cuantización ocupe más en descarga que en memoria residente.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de escala frontier en hardware de consumo Apple Silicon de gama alta, con velocidades de decodificación de 50-70 tok/s y prefill de hasta 2.769 tok/s en un Mac Studio M5 Ultra de 256 GB. La licencia MIT facilita su uso comercial, aunque los requisitos de memoria (152-278 GiB residentes) limitan el despliegue a configuraciones multi-Mac o estaciones con 512 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con tablas Engram y codificador de visión separado (detalles del transformer base no disponibles) |
| Parametros totales | 485.268.480 (dato safetensors del modelo base; no disponible el desglose MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren prompts de hasta 32K tokens) |
| Tipos de cuantizacion | MXFP4 (Pure), IQ2_XXS-Q2_K con imatrix (Squeezed) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards MXFP4 o archivo único IQ2_XXS-Q2_K), safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer base de DeepSeek V4.1 Flash. La model card de esta cuantización sí especifica que el modelo incorpora tablas Engram de 189 GiB que el motor Jucee lee desde disco según demanda, lo que sugiere un mecanismo de memoria externa o embeddings de gran escala desacoplados de los pesos residentes. El codificador de visión se distribuye como un GGUF independiente de 0,90 GiB, lo que confirma capacidades multimodales.

El proceso de cuantización incluye dos variantes: MXFP4 para los expertos (9 shards que se unen tras la descarga) e IQ2_XXS-Q2_K con imatrix para la versión compacta. La decodificación especulativa se realiza con el drafter DFly2, construido a partir de `AngelSlim/DS-V4.1-Flash-DFly2-B6` (Apache 2.0), con verificación lossless por parte del modelo objetivo, de modo que la salida es idéntica a la decodificación sin drafter. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte de prompts largos (hasta 32K tokens verificados en benchmarks).
- Procesamiento de visión mediante el codificador `DeepSeek-V4.1-Flash-Vision.gguf`, cargado junto a cualquiera de las dos cuantizaciones.
- Decodificación especulativa lossless con DFly2, que acelera la generación sin alterar la salida.
- Ejecución distribuida entre varios Macs mediante Thunderbolt 5 RDMA (modos Tensor y Pipeline), con reparto asimétrico de memoria.
- Streaming de tablas Engram desde SSD, lo que permite ejecutar la cuantización Squeezed en Macs de 128 GB.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones Apple Silicon de gama alta: un Mac Studio M5 Ultra con 256 GB puede ejecutar la cuantización Squeezed a 68-71 tok/s de decodificación, adecuado para asistentes de código y análisis de documentos en local sin depender de la nube.
- Despliegue distribuido en clústeres de Macs: la cuantización Pure (278 GiB residentes) se reparte entre un Mac Studio de 256 GB y un MacBook Pro de 128 GB mediante RDMA sobre Thunderbolt 5, lo que permite servir el modelo completo en una oficina o laboratorio con hardware Apple existente.
- Análisis de documentos con imágenes: el codificador de visión de 0,90 GiB permite procesar capturas, diagramas y páginas escaneadas junto con texto, útil para extracción de información en flujos documentales.
- Investigación en eficiencia de inferencia: el repositorio sirve como banco de pruebas para decodificación especulativa DFly2, streaming de Engram desde disco y reparto asimétrico de tensores, con métricas reproducibles de prefill y decodificación.
- Generación de código en local para equipos con requisitos de privacidad: al ejecutarse íntegramente en hardware propio y con licencia MIT, encaja en entornos donde el código no puede salir de la red interna.
- Prototipado de aplicaciones multimodales en macOS: la app Jucee gestiona descarga, verificación SHA-256, unión de shards y lanzamiento, lo que reduce la fricción para desarrolladores que quieran integrar el modelo en herramientas de escritorio.
- Evaluación comparativa de cuantizaciones: las dos variantes publicadas (MXFP4 e IQ2_XXS-Q2_K) permiten medir el compromiso entre calidad y huella de memoria en un mismo hardware.

## Benchmarks y rendimiento

Los datos publicados corresponden a velocidad de inferencia en Jucee v0.1.0, no a benchmarks de calidad (MMLU, HumanEval, GSM8K no disponibles).

| Cuantizacion / modo / prompt | Jucee v0.1.0 | Comparativa |
|---|---|---|
| Q2, 1 Mac Studio, prompt de 20.319 tokens | 70,2 tok/s dec, 2.193 tok/s prefill | DwarfStar (mismo GGUF): 57,4 tok/s dec, 1.406 tok/s prefill |
| Q2, 1 Mac Studio, 4K / 16K / 32K | 68,8 / 70,8 / 71,5 tok/s dec; 1.860 / 2.339 / 2.769 tok/s prefill | 152 GiB residentes (Engram en streaming desde disco) |
| MXFP4 (278 GiB), TB5 Tensor, 16K / 32K | 64,8 / 50,9 tok/s dec; 2.209 / 2.446 tok/s prefill | Reparto asimétrico RDMA TB5 entre Studio y MacBook Pro de 128 GB |

Medido en Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB), con KV cache frío, 128 tokens de salida y RDMA sobre Thunderbolt 5 verificado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 278 GiB residentes para MXFP4 (Pure) y 152 GiB para IQ2_XXS-Q2_K (Squeezed), más contexto y KV cache.
- Memoria recomendada: 256 GB + 128 GB en pareja (Tensor o Pipeline), 384 GB o más repartidos entre varios Macs, o un Mac de 512 GB para Pure; 256 GB, 128 GB con streaming desde SSD, o dos Macs de 128 GB en Tensor para Squeezed.
- Almacenamiento: 467,15 GiB de descarga para Pure (9 shards, más 95 GiB libres durante la unión) y 340,60 GiB para Squeezed; se recomienda SSD local rápido por el streaming de Engram.
- GPU recomendadas: Apple Silicon M5 Ultra (256 GB) y M5 Max (128 GB) son las configuraciones verificadas; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere memoria unificada de Apple Silicon de gama alta o agregación multi-Mac.
- Opciones de despliegue: app Jucee (macOS 15 o posterior) o compilación desde el código fuente con `download_model.sh` y `ds4-gguf-join`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,8-71,5 tok/s de decodificación y 1.860-2.769 tok/s de prefill en Q2 sobre un Mac Studio; 50,9-64,8 tok/s de decodificación en MXFP4 distribuido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash (esta ficha, GGUF) | 485.268.480 (safetensors del base) | no disponible (32K verificados) | 70,2 tok/s dec en Q2, 1 Mac Studio | MIT | Hugging Face, app Jucee |
| DwarfStar (mismo GGUF) | no disponible | no disponible | 57,4 tok/s dec, 1.406 tok/s prefill | no disponible | motor alternativo citado en la model card |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada es frente a DwarfStar ejecutando el mismo GGUF, donde Jucee v0.1.0 logra 1,6× en prefill y 1,2× en decodificación. No se dispone de datos frente a otros modelos de la misma escala.

## Limitaciones y advertencias

- Requisitos de memoria muy elevados: 152-278 GiB residentes más contexto y KV cache, lo que excluye cualquier GPU de consumo convencional.
- Dependencia de SSD rápido: las tablas Engram de 189 GiB se leen desde disco, por lo que un almacenamiento lento degrada gravemente el rendimiento.
- Ecosistema restringido: la model card solo documenta la app Jucee y su código fuente; no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI.
- Descarga y unión de shards: la variante Pure requiere 467,15 GiB de descarga y 95 GiB adicionales libres durante la unión de los 9 shards.
- Sin datos de calidad: no se han publicado resultados de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo o alucinación en la información disponible.
- Idiomas soportados no especificados, lo que impide garantizar un rendimiento adecuado en castellano sin evaluación previa.
- El repositorio tiene 0 likes pese a 3.921 descargas y procede de un usuario individual (`jucee`), no de la organización DeepSeek; conviene verificar la integridad mediante los SHA-256 publicados.
- Licencia MIT declarada, pero el modelo base y el drafter tienen sus propias condiciones (el drafter es Apache 2.0); revisar la licencia del modelo base antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Drafter DFly2: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-DFly2
- Drafter original: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- App Jucee: https://jucee.ai
- Código fuente de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
