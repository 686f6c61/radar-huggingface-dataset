# Gabt123/Huihui-Inkling-2-Mini-abliterated-NInfer-V3

## Resumen

Huihui-Inkling-2-Mini-abliterated-NInfer-V3 es un artefacto de inferencia empaquetado en formato nativo NInfer v3 (`.ninfer`) a partir de los pesos de `huihui-ai/Huihui-Inkling-2-Mini-abliterated`, que a su vez es una version "abliterated" (con las capas de rechazo eliminadas) del modelo `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario Gabt123 en Hugging Face y su proposito es ofrecer una conversion optimizada para GPUs Blackwell (SM120) con runtime NInfer v3 y CUDA 13, preservando las codificaciones nativas de los expertos enrutados (NVFP4 en capas 0-19, MXFP8 en capas 20-23) sin recuantizacion.

El modelo base es un transformer de tipo mezcla de expertos (MoE) multimodal, capaz de procesar texto e imagen (pipeline `image-text-to-text`), con una longitud de contexto nativa de 1.048.576 tokens y una cabeza de decodificacion especulativa DSpark de 3 capas con `block_size=8`. La relevancia actual radica en que demuestra un flujo de empaquetado de pesos para hardware Blackwell, con soporte de KV cache en FP8 y ventanas deslizantes, pensado para despliegue local en tarjetas de 32 GiB como la RTX 5090.

La version abliterated elimina los mecanismos de rechazo en las capas 8-12 (indices 0-based), sin tocar la parte de expertos, segun la model card original de Huihui. Esto la orienta a investigacion local, red-teaming, analisis de seguridad y flujos agenticos controlados por el usuario, no a despliegues directos con usuarios finales sin salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con cabeza de decodificacion especulativa DSpark (RNN de Markov recurrente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 524.288 tokens practicos en GPU de 32 GiB con KV FP8 + SWA FP8 |
| Tipos de cuantizacion | NVFP4_MUL (capas 0-19), MXFP8 (capas 20-23) en expertos enrutados; KV cache BF16/FP8; variantes A16Only y W4A4 (AllowA4) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 `.ninfer` (artefacto unico de 18,89 GiB); metadatos fuente en safetensors/JSON |
| Tamano del repositorio | 40,6 GB |
| Hash SHA-256 del artefacto | `ce20d00d29f5a5a73ac2ee139add93e8324ab52fbbdc2335c485f63cd359142c` |
| Runtime | NInfer v3 sobre SM120 (Blackwell), CUDA 13 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) multimodal que combina procesamiento de texto e imagen. Segun la model card, los expertos enrutados conservan sus codificaciones nativas del checkpoint original: NVFP4_MUL en las capas 0-19 y MXFP8 en las capas 20-23, importadas sin recuantizacion. Incorpora ademas una cabeza DSpark de 3 capas (archivo `mtp.safetensors`, `block_size=8`, RNN de Markov recurrente) cuya proyeccion de unembed se pliega offline en FP64, lo que permite decodificacion especulativa con hasta 7 tokens de borrador (`--draft-tokens 7`).

La conversion se realizo con la receta `inkling2` de NInfer, con `--components text,vision,dspark`, en 39,1 segundos y generando 892 objetos en un unico artefacto. La variante por defecto es A16Only, que no incorpora la calibracion W4A4 de activaciones del artefacto oficial; la rama AllowA4 ofrece la version calibrada W4A4 con calibracion oficial transferida (experimental). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con presupuesto de activaciones de vision separado (aproximadamente 1 GiB por defecto).
- Decodificacion especulativa mediante cabeza DSpark, con propuesta de hasta 7 tokens por paso (`--spec dspark --draft-tokens 7 --proposal-head full`).
- Soporte de KV cache en FP8 para atencion completa y ventana deslizante (SWA), lo que permite contextos largos en GPUs de 32 GiB.
- Capacidades multilingues limitadas al ingles segun el campo `language` del modelo.
- Orientacion a flujos agenticos y de investigacion controlados por el usuario, sin salvaguardas de rechazo en las capas abliteradas (8-12).
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling ni modo thinking con etiquetas think.

## Casos de uso

- Red-teaming y analisis de seguridad: el modelo, al tener eliminados los mecanismos de rechazo en las capas 8-12, sirve para probar la robustez de filtros y salvaguardas en pipelines propios, comparando respuestas frente a la version no abliterated.
- Investigacion sobre abliteration: permite estudiar el efecto de eliminar direcciones de rechazo en un subconjunto de capas sin tocar los expertos, evaluando cambios en comportamiento y calidad.
- Procesamiento de documentos largos con imagen: con contexto de hasta 524.288 tokens en una RTX 5090, se puede ingerir documentacion extensa junto con capturas o diagramas para extraccion y resumen.
- Analisis forense de conversaciones: el contexto largo y el soporte multimodal permiten revisar hilos completos con adjuntos de imagen en tareas de auditoria interna.
- Generacion de ficcion y narrativa extendida: el contexto nativo de mas de un millon de tokens facilita mantener coherencia en novelas o guiones largos, aunque el idioma soportado es solo ingles.
- Despliegue local en estacion de trabajo Blackwell: con el runtime NInfer v3 y un artefacto de 18,89 GiB, se puede servir el modelo en una RTX 5090 o RTX PRO 4500 para experimentacion sin dependencia de la nube.
- Evaluacion de cuantizacion NVFP4/MXFP8: util para medir el impacto de las codificaciones nativas de expertos y de la calibracion A16Only frente a W4A4 en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun benchmark para esta conversion; solo se valida que el artefacto carga en NInfer y sirve peticiones cortas y de contexto largo sin errores de API ni de tokenizer.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 18,89 GiB; con KV cache FP8 y vision habilitada se recomienda una GPU de 32 GiB para contexto largo (hasta 524.288 tokens).
- GPUs recomendadas: RTX 5090 y RTX PRO 4500 (32 GiB, SM120 Blackwell) para el maximo contexto practico; se requiere SM120 y CUDA 13.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GiB) con `--max-context 524288 --kv-dtype fp8 --swa-kv-dtype fp8`; en GPUs de menor VRAM el contexto maximo sera menor y debe consultarse con `--context-capacity auto`.
- Opciones de despliegue: exclusivamente runtime NInfer v3 mediante `ninfer-serve`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Vision: consume un presupuesto de activaciones separado (aproximadamente 1 GiB por defecto), reduciendo la memoria disponible para KV/State.
- Latencia y throughput: no disponibles; la model card advierte que la variante A16Only puede ser mas lenta en runtime que el artefacto oficial calibrado W4A4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated-NInfer-V3 | no disponible | 1.048.576 nativo; 524.288 practico en 32 GiB | Apache-2.0 | `.ninfer`, NInfer v3, SM120 | Abliterated en capas 8-12; conversion A16Only |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated | no disponible | no disponible | Apache-2.0 | safetensors (checkpoint fuente) | Modelo base del artefacto, sin empaquetar para NInfer |
| thinkingmachines/Inkling-2-Mini | no disponible | 1.048.576 (segun config del artefacto) | Apache-2.0 | safetensors | Modelo original sin abliteration; referencia de calidad |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de salvaguardas: los pesos abliterated eliminan el rechazo en las capas 8-12, por lo que el modelo puede producir contenido que otros modelos rechazarian; no debe desplegarse a usuarios finales sin filtros propios.
- Sesgos conocidos: no documentados en la informacion disponible, pero al derivar de un modelo entrenado principalmente en ingles, es esperable un sesgo cultural y linguistico hacia ese idioma.
- Riesgo de alucinacion: no cuantificado; el modelo es generativo y no se han publicado evaluaciones de fidelidad.
- Limitacion de idioma: solo se declara soporte de ingles (`language: en`), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.
- Compatibilidad de hardware: requiere GPU SM120 (Blackwell) y CUDA 13; no funciona en arquitecturas anteriores con este runtime.
- Limitacion de KV cache: NInfer no soporta KV de atencion completa en `k8v4` ni `nvfp4` para Inkling2; solo BF16 y FP8.
- Variante A16Only: sin calibracion W4A4 oficial, puede ser mas lenta que el artefacto calibrado; la rama AllowA4 es experimental.
- Idiomas y tokenizer: el tokenizer y la plantilla de chat estan embebidos, pero no se documenta validacion en idiomas distintos del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabt123/Huihui-Inkling-2-Mini-abliterated-NInfer-V3
- Modelo base (Huihui): https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Rama A16Only: https://huggingface.co/Gabt123/Huihui-Inkling-2-Mini-abliterated-NInfer-V3/tree/A16Only
- Rama AllowA4: https://huggingface.co/Gabt123/Huihui-Inkling-2-Mini-abliterated-NInfer-V3/tree/AllowA4
