# junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP

## Resumen

Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP es un repack en formato MLX de un modelo Qwen4 MoE de la familia Qwen, publicado por el usuario junmo-k. Parte del checkpoint dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M, que a su vez deriva del modelo oficial Qwen/Qwen4-35B-A3B de Alibaba Cloud, y aplica una cuantizacion mixta (6 bits en expertos, 8 bits en atencion y embeddings, 4 bits en la tabla PLE) para que el checkpoint cargue de forma nativa en oMLX y mlx-vlm sobre Apple Silicon, sin necesidad de un loader JANG personalizado.

El modelo es un transformer MoE multimodal (image-text-to-text) con capacidades de vision y video, razonamiento, tool calling y una ventana de contexto de hasta 1M de tokens segun las etiquetas del repositorio. Incluye ademas un modulo MTP (multi-token prediction) para decodificacion especulativa y una tabla Engram/PLE de n-gramas de 20.5B parametros que se puede descargar bajo demanda desde SSD. El checkpoint completo ocupa 43.94 GB en disco y, con el offload de PLE a SSD de oMLX, requiere unos 29 GiB de pesos en RAM.

La relevancia de este repack es practica: permite ejecutar un modelo MoE de gran tamano con vision y contexto largo en hardware Apple Silicon de gama alta (verificado en un M5 Ultra), manteniendo la fidelidad de pesos respecto al original (normas y torre de vision verificadas bit a bit contra mlx-community/Qwen4-35B-A3B-oQ6e-mtp). La variante "uncensored/abliterated" elimina las capas de rechazo del modelo base, lo que cambia radicalmente el perfil de uso y las consideraciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion hibrida, Gated DeltaNet, Hyper-Connections, MTP y tabla PLE/Engram |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B en la denominacion comercial |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo) |
| Longitud de contexto | Hasta 1M de tokens (etiqueta 1m-context; no verificado en la model card) |
| Tipos de cuantizacion | Mixta: 6 bits en expertos MoE (group_size=64), 8 bits en atencion/Gated DeltaNet/shared experts/embeddings/lm_head/MTP (group_size=64), 4 bits en tabla PLE (group_size=32), BF16 sin cuantizar en normas, Hyper-Connections y torre de vision |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (upstream Qwen4 bajo Apache 2.0, preservada en LICENSE.upstream) |
| Formato de pesos | safetensors en formato MLX affine (uint32 empaquetado con scales y biases), 2.558 tensores en 11 shards |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas y 256 expertos enrutados por capa (switch_mlp), complementado con expertos compartidos. Incorpora mecanismos poco habituales: Gated DeltaNet (una variante de atencion lineal con estado recurrente), Hyper-Connections (mezclador de conexiones residuales), un modulo MTP para prediccion multi-token y una tabla PLE/Engram de n-gramas de 20.5B parametros que actua como memoria de n-gramas y se puede descargar dinamicamente desde SSD. La torre de vision procesa parches con Conv3d y esta verificada como bit-exacta respecto al modelo oficial Qwen4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El modelo base Qwen4-35B-A3B es de Alibaba Cloud; la variante "uncensored" fue producida por DealignAI mediante tecnicas de abliteration sobre los pesos, y la cuantizacion JANG_6M la realizo OsaurusAI. El repack de junmo-k no recuantiza: solo remapea claves de pesos al layout de mlx-vlm, transpone el Conv3d de vision al orden de ejes de MLX, ajusta la convencion de RMSNorm (revierte el desplazamiento +1 de JANG), homogeneiza scales/biases a BF16 y genera un config.json estandar de MLX.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) segun las etiquetas del repositorio.
- Comprension de imagenes (image-text-to-text) y de video, gracias a la torre de vision integrada.
- Tool calling y function calling, adecuado para agentes y flujos automatizados.
- Capacidades multilingues en ingles, chino, japones, coreano, aleman, frances y espanol.
- Contexto largo de hasta 1M de tokens (etiqueta del repositorio).
- Decodificacion especulativa mediante el modulo MTP (multi-token prediction).
- Variante sin censura (abliterated): no aplica las capas de rechazo del modelo original.
- Requiere trust_remote_code: true por los ficheros Python de tokenizer y processor incluidos.

## Casos de uso

