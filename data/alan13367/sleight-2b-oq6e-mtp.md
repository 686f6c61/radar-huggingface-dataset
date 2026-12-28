# alan13367/Sleight-2B-oQ6e-mtp

## Resumen

Sleight-2B-oQ6e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen3.5 de 2 B de parametros, publicado por el usuario alan13367. Se trata de una redistribucion cuantizada de forma mixta con la herramienta oQ (oMLX v0.8.10.dev1), pensada para ejecucion en Apple Silicon mediante la libreria MLX. El checkpoint combina pesos en 6 bits afines (grupo 64), 8 bits afines (grupo 64) y un 15% en BF16 sin cuantizar, con un promedio efectivo de 8,090 bits por peso.

El modelo incluye tres componentes: el modelo de lenguaje (1.882 B de pesos logicos), un encoder de vision (0.331 B) y una cabeza MTP de prediccion multi-token (0.061 B), lo que lo convierte en un modelo multimodal con decodificacion multi-token especulativa. El repo ocupa 2,3 GB en disco.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~2 B con decodificacion especulativa integrada en Macs con memoria unificada, aunque el proyecto no publica licencia, idiomas, benchmarks ni pipeline, y la cuenta de parametros no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) multimodal con cabeza MTP; detalles de capas no disponibles |
| Parametros totales | 2.274 B (pesos logicos: 1.882 B LM + 0.331 B vision + 0.061 B MTP); recuento no verificado por el autor |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 6-bit afine grupo 64 (76,626%), 8-bit afine grupo 64 (8,406%), BF16 (14,967%); media efectiva 8,090 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (2,3 GB en repo; 2,142 GiB de almacenamiento real) |

## Arquitectura y entrenamiento

La model card solo describe la cuantizacion: el checkpoint se genera con oQ (oMLX v0.8.10.dev1) usando cuantizacion de precision mixta. Las capas consideradas sensibles se mantienen en 8 bits o BF16 (en concreto, los 0.340 B de pesos en BF16 y los 0.191 B en 8 bits), mientras que el cuerpo principal se almacena en bloques afines de 6 bits con tamano de grupo 64. El desglose por componente es: 1.576 GB para el LM, 0.663 GB para vision y 0.061 GB para la cabeza MTP.

No se dispone de informacion sobre el entrenamiento original de Qwen3.5 (tokens, composicion del dataset, RLHF/DPO, entrenamiento de la cabeza MTP) ni sobre innovaciones tecnicas mas alla de la propia cuantizacion. La arquitectura base pertenece a la familia Qwen3.5, pero la model card no detalla numero de capas, dimensiones de atencion ni detalles del encoder de vision.

## Capacidades

- Generacion de texto y razonamiento en la linea del modelo base Qwen3.5 (capacidades concretas no verificadas).
- Procesamiento de vision: el checkpoint incluye un componente de vision de 0.331 B de parametros.
- Decodificacion multi-token especulativa mediante la cabeza MTP de 0.061 B, que permite proponer varios tokens por paso.
- Ejecucion nativa en MLX sobre Apple Silicon; no se declara soporte para CUDA ni formatos GGUF.
- Soporte de tool calling, agentes, matematicas, codigo y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Macs: el checkpoint esta disenado para MLX y ocupa ~2,1 GiB en disco, por lo que se puede cargar en portatiles Apple Silicon con 16 GB de memoria unificada. Adecuado para pruebas de modelos Qwen3.5 multimodal sin GPU dedicada.
- Asistentes personales multimodal en local: el componente de vision permite describir imagenes o extraer texto de capturas en un flujo sin conexion, siempre que se use el runtime MLX y se valide la calidad de la cuantizacion.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite experimentar con generacion multi-token en entornos de investigacion sobre optimizacion de inferencia en MLX.
- Evaluacion de cuantizacion mixta: util como referencia para comparar calidad frente al modelo Qwen3.5 original en BF16 y medir el impacto de 6 bits con grupos de 64 en el LM.
- Agentes locales con tool calling: aunque no esta confirmado, el modelo base Qwen3.5 suele soportar function calling; se deberia verificar antes de usarlo en pipelines de agentes.
- Pruebas de CI en equipos Apple: dado su tamano reducido, puede integrarse en tests que validen cargas de modelos MLX y tiempos de arranque, sin necesidad de servidores GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano en disco del checkpoint: 2,300 GB (2,142 GiB reales; el desglose es 1.576 GB LM + 0.663 GB vision + 0.061 GB MTP).
- Memoria necesaria en ejecucion: no disponible de forma explicita; al ser MLX con cuantizacion 8,090 bits/peso, se espera que el modelo cargue en Macs con 16 GB o mas de memoria unificada, pero no se confirma.
- GPU recomendadas: solo relevante Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max). No hay soporte documentado para A100, H100 ni RTX 4090 en formato MLX.
- Opciones de despliegue: libreria MLX (mlx-lm / MLX Swift) y la herramienta oMLX; no se indica conversion a GGUF, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La cabeza MTP existe para acelerar la generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Sleight-2B-oQ6e-mtp | 2.274 B (no verificado) | no disponible | Mixta 6/8/BF16 (8,090 bits/peso) | no disponible | MLX safetensors |
| Qwen3.5 2B (modelo base) | ~2 B | no disponible en esta ficha | BF16 nativo | no disponible | safetensors |
| Alternativas MLX cuantizadas de la familia Qwen | no disponible | no disponible | 4/6/8 bits | no disponible | MLX safetensors |

Solo se dispone de referencias genericas; no hay datos de benchmarks ni de licencias para construir una comparativa numerica.

## Limitaciones y advertencias

- La cuenta de parametros no esta verificada por el autor, y el modelo base original (Qwen3.5) tampoco se enlaza en la model card.
- No se indica licencia: no usar en produccion comercial sin aclarar la licencia de Qwen3.5 subyacente.
- No se declaran idiomas soportados ni longitud de contexto; el modelo puede degradarse fuera de los idiomas del modelo base.
- La cuantizacion 6-bit afine con grupo 64 en el 76,6% de los pesos puede introducir perdida de calidad en tareas sensibles (matematicas, codigo, razonamiento largo).
- Riesgo de alucinacion no cuantificado: sin benchmarks, no se conoce el efecto de la cuantizacion en la fidelidad del modelo.
- El checkpoint esta atado al ecosistema MLX; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-28: poca validacion comunitaria.
- La model card menciona una actualizacion de quantizacion (re-quantized con oMLX v0.8.10.dev1), por lo que copias anteriores pueden ser inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/alan13367/Sleight-2B-oQ6e-mtp
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5: no disponible (no se enlaza en la model card)
- Paper, blog, demo: no disponibles
