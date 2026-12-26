# litert-community/Gemma3-1B-IT-Tensor-G4-NPU

## Resumen

Gemma3-1B-IT-Tensor-G4-NPU es una variante cuantizada y reempaquetada de `google/gemma-3-1b-it`, mantenida por la comunidad `litert-community` (concretamente por el usuario @xThr45hx), que precompila (AOT) el modelo para ejecutarse en la NPU Edge TPU de los SoC Google Tensor presentes en la gama Pixel. El paquete se distribuye en formato `.litertlm` para el runtime LiteRT-LM y emplea cuantización `w4a16_int8kv`: pesos en int4, activaciones en float16 y caché KV en int8.

El problema que resuelve es la inferencia completamente en dispositivo (on-device) sobre aceleradores NPU de telefonía, evitando el uso de CPU o GPU y reduciendo el consumo energético y la latencia en escenarios sin conectividad. El repositorio incluye variantes para Tensor G3 (Pixel 8), G4 (Pixel 9), G5 (Pixel 10) y G6 (Pixel 11), con ficheros de entre 756 MB y 1,06 GB.

Es relevante porque demuestra que un modelo de 1B parámetros con 4096 tokens de contexto puede ejecutarse íntegramente en la NPU de un teléfono de gama alta, con builds verificadas en Pixel 9 Pro XL y Pixel 11 Pro XL, y porque su publicación de diciembre de 2026 corrige un problema de rendimiento (caídas a ~0,1 tok/s con LiteRT-LM 0.20 o superior) y habilita int4 en Tensor G6. No es un lanzamiento oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B-IT, 26 capas) |
| Parametros totales | 1B (aproximadamente; heredado de google/gemma-3-1b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache de 4096 embebida en el bundle) |
| Tipos de cuantizacion | int4 en pesos (w4), activaciones float16 (a16), KV cache int8 (`w4a16_int8kv`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (sujeta a los Gemma Terms of Use, acceso con gate) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM precompilado AOT para NPU) |

## Arquitectura y entrenamiento

La variante parte de `google/gemma-3-1b-it`, un transformer denso de 26 capas con 1B parámetros. Los pesos originales no se reentrenan: se cuantizan y se reempaquetan para la Edge TPU de los SoC Google Tensor. Según la model card, la receta de int4 combina cuantización por bloques con transformada de Hadamard y GPTQ con recorte OCTAV, manteniendo activaciones en float16 y la caché KV en int8. Todo el grafo se compila 100 % para la NPU (compilación AOT), de modo que prefill y decode ocurren en el acelerador.

Detalles de entrenamiento (dataset, número de tokens, RLHF/DPO) no disponibles en la información proporcionada; corresponden al modelo base publicado por Google. La model card describe una compatibilidad DGC entre generaciones: los builds G3 y G4 se compilan al mismo programa y solo difieren en un campo de tipo de dispositivo y su hash, mientras que G5 y G6 requieren compilaciones propias. La revisión del 22 de diciembre de 2026 incorpora una configuración que reactiva la actualización rápida de la caché KV en LiteRT-LM 0.20 y posteriores, reduce el tamaño de los ficheros y corrige el rendimiento.

## Capacidades

- Generación de texto y conversación (chat) con hasta 4096 tokens de contexto.
- Razonamiento y respuesta a instrucciones, heredados del ajuste IT de Gemma 3 1B.
- Ejecución íntegra en la NPU Edge TPU del SoC Tensor, con prefill y decode acelerados.
- Compatibilidad con LiteRT-LM y con la aplicación Edge Gallery 1.0.25 en Pixel.
- Builds específicas por generación de SoC: G3, G4, G5 y G6.
- Compatibilidad entre G3 y G4 (mismo programa compilado, respuestas idénticas palabra por palabra en hardware G4).
- Soporte de tool calling, agentes o multimodalidad: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de texto sin conexión en Pixel 9: el modelo se carga con LiteRT-LM o Edge Gallery y responde en local con la NPU, funcionando en modo avión o sin cobertura.
- Chat contextual de documentos cortos: con 4096 tokens de ventana, permite resumir notas, correos o mensajes largos directamente en el teléfono sin enviar datos a la nube.
- Clasificación y extracción en el dispositivo: análisis de texto, etiquetado de entradas o extracción de campos en aplicaciones Android que priorizan privacidad y no quieren salida de datos.
- Aplicaciones de accesibilidad: transcripción y reformulación de texto en tiempo real con baja dependencia de la batería al delegar en la NPU.
- Prototipado de pipelines LiteRT-LM: base para desarrolladores que quieran validar arquitecturas Gemma 3 en NPU antes de portar modelos más grandes.
- Retransmisión o ayuda en campo: asistentes de soporte técnico offline que consultan manuales locales, con la ventaja de no requerir red.
- Investigación sobre cuantización en NPU: el paquete incluye la receta `RECIPE_W4A16_INT8KV.md` y herramientas de parcheo (`tools/litertlm_npu_meta.py`), útiles para experimentar con int4 y caché KV int8 en Edge TPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card no reporta métricas estándar del modelo, y los datos de velocidad de inferencia que aparecen corresponden a otros modelos del mismo runtime (`pixel-tensor-npu`), como LFM2.5-8B a ~31 tok/s con 128k de contexto en Pixel 11 Pro XL, y no a esta variante cuantizada de Gemma 3 1B.

