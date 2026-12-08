# levibrg/Qwen3.5-4B-Base-IQ4_XS-GGUF

## Resumen

Qwen3.5-4B-Base-IQ4_XS-GGUF es una cuantizacion en formato GGUF del modelo base preentrenado Qwen/Qwen3.5-4B-Base, publicada por el usuario levibrg. No se trata de un modelo nuevo ni de un ajuste fino: es una conversion directa del checkpoint original en safetensors a BF16 GGUF y su posterior cuantizacion a IQ4_XS mediante llama.cpp, sin imatrix ni modificaciones adicionales. El resultado es un unico fichero de 2,59 GB pensado para inferencia local en llama.cpp.

El modelo subyacente, desarrollado por el equipo Qwen, es un transformer de 4.326.350.848 parametros (aproximadamente 4,3B) con una arquitectura hibrida que combina Gated DeltaNet y atencion clasica, e incluye una cabeza de prediccion multi-token (MTP). Al ser la variante base y no la instruct, no ha pasado por ajuste de instrucciones ni RLHF, por lo que su uso natural es la continuacion de texto y el autocompletado, no el dialogo asistencial.

La relevancia de esta publicacion es practica: demuestra un caso de uso concreto de autocompletado de tabulador para redaccion de correo en Apple Silicon, con unas 27,5 tokens/s en un M2 con todas las capas en GPU. La licencia Apache-2.0 facilita su reutilizacion comercial, aunque el autor advierte de que la vision no esta incluida y de que se requiere una build de llama.cpp con soporte para la arquitectura hibrida de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + atencion (Qwen3.5), con cabeza MTP (multi-token prediction) |
| Parametros totales | 4.326.350.848 (aprox. 4,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (unico fichero publicado); el autor menciona haber medido tambien Q4_K_M y Q4_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen3.5-4B-Base-IQ4_XS.gguf`, 2.593.556.128 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de unos 4,3B parametros con arquitectura hibrida que mezcla capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion tradicional. Incluye ademas una cabeza de prediccion multi-token (MTP), etiquetada en el GGUF como `blk.32.nextn`, que permite predecir varios tokens por paso y puede aprovecharse para decodificacion especulativa. Esta estructura hibrida es la razon por la que el autor exige una build de llama.cpp con soporte especifico para Qwen3.5; fue probado con el commit `d812350`.

Sobre el entrenamiento del modelo original no se aporta informacion en la model card de esta cuantizacion: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Al tratarse de la variante base, cabe esperar un entrenamiento puramente preentrenado, pero este extremo no esta confirmado en la informacion disponible. El proceso de esta publicacion es reproducible y esta documentado: descarga del checkpoint en el commit `1001bb4d826a52d1f399e183466143f4da7b741b`, verificacion de los shards safetensors contra los SHA-256 de Hugging Face, conversion a BF16 GGUF con `convert_hf_to_gguf.py` y cuantizacion con `llama-quantize` a IQ4_XS, sin imatrix ni fine-tuning.

## Capacidades

- Generacion de texto por continuacion, orientada a autocompletado y prediccion de siguiente token.
- Autocompletado de tabulador en editores: el propio autor lo emplea como modelo local de tab-autocomplete para redactar correo.
- Prediccion multi-token mediante la cabeza MTP, aprovechable para decodificacion especulativa.
- Inferencia local en CPU/GPU via llama.cpp, con todas las capas descargables a GPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible (el modelo base no esta ajustado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no se ha optimizado para estas tareas.
- Vision: no incluida; la cuantizacion es solo texto y omite el encoder visual.
- Modo thinking: no disponible.

## Casos de uso

- Autocompletado de tabulador en clientes de correo: el modelo genera continuaciones cortas de texto mientras el usuario escribe, con baja latencia en Apple Silicon (27,5 tokens/s en M2), lo que encaja con la naturaleza base del modelo y su tamano reducido.
- Asistentes de redaccion en local: integrado en editores o procesadores de texto para sugerir frases completas sin enviar datos a la nube, gracias a que el fichero de 2,59 GB cabe en un portatil.
- Prototipado rapido de pipelines de generacion de texto: sirve como modelo de referencia para validar infraestructura llama.cpp antes de escalar a variantes mayores de Qwen3.5.
- Generacion de texto por lotes en entornos con recursos limitados: la cuantizacion IQ4_XS reduce el peso a 2,59 GB, lo que permite ejecutarlo en maquinas sin GPU dedicada.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida en el GGUF permite probar tecnicas de prediccion multi-token en llama.cpp.
- Base para ajuste fino posterior: al ser un modelo base con licencia Apache-2.0, puede servir de punto de partida para tareas de continuacion de dominio especifico, aunque requeriria reconvertir desde el checkpoint original.
- Evaluacion comparativa de cuantizaciones: el autor documenta que Q4_K_M, Q4_K_S e IQ4_XS dieron la misma velocidad y precision de siguiente palabra en su hardware, lo que lo convierte en un caso util para estudiar el impacto de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es empirico: aproximadamente 27,5 tokens/s en un Apple M2 con todas las capas en GPU, con velocidad y precision de siguiente palabra equivalentes entre Q4_K_M, Q4_K_S e IQ4_XS.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero IQ4_XS ocupa 2,59 GB; con overhead de contexto y buffers de llama.cpp, cabe holgadamente en 4 GB de memoria unificada o VRAM.
- GPU recomendadas: no se especifican; el autor lo probo en Apple Silicon (M2) con todas las capas en GPU.
- Cabe en GPU de consumo: si, por el tamano del fichero; cualquier GPU con 4 GB o mas de VRAM deberia poder cargarlo, aunque no se aportan mediciones en GPU dedicadas.
- Opciones de despliegue: llama.cpp (commit `d812350` o posterior con soporte Qwen3.5); no se mencionan vLLM, TGI, Ollama ni otros backends.
- Latencia y throughput: aproximadamente 27,5 tokens/s en M2 con descarga completa a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-IQ4_XS-GGUF (este) | 4,3B | no disponible | GGUF IQ4_XS | Apache-2.0 | Cuantizacion comunitaria, solo texto, 2,59 GB |
| Qwen/Qwen3.5-4B-Base | 4,3B | no disponible | safetensors | Apache-2.0 | Checkpoint original, incluye encoder visual |
| Otras cuantizaciones del mismo base (Q4_K_M, Q4_K_S) | 4,3B | no disponible | GGUF | Apache-2.0 | Misma velocidad y precision segun el autor, mayor tamano |

No se dispone de datos de benchmarks ni de modelos alternativos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Modelo base, no instruct: no sigue instrucciones ni mantiene dialogos asistenciales de forma fiable; su uso previsto es la continuacion de texto.
- Sin encoder visual: la cuantizacion es solo texto, por lo que no puede procesar imagenes aunque el modelo original las soporte.
- Requiere build especifica de llama.cpp: sin soporte para la arquitectura hibrida Gated DeltaNet + atencion de Qwen3.5, el modelo no cargara correctamente.
- Riesgo de alucinacion: al no haber pasado por RLHF ni ajuste de instrucciones, las continuaciones pueden ser incoherentes o factualmente incorrectas.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue en esta cuantizacion.
- Contexto no documentado: se desconoce la longitud de ventana efectiva tras la conversion.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un preentrenamiento web sin filtrado adicional, es probable que los herede.
- Licencia Apache-2.0 permite uso comercial, pero la titularidad de los pesos corresponde al equipo Qwen; conviene revisar el LICENSE original.
- Publicacion comunitaria con 365 descargas y 0 likes: no hay validacion amplia de la comunidad ni garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/levibrg/Qwen3.5-4B-Base-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- llama.cpp (commit de referencia `d812350`): https://github.com/ggml-org/llama.cpp
