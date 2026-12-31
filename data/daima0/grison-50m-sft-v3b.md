# daima0/Grison-50M-SFT-V3B

## Resumen

Grison-50M-SFT-V3B es un modelo de lenguaje en ingles de 49.262.400 parametros, desarrollado por el usuario daima0, que explora cuanto rendimiento de lectura y generacion sobrevive al paso de la completacion de texto a un formato de chat. Se construye sobre una base entrenada desde cero con aproximadamente 2.000 millones de tokens en GPUs gratuitas de Kaggle, y aplica una epoca de ajuste supervisado (SFT) sobre conjuntos de instrucciones publicos y datos sinteticos.

El modelo emplea una arquitectura transformer decoder de 10 capas con 576 dimensiones ocultas, 9 cabezas de consulta y 3 cabezas KV (atencion por grupos), SwiGLU, RoPE, RMSNorm y embeddings ligados (tied). El tokenizador es BPE de 16.384 tokens y la ventana de contexto completa es de solo 512 tokens, incluida la respuesta.

Es relevante como pieza de investigacion educativa de escala muy reducida: permite ejecutar inferencia en CPU, en el navegador via WebAssembly y en entornos sin GPU, y documenta de forma transparente el deterioro de capacidades al aplicar SFT a un modelo tan pequeno. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con 10 capas, 576 dims ocultas, 9 cabezas de consulta y 3 cabezas KV, SwiGLU, RoPE, RMSNorm, embeddings ligados |
| Parametros totales | 49.262.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens, incluida la respuesta |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en pesos PyTorch; la demo en navegador descarga 99 MB por WebAssembly, cuantizacion no detallada) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible para los pesos; el codigo fuente del repositorio Grison tiene licencia MIT |
| Formato de pesos | PyTorch (`.pt`, `GRISON-50M-SFT-V3B_best_infer.pt`), requiere loader personalizado con `weights_only=True` |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder denso de 10 capas, con dimension de modelo de 576, 9 cabezas de atencion de consulta y 3 de clave/valor (GQA con ratio 3:1), activacion SwiGLU, normalizacion RMSNorm y embeddings de entrada/salida compartidos. El tokenizador es un BPE de 16.384 tokens y el formato de turnos de chat es `<|user|>pregunta<|assistant|>respuesta<|eos|>` (etiquetas de formato, no de razonamiento).

La base es la ejecucion EXP-029-RUN1, con aproximadamente 2.000 millones de tokens de entrenamiento desde cero. El ajuste SFT V3B aplica una unica epoca sobre conjuntos publicos de instrucciones (smoltalk, oasst1, dolly-15k), conversaciones originales, preguntas sinteticas con fundamento factual (grounded) y cerca de un 15 % de replay por tokens supervisados. La tasa de aprendizaje maxima fue de 0,000015 y el checkpoint publicado corresponde al mejor en validacion, en el paso 1.200. No se documenta uso de RLHF ni DPO. El codigo de preparacion de datos (data builder) incluye revisiones y filtrado de las fuentes, aunque el snapshot publicado incorpora cambios posteriores de preparacion.

## Capacidades

- Generacion de texto en ingles con formato conversacional simple de un turno (`user`/`assistant`/`eos`).
- Responder preguntas factuales basicas y muy conocidas, como capitales de paises, con respuestas cortas y cerradas.
- Completar y seguir instrucciones de un turno sobre conjuntos de tarea mas habituales (dolly y smoltalk), con limite de 512 tokens totales.
- Detencion coherente en EOS en decodificacion codiciosa: 30 de 30 respuestas de desarrollo terminaron en EOS.
- Respuestas ante preguntas con contexto factual en formato de chat: 65 de 116 pares de QA estrictos; 66 de 116 en prompts planos.
- No dispone de tool calling ni function calling documentado.
- No dispone de razonamiento multi-paso fiable, ni aritmetica fiable, ni comportamiento de rechazo consistente.
- No dispone de capacidades de vision, audio ni modo `thinking` (no mencionado).

## Casos de uso

- Educacion y docencia en NLP: el modelo y su codigo Grison permiten a estudiantes reproducir un pipeline completo de entrenamiento desde cero, ajuste SFT y evaluacion en GPUs modestas o CPU, dado que el tamaño del checkpoint es de 0,2 GB.
- Experimentos academicos sobre catastrófico olvido (catastrophic forgetting): la model card documenta explicitamente la perdida de capacidad de lectura al pasar de completacion a chat, por lo que sirve de caso controlado para estudiar efectos del SFT a escala 50 M.
- Demonstraciones locales sin GPU: el ejemplo en Python corre en CPU con el loader propio del repositorio, por lo que es adecuado para talleres, notebooks y pruebas de infraestructura de inferencia minima.
- Demos en el navegador: la Space oficial Grison-Chat ejecuta inferencia local con WebAssembly (descarga de 99 MB), util para validar formatos de chat y prompts en entornos sin backend.
- Investigacion de tokenizacion BPE: con 16.384 tokens y 512 de contexto, sirve como banco de pruebas para estudiar efectos de vocabularios pequenos y ventanas cortas en modelos de escala reducida.
- Pruebas de integracion de pipelines SFT: los scripts `prepare_sft_grison.py` y `train_sft_grison.py` permiten probar tecnicas de filtrado de datos, replay y seleccion de checkpoint de validacion en un modelo pequeno y trazable.
- Evaluacion de limites de seguridad y alucinacion en modelos minimos: la model card advierte de respuestas repetitivas, incorrectas o inseguras, por lo que sirve para construir baterias de prueba de calidad antes de escalar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas documentadas son evaluaciones internas:

