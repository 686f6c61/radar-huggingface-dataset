# kdqemre/Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF

## Resumen

Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF es una cuantizacion comunitaria en formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un derivado de Gemma 3 27B de Google afinado para traduccion bidireccional ingles-turco. Lo publica el usuario kdqemre en Hugging Face y no constituye una release oficial de TUBITAK BILGEM. El modelo base parte de google/gemma-3-27b-pt y ha sido especializado en traduccion, con un pipeline declarado de translation y soporte para los idiomas turco (tr) e ingles (en).

La particularidad de esta ficha es que emplea un formato de cuantizacion propietario denominado RQFP4_K_XL (general.file_type = 150), con 5,6792 bits por peso y un peso de fichero de 19.189 GB (17.871 GiB). Este formato NO es compatible con llama.cpp upstream: requiere un fork especifico del autor (github.com/kdqemre/llama.cpp-rq) que incluye los tipos de tensor RQ y kernels CUDA/CPU asociados. Con esa build, el modelo cabe en una unica GPU de 24 GB (probado en RTX 4090) con hasta 16K de contexto usando cache KV en q8_0.

Es relevante ahora porque permite ejecutar localmente un modelo de traduccion de 27B parametros en hardware de consumo de gama alta, algo que con cuantizaciones estandar de llama.cpp exigiria mas VRAM o reducir drasticamente el contexto. La contrapartida es la dependencia de un fork no oficial y de un formato de cuantizacion no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 27B; solo texto, sin vision encoder) |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 16K probado con cache KV q8_0; 4K y 8K tambien testeados |
| Tipos de cuantizacion | RQFP4_K_XL (general.file_type = 150), 5,6792 bpw |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use + Bilge Additional Terms |
| Formato de pesos | GGUF (808 tensores de texto; salida atada a token_embd) |

## Arquitectura y entrenamiento

El modelo es un derivado de Gemma 3 27B de Google, una arquitectura transformer densa de 27.009.346.304 parametros. La cuantizacion elimina el vision encoder del modelo original y conserva unicamente los 808 tensores de texto, con la capa de salida atada a token_embd. Esto confirma que la variante esta orientada exclusivamente a texto.

No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base BILGEM-AI/Bilge-gemma3-27b-translate en la informacion proporcionada: no se especifican numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO. La cuantizacion RQFP4_K_XL fue producida y probada con el fork en el commit 89d1030, y existe una build compatible previa en 3da3b53f6.

## Capacidades

- Traduccion bidireccional ingles-turco (EN a TR y TR a EN) como tarea principal.
- Generacion de texto conversacional con plantilla de chat Gemma 3 embebida, aplicable via --jinja.
- Traduccion literal, tecnica, legal y de tablas con decodificacion determinista (temperature 0.0).
- Traduccion literaria o idiomatica con temperature 0.1-0.2.
- Servidor compatible con la API OpenAI a traves de llama-server.
- Modo chat interactivo mediante llama-cli con la plantilla Jinja.
- No dispone de vision ni audio (el vision encoder fue omitido en la cuantizacion).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Traduccion automatica EN a TR en servidores locales: el modelo se despliega con llama-server y expone la API OpenAI, permitiendo integrarlo en pipelines de traduccion sin enviar datos a terceros. Es adecuado porque el modelo esta afinado especificamente para esta direccion y ofrece decodificacion determinista con temperature 0.0.
- Traduccion TR a EN de documentacion tecnica: usando la instruccion "Translate the following segment into English, without additional explanation", el modelo produce traducciones literales adecuadas para manuales y documentacion, con repeat_penalty 1.0-1.05.
- Localizacion de contenido editorial: con temperature 0.1-0.2 el modelo maneja textos idiomaticos y literarios, util para traducir articulos, blogs o narrativa manteniendo matices.
- Traduccion de tablas y contenido estructurado: con temperature 0.0 y contexto de hasta 16K, el modelo puede procesar bloques tabulares extensos en una sola pasada en una RTX 4090.
- Procesamiento por lotes en una sola GPU de 24 GB: la cuantizacion RQFP4_K_XL permite mantener el modelo residente en VRAM con 16K de contexto y cache KV q8_0, facilitando servicios de traduccion continuos.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este GGUF para medir la perdida de calidad frente al modelo base BILGEM-AI/Bilge-gemma3-27b-translate en tareas de traduccion.
- Integracion en aplicaciones de chat multilingue: el modelo admite conversacion multi-turno con la plantilla Gemma 3, aunque su especializacion es la traduccion y no el dialogo general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del fichero es de 19.189 GB (17.871 GiB); con cache KV q8_0 y 16K de contexto cabe en una GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 4090 24 GB (probada por el autor); otras GPU de 24 GB deberian funcionar.
- Cabe en consumer GPU de gama alta (RTX 4090 24 GB). No cabe en GPU de 16 GB o menos con contexto completo.
- Opciones de despliegue: llama-server, llama-cli y llama-completion del fork github.com/kdqemre/llama.cpp-rq. NO es compatible con llama.cpp upstream, vLLM, Ollama ni TGI sin adaptacion.
- Build CUDA recomendada con -DGGML_CUDA=ON -DGGML_CUDA_FA=ON -DGGML_CUDA_GRAPHS=ON; para RTX 4090, -DCMAKE_CUDA_ARCHITECTURES=89.
- Fallback solo CPU posible pero no practico para un modelo de 27B.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Contexto: 4K, 8K y 16K probados en RTX 4090 con escritorio activo; si falta VRAM, reducir -c a 8192 o 4096.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen datos de rendimiento ni comparativas con otros modelos de traduccion o de tamano equivalente.

## Limitaciones y advertencias

- Requiere obligatoriamente el fork llama.cpp-rq: la build upstream de llama.cpp no puede cargar el formato RQFP4_K_XL (file_type = 150) y fallara al cargar el GGUF.
- Formato de cuantizacion no estandar: RQFP4_K_XL es un formato propietario del autor, lo que limita la portabilidad a otras herramientas de inferencia.
- Es una cuantizacion comunitaria, no una release oficial de TUBITAK BILGEM; la calidad puede diferir del modelo base.
- Solo cubre turco e ingles; no esta entrenado para otros idiomas.
- El vision encoder fue eliminado: no admite entrada de imagenes.
- Riesgo de alucinacion y de anadir comentarios no solicitados si se modifica la instruccion de traduccion; el modelo esta entrenado para traducir sin explicaciones adicionales.
- Restricciones de licencia: Gemma Terms of Use mas Bilge Additional Terms; es necesario revisar ambas para uso comercial.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Gemma 3 hereda los sesgos del modelo base.
- El contexto maximo probado es 16K; no se garantiza comportamiento correcto por encima de ese valor.
- La compatibilidad depende del commit de la build del fork; builds anteriores a RQFP4 pueden no cargar el fichero.

## Enlaces

- Hugging Face: https://huggingface.co/kdqemre/Bilge-gemma3-27b-translate-RQFP4_K_XL-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Fork llama.cpp-rq: https://github.com/kdqemre/llama.cpp-rq
- Modelo fundacional: https://huggingface.co/google/gemma-3-27b-pt
