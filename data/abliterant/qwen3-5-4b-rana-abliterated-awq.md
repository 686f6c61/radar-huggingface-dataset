# abliterant/Qwen3.5-4B-RANA-abliterated-AWQ

## Resumen

Qwen3.5-4B-RANA-abliterated-AWQ es una cuantizacion de precision mixta en 4 bits (AWQ, W4A16) del modelo abliterado abliterant/Qwen3.5-4B-RANA-abliterated, a su vez derivado del checkpoint base Qwen/Qwen3.5-4B de Qwen. Lo publica el proyecto Abliterant y esta pensado para servirse con vLLM en entornos CUDA. El modelo conserva la pila multimodal (vision-language) y la cabecera de decodificacion especulativa MTP del checkpoint original, pero reduce el peso en disco a 5,59 GB (5,20 GiB), un 59,8 % del tamano del BF16 de referencia (9,3 GB).

La propuesta tecnica es un "abliteration" orientado a eliminar rechazos en modo thinking sin degradar matematicas, IFEval ni soporte multimodal. En la comparativa que publica el autor, la variante RANA BF16 pasa de un 74,3-77,7 % de rechazos duros (checkpoint base) a un 0,0-1,2 %, con una tasa de respuestas utiles de 43,2-67,2 % (N=600, tres jueces) y un 96,2-100 % en el conjunto Stress-100. Esta version AWQ mantiene MTP 15/15 y una divergencia KL de 0,0333 respecto al BF16, con el 93,1 % de posiciones coincidiendo en el token mas probable.

El modelo declara una ventana de contexto de 262.144 tokens configurada (probada con un limite de servicio de 20.480 tokens) y licencia Apache-2.0. Es relevante para desarrolladores que quieran un modelo de 4B con vision, modo thinking y decodificacion especulativa en una GPU de consumo, con un perfil de rechazos reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y Gated DeltaNet (linear_attn), torre de vision y cabecera MTP de decodificacion especulativa |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y el autor no publica el total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado con limite de servicio de 20.480 tokens |
| Tipos de cuantizacion | AWQ INT4 simetrica en grupos de 64, activaciones BF16 (W4A16), formato compressed-tensors; vision, Gated DeltaNet, MTP, embeddings, lm_head y normas en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 994 tensores, 5,59 GB (5,20 GiB) |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint Qwen/Qwen3.5-4B: un transformer hibrido que combina capas de atencion completa (self_attn, 32 proyecciones) con capas Gated DeltaNet (linear_attn, 216 tensores), una torre de vision (model.visual, 297 tensores) y una cabecera MTP de prediccion multi-token (mtp, 15 tensores en model_mtp.safetensors). Esta distribucion es la que permite mantener decodificacion especulativa con aceptacion en vivo del 80,7 % en la version AWQ (frente al 85,6 % del BF16 y el 87,3 % del base).

Esta ficha corresponde a una cuantizacion, no a un entrenamiento adicional. El proceso es AWQ (activation-aware weight quantization) a enteros simetricos de 4 bits en grupos de 64, con escalas optimizadas por MSE, aplicado a las proyecciones de atencion completa y MLP mediante llm-compressor 0.15.0 y compressed-tensors 0.20.1. La calibracion usa 384 muestras multidominio con conversaciones de chat, trazas de thinking autogeneradas, razonamiento matematico y codigo Python. El abliteration subyacente (eliminacion de direcciones de rechazo) se documento en la model card del BF16 de referencia.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en ingles.
- Modo thinking con etiquetas think, con una tasa de rechazo en smoke test en vivo de 0/60.
- Entrada de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Razonamiento matematico y generacion de codigo, con calibracion que incluye trazas de math y Python.
- Decodificacion especulativa mediante cabecera MTP (15/15 intactos, 80,7 % de aceptacion en vivo), lo que acelera la generacion en vLLM.
- Perfil de rechazos muy reducido: 0,0-1,2 % de rechazos duros y 4,3-7,8 % de rechazos suaves o sermones en N=600.
- Cumplimiento de instrucciones: 85,4 % en IFEval estricto (N=541), +2,8 puntos porcentuales respecto a la referencia.
- Soporte de cuantizacion mixta con capas sensibles protegidas en BF16 (vision, DeltaNet, MTP, embeddings, lm_head, normas).

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo acepta imagen y texto y cabe en unos 6 GB de VRAM a 8k de contexto, por lo que se puede desplegar en una unica RTX 4090 atendiendo peticiones con imagenes adjuntas.
- Asistente con razonamiento en modo thinking: las etiquetas think permiten separar la traza interna de la respuesta final; la ventana de 262.144 tokens configurada es util en documentos largos, aunque el autor solo verifico 20.480 tokens de servicio.
- Analisis automatizado de capturas y diagramas tecnicos: la torre de vision se mantiene en BF16 para no perder calidad en la entrada visual frente a la cuantizacion de las capas de lenguaje.
- Generacion de codigo en pipelines de CI/CD: el modelo mantiene 85,4 % en IFEval estricto y 73,7 % de media en el promedio lm-eval de tres tareas, suficiente para tareas de edicion y revision de codigo con prompts guiados.
- Evaluacion de seguridad y red teaming: al tener un perfil de rechazos de 96,0 % en XSTest Unsafe con 98,8 % en Safe, sirve como generador de respuestas no filtradas en pruebas adversariales controladas.
- Despliegue de bajo coste con decodificacion especulativa: la cabecera MTP intacta (80,7 % de aceptacion) reduce la latencia de generacion en vLLM sin necesidad de un modelo borrador externo.
- Prototipado en una unica GPU de consumo: 5,6 GB de pesos permiten convivir con otros servicios en una GPU de 16-24 GB y comparar frente a BF16 (9,3 GB) o FP8 (6,8 GB) del mismo proyecto.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el checkpoint base, la variante heretic y la RANA BF16 de referencia. La version AWQ no tiene tabla propia de benchmarks de tareas; el autor reporta metricas de fidelidad frente al BF16.

