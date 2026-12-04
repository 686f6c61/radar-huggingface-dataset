# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer

## Resumen

Swift 1.5 Qwen3.8 27B Uncensored en formato NInfer NVFP4 es un artefacto de inferencia empaquetado en un unico fichero para el motor NInfer sobre GPUs Blackwell (sm_120a). Deriva del checkpoint BF16 ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP, un fine-tune de Qwen3.8 27B con la censura eliminada (abliterated) y vision integrada, y empaqueta en un solo contenedor los componentes de texto, vision, MTP (multi-token prediction) y DFlash2 (decodificacion especulativa).

El modelo resuelve el problema de desplegar un modelo de 27B multimodalen una GPU de consumo de 32 GB: los pesos residentes ocupan aproximadamente 18,1 GiB sin especulacion, 18,9 GiB con MTP y 20,5 GiB con DFlash2. La receta de cuantizacion combina NVFP4 calibrado en las 64 capas MLP con FP8 E4M3 en las proyecciones de atencion y GDN, y Q4/Q5/Q6/Q8 en cabezas auxiliares y componentes de especulacion.

Es relevante porque demuestra una cadena de conversion completa y verificada (pesos NVFP4 byte-identicos al export de ModelOpt, filas FP8 con error L2 relativo de aproximadamente 2,6 % frente a BF16) y porque integra decodificacion especulativa con dos drafters distintos, con aceleraciones medidas de 1,9x a 3,3x sobre la decodificacion plana. El modelo solo declara soporte de ingles y su licencia es la Swift Open License v1.0, con los terminos del modelo base Qwen3.8 aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y capas GDN (gated delta net), vision encoder, cabeza MTP y drafter DFlash2; fine-tune abliterated de Qwen3.8 27B |
| Parametros totales | 27B (denominacion del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la invocacion de ejemplo; validado con `--max-context 81920` en las pruebas de especulacion |
| Tipos de cuantizacion | NVFP4 (bloque 16, escalas E4M3 calibradas) en MLP; FP8 E4M3 row-scaled en atencion, GDN, embeddings y cabeza de salida; Q4 g64 en cabeza de propuesta; Q8 g32 en MTP y DFlash2; Q4/Q5/Q6 en vision; BF16 en normas y resto |
| Idiomas soportados | en (solo ingles declarado) |
| Licencia | swift-open-license-1.0 (other), con terminos del modelo base Qwen3.8 |
| Formato de pesos | NInfer (fichero unico `.ninfer`, 22.783.241.220 bytes); tambien disponibles safetensors, GGUF, NVFP4 para vLLM/SGLang y Basalt |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido de Qwen3.8 27B que combina capas de atencion con capas GDN (gated delta net), segun se deduce de la presencia de proyecciones GDN en el desglose de tensores. El modelo incorpora un encoder de vision, una cabeza MTP para prediccion multi-token y un drafter DFlash2 entrenado sobre el Qwen3.8 base (repositorio z-lab/Qwen3.8-27B-DFlash2). El fine-tune abliterated elimina los mecanismos de rechazo del modelo original.

La cuantizacion se realizo en dos fases: las 64 capas MLP usan codigos NVFP4 calibrados importados literalmente del export de ModelOpt 0.47.0rc0, con escalas de bloque E4M3 y escalas de entrada estaticas; las 208 proyecciones de atencion y GDN, los embeddings y la cabeza de salida se codifican en FP8 E4M3 con una escala BF16 por fila (`fp8_row_maxabs`) a partir del checkpoint BF16. La validacion reportada incluye comprobaciones de identidad byte a byte de los objetos NVFP4, reproduccion de filas BF16 con error E4M3 inherente (L2 relativo aproximado de 2,6 %) y renderizado byte-identico de la plantilla de chat respecto a la plantilla original de Swift. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; la plantilla admite `reasoning_effort` en medium y low, y `enable_thinking: false`; los valores high, minimal y max se rechazan con HTTP 400.
- Comprension de imagenes (pipeline image-text-to-text), validada mediante CLI y mediante `ninfer-serve --vision` con prompt-cache reutilizado entre turnos.
- Decodificacion especulativa con dos drafters: MTP con 3 tokens de borrador y DFlash2 con 7 tokens de borrador.
- Seguimiento de turnos de sistema intercalados en mitad de la conversacion (validado en las pruebas del motor).
- Generacion de codigo y conversacion, con las mejores tasas de aceptacion de DFlash2 en cargas de chat y codigo.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el artefacto cabe en una RTX 5090 de 32 GB con 18,1 a 20,5 GiB de pesos residentes, lo que permite servir un modelo de 27B multimodal en una estacion de trabajo sin hardware de centro de datos.
- Asistentes de chat multi-turno: la ventana de contexto de 32.768 tokens configurada en el ejemplo y la validacion con 81.920 tokens permiten mantener conversaciones largas con historial extenso y reutilizacion de cache de prompt.
- Analisis de imagenes en flujo conversacional: el soporte de vision integrado en el mismo fichero permite responder preguntas sobre imagenes dentro de una conversacion, con DFlash2 activo entre turnos.
- Servicio de inferencia de baja latencia: con DFlash2 y 7 tokens de borrador se obtiene de 2,0x a 3,3x la tasa de decodificacion plana, adecuado para aplicaciones interactivas donde la latencia percibida es critica.
- Generacion de codigo asistida: las cargas de codigo son donde DFlash2 rinde mejor, y la cabeza MTP con 3 borradores acepta entre el 55 % y el 71 % de los tokens propuestos.
- Investigacion sobre decodificacion especulativa: el artefacto incluye metricas de aceptacion y aceleracion para MTP y DFlash2 sobre cargas estandar de 512 tokens nuevos, util para comparar drafters sobre un mismo modelo objetivo.
- Escenarios que requieren respuestas sin rechazo: el fine-tune abliterated esta pensado para aplicaciones donde los filtros de rechazo del modelo base resultan un obstaculo, siempre dentro de los limites legales aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las metricas de decodificacion especulativa medidas en una RTX 5090 (WSL2, NInfer `9e163eee`, KV INT8, 512 tokens nuevos, `--max-context 81920`):

| Modo | Tokens de borrador | Tasa de aceptacion | Aceleracion frente a decodificacion plana |
|---|---|---|---|
| MTP | 3 | 55 % a 71 % | 1,9x a 2,2x |
| DFlash2 | 7 | 27 % a 55 % | 2,0x a 3,3x (mejor en chat y codigo) |

## Requisitos de hardware

- VRAM estimada: 18,1 GiB de pesos residentes sin especulacion, 18,9 GiB con MTP y 20,5 GiB con DFlash2, sobre una GPU de 32 GB.
- GPU compatibles: exclusivamente Blackwell (sm_120a) para este artefacto NInfer; las pruebas se realizaron en una RTX 5090. El formato NVFP4 equivalente esta pensado para vLLM y SGLang sobre GPUs Blackwell.
- GPU de consumo: si, cabe en una RTX 5090 de 32 GB; no se documenta compatibilidad con GPUs de generaciones anteriores en este formato.
- Opciones de despliegue: motor NInfer (`ninfer-serve` y CLI `ninfer`); para otros motores existen los formatos safetensors (transformers, vLLM), GGUF (llama.cpp), NVFP4 (vLLM, SGLang) y Basalt.
- Parametros de servicio: KV cache en INT8 (`--kv-dtype int8`), contexto maximo configurable (32.768 en el ejemplo, validado hasta 81.920), flags `--spec mtp --draft-tokens 3 --lm-head-draft` o `--spec dflash2 --draft-tokens 7 --lm-head-draft`.
- Throughput: no se publican valores absolutos de tokens por segundo; solo las aceleraciones relativas de la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8 27B Uncensored NInfer NVFP4 (este) | 27B | 32.768 configurado, validado hasta 81.920 | NInfer, fichero unico, solo Blackwell | swift-open-license-1.0 | Hugging Face, 897 descargas |
| Swift 1.5 Qwen3.8 27B Uncensored NVFP4 | 27B | no disponible | NVFP4 para vLLM y SGLang, Blackwell | swift-open-license-1.0 | Hugging Face |
| Swift 1.5 Qwen3.8 27B Uncensored Dynamic MTP GGUF | 27B | no disponible | GGUF para llama.cpp | swift-open-license-1.0 | Hugging Face |
| Qwen3.8 27B base (referencia del fine-tune) | 27B | no disponible | safetensors y derivados | terminos Qwen3.8 | Hugging Face (z-lab publica el drafter DFlash2 sobre el base) |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre si.

## Limitaciones y advertencias

- El artefacto esta atado al motor NInfer y a GPUs Blackwell (sm_120a); no es portable a otras arquitecturas sin reconvertir a otro formato.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- El fine-tune es abliterated y uncensored: elimina los rechazos del modelo base, lo que traslada al operador la responsabilidad sobre el contenido generado y su adecuacion legal.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se publican evaluaciones de fidelidad ni de tasas de alucinacion.
- La plantilla de chat rechaza `reasoning_effort` en high, minimal y max con HTTP 400; solo admite medium, low y desactivacion del thinking.
- La licencia swift-open-license-1.0 se etiqueta como "other" y remite a un enlace externo; ademas aplican los terminos del modelo base Qwen3.8, por lo que el uso comercial requiere revisar ambas licencias.
- El drafter DFlash2 fue entrenado sobre el Qwen3.8 base, no sobre este fine-tune; el autor indica que funciona tal cual, pero las tasas de aceptacion pueden variar en dominios alejados de chat y codigo.
- Las metricas de aceleracion se midieron en una unica GPU (RTX 5090 bajo WSL2) compartida con una sesion de escritorio, por lo que no son extrapolables a otros entornos.
- El repositorio tiene 897 descargas y 4 likes, un nivel de adopcion bajo que reduce la validacion comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Checkpoint base BF16: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Version NVFP4 para vLLM y SGLang: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Version GGUF para llama.cpp: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Version Basalt: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Licencia Swift Open License v1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
