# litert-community/LFM2.5-1.2B-Base

## Resumen

LFM2.5-1.2B-Base es un modelo de lenguaje base de 1,17 mil millones de parametros desarrollado por Liquid AI, empaquetado por la comunidad `litert-community` en formato LiteRT-LM (`.litertlm`) para ejecucion en dispositivo (on-device). El paquete permite inferencia en CPU portatil mediante XNNPACK y, de forma destacable, ejecucion completamente descargada en NPU sobre Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 (TPU), lo que lo convierte en una opcion relevante para despliegues en movil y edge sin depender de la nube.

La arquitectura es un hibrido `lfm2` de 16 capas: 10 convoluciones cortas con compuerta (width-3) y 6 capas de atencion global con grouped-query attention. Tiene tamano oculto de 2.048, tamano intermedio de 12.288 y vocabulario de 65.536 tokens. Su ventana de contexto es de solo 2.048 tokens, una limitacion importante frente a modelos contemporaneos.

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo de ~1.200 millones de parametros con cuantizacion int8 en aceleradores NPU/TPU de telefonos de gama alta, con paridad numerica verificada frente a las salidas de referencia en PyTorch. Es un checkpoint base, no un asistente afinado para chat, orientado a continuacion de texto y como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `lfm2` (10 convoluciones cortas con compuerta width-3 + 6 capas de atencion global GQA) |
| Parametros totales | 1,17 mil millones (1.17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 por canal con activaciones fp32 (`dynamic_wi8_afp32` / `weight_only_wi8_afp32`); truncamiento `half` en la variante Tensor G6 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); tres variantes: CPU int8, Qualcomm SM8850, Google Tensor G6 |
| Tamano del repo | 4,9 GB |
| Capas | 16 (10 conv + 6 atencion) |
| Tamano oculto | 2.048 |
| Tamano intermedio | 12.288 |
| Vocabulario | 65.536 tokens |
| Tokens especiales | EOS = 7, BOS = 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `lfm2` de Liquid AI, un diseno hibrido que combina convoluciones cortas con compuerta (gated short convolutions, width-3) y capas de atencion global con grouped-query attention. Este esquema reduce el coste computacional y de memoria frente a un transformer de atencion completa, lo que facilita su despliegue en hardware de bajo consumo. Las 16 capas se reparten en 10 convolucionales y 6 de atencion, con un tamano oculto de 2.048 y una capa intermedia de 12.288.

Los paquetes NPU emplean pesos int8 por canal con reescalados fp16 de rango potencia de dos exactos (`lm_head * 8`, `w1`/`w3` del MLP `* 4`), normalizacion `PlainRMSNorm`, guardas de tokens validos en la prefill de convolucion corta derivadas de la mascara, y convoluciones de decodificacion con `tfl.sum(..., keepdim=True)`. El autor declara paridad numerica verificada frente a las salidas de referencia en PyTorch y CPU. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un checkpoint base, es de esperar que no incluya ajuste por preferencias, pero este extremo no se confirma en la model card.

## Capacidades

- Generacion de texto y continuacion de texto sin formato de chat (modelo base).
- Razonamiento y conocimiento general derivados del preentrenamiento (sin garantias de calidad conversacional).
- Capacidades multilingues: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Ejecucion on-device en CPU (XNNPACK) para Android arm64, Linux y macOS.
- Ejecucion acelerada en NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) con descarga del 100% en una sola particion.
- Ejecucion acelerada en TPU Google Tensor G6 con descarga del 100% en una sola particion.
- Soporte de sesiones con cache de KV y convolucion de 2.048 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Autocompletado y continuacion de texto en aplicaciones moviles: el modelo base puede generar continuaciones sobre prompts sin plantilla de chat, adecuado para teclados predictivos o asistentes de redaccion que funcionan sin conexion.
- Inferencia local en Android de gama alta: gracias al paquete NPU para Snapdragon SM8850, se puede integrar en apps que requieran baja latencia y privacidad de datos, sin enviar texto a servidores externos.
- Procesamiento en dispositivos con Google Tensor G6: la variante TPU permite ejecutar generacion de texto en el telefono con descarga completa del modelo en el acelerador, util para funciones de resumen o reescritura offline.
- Base para fine-tuning especifico de dominio: al ser un checkpoint base, sirve como punto de partida para adaptar el modelo a tareas concretas (clasificacion, extraccion, generacion especializada) con datasets propios.
- Prototipado en Linux y macOS: la variante CPU int8 permite probar el modelo en portatiles y estaciones de trabajo sin GPU, agilizando la validacion de pipelines antes de desplegar en movil.
- Generacion de texto multilingue en edge: con soporte para ocho idiomas, puede emplearse en aplicaciones de traduccion o generacion de contenido en dispositivos con recursos limitados.
- Investigacion en eficiencia de modelos: el empaquetado LiteRT-LM y la receta incluida (`recipe/`) permiten estudiar tecnicas de cuantizacion y descarga en NPU/TPU con paridad numerica verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,21 GB para la variante CPU int8; 1,35 GB para la variante Qualcomm SM8850; 2,32 GB para la variante Google Tensor G6 (tamanos de fichero).
- GPU recomendadas: no aplica; el paquete esta orientado a CPU y NPU/TPU, no a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, A100 ni H100 en este empaquetado.
- Aceleradores soportados: Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 (TPU); CPU XNNPACK en Android arm64, Linux y macOS.
- Opciones de despliegue: CLI `litert_lm_advanced_main` (build con Bazel), SDK Kotlin/C++ de LiteRT-LM, paquete Python `litert-lm`, y runtime NPU de Google via Maven (`com.google.ai.edge.litert:litert-npu-runtime-google-tensor`) con Play for On-Device AI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Base (este) | 1,17B | 2.048 | `.litertlm` (CPU, NPU Qualcomm, TPU Google) | lfm1.0 | Hibrido conv + atencion, orientado a edge |
| LiquidAI/LFM2.5-1.2B-Base (original) | 1,17B | 2.048 | safetensors (PyTorch) | lfm1.0 | Checkpoint fuente sin empaquetar para LiteRT |
| Alternativas de ~1B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base, no un asistente de chat: no incluye plantilla de instrucciones ni ajuste conversacional; requiere prompts de continuacion o fine-tuning para tareas de instruccion.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generar contenido sesgado o incorrecto, comun en modelos base preentrenados; no se documentan mitigaciones.
- No se documentan sesgos conocidos especificos en la informacion disponible.
- La licencia `lfm1.0` (etiquetada como `other`) puede imponer restricciones al uso comercial; es necesario revisar el fichero `LICENSE` antes de desplegar en produccion.
- El soporte de hardware esta restringido a plataformas concretas (Snapdragon SM8850, Tensor G6 y CPU XNNPACK); no hay paquetes para GPU de escritorio ni para otros aceleradores.
- La paridad numerica se declara verificada por el autor, pero no se aportan resultados de benchmarks de calidad.
- El modelo esta empaquetado por la comunidad `litert-community`, no por Liquid AI; la responsabilidad del empaquetado y de las recetas recae en dicha comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guia de aceleracion NPU de LiteRT: https://developers.google.com/edge/litert/next/npu
- Play for On-Device AI: https://developers.google.com/edge/litert/next/npu
- Licencia: fichero `LICENSE` en el repositorio de Hugging Face
