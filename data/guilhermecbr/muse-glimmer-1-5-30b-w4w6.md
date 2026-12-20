# GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6

## Resumen

Muse-Glimmer-1.5-30B-W4W6 es una cuantizacion post-entrenamiento del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario independiente GuilhermeCBR. No es un lanzamiento oficial de Meta ni cuenta con su respaldo: los pesos derivan del checkpoint BF16 original (licencia Apache-2.0) y se distribuyen bajo la misma licencia, con la politica de uso de Meta aplicable. El modelo resuelve el problema de servir un modelo de 30B parametros con vision en GPUs Ampere consumer (RTX 3090) sin renunciar a calidad, mediante una mezcla de precisiones por capas: 4 bits en las capas 0-39, MLPs a 6 bits y atencion a 8 bits en las capas 40-51.

El checkpoint ocupa 18,38 GiB, frente a los 55,46 GiB del BF16 original, y esta preparado para vLLM con el formato `compressed-tensors`. Su propuesta de valor es un equilibrio medido entre tamano y fidelidad: conserva un 95,76% de coincidencia top-1 con el BF16 en el dominio assistant, un 94,10% en texto general y un 93,80% en portugues de Brasil, con una perplexity practicamente identica en el dominio assistant y un incremento inferior al 1,2% en texto y PT-BR. En cuatro RTX 3090 alcanza 78-81 tokens/s en prosa y 198 tokens/s en codigo con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens en las mediciones de velocidad del autor (configuracion de servicio) |
| Tipos de cuantizacion | W4W6: 4 bits en capas 0-39, MLPs a 6 bits y atencion a 8 bits en capas 40-51; formato compressed-tensors; KV cache FP8 en capas globales en las pruebas |
| Idiomas soportados | No disponibles en la metadata; evaluado en texto general, dominio assistant y portugues de Brasil (PT-BR) |
| Licencia | Apache-2.0 (con politica de uso de Meta aplicable) |
| Formato de pesos | safetensors (compressed-tensors), 18,38 GiB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card indica que el modelo base tiene 52 capas, dado que la cuantizacion se aplica a capas 0-39 y 40-51, y que incluye una torre de vision que puede cargarse o no en el servicio. El modelo es multimodal de tipo image-text-to-text y esta pensado para conversacion.

La innovacion tecnica de este checkpoint es la asignacion no uniforme de precision: las primeras 40 capas se cuantizan a 4 bits, mientras que las capas finales (40-51) mantienen los MLPs a 6 bits y la atencion a 8 bits, donde la sensibilidad a la cuantizacion suele ser mayor. La evaluacion se realizo offline contra el BF16 en 48 secuencias retenidas de 4.096 tokens, midiendo coincidencia top-1 del siguiente token, cambio en perplexity y divergencia KL. Las mediciones de velocidad emplean el drafter DFlash-2 con siete tokens de borrador, KV cache FP8 en capas globales y muestreo de Meta (temperatura 1.0, top_p 0.95, top_k 64) sobre RTX 3090 en PCIe 3.0 sin NVLink.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens en la configuracion medida.
- Comprension de imagenes y texto (pipeline image-text-to-text), con torre de vision cargable en despliegues de cuatro GPUs.
- Razonamiento matematico: 0,9712 en GSM8K (1.319 preguntas), frente a 0,9750 del BF16.
- Generacion de codigo: 198 tokens/s en cuatro RTX 3090 con decodificacion especulativa.
- Multilingue: evaluado en texto general y portugues de Brasil, con degradacion inferior al 1,2% en perplexity frente al BF16.
- Decodificacion especulativa compatible con el drafter INT4-assistant-vLLM del mismo autor (1,78 tokens por paso con INT4-vLLM).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de chat multimodal en GPUs Ampere consumer: el checkpoint cabe en cuatro RTX 3090 (18,38 GiB de pesos) y sirve conversaciones con imagenes mediante vLLM, con un pool de KV de 7,20M tokens en esa configuracion.
- Atencion al cliente automatizada: el contexto de hasta 1M tokens permite mantener historiales largos y documentos de referencia sin truncar, y la coincidencia top-1 del 95,76% en dominio assistant indica que el comportamiento conversacional se mantiene fiel al modelo original.
- Asistentes de codigo en produccion: los 198 tokens/s en cuatro RTX 3090 y los 78-81 tokens/s en prosa lo hacen viable para autocompletado y generacion de codigo en entornos con hardware limitado, siempre que se valide el comportamiento en el dominio concreto.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de back-office.
- Despliegue en portugues de Brasil: es el checkpoint de la familia con mejor equilibrio medido en PT-BR (93,80% top-1, +0,7% perplexity) entre las variantes de 4 bits, adecuado para productos dirigidos a ese mercado.
- Investigacion sobre cuantizacion: la familia de checkpoints del autor (W4, W4W6, W6, W8, INT4-vLLM, INT4-Hybrid) y su repositorio de recetas permiten reproducir y comparar esquemas de cuantizacion sobre el mismo modelo base.
- Evaluacion de latencia con decodificacion especulativa: el drafter DFlash-2 y las mediciones publicadas sirven de referencia para dimensionar infraestructura con RTX 3090 en tensor parallel y pipeline parallel.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta NVFP4 (weight-only) | Meta INT4 | W4W6 (este checkpoint) |
|---|---:|---:|---:|---:|
| Tamano (GiB) | 55,46 | 16,21 | 14,92 | 18,38 |
| Top-1 vs BF16: assistant / text / PT-BR | 100% | 94,19% / 92,17% / 91,59% | 93,76% / 90,13% / 89,74% | 95,76% / 94,10% / 93,80% |
| Perplexity vs BF16: assistant / text / PT-BR | 0 | +5,4% / +2,2% / +3,8% | -2,6% / +2,6% / +2,0% | 0,0% (ns) / +1,1% / +0,7% |
| KL vs BF16: assistant / text / PT-BR | 0 | 0,0769 / 0,0492 / 0,0738 | 0,0720 / 0,0677 / 0,0867 | 0,0506 / 0,0295 / 0,0470 |
| GSM8K (1.319 preguntas) | 0,9750 | n/m | 0,9727 | 0,9712 |
| 4x RTX 3090: prosa / codigo (tok/s) | 34-35 / 103 | n/m | 82-83 / 203 | 78-81 / 198 |
| 4 tarjetas con vision: KV pool | 1,31M | n/m | 7,75M | 7,20M |