## Requisitos de hardware

- El modelo no está pensado para GPU ni CPU convencionales: se ejecuta sobre la NPU Edge TPU de los SoC Google Tensor a través de LiteRT-LM.
- Variantes por SoC: Tensor G6 (Pixel 11) 1,06 GB, Tensor G5 (Pixel 10) 1,04 GB, Tensor G4 (Pixel 9) 756 MB, Tensor G3 (Pixel 8) 756 MB.
- Verificado en Pixel 11 Pro XL con LiteRT-LM y Edge Gallery 1.0.25, y en Pixel 9 Pro XL con runtime propio y Edge Gallery 1.0.25.
- G3 confirmado en un Pixel 8a sin root mediante LiteRT-LM 0.20.1 sobre adb, con prefill y decode en NPU y texto coherente; velocidad sin reportar.
- G5 no probado todavía en un Pixel 10: compila al 100 % para NPU, pero no hay confirmación de ejecución.
- No cabe ni está orientado a GPU de consumo como RTX 4090; el bundle está empaquetado para el formato `.litertlm`.
- Latencia y throughput estimados: no disponibles para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-1B-IT-Tensor-G4-NPU (este) | 1B | 4096 | w4a16_int8kv | Gemma | Hugging Face (gate), builds G3/G4/G5/G6 |
| google/gemma-3-1b-it | 1B | 4096 (no disponible en la info) | bf16/fp32 original | Gemma | Google / Hugging Face |
| LiteRT-LM estándar (pesos sin AOT NPU) | 1B | 4096 (según Gemma 3) | int4/int8 | Gemma | Google LiteRT-LM |
| LFM2.5-8B en pixel-tensor-npu | 8B | 128k | no disponible | no disponible | GitHub xThr45hx-npu |

## Limitaciones y advertencias

- La licencia Gemma exige aceptar los Gemma Terms of Use; el acceso al repositorio está condicionado a un gate en Hugging Face.
- Es una build comunitaria, no oficial de Google; no cuenta con soporte ni respaldo del fabricante.
- La compilación G5 no se ha ejecutado en un Pixel 10; puede haber problemas de carga en la NPU.
- La build G3 funciona en Pixel 8a, pero no hay mediciones de velocidad; el rendimiento real por dispositivo es incierto.
- Compatibilidad limitada entre generaciones: G5 y G6 requieren compilaciones propias; un DGC de G5 compiló en G4 con prefill funcional pero decode inválido.
- Los ficheros antiguos (anteriores al 22 de diciembre de 2026) sufren problemas de rendimiento con LiteRT-LM 0.20 y superiores, con valores como 0,1 tok/s en Edge Gallery 1.0.25; es necesario descargar la versión actual.
- Contexto limitado a 4096 tokens, lo que descarta tareas de documentos largos.
- Idiomas soportados no disponibles en la información; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a un modelo de 1B; se recomienda validación en producción.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-G4-NPU
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Runtime comunitario pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Issues de pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu/issues
- Informe de compatibilidad en Pixel 8a: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B/discussions/1
- Discusión de la release anterior: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU/discussions/2
- Receta de cuantización: `RECIPE_W4A16_INT8KV.md` (en el repositorio)
- Herramienta de parcheo: `tools/litertlm_npu_meta.py` (en el repositorio)
- Releases anteriores: `past_releases/` (en el repositorio)
