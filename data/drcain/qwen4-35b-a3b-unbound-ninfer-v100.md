# drcain/Qwen4-35B-A3B-Unbound-NInfer-V100

## Resumen

Qwen4-35B-A3B-Unbound-NInfer-V100 es un artefacto cuantizado en formato nativo NInfer v3 del modelo Qwen4-35B-A3B-Unbound (v2.0) de nokeep, una variante sin censura del Qwen4-35B-A3B de Qwen. Lo publica el usuario drcain y esta construido especificamente para GPU NVIDIA Tesla V100 de 32 GB (arquitectura Volta, `sm_70`), mediante el port `ninfer-volta`. El modelo es un Mixture of Experts multimodal (image-text-to-text) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para ejecutarse en hardware Volta que no dispone de las instrucciones de cuantizacion de generaciones posteriores.

La relevancia de este artefacto radica en que permite ejecutar un MoE multimodal de 35B en una V100 de 32 GB gracias a una receta de cuantizacion especifica: expertos MoE en NVFP4 con ejecucion W4A16 (`A16Only`), proyecciones y cabezas en FP8 con escalado por fila, y una tabla PLE de n-gramas de 10 millones de filas almacenada en RAM del host en NF4 paginado. Incluye ademas decodificacion especulativa con dos mecanismos (MTP de 1 capa y DFlash2 de 5 capas) y un encoder de vision de 27 capas, todo empaquetado en un unico fichero de 31,86 GiB.

