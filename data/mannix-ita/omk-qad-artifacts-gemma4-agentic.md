# ManniX-ITA/omk-qad-artifacts-gemma4-agentic

## Resumen

Este repositorio no contiene un modelo ejecutable, sino artefactos intermedios de cuantización generados por ManniX-ITA con la herramienta [omk-model-optimizer](https://github.com/mann1x/omk-model-optimizer). Concretamente, incluye factores K-FAC, cachés QAD (quantization-aware distillation) y semillas IQ2 construidos sobre los modelos "Gemma-4 agentic", una familia de modelos MoE derivada de Gemma 4 en variantes de 26B (con 4B activos) y 20B ajustadas para uso agéntico.

El objetivo del repo es reproducir los experimentos de cuantización extrema descritos en la documentación del proyecto: construir escaleras de cuantización GGUF con redondeo K-FAC y sembrar destilaciones conscientes de la cuantización (QAD) a partir de un redondeo K-FAC previo. Es relevante porque demuestra mejoras medibles en cuantización IQ2_XXS: la KL respecto al profesor bf16 baja de 0,0790 (llama-quantize estándar) a 0,0669 (K-FAC GPTQ) en el modelo de 20B.

El repositorio pesa 233 GB y se ha descargado 1.347 veces. Los modelos base a los que aplican los artefactos se publican por separado: [gemma-4-26B-A4B-agentic](https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic) y su versión GGUF. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de cuantización sobre modelos MoE derivados de Gemma 4, 30 capas decodificadoras) |
| Parametros totales | no disponible (modelos base: 26B-A4B y 20B) |
| Parametros activos | ~4B en el modelo base 26B-A4B (MoE); no disponible para la variante 20B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (objetivo de los experimentos QAD y K-FAC GPTQ); F16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los modelos base); este repo contiene factores y cachés en formato .pt y GGUF intermedios |

## Arquitectura y entrenamiento

Los artefactos se construyen sobre dos checkpoints: gemma-4-26B-A4B-agentic, un MoE con expertos enrutados y MLP densa de 30 capas, y gemma-4-20B-v9-agentic-base-mlk8-noa-sft11, una poda a 98 expertos del checkpoint de 26B, posteriormente ajustada (sft11/sft12). No se entrenan pesos en este repo: lo que se publica son estadísticas de segundo orden (factores K-FAC) y datos de destilación.

Los factores K-FAC se recogen con 512 ventanas de 2.048 tokens extraídas de la caché QAD del modelo agentic de 26B (identidad `166c5ffbaa47fdda`, semilla 1, `--down-g diag`, `--dense`, corte de norma de gradiente `--drop-grow 10`). Cada fichero `layer_NN.pt` almacena, por capa lineal, la aproximación `H ≈ G ⊗ A`, donde `A = E[x xᵀ]` es la covarianza de las entradas y `G = E[g gᵀ]` el gradiente de Fisher verdadero de la salida, en fp16 con escalas fp32. Para los expertos enrutados se guardan factores separados de `gate_up` y `down` (con `G` diagonal en `down`), además de los tokens por experto.

La caché QAD del modelo de 20B contiene 4.217 ventanas de 16.384 tokens con los top-64 logits del profesor bf16, junto con un conjunto de evaluación de referencia (`eval_20b_base.pt`, puntuado sobre el top-K del GGUF F16 propio en filas held-out). El redondeo K-FAC GPTQ se aplica al `gate_up` enrutado hacia IQ2_XXS, y los latentes de error por capa (`E6_latents/`) actúan como semilla para la destilación QAD posterior.

## Capacidades

Al no ser un modelo de inferencia, este repositorio no tiene capacidades de generación. Su utilidad para desarrolladores es la siguiente:

- Reproducción de escaleras de cuantización GGUF con redondeo K-FAC sobre los modelos Gemma-4 agentic de 26B y 20B.
- Siembra de experimentos QAD (quantization-aware distillation) a IQ2_XXS a partir de los latentes de error incluidos (`E6_latents/`).
- Verificación de identidad de checkpoint: cada factor o caché solo aplica al checkpoint exacto sobre el que se construyó, y cada etapa valida la identidad registrada.
- Datos de evaluación comparativa: informes JSON de PTQ/K-FAC por nivel de la escalera, logs (`twins.log`) y evaluaciones de la KL respecto al profesor bf16.
- Snapshots de memoria CUDA del entrenador (`bm888_probe/`) útiles para planificar reanudaciones de entrenamiento desde `last.pt`.

## Casos de uso

