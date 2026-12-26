# litert-community/Qwen3.5-4B

## Resumen

Qwen3.5-4B en formato LiteRT-LM es la conversion del modelo base Qwen/Qwen3.5-4B de Alibaba al runtime on-device de Google (LiteRT, anteriormente TensorFlow Lite), empaquetado en archivos `.litertlm` para inferencia en dispositivos edge como telefonos Android. El modelo emplea una arquitectura hibrida que intercala bloques GatedDeltaNet (atencion lineal con regla delta controlada) con bloques de atencion completa: en concreto, 24 capas de atencion lineal y 8 capas de atencion completa. Esta combinacion mantiene un estado recurrente de tamano constante en las capas lineales, de modo que el consumo de memoria crece muy poco con la longitud de contexto; solo las 8 capas de atencion completa conservan cache KV, con un presupuesto de 4096 tokens.

El paquete es solo el decodificador de texto: la torre de vision y las cabezas MTP del checkpoint original se han eliminado, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`. La relevancia actual reside en que permite ejecutar un modelo de 4B parametros en telefonos de 8 GB de RAM mediante cuantizacion mixta int4/int8, con variantes especificas para CPU y para delegacion GPU en distintas versiones de LiteRT-LM (0.15 a 0.20).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas GatedDeltaNet (atencion lineal) + 8 capas de atencion completa |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las capas de atencion completa |
| Tipos de cuantizacion | int4 blockwise-32, int8 dinamico, mixta int4/int8, fp16 en activaciones GPU |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B de Alibaba utiliza una arquitectura hibrida que combina bloques GatedDeltaNet, basados en la regla delta controlada como atencion lineal, con un numero reducido de bloques de atencion completa. En esta conversion, las 24 capas lineales mantienen un estado recurrente y de convolucion de tamano constante por capa en lugar de una cache KV creciente, mientras que las 8 capas de atencion completa gestionan una cache KV con presupuesto de 4096 tokens. El resultado es un consumo de memoria casi plano respecto a la longitud de contexto.

La conversion a LiteRT-LM se realizo mediante `litert-torch` (anteriormente `ai-edge-torch`), con un kernel gated-delta de rango ≤4 delegable a GPU y dos correcciones especificas para el tamano 4B documentadas en las notas de conversion. Las variantes `_v0190` y `_v0200` provienen de exportaciones del propio grafo Qwen3.5 de litert-torch. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El checkpoint upstream es multimodal, pero este paquete elimina la torre de vision y las cabezas MTP.

## Capacidades

- Generacion de texto en modo decodificador puro (sin vision ni audio).
- Razonamiento con modo thinking: la plantilla de chat incluye un interruptor de thinking, canal de razonamiento y la marca `supports_thinking` (etiquetas think).
- Atencion lineal hibrida que permite contexto de 4096 tokens con memoria casi constante.
- Ejecucion on-device en Android mediante LiteRT-LM, con delegacion a CPU o GPU.
- Compatibilidad con el formato de content-parts de la plantilla de chat desde la version 0.18.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional en telefono Android de 8 GB: usar `Qwen3.5-4B_mixed_int4.litertlm` en CPU para conversaciones multi-turno con hasta 4096 tokens de contexto, aprovechando que las capas lineales no incrementan la cache KV.
- Generacion de texto offline en dispositivos edge: desplegar `Qwen3.5-4B_int8.litertlm` en CPU para tareas de resumen y redaccion sin conexion, con un peso de 4,42 GB.
- Razonamiento con modo thinking en movil: activar el interruptor de thinking de la plantilla de chat para tareas de matematicas o logica que requieran cadena de razonamiento, aceptando el coste adicional de tokens.
- Aceleracion GPU en Android con LiteRT-LM 0.20.0: usar `Qwen3.5-4B_mixed_int4_fp16_gpu_composite_v0200.litertlm` (2,40 GB) para inferencia delegada a GPU con activaciones fp16.
- Integracion en aplicaciones Android via `com.google.ai.edge.litert:litert`: empaquetar el archivo `.litertlm` como recurso de la app para funciones de generacion de texto locales.
- Prototipado de modelos hibridos en edge: emplear la variante `_v0190` o `_v0200` para evaluar el rendimiento de GatedDeltaNet con delegacion GPU frente a la ruta CPU int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones cualitativas: en una Galaxy S26 con LiteRT 2.2.0 y Android 16, una conversion con `litert_torch.convert` coincide con el original con un error de 4e-7; y en la variante `Qwen3.5-4B_int8.litertlm` ejecutada en GPU, la respuesta a 36 × 25 repite dos lineas tras la respuesta cuando supera los 400 tokens.

## Requisitos de hardware

- Telefono con 8 GB de memoria: `Qwen3.5-4B_mixed_int4.litertlm` (2,75 GB) en CPU.
- CPU: `Qwen3.5-4B_int8.litertlm` (4,42 GB), recomendado para CPU.
- GPU con LiteRT-LM 0.20.0 o superior: `Qwen3.5-4B_mixed_int4_fp16_gpu_composite_v0200.litertlm` (2,40 GB) o `Qwen3.5-4B_mixed_int4_gpu_composite_v0200.litertlm` (2,70 GB).
- GPU con LiteRT-LM 0.19.x: `Qwen3.5-4B_mixed_int4_gpu_composite_v0190.litertlm` (2,71 GB).
- GPU con LiteRT-LM 0.15.0 a 0.18.x: `Qwen3.5-4B_mixed_int4.litertlm`.
- Despliegue: runtime LiteRT-LM (version 0.15 o superior para archivos sin version en el nombre); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (LiteRT-LM) | 4B | 4096 (KV) | litertlm | apache-2.0 | Hugging Face, litert-community |
| Qwen3.5-0.8B (LiteRT-LM) | 0.8B | no disponible | litertlm | no disponible | Hugging Face, litert-community |
| Qwen/Qwen3.5-4B (upstream) | 4B | no disponible | safetensors (multimodal) | no disponible | Hugging Face, Qwen |

El modelo de 0.8B comparte la misma ruta de conversion y el kernel gated-delta delegable a GPU, pero con menor tamano. El checkpoint upstream incluye torre de vision y cabezas MTP que esta conversion descarta.

## Limitaciones y advertencias

- Solo decodificador de texto: sin capacidad de vision ni audio.
- Presupuesto KV limitado a 4096 tokens en las 8 capas de atencion completa.
- En GPU, `Qwen3.5-4B_int8.litertlm` repite dos lineas tras la respuesta a 36 × 25 cuando supera los 400 tokens; se recomienda usar las variantes `_gpu_composite`.
- `Qwen3.5-4B_int8_gpu_composite_v0190.litertlm` no se probo en Galaxy S26 y presenta el mismo problema de repeticion en GPU.
- Los archivos sin version en el nombre requieren LiteRT-LM 0.15 o superior; las variantes `_v0190` y `_v0200` dependen de la version exacta del runtime.
- Licencia apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversion 0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medicion de coincidencia en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