| Evaluacion | Resultado | Notas |
|---|---|---|
| QA con fundamento estricto (prompts planos) | 66/116 | Evaluacion interna de desarrollo, conjunto pequeno |
| QA con fundamento estricto (formato chat) | 65/116 | Misma evaluacion, formato conversacional |
| Terminacion por EOS | 30/30 | Decodificacion codiciosa, respuestas de desarrollo |
| Salida de ejemplo ("capital of France?") | "The capital of France is Paris." | Decodificacion codiciosa en CPU |

No se documentan comparaciones cuantitativas con modelos de la misma escala en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint completo pesa unos 0,2 GB en PyTorch; con pesos en precision estandar de inferencia (float32, 49,3 M parametros) se situa en el rango de 0,2-0,4 GB de memoria, muy por debajo de 1 GB. La cuantizacion exacta no esta documentada.
- GPU recomendadas: cualquier GPU consumer moderna, incluida RTX 4090, RTX 3090, RTX 2080 y GPUs integradas, dada la escala minima. Para el entrenamiento documentado se emplearon GPUs gratuitas de Kaggle.
- Cabe en GPUs consumer: si, con amplio margen, y tambien en CPU (el ejemplo de la model card se ejecuta en CPU).
- Despliegue: el flujo principal es el cargador personalizado de Grison (`load_inference_checkpoint` + `verify_tokenizer_file` + `generate_chat_reply`), no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. La demo web usa WebAssembly.
- Latencia y throughput: no disponibles de forma numerica. El modelo corre con decodificacion codiciosa en CPU en el ejemplo de la model card; el tamano de la ventana (512 tokens) limita la longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Grison-50M-SFT-V3B (daima0) | 49,26 M | 512 tokens | en | no disponible para pesos; MIT para codigo | PyTorch `.pt` | 66/116 QA plano, 65/116 QA chat (internos) |
| SmolLM-135M (HuggingFace) | 135 M | 8192 tokens (segun informacion publica del modelo) | en/multi | Apache 2.0 | safetensors/GGUF | no disponible en esta ficha |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32768 tokens (segun informacion publica) | multi | Apache 2.0 | safetensors/GGUF | no disponible en esta ficha |
| TinyStories (Ronen Eldan et al.) | ~1 M-33 M | 512-1024 tokens | en | MIT (investigacion) | PyTorch | no disponible en esta ficha |

Los modelos comparados son de dominios publicos para referencia generica; no se aportan metricas homogeneas en la informacion disponible. Grison-50M destaca por su licencia no definida para pesos, su contexto muy corto (512 tokens) y la ausencia de formatos GGUF/safetensors publicados.

## Limitaciones y advertencias

- Licencia de pesos no especificada: la licencia MIT del repositorio aplica solo al codigo fuente; no se define una licencia separada para los pesos. Esto impide asumir permisos comerciales.
- Uso declarado solo para educacion y experimentos; la model card recomienda evitar uso como asistente no supervisado o fuente de consejo factual.
- Alucinacion y errores: las respuestas pueden ser incorrectas, repetitivas o inseguras; el modelo no tiene un mecanismo de rechazo fiable.
- Identidad, aritmetica y razonamiento multi-turno son poco fiables segun la model card.
- Ventana de contexto muy corta (512 tokens incluida la respuesta), lo que limita conversaciones multi-turno y documentos largos.
- Un solo idioma documentado: ingles. Sin datos de rendimiento en castellano.
- Evaluaciones de desarrollo pequenas y no publicadas como benchmark reproducible fuera del repositorio; los 66/116 y 65/116 no son comparables con benchmarks estandar.
- Datasets de origen con sus propias condiciones de uso (smoltalk, oasst1, dolly-15k); la redistribucion y el uso de datos derivados deben respetar esas condiciones.
- Repositorio sin descargas ni likes en el momento de la consulta y creado recientemente, por lo que no existe validacion comunitaria independiente.
- Checkpoint con `weights_only=True`; la carga requiere el loader de Grison y la verificacion SHA256 del tokenizador, por lo que la integracion directa en frameworks estandar no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daima0/Grison-50M-SFT-V3B
- Demo en el navegador (Space Grison-Chat): https://huggingface.co/spaces/daima0/Grison-Chat
- Repositorio Grison (implementacion en PyTorch): https://github.com/VyshnavMD/Grison
- Script de construccion de datos SFT: https://github.com/VyshnavMD/Grison/blob/v0.1.0/src/prepare_sft_grison.py
- Comparativa y limitaciones del autor: https://github.com/VyshnavMD/Grison/blob/main/RESULTS.md
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
