# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt

## Resumen
Swift 1.5 Qwen3.8-27B Uncensored (pack Basalt NVFP4) es un modelo multimodal de generacion de texto e imagen-a-texto derivado de Qwen3.8-27B, una variante de la familia Qwen3 con 27 mil millones de parametros. El modelo ha sido sometido a un proceso de abliteration (abliterated) que elimina las capas de rechazo del modelo original, dando lugar a una version "uncensored" con menos restricciones en sus respuestas. Lo publica el usuario ajgazin en Hugging Face.

Este repositorio concreto no contiene los pesos en un formato convencional, sino un unico fichero `.basalt` de 23,7 GB empaquetado para el motor de inferencia Basalt 0.5.6. El pack integra la torre de vision, una capa MTP (multi-token prediction) y un drafter DFlash2 para decodificacion especulativa, disenado para ejecutarse de forma nativa en Windows o Linux sobre una unica GPU Blackwell de 32 GB. Es relevante para quienes quieran desplegar un modelo de 27B multimodal con contexto largo (hasta 81.920 tokens) en hardware consumer de gama alta, aunque su licencia y su naturaleza "uncensored" limitan su uso en entornos productivos regulados.

La relevancia practica del pack radica en la combinacion de cuantizacion NVFP4/FP8, decodificacion especulativa integrada y un unico fichero autocontenido, lo que simplifica el despliegue frente a los formatos safetensors o GGUF tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con capa MTP y drafter DFlash2; derivado de Qwen3.8-27B |
| Parametros totales | 27B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 81.920 tokens (configurado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | NVFP4 (MLP y head), FP8 E4M3 (proyecciones de atencion), BF16 (embeddings y pesos 2-D), F32 (norms, biases, scales), Q8_0 (proyecciones MTP y DFlash2) |
| Idiomas soportados | en (ingles) |
| Licencia | Swift Open License 1.0 (modelo base Qwen3.8-27B y drafter DFlash2 bajo Apache 2.0) |
| Formato de pesos | `.basalt` (fichero unico, 23.749.973.375 bytes); tambien existen safetensors, GGUF, NVFP4 y NInfer en repos separados |

## Arquitectura y entrenamiento
El modelo se basa en Qwen3.8-27B, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). El pack Basalt incluye explicitamente la torre de vision (`qwen3vl_merger`), una capa MTP (multi-token prediction) y un drafter DFlash2 entrenado sobre el modelo base Qwen3.8, que habilita decodificacion especulativa. La capa MTP y el drafter permiten predecir varios tokens por paso, acelerando la generacion sin cambiar la salida greedy (segun las comprobaciones del autor, la respuesta greedy con y sin drafting es identica: 189 tokens).

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El proceso de abliteration se aplico para eliminar el comportamiento de rechazo, pero no se documentan los metodos concretos ni los datos usados en ese ajuste. La cuantizacion se realizo con ModelOpt (NVFP4) y un conversor propio de Basalt, con escalas por bloque para NVFP4 y una escala por tensor para FP8 E4M3.

