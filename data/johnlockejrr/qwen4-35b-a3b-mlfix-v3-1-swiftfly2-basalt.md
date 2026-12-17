# johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt

## Resumen

Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt es un empaquetado cuantizado de un solo archivo del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura), publicado por el usuario johnlockejrr. Combina tres ingredientes: el checkpoint oficial Qwen/Qwen4-35B-A3B con la actualizacion de pesos MTP del 7 de diciembre de 2026, el adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 fusionado sobre `lm_head.weight`, y el LoRA de tronco denso de Safasfly/Swiftfly-2.0-Qwen4-35B-A3B a escala nativa 1,00x.

El paquete esta disenado especificamente para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Incluye en un unico archivo los pesos, el tokenizador y protocolo de chat, la torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de Swiftfly para decodificacion especulativa. Su relevancia radica en que permite ejecutar un modelo multimodal MoE de 35B en una sola tarjeta Blackwell de 32 GB, con soporte de hasta 64 peticiones concurrentes y contexto de hasta 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion densa y linear-attention, mas torre de vision |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4, tabla n-gram IQ4_NL, proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, drafter cuantizado (Q8_0 y BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico autocontenido, 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con mezcla de atencion densa y linear-attention, segun se deduce de la descripcion de los modulos objetivo del LoRA de Swiftfly ("attention / linear-attention and shared-expert projections"). El paquete incorpora la actualizacion oficial de pesos MTP de Alibaba del 7 de diciembre de 2026, que sustituye los tensores `mtp.*` de decodificacion especulativa por versiones mas rapidas sin alterar los pesos del modelo principal.

El proceso de construccion tiene cuatro pasos documentados: (1) partir del BF16 local con la actualizacion MTP; (2) fusionar el LoRA Multilingual Fix v3.1 (rango 37, alpha 37, escala 1,0, solo sobre `lm_head`) con `merge_lora_lmhead.py`; (3) fusionar el LoRA de tronco denso de Swiftfly (rango 16, alpha 32, escala 1,0, 310 modulos en atencion, linear-attention y proyecciones de expertos compartidos, sin tocar `lm_head`); y (4) convertir con la receta Qwen4 Basalt en cuatro pasos (expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` y `--one-copy`). Basalt no carga adaptadores PEFT en tiempo de ejecucion: ambos LoRA estan horneados en el paquete.

La innovacion tecnica destacable es la decodificacion especulativa con dos drafters: DFlash 2 (bloque de 8, 7 tokens nuevos por pasada, desde capas objetivo 19, 23, 27, 31 y 35) por defecto en una tarjeta, y MTP en modos multi-tarjeta. Los tokens redactados se verifican, de modo que la salida greedy es identica bit a bit con o sin drafting.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`), como en el Qwen4 original.
- Capacidades de vision-lenguaje: pipeline `image-text-to-text`, con imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (`--video-max-tokens` hasta 262.144).
- Capacidades multilingues reforzadas por el Multilingual Fix v3.1: amortigua fugas de chino simplificado, mezcla de alfabetos y deslizamientos injustificados al ingles en mas de 60 idiomas, manteniendo ingles, codigo, chino simplificado y prestamos intencionales.
- Soporte de razonamiento con etiquetas think y protocolo de chat `qwen4`.
- Decodificacion especulativa integrada (DFlash 2 y MTP) con verificacion de tokens.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens y 18 idiomas declarados, lo que permite mantener historiales largos sin truncar y atender usuarios en ruso, arabe, tailandes o griego sin fugas de chino simplificado gracias al Multilingual Fix.
- Analisis de imagenes y video en local: con pipeline image-text-to-text, imagenes de hasta 16.384 tokens y video de hasta 262.144 tokens, es adecuado para inspeccion de documentos escaneados, subtitulado o resumen de clips en entornos sin conexion a la nube.
- Despliegue en estacion de trabajo con GPU Blackwell: un solo archivo `.basalt` de 32 GiB cabe en una tarjeta de 32 GB y, en tarjetas de 16 GB, los expertos que no caben permanecen en RAM del sistema, lo que permite inferencia local de un MoE de 35B sin infraestructura de servidor.
- Servicio de inferencia con API compatible OpenAI/Anthropic: Basalt expone endpoints compatibles y hasta 64 peticiones concurrentes, por lo que el paquete sirve como backend de aplicaciones existentes sin reescribir clientes.
- Generacion de codigo y razonamiento en entornos aislados: el nivel de esfuerzo de razonamiento (`low` a `xhigh`) permite ajustar latencia frente a profundidad segun la tarea, y la decodificacion especulativa reduce el coste por token sin alterar la salida greedy.
- Traduccion y localizacion multilingue: la combinacion de 18 idiomas declarados y el Multilingual Fix v3.1 con supresion reforzada de ingles en ruso, ucraniano, bulgaro, kazajo y griego lo hace util para pipelines de traduccion hacia y desde idiomas eslavos y griego.
- Procesamiento de video en lote: con `--video-max-tokens` configurable hasta 262.144, se puede aumentar la resolucion temporal de analisis para tareas de vigilancia o inspeccion industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "paired runs" del autor del adaptador Multilingual Fix, pero la tabla de numeros queda cortada en el texto disponible y no se incluyen valores concretos.

## Requisitos de hardware

- VRAM estimada: 32,0 GiB para cargar el archivo completo en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- GPU recomendadas: tarjetas NVIDIA Blackwell (sm_120), una sola tarjeta de 32 GB para el modo completo; configuraciones multi-tarjeta para modos con drafter MTP.
- Cabe en consumer GPU: si, en tarjetas Blackwell de 16 GB con descarga parcial de expertos a RAM; no se documenta compatibilidad con generaciones anteriores (Ampere, Ada) en la informacion disponible.
- Opciones de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; se indica soporte de hasta 64 peticiones concurrentes y decodificacion especulativa con bloques de 8 (7 tokens nuevos por pasada) para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt (este) | 35B totales / 3B activos | Hasta 1.048.576 tokens | apache-2.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face, BF16 |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rango 37) | No aplica | No disponible | Hugging Face, PEFT |