- Investigación en cuantización post-entrenamiento: los factores K-FAC permiten reproducir el redondeo GPTQ guiado por Fisher descrito en la documentación del proyecto y comparar metodologías de cuantización en modelos MoE.
- Destilación consciente de la cuantización: la caché QAD con top-64 logits del profesor bf16 sobre 4.217 ventanas de 16.384 tokens sirve como material de entrenamiento para destilar un modelo de 20B hacia IQ2_XXS.
- Construcción de modelos GGUF de bajo consumo: combinando los redondeos K-FAC con la semilla QAD se obtienen cuantizaciones IQ2_XXS de mejor fidelidad (KL 0,0669 frente a 0,0790 del método estándar), adecuadas para hardware con poca VRAM.
- Poda y reentrenamiento de MoE: la variante de 20B con 98 expertos podados del checkpoint de 26B ilustra un flujo de poda de expertos con factores K-FAC recalculados.
- Auditoría de pipelines de cuantización: los ficheros `published.json`, `shas`, `bytes_vs_kfac.txt` y los informes por nivel permiten verificar la trazabilidad y la identidad de cada artefacto en un pipeline de producción.
- Planificación de entrenamientos largos: los snapshots de memoria CUDA del probe `bm888_probe/` ayudan a estimar la memoria necesaria para reanudar entrenamientos desde checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento cuantitativo publicado es la divergencia KL respecto al profesor bf16 en el conjunto de evaluación held-out del modelo de 20B:

| Metodo | KL respecto al profesor bf16 |
|---|---|
| llama-quantize IQ2_XXS (referencia) | 0,0790 |
| K-FAC GPTQ IQ2_XXS | 0,0669 |

## Requisitos de hardware

- Este repositorio no se ejecuta como modelo; los requisitos dependen de los modelos base (26B-A4B y 20B) y del proceso de cuantización que se quiera reproducir.
- El repo completo ocupa 233 GB de disco; solo el directorio de factores K-FAC del modelo de 26B ya ocupa 81,7 GB y el de la variante de 20B unos 63 GB.
- La recopilación de factores y el redondeo K-FAC GPTQ requieren GPU con VRAM amplia (el probe de memoria CUDA se realizó sobre hardware con aceleración NVIDIA, según el directorio `bm888_probe/`); no se especifican modelos de GPU concretos.
- La inferencia de los modelos resultantes en IQ2_XXS es viable en GPUs de consumo, dado el tamaño reducido de la cuantización de 20B, aunque no se publican cifras de VRAM exactas.
- Despliegue de los modelos derivados: llama.cpp / llama-quantize (herramienta usada en los experimentos), y los GGUF publicados son compatibles con llama.cpp, Ollama, LM Studio y backends similares; no se menciona vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Este repositorio no es un modelo comparable, sino artefactos de cuantización. Como referencia, los modelos base asociados frente a alternativas de cuantización extrema de tamaño similar:

| Modelo | Tipo | Parametros | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-agentic (base de estos artefactos) | MoE agentic | 26B (~4B activos) | F16/GGUF | Apache-2.0 | Publicado en Hugging Face |
| gemma-4-20B-v9-agentic | MoE agentic podado | 20B | IQ2_XXS (via estos artefactos) | Apache-2.0 | Checkpoint referenciado, GGUF no incluido en este repo |
| Qwen3-30B-A3B (referencia de categoria) | MoE generalista | 30B (~3B activos) | variadas (GGUF, AWQ) | Apache-2.0 | Publicado en Hugging Face |

## Limitaciones y advertencias

- No es un modelo de inferencia: descargar este repo no permite ejecutar nada por sí mismo; se necesitan los checkpoints base y las herramientas de omk-model-optimizer.
- Los factores y cachés aplican exclusivamente al checkpoint exacto sobre el que se construyeron: cualquier desviación de identidad invalida los artefactos, y las etapas lo comprueban.
- La caché QAD del modelo de 26B (identidad `166c5ffbaa47fdda`) no está incluida en este repositorio, lo que limita la reproducción completa del pipeline de recopilación de factores.
- Algunos directorios (como `bm888_probe/`) son material de diagnóstico interno con utilidad limitada fuera del proyecto.
- Alucinaciones y sesgos: heredan de los modelos base Gemma-4 agentic; no se documentan evaluaciones de seguridad específicas en la model card.
- Licencia Apache-2.0, sin restricciones de uso comercial, pero conviene revisar la licencia de los modelos base originales de Gemma si se redistribuyen derivados.
- La documentación técnica detallada reside en el repositorio de GitHub del proyecto, no en la model card, por lo que reproducir los experimentos exige leer la documentación externa (K-FAC rounding §4-§6 y QAD).

## Enlaces

- Repositorio de artefactos: https://huggingface.co/ManniX-ITA/omk-qad-artifacts-gemma4-agentic
- Modelo base 26B: https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic
- GGUF del modelo 26B: https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic-GGUF
- Herramienta omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
- Documentación K-FAC rounding: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
- Documentación QAD: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/qad.md