## Capacidades
- Generacion de texto y razonamiento general en ingles.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision incluida.
- Decodificacion especulativa con drafter DFlash2 (activa por defecto, desactivable con `--spec 0`).
- Prediccion multi-token (MTP) integrada como capa adicional.
- Respuestas sin capas de rechazo (uncensored/abliterated).
- Servicio compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages en `/v1`.
- Soporte de contexto largo (hasta 81.920 tokens) con KV cache en int8.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso
- Despliegue local multimodal en una unica GPU Blackwell de 32 GB: el pack `.basalt` permite servir el modelo con vision y contexto largo sin infraestructura multi-GPU, arrancando con `basalt serve`.
- Asistencia sobre documentos e imagenes: al combinar vision y 81.920 tokens de contexto, puede procesar capturas, diagramas o paginas escaneadas junto a texto extenso en una sola llamada.
- Generacion de texto en ingles con baja latencia: la decodificacion especulativa DFlash2 reduce el coste por token en comparacion con generacion autoregresiva estandar, adecuada para chat interactivo.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base.
- Prototipado de agentes conversacionales multi-turno: la ventana de contexto y la API compatible con OpenAI facilitan integrarlo en frameworks existentes mediante `http://localhost:8080/v1`.
- Evaluacion de cuantizacion NVFP4/FP8 en produccion: el pack permite medir calidad y rendimiento de pesos de 4 y 8 bits en hardware Blackwell frente a los formatos safetensors o GGUF.
- Pruebas de pipelines de inferencia en Windows nativo: el motor Basalt corre en Windows 11 y Linux, lo que facilita entornos de desarrollo no basados en Linux.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta comprobaciones funcionales: coincidencia de hashes de seccion, salida greedy identica con y sin drafting (189 tokens) y descripcion correcta de una imagen con `--vision dynamic`. No se ha medido KLD para este pack.

## Requisitos de hardware
- VRAM: 23,8 GiB para la tarjeta completa en plano; 26,1 GiB con el drafter, a 81.920 tokens de contexto y KV en int8, con unos 2,1 GiB de escritorio adicionales.
- GPU recomendada: una unica GPU Blackwell de 32 GB (probado en RTX 5090 bajo Windows 11).
- No cabe en GPUs consumer de 24 GB o menos en esta configuracion de contexto; requeriria reducir contexto o prescindir del drafter.
- Despliegue: motor Basalt 0.5.6 (commit `7e241125`) con `basalt serve`; existen formatos alternativos para vLLM y SGLang (NVFP4), llama.cpp (GGUF), transformers (safetensors) y NInfer.
- Latencia y throughput: no disponibles; solo se indica que el drafting DFlash2 esta activo por defecto y puede desactivarse con `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B Uncensored NVFP4 Basalt | 27B | 81.920 | Texto + vision | Swift Open License 1.0 | `.basalt` |
| Qwen3.8-27B (base) | 27B | no disponible | Texto + vision | Apache 2.0 | safetensors, GGUF, etc. |
| Swift-1.5-Qwen3.8-27B-Uncensored (safetensors) | 27B | no disponible | Texto + vision | Swift Open License 1.0 | safetensors |
| Swift-1.5-Qwen3.8-27B-Uncensored Dynamic MTP GGUF | 27B | no disponible | Texto + vision | Swift Open License 1.0 | GGUF |

La comparativa se limita a variantes del mismo modelo en distintos formatos, ya que no se dispone de datos de rendimiento frente a otras familias. El pack Basalt se distingue por integrar vision, MTP y drafter en un unico fichero y por su soporte nativo en Windows.

## Limitaciones y advertencias
- Modelo abliterated/uncensored: la eliminacion de capas de rechazo aumenta el riesgo de generar contenido inapropiado, ofensivo o danino; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por la falta de benchmarks publicados que permitan calibrar su calidad.
- La licencia Swift Open License 1.0 no es una licencia de codigo abierto estandar; es necesario revisar sus terminos para uso comercial. El modelo base y el drafter son Apache 2.0, pero el modelo derivado no.
- El pack esta ligado al motor Basalt y a hardware Blackwell; no es portable a otras GPUs sin usar los formatos alternativos.
- No se ha medido KLD, por lo que la perdida de calidad frente al modelo original en NVFP4/FP8 no esta cuantificada.
- El fichero debe pasarse por su ruta real, no mediante enlace simbolico, segun indica el autor.
- Fecha de creacion futura (2026-12-02) y solo 108 descargas y 1 like: ecosistema muy reducido, poca validacion externa.

## Enlaces
- Hugging Face (pack Basalt): https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Modelo base NVFP4: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Safetensors (transformers, vLLM): https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- GGUF (llama.cpp): https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- NInfer: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Swift Open License 1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
