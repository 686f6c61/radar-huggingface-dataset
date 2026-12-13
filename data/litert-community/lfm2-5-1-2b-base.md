# litert-community/LFM2.5-1.2B-Base

## Resumen

LFM2.5-1.2B-Base es un modelo de lenguaje base de 1,17 mil millones de parametros desarrollado por LiquidAI, empaquetado por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para ejecucion en dispositivos. El paquete permite inferencia portable en CPU mediante XNNPACK (Android arm64, Linux, macOS) y ejecucion con offload completo en NPU sobre Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 TPU.

La arquitectura es un hibrido de 16 capas que combina 10 convoluciones cortas con compuerta (gated short convolutions, ancho 3) y 6 capas de atencion global con grouped-query attention. Tiene un tamano oculto de 2.048, tamano intermedio de 12.288 y un vocabulario de 65.536 tokens, con una ventana de contexto de 2.048 tokens. Es un checkpoint preentrenado, no ajustado para instrucciones, orientado a continuacion de texto sin formato de chat.

El interes de esta publicacion reside en el despliegue edge: ofrece variantes precompiladas con cuantizacion int8 por canal y paridad numerica verificada frente a PyTorch, lo que permite ejecutar un modelo de 1,2B en telefonos de gama alta sin conexion a la nube. El modelo base subyacente es `LiquidAI/LFM2.5-1.2B-Base` (revision `7453bca9`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` hibrida: 10 capas de convolucion corta con compuerta (ancho 3) + 6 capas de atencion global con GQA |
| Parametros totales | 1,17 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 por canal con activaciones fp32 (`weight_only_wi8_afp32` / `dynamic_wi8_afp32`); variante Tensor G6 con truncacion `half` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); no se distribuyen safetensors ni GGUF en este repositorio |
| Capas | 16 (10 conv + 6 atencion) |
| Tamano oculto | 2.048 |
| Tamano intermedio | 12.288 |
| Vocabulario | 65.536 tokens |
| Tokens especiales | BOS `1`, EOS `7` |
| Tamano del repo | 4,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo `lfm2` que sustituye la mayoria de capas de atencion por convoluciones cortas con compuerta (ancho de kernel 3) y conserva solo 6 capas de atencion global con grouped-query attention. Esta combinacion reduce el coste computacional y de memoria del cache KV frente a un transformer denso de tamano equivalente, lo que facilita su despliegue en hardware de baja potencia. La ventana de contexto es de 2.048 tokens, con cache KV y de convolucion de 2.048 entradas.

Los empaquetados NPU emplean pesos int8 por canal con reescalados fp16 de potencia de dos exacta (`lm_head * 8`, MLP `w1`/`w3 * 4`), `PlainRMSNorm`, guardas de tokens validos derivadas de mascara para la prefill de convolucion corta y convoluciones de decodificacion con `tfl.sum(..., keepdim=True)` de taps apilados. La model card indica paridad numerica verificada frente a salidas de referencia de PyTorch y CPU.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para el checkpoint base. La model card advierte explicitamente que es un modelo preentrenado, no un asistente ajustado para chat.

## Capacidades

- Generacion y continuacion de texto sin formato de chat (requiere `--use_session=true --async=false` para evitar el envoltorio de plantilla Jinja).
- Modelo base preentrenado: adecuado para fine-tuning posterior, no para conversacion directa sin ajuste.
- Soporte multilingue declarado en 8 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Inferencia en dispositivo con backend CPU (XNNPACK) portable en Android arm64, Linux y macOS.
- Ejecucion con offload completo en NPU: 100,0 % de offload en una sola particion HTP en Snapdragon SM8850 y 100,0 % en TPU en Google Tensor G6.
- Buckets de prefill optimizados (`1024, 256, 64, 16, 4, 1`) para distintos tamanos de prompt.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Continuacion de texto en aplicaciones moviles offline: el paquete int8 de 1,21 GB se ejecuta en CPU arm64 con XNNPACK, permitiendo autocompletado y generacion de texto sin conexion en Android, Linux o macOS.
- Fine-tuning para dominios verticales: al ser un checkpoint base, sirve como punto de partida para ajustar tareas especificas (clasificacion, extraccion, redaccion) antes de reempaquetar a LiteRT-LM.
- Procesamiento de lenguaje natural en el dispositivo con privacidad: la inferencia local evita enviar texto del usuario a servidores, util para aplicaciones sensibles como notas o correo.
- Despliegue en telefonos de gama alta con NPU: la variante Qualcomm SM8850 permite ejecutar el modelo con offload completo en Hexagon HTP, reduciendo consumo energetico frente a CPU en asistentes de teclado o correctores.
- Integracion en apps Android con Google Tensor G6: la variante TPU se integra mediante el SDK Kotlin/C++ de LiteRT-LM y la distribucion via Play for On-Device AI para funciones de generacion de texto en dispositivo.
- Generacion de texto multilingue en edge: con soporte declarado de 8 idiomas, puede emplearse en traduccion asistida o resumen local en aplicaciones de mensajeria.
- Prototipado de pipelines edge: los buckets de prefill y la API Python de `litert-lm` permiten validar latencia y calidad antes de pasar a produccion en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,21 GB para la variante CPU int8 (`LFM2.5-1.2B-Base_int8_ekv2048.litertlm`, 1.214.513.152 B), 1,35 GB para la variante Qualcomm SM8850 y 2,32 GB para la variante Google Tensor G6.
- CPU: ejecucion portable en Android arm64, Linux y macOS mediante XNNPACK; la model card usa `--num_cpu_threads=4` en el ejemplo de CLI.
- NPU Qualcomm: Snapdragon SM8850 con Hexagon HTP v81, offload del 100,0 % en una sola particion, `vtcm_size=4`.
- NPU Google: Google Tensor G6 TPU (`SocModel.TENSOR_G6`), offload del 100,0 % en una sola particion.
- GPU de escritorio: no se documenta soporte CUDA en la informacion disponible; el formato `.litertlm` esta orientado a CPU y NPU movil.
- Opciones de despliegue: `litert-lm` (Python, macOS/Linux), CLI `litert_lm_advanced_main` (Android arm64), SDK Kotlin/C++ de LiteRT-LM con `Backend.NPU`, y runtime `com.google.ai.edge.litert:litert-npu-runtime-google-tensor`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Base (este) | 1,17B | 2.048 | `.litertlm` | lfm1.0 | Edge CPU/NPU, hibrido conv+atencion |
| LiquidAI/LFM2.5-1.2B-Base | 1,17B | 2.048 | pesos originales | lfm1.0 | Modelo base sin empaquetar |
| Alternativas de ~1B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un asistente de chat: sin ajuste de instrucciones puede producir continuaciones incoherentes ante prompts conversacionales.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generar contenido sesgado o incorrecto inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia `lfm1.0` es de tipo "other"; deben revisarse los terminos del archivo `LICENSE` antes de uso comercial.
- El formato `.litertlm` esta atado al runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- Las variantes NPU estan precompiladas para SoCs concretos (SM8850 y Tensor G6); no son portables a otros chips sin recompilacion.
- La variante Tensor G6 usa truncacion `half`, lo que puede introducir diferencias numericas frente a la referencia.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.
- El repositorio tiene pocas descargas (85) y 0 likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Releases de LiteRT: https://github.com/google-ai-edge/LiteRT
- Guia de aceleracion NPU de LiteRT: https://developers.google.com/edge/litert/next/npu
