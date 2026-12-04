# bouroo/Ornith-1.5-9B-mlx-mxfp4-text

## Resumen

Ornith-1.5-9B-mlx-mxfp4-text es una distribucion cuantizada en formato MLX del modelo Ornith-1.5-9B, publicada por el usuario bouroo. Se trata de una build "text-only" del paquete original Ornith-1.5-9B-mlx-mxfp4: se ha eliminado la torre de vision (333 tensores, 0,849 GiB, 456 M de parametros) para dejar unicamente las partes necesarias para generacion de texto. El resultado ocupa 5,51 GiB en disco y mantiene el resto de pesos byte-identicos al paquete multimodal.

El modelo base es Ornith-1.5-9B, de ornith-ai, con arquitectura etiquetada como qwen3_5 y atencion hibrida (hybrid-attention). La cuantizacion emplea MXFP4 para el cuerpo y MXFP8 para los embeddings y la cabeza LM, con un BPW efectivo de 5,550. El contexto heredado es de 262 000 tokens.

Esta pensado para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm 0.8.0 o superior, y es relevante para desarrolladores que quieran desplegar un modelo de 9B con contexto muy largo en hardware de Apple sin cargar la parte de vision. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 con hybrid-attention (segun tags del autor) |
| Parametros totales | 8 953 803 264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | MXFP4 en el cuerpo, MXFP8 en embeddings y cabeza LM; 4 bit; BPW efectivo 5,550 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx, requiere mlx-vlm 0.8.0+) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento del modelo base Ornith-1.5-9B en la informacion proporcionada. Los tags indican una arquitectura qwen3_5 con atencion hibrida, lo que sugiere una combinacion de mecanismos de atencion (probablemente atencion completa y algun esquema lineal o de ventana deslizante), pero no se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovacion principal de este paquete es la eliminacion selectiva de la torre de vision: se han retirado 333 tensores (0,849 GiB, 456 M de parametros) que representaban el 13,6% del paquete original, dejando 629 tensores. Segun el autor, las metricas de calidad de texto (NLL 0,671, Top-1 0,805, 4-grama repetido mas largo 1,2%) son identicas al paquete con vision, por lo que la eliminacion no altera el comportamiento en texto. El proceso se reproduce con los scripts `strip_vision.py` y `verify.py`.

## Capacidades

- Generacion de texto conversacional y continuacion de texto.
- Razonamiento y respuesta multi-turno con contexto largo (hasta 262 000 tokens).
- Soporte de chat completions a traves de LM Studio (`/v1`), segun verificacion del autor.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles (`en`).
- No incluye vision ni video: la torre multimodal ha sido eliminada en esta build.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx-vlm y 5,41 GiB residentes en LM Studio, lo que permite mantener un chatbot multi-turno en un equipo Apple Silicon sin depender de la nube.
- Procesamiento de documentos largos: con 262 000 tokens de contexto se pueden analizar informes, contratos o transcripciones extensas en una sola pasada, resumirlos o extraer informacion estructurada.
- Generacion de texto en pipelines offline: al ser un paquete MLX ligero (5,51 GiB) y con licencia MIT, se puede integrar en scripts de generacion de contenido, redaccion asistida o transformacion de texto sin coste de licencia.
- Prototipado de aplicaciones de chat sobre LM Studio: la verificacion del autor confirma que el modelo aparece listado con arquitectura `qwen3_5` y responde por el endpoint `/v1`, lo que facilita construir demos locales con la API compatible con OpenAI.
- Analisis y sintesis de corpus en ingles: adecuado para tareas de summarization, clasificacion o reescritura sobre grandes volumenes de texto en ingles, aprovechando el contexto largo.
- Desarrollo y pruebas de sistemas RAG: el contexto de 262K permite inyectar muchos fragmentos recuperados en el prompt; util para evaluar estrategias de recuperacion sin truncar evidencia.
- Base para fine-tuning o experimentacion: al estar en safetensors MLX y con licencia MIT, sirve como punto de partida para adaptaciones locales en Apple Silicon.

## Benchmarks y rendimiento

El autor publica unicamente metricas internas de calidad de texto comparando esta build con el paquete con vision:

| Metrica | Esta build (text-only) | mxfp4 con vision |
|---|---|---|
| NLL | 0,671 | 0,671 |
| Top-1 | 0,805 | 0,805 |
| 4-grama repetido mas largo | 1,2% | 1,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 5,41 GiB residentes segun la prueba del autor en LM Studio; el paquete en disco ocupa 5,51 GiB.
- Hardware objetivo: Apple Silicon (tags `apple-silicon`), ejecutado mediante MLX y mlx-vlm 0.8.0+.
- GPU NVIDIA (A100, H100, RTX 4090): no es el formato soportado de forma nativa; requeriria conversion a otro formato (por ejemplo GGUF) no documentada en esta ficha.
- Cabe en equipos Apple con memoria unificada de 8 GB o superior en la practica, dado el tamano residente.
- Opciones de despliegue: MLX (mlx-vlm), LM Studio (verificado por el autor). vLLM, llama.cpp, Ollama y TGI no estan documentados para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-mlx-mxfp4-text (este) | 8,95 B | 262K | MLX safetensors | MIT | Text-only, Apple Silicon |
| Ornith-1.5-9B-mlx-mxfp4 | no disponible | 262K | MLX safetensors | MIT | Incluye vision, 6,24 GiB |
| Ornith-1.5-9B (base) | no disponible | no disponible | no disponible | MIT (segun este repo) | Modelo original de ornith-ai |

No se dispone de datos de rendimiento comparativo con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- No procesa imagenes ni video: la torre de vision fue eliminada deliberadamente.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Dependencia de mlx-vlm 0.8.0+ y del ecosistema MLX; no es portable directamente a otros runtimes sin conversion.
- El aviso `Checkpoint has no weights for module(s): vision_tower` es esperado al cargar, pero puede confundir en pipelines automatizados.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Ornith-1.5-9B antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp4-text
- Paquete con vision: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
