# litert-community/Gemma3-1B-IT-Tensor-NPU

## Resumen

Gemma3-1B-IT-Tensor-NPU es un paquete de variantes cuantizadas y recompiladas (AOT) de `google/gemma-3-1b-it` para ejecutarse en la NPU Edge TPU de los SoC Google Tensor que equipan la familia Pixel. Lo mantiene la comunidad `litert-community` (concretamente @xThr45hx) y no es una publicación oficial de Google. El objetivo es llevar la inferencia de un modelo de 1B de parámetros completamente al acelerador NPU del móvil, evitando la CPU y el consumo asociado.

La distribución se realiza en ficheros `.litertlm` para el runtime LiteRT-LM, con pesos cuantizados en int4, activaciones en coma flotante de 16 bits y caché KV en int8 (esquema `w4a16_int8kv`). El contexto embebido es de 4096 tokens y existen compilaciones separadas para Tensor G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10) y G6 (Pixel 11).

Su relevancia actual radica en que demuestra inferencia de un LLM de 1B íntegramente en NPU de teléfono con una huella de entre 756 MB y 1,06 GB, y en que documenta de forma abierta la receta de cuantización (Hadamard por bloques, GPTQ con recorte OCTAV) que hizo viable int4 en Tensor G6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 3 (26 capas), derivado de google/gemma-3-1b-it |
| Parametros totales | ~1B (modelo base Gemma 3 1B-IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto embebido en KV) |
| Tipos de cuantizacion | int4 en pesos (w4), activaciones fp16, caché KV int8 (w4a16_int8kv) |
| Idiomas soportados | no disponible en la ficha del repo (heredados del modelo base) |
| Licencia | Gemma Terms of Use (acceso con gate en Hugging Face) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, compilación AOT para NPU) |
| Tamano del repo | 11,3 GB |
| Variantes | G6: 1,06 GB; G5: 1,04 GB; G4: 756 MB; G3: 756 MB |
| Libreria | litert-lm |
| Pipeline | text-generation (chat) |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del Gemma 3 1B-IT de Google, un transformer de 26 capas orientado a instrucciones y conversación. No se ha entrenado de nuevo: se parte de los pesos del modelo base y se aplica un pipeline de cuantización y reempaquetado para la NPU Edge TPU de Google Tensor.

La innovación técnica principal está en el proceso de cuantización: pesos int4 con cuantización por bloques mediante transformada de Hadamard, GPTQ con recorte de pesos (OCTAV clipping), activaciones en fp16 y caché KV en int8. Esta combinación es la que permitió que int4 funcione en Tensor G6, algo que una versión anterior de la ficha descartaba. Los ficheros se compilan ahead-of-time (AOT) por generación de chip: G3 y G4 comparten programa (solo difieren en el campo de tipo de dispositivo y su hash), mientras que G5 y G6 requieren compilaciones propias por usar optimizaciones de doble clúster ausentes en G4. Las compilaciones incluyen la marca de actualización rápida de caché KV, necesaria para evitar caídas de rendimiento (hasta 0,1 tok/s) con LiteRT-LM 0.20 y posteriores.

## Capacidades

- Generación de texto y conversación en formato chat (variante IT, instruction-tuned).
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 3 1B-IT.
- Ejecución de prefill y decode íntegramente en la NPU del SoC Tensor.
- Compatibilidad con LiteRT-LM y con Edge Gallery (versión 1.0.25 verificada).
- Contexto de 4096 tokens embebido en la caché KV.
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling, agentes, visión y modo thinking: no disponibles en esta variante (el modelo base Gemma 3 1B-IT es de texto).

## Casos de uso

