# maternion/LFM3-1.7B-NVFP4-GGUF

## Resumen

LFM3-1.7B-NVFP4-GGUF es una conversión no oficial del checkpoint NVFP4 de LiquidAI (LiquidAI/LFM3-1.7B-NVFP4) al formato GGUF para su uso con llama.cpp. El modelo base pertenece a la familia LFM3 de Liquid AI, una tercera generación de modelos de lenguaje de aproximadamente 1.728 millones de parámetros totales, publicada originalmente en formato NVFP4 (4 bits con escalas por bloque). Esta conversión, realizada por el usuario maternion, preserva los pesos NVFP4 sin dequantizar las proyecciones FFN, mientras que atención, convoluciones, embeddings y `lm_head` permanecen en BF16 tal como los publicó LiquidAI.

El interés de esta ficha radica en que permite ejecutar el modelo cuantizado en llama.cpp sin pérdida adicional por re-cuantización: no hay imatrix ni pérdida extra, y el archivo final ronda los 7,9 bits por peso en promedio (1,71 GiB). Es una opción útil para desarrolladores que quieran probar LFM3 en hardware de consumo o en backends CPU/CUDA/ROCm/Metal con un binario reciente de llama.cpp.

La relevancia actual es doble: por un lado, muestra el soporte emergente de NVFP4 como tipo de almacenamiento en el ecosistema GGUF (requiere build b12818 o superior); por otro, permite evaluar el modelo LFM3 de 1.7B en local sin necesidad de GPUs de datacenter. La licencia del modelo base es LFM1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card de la conversion no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 4096`, pero no confirma el maximo del modelo) |
| Tipos de cuantizacion | NVFP4 en proyecciones FFN (gate/up/down, 4,5 bpw en super-bloques de 64 pesos); BF16 en atencion, convoluciones, embeddings y `lm_head`; F32 en escalas y normas. Promedio ~7,9 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | GGUF (1 archivo, 431 tensores, 1,71 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-1.7B (si es transformer denso, híbrido con SSM o convolucional). Lo que sí se documenta es el esquema de cuantizacion: el checkpoint original de LiquidAI usa ModelOpt NVFP4 con tensores `weight`, `weight_scale`, `weight_scale_2` e `input_scale`. Solo las proyecciones FFN (gate/up/down) llevan `weight_scale` y por tanto se empaquetan en NVFP4; atención, convoluciones, embeddings y `lm_head` quedan en BF16. El `hf_quant_config.json` confirma `quant_algo: NVFP4`, `group_size: 16`, con atención, conv, embeddings y `lm_head` en la lista de exclusión.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` sin parchear el conversor, ya que los checkpoints NVFP4 puros omiten la dequantizacion y `modify_tensors` de LFM3 es pass-through para pesos de texto. No se aplicó re-cuantizacion, imatrix ni pérdida adicional. El resultado son 72 tensores NVFP4, 277 tensores F32 (escalas `.scale`, `.input_scale` y normas) y 82 tensores BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modelo solo texto: la model card indica explicitamente "Everything here is text only".
- Compatible con endpoints (tag `endpoints_compatible` en Hugging Face).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni multilingüismo.
- El tamaño (1.7B) sugiere un uso orientado a tareas ligeras de generacion y conversacion, pero no se aportan detalles adicionales sobre capacidades especificas.

## Casos de uso