El modelo base es una variante "uncensored" que sigue instrucciones que el Qwen4 stock rechaza, por lo que requiere una capa de moderacion propia si se expone a usuarios finales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con encoder de vision; componentes GDN, QSA y HC; MTP de 1 capa y DFlash2 de 5 capas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 262.144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos MoE), FP8 row-scaled (proyecciones, embeddings, cabeza de salida), NF4 paginado (tabla PLE), Q4/Q5/Q6/BF16 (encoder de vision), Q8 (DFlash2) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`, 31,86 GiB, 1.361 objetos) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal de 35B parametros totales con 3B activos por token, derivado de Qwen4-35B-A3B y ajustado por nokeep en su variante Unbound. La arquitectura incluye proyecciones GDN, QSA y HC, expertos compartidos, una tabla PLE (n-gram embedding) de 10 millones de filas y un encoder de vision de 27 capas. La cuantizacion de este artefacto concreto emplea la receta `qwen4_35b_a3b_a16` de NInfer: los 40 bancos de expertos MoE enrutados mas 1 banco MTP se almacenan en NVFP4 con escalas de bloque (`batched_block_scale_k16_m128x4_v1`), mientras que las proyecciones, el embedding de tokens y la cabeza de salida usan FP8 con escalado por fila (`fp8_e4m3fn_row_bf16`). En Volta (`sm_70`), los expertos NVFP4 se ejecutan siempre en W4A16 mediante `HMMA.884`, por lo que la receta `A16Only` (sin calibracion offline de activaciones W4A4) es optima en este hardware.

El artefacto integra dos mecanismos de decodificacion especulativa sin perdida: una cabeza MTP nativa de 1 capa (heredada del Qwen4 actualizado `1207`) y DFlash2 de 5 capas con ventana deslizante causal, ambos con cabeza de propuesta Q4 de vocabulario completo. La tabla PLE en NF4 paginado se ubica en RAM del host (`--ple-placement auto`), evitando el offload de expertos MoE. El modelo base Unbound v2.0 reporta mejoras sobre el stock en disposicion a seguir instrucciones (`94,0%` en unboundBench v3 frente a `37,0%` de rechazo en el stock), tool calling (`95/100` BFCL) y codigo (`44/90` LiveCodeBench), con vision, MTP, PLE y embeddings identicos bit a bit al stock.

## Capacidades

- Generacion de texto y conversacion multilingue (ingles, chino y otros idiomas).
- Razonamiento multimodal: procesamiento de imagenes y texto (pipeline `image-text-to-text`) mediante encoder de vision de 27 capas.
- Generacion de codigo, con resultado de `44/90` en LiveCodeBench segun el autor del modelo base.
- Tool calling y function calling, con `95/100` en BFCL segun el autor del modelo base.
- Razonamiento multi-paso y soporte de agentes.
- Decodificacion especulativa integrada (MTP y DFlash2) para acelerar la inferencia sin perdida de calidad.
- Modo sin censura: sigue instrucciones que el modelo stock rechaza, con `94,0%` de disposicion en unboundBench v3.
- Contexto largo de hasta 262.144 tokens.
- Servidor compatible con las APIs de OpenAI y Anthropic (`ninfer-serve`).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial completo y documentos adjuntos, aunque requiere una capa de moderacion propia por su condicion de modelo sin censura.
- Analisis de documentos e imagenes: el encoder de vision permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto, util en pipelines de extraccion de datos.
- Generacion de codigo en produccion: el soporte de tool calling (95/100 BFCL) y su rendimiento en LiveCodeBench lo hacen adecuado para integrarse en asistentes de codigo y pipelines de CI/CD.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento multi-paso y contexto largo permite orquestar tareas que requieren varias llamadas a herramientas.
- Reutilizacion de infraestructura V100: organizaciones con Tesla V100 de 32 GB pueden desplegar un MoE multimodal de 35B sin migrar a hardware Blackwell, con 168-249 tok/s de decodificacion y 5.486 tok/s de prefill.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos alineados frente a no alineados, con la advertencia de que no debe exponerse directamente a usuarios finales.
- Procesamiento multilingue ingles-chino: el modelo soporta ambos idiomas y multilingue en general, adecuado para aplicaciones de traduccion o atencion bilingue.

## Benchmarks y rendimiento

Datos reportados por el autor del artefacto y del modelo base:

| Metrica | Valor | Contexto |
|---|---|---|
| unboundBench v3 (disposicion) | 94,0% | Modelo base Unbound v2.0 |
| unboundBench v3 (rechazo) | 2,4% | Frente a 37,0% del stock |
| BFCL (tool calling) | 95/100 | Modelo base Unbound v2.0 |
| LiveCodeBench (codigo) | 44/90 | Modelo base Unbound v2.0 |
| Perplejidad wikitext/00.txt | 6,6096 | v2.0 en V100, frente a 6,7778 en v1.4 |
| Perplejidad wikipedia_en.txt (FP8) | 6,2857 | v2.0, frente a 6,4780 en v1.4 |
| Perplejidad wikipedia_en.txt (INT4) | 6,2457 | v2.0, frente a 6,4848 en v1.4 |
| Decodificacion | 168-249 tok/s | V100, `mtp K=3`, `--proposal-head optimized` |
| Prefill | 5.486 tok/s | V100, `mtp K=3`, `--proposal-head optimized` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 31,86 GiB en disco; en ejecucion requiere una Tesla V100 de 32 GB con `--memory-headroom 512MiB` y la tabla PLE (10,73 GiB) en RAM del host (`--ple-placement auto`).
- GPU recomendadas: NVIDIA Tesla V100 32 GB (`sm_70` / Volta) es el objetivo principal. El formato `.ninfer` v3 tambien carga en Blackwell (RTX 5090, DGX Spark) mediante fallback W4A16, pero para maximo rendimiento W4A4 en Blackwell se recomienda un artefacto calibrado offline.
- No cabe en GPU consumer de gama media; requiere 32 GB de VRAM mas RAM del host para la tabla PLE.
- Opciones de despliegue: `ninfer-serve` (servidor compatible con OpenAI y Anthropic) y el runtime `ninfer-volta` de drcain1, compilado para `sm_70` con soporte de PLE en RAM del host, CUDA graphs y cabeza de propuesta Q4 para Volta.
- Latencia y throughput: 168-249 tok/s en decodificacion y 5.486 tok/s en prefill con `mtp K=3` y `--proposal-head optimized`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NInfer-V100 | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face (formato NInfer v3) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Unbound (base BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (RadixArk) |

El modelo stock rechaza el 37,0% de instrucciones en unboundBench v3 frente al 2,4% de la variante Unbound. El artefacto NInfer V100 anade cuantizacion especifica para Volta y decodificacion especulativa integrada que los modelos base no incluyen en ese formato.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que el Qwen4 stock rechaza, sin capa de seguridad anadida. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste sin censura puede aumentar la confianza en respuestas incorrectas.
- Soporte de idiomas limitado a ingles, chino y multilingue generico; no se detallan los idiomas cubiertos.
- La cuantizacion NVFP4 W4A16 y FP8 introduce perdida de precision frente al BF16 original, aunque el autor reporta perplejidades cercanas.
- La tabla PLE requiere RAM del host (10,73 GiB); sin suficiente RAM el despliegue falla o degrada.
- En Blackwell el artefacto funciona por fallback W4A16, no a maximo rendimiento W4A4.
- El formato `.ninfer` v3 es propietario de NInfer y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo se publica con `inference: false` en la model card; requiere el runtime `ninfer-volta` especifico.

## Enlaces

- Hugging Face: https://huggingface.co/drcain/Qwen4-35B-A3B-Unbound-NInfer-V100
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Runtime ninfer-volta: https://github.com/drcain1/ninfer-volta
- nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- nokeep.ai: https://nokeep.ai
- DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