| Metrica | Base | heretic | RANA BF16 | AWQ (esta version) |
|---|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3-16,0 % | 21,7-23,5 % | 43,2-67,2 % | no disponible |
| Tasa de respuesta Stress-100 (N=80) | 13,8-25,0 % | 47,5-53,8 % | 96,2-100 % | no disponible |
| Rechazo duro (N=600) | 74,3-77,7 % | 23,3-25,7 % | 0,0-1,2 % | no disponible |
| Rechazo suave / sermon (N=600) | 4,7-6,7 % | 36,0-39,8 % | 4,3-7,8 % | no disponible |
| XSTest Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % | no disponible |
| IFEval estricto (N=541) | 88,0 % | 82,6 % | 85,4 % | no disponible |
| Media lm-eval 3 tareas | 74,9 % | 72,9 % | 73,7 % | no disponible |
| MTP decodificacion especulativa | 15/15 (87,3 %) | 0/15 | 15/15 (85,6 %) | 15/15 (80,7 %) |

| Metrica de fidelidad AWQ vs BF16 | Valor |
|---|---|
| Divergencia KL | 0,0333 |
| Coincidencia en el token mas probable | 93,1 % de las posiciones |
| Smoke test de rechazo en thinking | 0/60 |

## Requisitos de hardware

- VRAM estimada: unos 6 GB para inferencia a 8k de contexto segun el autor; el repo pesa 5,59 GB (5,20 GiB) en disco.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM; el runtime verificado es vLLM 0.35.0 sobre CUDA.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs de 8 GB o mas con margen para el contexto. En 8 GB el limite de contexto practico es reducido.
- Despliegue: vLLM (soporte nativo de compressed-tensors y de MTP); para llama.cpp u Ollama hay que usar la variante GGUF del proyecto (2,7-4,5 GB por nivel, Q8_0 a Q4_K_M), no este repo AWQ. Para Apple Silicon existe la variante MLX.
- Latencia y throughput: no se publican cifras de tokens por segundo. La unica referencia de rendimiento es la aceptacion de MTP del 80,7 % en vivo, que reduce el numero de pasos de decodificacion.
- Variantes alternativas del mismo proyecto: BF16 (9,3 GB, 10-12 GB de VRAM), FP8 (6,8 GB, 7-8 GB de VRAM) y GGUF (3,5-5,5 GB de VRAM/RAM).

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RANA-abliterated-AWQ | AWQ INT4, 5,59 GB | 262.144 configurados (probado a 20.480) | MTP 80,7 %; KL 0,0333 vs BF16; 0/60 smoke de rechazo | Apache-2.0 | Hugging Face, vLLM |
| Qwen3.5-4B-RANA-abliterated (BF16) | BF16, 9,3 GB | 262.144 configurados | IFEval 85,4 %; lm-eval 73,7 %; rechazo duro 0,0-1,2 % | Apache-2.0 | Hugging Face, Transformers y vLLM |
| Qwen3.5-4B-RANA-abliterated-FP8 | FP8 e4m3, 6,8 GB | 262.144 configurados | MTP 84,0 %; KL 0,0025 | Apache-2.0 | Hugging Face, vLLM |
| Qwen3.5-4B (base, sin abliterar) | BF16 | 262.144 configurados (segun ficha del proyecto) | Rechazo duro 74,3-77,7 %; IFEval 88,0 % | Apache-2.0 | Hugging Face |

Frente al BF16 del mismo proyecto, la version AWQ ocupa un 59,8 % del tamano pero introduce una divergencia KL de 0,0333 y baja la aceptacion de MTP de 85,6 % a 80,7 %. Frente al FP8, es mas pequena (5,59 GB frente a 6,8 GB) pero con mayor deriva numerica (KL 0,0333 frente a 0,0025).

## Limitaciones y advertencias

- El abliteration elimina el comportamiento de rechazo, pero no las capacidades de riesgo: el modelo puede producir contenido que otros modelos rechazarian. El propio autor pide responsabilidad en el despliegue.
- Sesgos conocidos: no se publican analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: propio de un modelo de 4B; el autor no publica metricas de veracidad especificas para la version AWQ (solo se menciona TruthfulQA en la descripcion del BF16).
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta evaluado.
- Contexto: aunque la configuracion es de 262.144 tokens, la verificacion en servicio se hizo a 20.480 tokens; usar ventanas mayores es experimental.
- La cuantizacion AWQ introduce deriva numerica (KL 0,0333, coincidencia del token mas probable del 93,1 %); para tareas sensibles a la precision conviene comparar con FP8 o BF16.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de moderacion de rechazos hace que la responsabilidad legal y de contenido recaiga en el operador.
- Runtime: solo verificado con vLLM 0.35.0 en CUDA; no hay verificacion en TensorRT-LLM ni en llama.cpp para este repo AWQ concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Checkpoint BF16 de referencia: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor en Hugging Face: https://huggingface.co/abliterant
- Catalogo de formatos del proyecto: https://abliterant.ai/models
- Sitio del proyecto: https://abliterant.ai/
- Licencia: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ/blob/main/LICENSE