- Prototipado local de chatbots: el modelo cabe en 1,71 GiB y puede ejecutarse con llama.cpp en CPU o GPU de consumo, lo que permite montar un asistente conversacional basico sin infraestructura cloud.
- Evaluacion de LFM3 en hardware modesto: util para investigadores que quieran medir el comportamiento de la familia LFM3 sin descargar el checkpoint BF16 completo ni montar un stack de inferencia pesado.
- Pruebas de cuantizacion NVFP4 en llama.cpp: sirve como caso de referencia para validar el soporte de super-bloques NVFP4 con escalas externas en builds recientes (b12818+).
- Generacion de texto en pipelines offline: al ser un GGUF con backend CPU, encaja en entornos sin GPU para tareas de generacion por lotes de baja exigencia.
- Integracion en aplicaciones de escritorio o edge: el tamaño reducido y la licencia LFM1.0 permiten evaluar su inclusion en herramientas locales, siempre revisando las condiciones de uso comercial.
- Benchmarking comparativo de conversiones GGUF: permite comparar el rendimiento (t/s) de un GGUF NVFP4 preservado frente a cuantizaciones tradicionales Q4_K_M o Q8_0 del mismo modelo base.
- Educacion y demostraciones: por su tamaño, es adecuado para talleres o tutoriales sobre llama.cpp, conversion HF→GGUF y cuantizacion de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una medicion de throughput en ROCm (AMD Radeon RX 9060 XT) con `-dev ROCm0 -ngl 99 -c 2048`: 11,3 t/s en prompt y 99,1 t/s en generacion. No se aportan datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 1,71 GiB; con overhead de contexto y buffers de llama.cpp, cabe holgadamente en GPUs con 4 GB o mas. En CPU requiere ~2 GB de RAM adicionales al modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) o AMD con ROCm (probado en RX 9060 XT). Tambien funciona en Apple Silicon via Metal.
- Cabe en GPU de consumo: si, sin problema, dado el tamaño del archivo.
- Opciones de despliegue: llama.cpp (unica via documentada; requiere build b12818 o superior, commit `a38695013`). Backends soportados: CPU, CUDA/HIP (ROCm) y Metal. No se mencionan vLLM, TGI ni Ollama para este archivo.
- Latencia y throughput: medido en ROCm con RX 9060 XT, `-ngl 99 -c 2048`: 11,3 t/s prompt, 99,1 t/s generacion. No hay datos para otras GPUs.
- Nota critica: `llama-quantize` no puede re-cuantizar este archivo porque los tensores NVFP4 son un tipo de almacenamiento con escalas externas.

## Comparativa con modelos similares

No se dispone de informacion suficiente en la model card para comparar con alternativas concretas (no se indican resultados de benchmarks ni modelos de referencia). Se puede senalar, a nivel estructural, que existen otras conversiones GGUF del mismo modelo base LFM3-1.7B en cuantizaciones tradicionales (Q4_K_M, Q8_0), pero no se aportan datos comparativos de rendimiento ni calidad en la informacion proporcionada.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| maternion/LFM3-1.7B-NVFP4-GGUF | 1,728 M | no disponible | NVFP4 + BF16 (~7,9 bpw) | LFM1.0 | GGUF |
| Otras conversiones GGUF de LFM3-1.7B | 1,728 M | no disponible | Q4_K_M / Q8_0 (no confirmado) | LFM1.0 | GGUF |
| Modelo base LiquidAI/LFM3-1.7B-NVFP4 | 1,728 M | no disponible | NVFP4 (ModelOpt) | LFM1.0 | safetensors |

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por LiquidAI; el autor lo indica explicitamente.
- Requiere llama.cpp build b12818 o superior (commit `a38695013`, PR #28898). Builds anteriores rechazan los tipos o cargan sin las escalas, produciendo resultados incorrectos.
- `llama-quantize` no puede re-cuantizar el archivo; no es posible generar variantes Q4_K_M u otras a partir de este GGUF.
- Solo texto: no soporta vision, audio ni otras modalidades.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia LFM1.0: es necesario revisar las condiciones antes de uso comercial; la licencia se hereda del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Contexto maximo no confirmado: el ejemplo usa 4096 tokens, pero no se garantiza que sea el limite del modelo.
- El rendimiento medido (99,1 t/s generacion) corresponde a una GPU concreta (RX 9060 XT con ROCm); no es extrapolable a otros backends.
- El tag `region:us` y la ausencia de datos de entrenamiento impiden evaluar procedencia y composicion del dataset.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/maternion/LFM3-1.7B-NVFP4-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit con soporte NVFP4: https://github.com/ggml-org/llama.cpp/commit/a38695013
- PR de soporte de escalas fp8/nvfp4: https://github.com/ggml-org/llama.cpp/pull/28898
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
