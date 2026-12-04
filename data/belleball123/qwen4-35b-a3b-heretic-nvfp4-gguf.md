# BelleBall123/Qwen4-35B-A3B-heretic-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-heretic-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, modificado mediante la tecnica de abliteration conocida como heretic (version 2.1.0) para eliminar la mayor parte de los rechazos de seguridad. El autor de la publicacion es el usuario BelleBall123, no el equipo original de Qwen, por lo que se trata de un derivado comunitario. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.721.400 parametros totales segun los safetensors del repositorio, de los cuales 35B corresponden a la denominacion comercial y 3B a los parametros activos por token.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: un modelo MoE de gran tamano, una ablacion de rechazos con metricas declaradas (2/100 rechazos frente a 83/100 del original, divergencia KL de 0.036) y una cuantizacion NVFP4 con escala FP8 por bloque de 16 elementos, pensada para aprovechar el hardware Blackwell de NVIDIA. El paquete incluye ademas el codificador de vision en f16 y la capa de prediccion multi-token (MTP) para decodificacion especulativa.

El repositorio ocupa 44,7 GB y esta publicado bajo licencia Apache 2.0, con cero descargas y un like en el momento de la consulta, lo que indica que es una publicacion muy reciente (creada el 4 de diciembre de 2026) y practicamente sin validacion independiente por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados, experto compartido, capa MTP y codificador de vision |
| Parametros totales | 56.376.721.400 (56,4B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`, pero no se documenta el maximo) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala FP8 E4M3 por bloque de 16 elementos y escala FP32 por tensor) para expertos enrutados y experto compartido; Q8_0 para el resto de tensores, incluida la tabla de embeddings n-gram por capa; codificador de vision en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con checkpoint intermedio en formato ModelOpt; codificador de vision en GGUF f16 separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados mas un experto compartido, y una capa de prediccion multi-token (`nextn_predict_layers = 1`) que habilita decodificacion especulativa. Incluye un codificador de vision que permite entrada de imagen y video. La modificacion heretic 2.1.0 aplica el modulador Arbitrary-Rank Ablation (ARA) por defecto sobre 100 ensayos, con el modelo cargado en 4 bits (bnb) durante la busqueda. El ensayo seleccionado fue el 86, que produce una LoRA de rango 50 sobre las capas 17 a 25, aplicada a las proyecciones de salida de atencion y al `down_proj` del experto compartido, posteriormente fusionada en los pesos bf16. Los 256 expertos enrutados no se modifican durante la ablacion.

La cuantizacion se realizo a partir de un checkpoint en formato ModelOpt y se convirtio con `convert_hf_to_gguf.py`. Los expertos usan NVFP4 con cuantizacion weight-only round-to-nearest y sin calibracion; el resto de tensores, incluida la tabla de embeddings n-gram por capa, se mantiene en Q8_0. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en esta publicacion.
- Vision: entrada de imagen y video mediante el codificador `mmproj-Qwen4-35B-A3B-heretic-f16.gguf` (899 MB), sin modificar respecto al original.
- Decodificacion especulativa mediante la capa MTP incluida en el GGUF principal, activable con `--spec-type draft-mtp`.
- Respuestas sin rechazos de seguridad en la mayoria de casos, tras la ablacion (2/100 rechazos declarados frente a 83/100 del original).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp en builds con soporte para Qwen4 (probado en el commit `1579b02`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de rechazos comparando directamente las respuestas del derivado heretic con las del Qwen4-35B-A3B original, con una metrica de divergencia KL declarada de 0.036 sobre prompts inofensivos.
- Despliegue en hardware Blackwell con VRAM limitada: la cuantizacion NVFP4 de los expertos reduce el peso a 43,8 GB y aprovecha las unidades FP4 de las GPU GB10/B200, lo que permite servir un MoE de 56B en una sola DGX Spark a unos 56 tokens/s.
- Procesamiento de documentos con imagen: el codificador de vision en f16 permite extraer informacion de capturas, formularios o fotogramas de video en pipelines locales con llama-server.
- Generacion de texto en local sin dependencia de la nube: al ser un GGUF ejecutable con llama.cpp, encaja en entornos air-gapped donde no se permite enviar datos a APIs externas.
- Prototipado de agentes con decodificacion especulativa: la capa MTP permite acelerar la generacion en cargas de trabajo de varios pasos sin necesidad de un modelo borrador separado.
- Evaluacion de cuantizaciones NVFP4: el repositorio sirve como referencia practica para medir la perdida de calidad de NVFP4 frente a Q8_0 en un MoE grande, ya que documenta exactamente que tensores van en cada formato.
- Experimentacion creativa sin filtros: util para guiones, ficcion o roleplay donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad de uso que declara el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el throughput declarado de aproximadamente 56 tokens/s en generacion sobre una DGX Spark (GB10). No hay cifras de MMLU, HumanEval, GSM8K ni de calidad tras la cuantizacion NVFP4.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 43,8 GB, por lo que se necesitan al menos 44-48 GB de memoria para cargar los pesos, mas el codificador de vision de 899 MB y el espacio de cache KV segun el contexto.
- GPU recomendadas: DGX Spark (GB10) es la plataforma probada por el autor; tambien encaja en GPU con soporte FP4 como B200 o RTX 5090 por capacidad de memoria, aunque no hay validacion publicada en estas.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) sin offloading parcial a RAM, dado el tamano de 43,8 GB. Una RTX 5090 de 32 GB tampoco lo alojaria completo.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (commit `1579b02` probado), mediante `llama-server`; requiere build reciente. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: aproximadamente 56 tokens/s en DGX Spark (GB10) con `-ngl 99` y decodificacion especulativa MTP; sin el flag `--spec-type draft-mtp` el rendimiento seria inferior, aunque no se documenta cuanto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-NVFP4-GGUF (este) | 56,4B totales, 3B activos | No disponible | GGUF NVFP4 + Q8_0 | Apache 2.0 | Abliterado, vision, MTP, ~56 tok/s en GB10 |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, 3B activos | No disponible | safetensors | Apache 2.0 | Modelo original con rechazos de seguridad intactos; referencia de calidad |
| Otras abliteraciones de la familia Qwen | No disponible | No disponible | GGUF / safetensors | Apache 2.0 habitualmente | No hay datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este derivado con alternativas de la misma categoria.

## Limitaciones y advertencias

- La ablacion elimina en gran medida los rechazos de seguridad: el autor declara 2/100 rechazos frente a 83/100 del original. El modelo puede producir contenido danino, ilegal o inseguro y el uso queda bajo responsabilidad del usuario.
- La cuantizacion NVFP4 de los expertos es weight-only y sin calibracion, por lo que puede degradar la calidad respecto al bf16 original; no se publican mediciones de esa perdida.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta publicacion.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera de los idiomas del modelo base.
- Longitud de contexto maxima no documentada; el ejemplo de uso fija 8192 tokens, lo que sugiere que contextos mayores no estan validados en esta configuracion.
- Requiere un build de llama.cpp con soporte Qwen4 (commit `1579b02` probado); versiones anteriores pueden fallar al cargar el GGUF.
- El repositorio tiene cero descargas y un like: no hay validacion independiente de las metricas declaradas por el autor.
- Aunque la licencia es Apache 2.0, la condicion de modelo abliterado puede incumplir las politicas de uso de plataformas de despliegue gestionado.
- El autor no es el equipo de Qwen; para produccion conviene contrastar el comportamiento con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BelleBall123/Qwen4-35B-A3B-heretic-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