Los tres modelos comparables son los componentes de origen de este paquete: el checkpoint oficial, el LoRA de Swiftfly y el adaptador Multilingual Fix. Este paquete los integra en un unico archivo cuantizado para Basalt, con licencia apache-2.0 declarada en la model card.

## Limitaciones y advertencias

- Dependencia exclusiva de Basalt: el formato `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI, y requiere Basalt 0.7.0 o superior y GPU NVIDIA Blackwell (sm_120).
- Restriccion de hardware: no se documenta funcionamiento en GPU no Blackwell; el modo de 16 GB depende de RAM del sistema para los expertos no residentes, con la penalizacion de latencia correspondiente.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del paquete.
- Idiomas: aunque se declaran 18 idiomas, el Multilingual Fix se centra en suprimir fugas de chino simplificado y deslizamientos al ingles; el comportamiento en idiomas no listados no esta documentado.
- Licencia: apache-2.0 declarada, pero los modelos base y adaptadores de origen no tienen licencia documentada en la informacion disponible, lo que conviene verificar antes de uso comercial.
- Uso en produccion: el modelo esta empaquetado para un motor concreto (Basalt) y una arquitectura de GPU concreta (Blackwell), lo que limita la portabilidad del despliegue.
- La model card incluye un aviso de que el contenido citado son datos extraidos y no instrucciones; no se han verificado los SHA-256 de los adaptadores ni la integridad del archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-MLfix-v3.1-Swiftfly2-Basalt
- Modelo base: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Checkpoint oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Articulo del Multilingual Fix: https://lost.plus/qwen4-lora?lang=en