Notas: las cifras de BF16 en cuatro tarjetas se midieron con quince tokens de borrador, KV cache BF16 y sin torre de vision, por lo que no son directamente comparables. Meta NVFP4 no se sirve en Ampere y se evaluo solo en pesos. `(ns)` indica que el intervalo de confianza al 95% incluye cero. Las diferencias de velocidad inferiores al 10% no se consideran resueltas.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,38 GiB de pesos en el checkpoint; el servicio requiere ademas KV cache y activaciones. Las pruebas del autor se hicieron en cuatro RTX 3090 (24 GB cada una) con 1M de contexto y vision cargada.
- GPU recomendadas: RTX 3090 o clase Ampere equivalente (A100, A6000) para servicio en vLLM; el checkpoint esta etiquetado para RTX 3090. Meta NVFP4 no es una alternativa en Ampere porque apunta a Blackwell.
- Cabe en consumer GPU: si, en configuraciones multi-GPU de RTX 3090; no se reportan mediciones en una sola tarjeta de 24 GB.
- Opciones de despliegue: vLLM con formato compressed-tensors (soporte nativo), con tensor parallel 2 o tensor parallel 2 x pipeline parallel 2; el autor publica recetas y parches en su repositorio de GitHub. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78-81 tok/s en prosa y 198 tok/s en codigo en cuatro RTX 3090 con DFlash-2 (siete tokens de borrador); en dos RTX 3090 no medido para este checkpoint. El drafter INT4-assistant-vLLM alcanza 1,78 tokens por paso con INT4-vLLM.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 vs BF16 (assistant / text / PT-BR) | GSM8K | 4x RTX 3090: prosa / codigo (tok/s) | Licencia |
|---|---:|---|---:|---|---|
| Muse-Glimmer-1.5-30B-W4W6 (este) | 18,38 | 95,76% / 94,10% / 93,80% | 0,9712 | 78-81 / 198 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4 | 16,99 | 95,14% / 92,67% / 92,45% | 0,9727 (2 tarjetas) | 80-84 / 237 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W6 | 23,47 | 98,15% / 97,67% / 97,39% | 0,9735 | 72-81 / 178 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-INT4-vLLM | 15,51 | 93,79% / 90,21% / 89,85% | no medido | 82-83 / 203 | Apache-2.0 |
| Meta INT4 (oficial) | 14,92 | 93,76% / 90,13% / 89,74% | 0,9727 (plugin comunitario) | no medido | Apache-2.0 |

Frente a W4, el checkpoint W4W6 ocupa 1,39 GiB mas pero mejora la fidelidad al BF16 en los tres dominios (por ejemplo, 95,76% frente a 95,14% en assistant) a costa de algo menos de throughput. Frente a W6, sacrifica aproximadamente un 2,4% de top-1 a cambio de 5,09 GiB menos y mayor velocidad. Frente a las variantes INT4, gana entre 1,3 y 2 puntos de top-1 en texto y PT-BR con un coste de 2,9-3,5 GiB adicionales.

## Limitaciones y advertencias

- Checkpoint comunitario: no esta publicado, respaldado ni afiliado a Meta; la politica de uso de Meta se aplica ademas de la licencia Apache-2.0.
- La cuantizacion introduce degradacion medible: 4,24% de perdida de coincidencia top-1 en dominio assistant, 5,90% en texto y 6,20% en PT-BR frente al BF16.
- La perplexity en dominio assistant no muestra diferencia estadisticamente significativa, pero en texto y PT-BR empeora un 1,1% y un 0,7% respectivamente.
- El modelo base puede alucinar y presentar sesgos; no se documentan evaluaciones de seguridad, sesgo ni toxicidad en la informacion disponible.
- Los idiomas soportados no estan declarados en la metadata; la evaluacion se limita a texto general, dominio assistant y PT-BR.
- El soporte de despliegue documentado es vLLM sobre Ampere; no hay evidencia de funcionamiento en llama.cpp, Ollama, TGI ni en GPUs Blackwell con este checkpoint.
- Las mediciones de velocidad en dos y cuatro tarjetas no son comparables entre si por diferencias de prompts, borradores y configuracion de KV cache; las diferencias inferiores al 10% no se consideran resueltas.
- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Repositorio de recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Meta NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Meta INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Variante INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Variante W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Variante W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Variante W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter INT4-assistant-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