- Asistentes conversacionales totalmente offline en Pixel: el modelo corre en la NPU con 4096 tokens de contexto, lo que permite mantener conversaciones multi-turno sin salida a red ni consumo de CPU apreciable.
- Funciones de sistema en el dispositivo (resumen de notificaciones, reescritura de texto, respuestas sugeridas): la huella de 756 MB en G3/G4 y ~1 GB en G5/G6 cabe en el almacenamiento del teléfono y se ejecuta en el acelerador dedicado.
- Integración en aplicaciones Android mediante LiteRT-LM: los bundles `.litertlm` se cargan directamente en el runtime, lo que simplifica el despliegue frente a empaquetar el modelo y compilarlo uno mismo.
- Experimentación e investigación en inferencia on-device: el repositorio publica la receta de cuantización (`RECIPE_W4A16_INT8KV.md`) y herramientas de parcheo de metadatos (`tools/litertlm_npu_meta.py`), útiles para reproducir el pipeline en otros modelos.
- Prototipado de agentes locales de bajo coste: con 1B de parámetros y ejecución en NPU, sirve para validar flujos de chat y automatización en móvil antes de escalar a modelos mayores.
- Evaluación comparativa de generaciones de Tensor: al existir builds para G3, G4, G5 y G6, permite medir tokens/s y coherencia entre generaciones de hardware con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento que aparecen en la ficha son cualitativos o de estado: los builds G6 y G4 están verificados en Pixel 11 Pro XL y Pixel 9 Pro XL respectivamente; el build G3 está confirmado en un Pixel 8a (prefill y decode en NPU, texto coherente, sin velocidad reportada); el build G5 no se ha ejecutado aún en un Pixel 10. Se menciona que versiones antiguas caían a 0,1 tok/s con LiteRT-LM 0.20, pero no se da la cifra de los ficheros nuevos.

## Requisitos de hardware

- Hardware objetivo: NPU Edge TPU de SoC Google Tensor G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10) y G6 (Pixel 11). No está pensado para GPU ni CPU de escritorio.
- Almacenamiento: 756 MB (G3/G4), 1,04 GB (G5), 1,06 GB (G6).
- Memoria: no se especifica el consumo de RAM; la caché KV es int8 con 4096 tokens.
- Despliegue: runtime LiteRT-LM (probado con 0.20.1 sobre adb en Pixel 8a) y Edge Gallery 1.0.25.
- Alternativa comunitaria: el runtime `pixel-tensor-npu` (backend NPU para llama.cpp y motores propios) que evita LiteRT; según su autor alcanza unos 31 tok/s con LFM2.5-8B a 128k de contexto en un Pixel 11 Pro XL, aunque esa cifra no corresponde a este modelo.
- Latencia y throughput de este modelo: no disponibles (pendientes de mediciones en G3 y G5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Estado |
|---|---|---|---|---|---|
| Gemma3-1B-IT-Tensor-NPU (este) | ~1B | 4096 | `.litertlm` AOT para NPU Tensor G3-G6 | Gemma | G3, G4 y G6 verificados; G5 sin probar |
| google/gemma-3-1b-it | ~1B | no disponible en esta ficha | safetensors (modelo base original) | Gemma | Oficial de Google |
| Ternary-Bonsai-2-2B (litert-community) | ~2B | no disponible | `.litertlm` para NPU Tensor | no disponible | Mencionado en el mismo ecosistema |
| LFM2.5-8B (via pixel-tensor-npu) | 8B | 128k | runtime NPU propio | no disponible | ~31 tok/s en Pixel 11 Pro XL según el autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento real entre estas opciones.

## Limitaciones y advertencias

- Es una compilación comunitaria, no oficial de Google, y no está afiliada ni respaldada por la compañía.
- Licencia Gemma con acceso restringido: requiere aceptar los Gemma Terms of Use en Hugging Face; hay que revisar las condiciones para uso comercial.
- Solo funciona en NPU Google Tensor; no es ejecutable en GPU, CPU de servidor ni en otras NPU sin recompilación.
- Los builds están atados a la generación de chip: usar el fichero de otra generación puede fallar o degradarse (G5 sobre G4 solo ejecuta prefill, no decode).
- El build G5 no se ha probado en ningún Pixel 10; el G3 no tiene cifras de velocidad publicadas.
- Los ficheros anteriores a 2026-12-22 son extremadamente lentos con LiteRT-LM 0.20+ (hasta 0,1 tok/s) y deben sustituirse por los nuevos o parchearse.
- Contexto limitado a 4096 tokens, muy por debajo de los 128k que el autor menciona para otros modelos en su runtime alternativo.
- Al ser un modelo de 1B cuantizado a int4, cabe esperar mayor riesgo de alucinación y menor precisión en tareas complejas que en modelos mayores; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos e idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Runtime comunitario pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Issues del runtime comunitario: https://github.com/xThr45hx-npu/pixel-tensor-npu/issues
- Receta de cuantizacion: `RECIPE_W4A16_INT8KV.md` (en el repositorio)
- Herramienta de parcheo de metadatos: `tools/litertlm_npu_meta.py` (en el repositorio)
- Releases anteriores: carpeta `past_releases/` (en el repositorio)
- Discusion sobre G3 en Pixel 8a: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B/discussions/1
- Discusion #2 del repositorio: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU/discussions/2