- Analisis de documentos largos con imagenes: informes, contratos o expedientes de cientos de miles de tokens combinando texto y figuras, aprovechando la ventana de contexto extendida y la torre de vision.
- Procesamiento de video para resumenes: extraccion de descripciones, transcripcion de eventos y respuesta a preguntas sobre clips, gracias al soporte de video del pipeline image-text-to-text.
- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones y razonamiento multi-paso en un bucle de agente, con MTP para acelerar la generacion.
- Asistencia de codigo en local sobre Apple Silicon: generacion y revision de codigo en un portatil o estacion de trabajo Mac, sin depender de la nube, con cuantizacion 6/8 bits que reduce el uso de memoria.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados de evaluacion de riesgos.
- Despliegue multilingue en mercados europeos y asiaticos: atencion al cliente o generacion de contenido en espanol, frances, aleman, chino, japones y coreano con un unico checkpoint.
- Prototipado de pipelines multimodales en oMLX/mlx-vlm: validacion de arquitecturas MoE con vision y contexto largo en hardware de consumo profesional (M5 Ultra), con offload de la tabla PLE a SSD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de verificacion de carga e inferencia en Apple Silicon M5 Ultra con oMLX v0.8.6rc1: carga en frio de 4,29 s, phys_footprint de 31 GB con offload de PLE a SSD y MTP activado, y verificacion estructural con 0 claves faltantes o inesperadas. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones de calidad.

## Requisitos de hardware

- VRAM/RAM estimada: ~29 GiB de pesos en RAM con offload de PLE a SSD en oMLX; el checkpoint completo en disco ocupa 43,94 GB (40,92 GiB).
- Hardware verificado: Apple Silicon M5 Ultra con oMLX v0.8.6rc1; phys_footprint en vivo de 31 GB incluyendo runtime y buffers KV.
- GPU recomendadas: no hay datos para GPU NVIDIA; el formato MLX esta disenado para Apple Silicon (series M). Para CUDA seria necesario convertir los pesos a otro formato (no disponible en este repositorio).
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con al menos 32 GB de memoria unificada; no se garantiza en configuraciones de 16 GB.
- Opciones de despliegue: oMLX (v0.8.5 / v0.8.6rc1+) y mlx-vlm; requiere trust_remote_code: true. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de carga en frio (4,29 s) en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP | 56,8B totales / 3B activos | 1M (etiqueta) | dealignai-community-v0.3 | MLX safetensors, Apple Silicon |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | ~35B (denominacion) | no disponible | segun modelo base Qwen4 (Apache 2.0) | MLX, usado como referencia de verificacion |
| Qwen/Qwen4-35B-A3B (oficial) | ~35B (denominacion) | no disponible | Apache 2.0 | safetensors original, sin cuantizar |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M | ~35B (denominacion) | no disponible | dealignai-community-v0.3 | JANG, requiere loader personalizado |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se han eliminado las capas de rechazo, por lo que puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de alineacion de seguridad.
- La licencia dealignai-community-v0.3 no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial, y la licencia Apache 2.0 del upstream Qwen4 se preserva solo en LICENSE.upstream.
- Requiere trust_remote_code: true, lo que implica ejecutar codigo Python del repositorio; auditar los ficheros encoding_qwen4.py, processing_qwen4.py, tokenization_qwen4.py y qwen4_detector.py antes de usarlo en produccion.
- Formato MLX exclusivo para Apple Silicon; no hay pesos GGUF ni compatibilidad directa con CUDA, vLLM o llama.cpp en este repositorio.
- El contexto de 1M de tokens es una etiqueta del repositorio no verificada en la model card; el rendimiento real con contextos muy largos no esta documentado.
- El offload de PLE a SSD introduce dependencia de almacenamiento rapido y puede afectar la latencia en equipos con discos lentos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay validacion independiente de la comunidad.
- Idiomas soportados limitados a siete; no se garantiza calidad fuera de ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junmo-k/Qwen4-35B-A3B-UNCENSORED-MLX-6bit-MTP
- Modelo base (uncensored JANG): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Base de cuantizacion (OsaurusAI): https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo oficial Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de verificacion MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Perfil del autor del repack: https://huggingface.co/junmo-k
- Perfil de DealignAI: https://huggingface.co/dealignai
- Perfil de OsaurusAI: https://huggingface.co/OsaurusAI
