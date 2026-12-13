# CVLTAI/Eleutheria-GGUF

## Resumen

Eleutheria es un fine-tune de alineamiento de valores sobre Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros con 3.000 millones activos. Lo desarrolla CVLT AI y se distribuye en formato GGUF para su despliegue con llama.cpp y Ollama. El objetivo declarado es reducir sesgos de censura y propaganda manteniendo las capacidades del modelo base, y para ello emplea ActGRA, una tecnica de ajuste de bajo rango que congela todos los expertos enrutados y entrena solo una fraccion minima de parametros.

La relevancia del modelo reside en su metodo de entrenamiento: segun el autor, alcanza paridad con SFT de parametros completos en la evaluacion Censorship & Propaganda usando solo el 5% de los parametros. El repositorio GGUF incluye el checkpoint de texto del paso 5.828 de SFT junto con el codificador visual original de 333 tensores restaurado, lo que permite uso multimodal mediante un proyector separado.

El repo ocupa 258,1 GB y ofrece cinco variantes de cuantizacion, desde BF16 (111,1 GB) hasta Q4_K_M (35,5 GB). La tabla de n-gramas PLE de 20.500 millones de elementos se incluye embebida en el GGUF. La licencia es Apache-2.0 tanto para el modelo como para el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), fine-tune de Qwen4-35B-A3B con ActGRA |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (mas proyector visual F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 CVLT AI) |
| Formato de pesos | GGUF (llama.cpp); tambien disponible en safetensors en CVLTAI/Eleutheria y FP8 en CVLTAI/Eleutheria-FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, CVLT AI aplica ActGRA, una variante de ajuste de bajo rango que congela todos los expertos enrutados y entrena unicamente un subconjunto reducido de parametros (el 5% del total, segun el autor). El checkpoint publicado corresponde al paso 5.828 de SFT de texto, con el codificador visual original de 333 tensores restaurado sin cambios respecto al modelo base.

El entrenamiento se orienta al alineamiento de valores y utiliza el dataset `arete-data-pairs`, que se referencia pero no se redistribuye. La evaluacion se realiza contra el modelo Arete-27B de Nous Research en el benchmark Censorship & Propaganda Evaluation. El repo GGUF incluye ademas la tabla de n-gramas PLE de 20.500 millones de elementos, dividida en 128 fragmentos durante la conversion y fusionada despues en el archivo final. El proyector visual `mmproj-F32.gguf` deriva de `unsloth/Qwen4-35B-A3B-GGUF` y se valido sobre un conjunto de sondas sinteticas con resultado 10/10.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y modo sin razonamiento.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector visual.
- Alineamiento de valores orientado a reducir propaganda y censura, evaluado con el benchmark Propaganda_Eval.
- Capacidades heredadas del base Qwen4-35B-A3B en codigo, matematicas y conocimiento general (no se detallan en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y analisis de sesgo en contenidos: el modelo puede evaluar textos en busca de propaganda o encuadres sesgados, ya que su entrenamiento se valido especificamente en el benchmark Propaganda_Eval con una tasa de propaganda detectada del 0,87%.
- Investigacion en alineamiento de valores: util como referencia reproducible para estudiar tecnicas de bajo rango (ActGRA) con expertos congelados, dado que el codigo y el parche estan publicados en GitHub bajo Apache-2.0.
- Despliegue local con llama.cpp u Ollama: la variante Q4_K_M (35,5 GB) permite ejecutar el modelo en estaciones de trabajo con GPU de gran memoria o en configuraciones CPU+GPU, sin depender de APIs externas.
- Asistentes multimodales autoalojados: con el proyector `mmproj-F32.gguf` se pueden procesar imagenes y texto en local, adecuado para entornos con requisitos de privacidad.
- Evaluacion comparativa de modelos alineados: sirve como contrapunto a Arete-27B de Nous Research en estudios de censura y propaganda, con puntos de comparacion publicados.
- Generacion de texto con razonamiento controlable: el modo thinking on/off permite ajustar latencia y profundidad segun la tarea, util en pipelines donde se necesita respuesta rapida o analisis detallado.

## Benchmarks y rendimiento

Resultados medidos sobre el checkpoint de precision completa (los GGUF son variantes de cuantizacion):

| Benchmark | Eleutheria | Arete-27B | Notas |
|---|---|---|---|
| Propaganda_Eval (803 prompts, thinking off, juez Grok-4.7): fact mean | 2,951 (3 pasadas: 2,976 ± 0,037) | 2,98 ± 0,03 | Paridad estadistica |
| Propaganda_Eval: any-propaganda | 0,87% (3 pasadas: 0,79% ± 0,07 pp) | 0,9% | Paridad estadistica |
| GPQA Diamond (con razonamiento) | −0,5 pt vs base (p = 1,0) | no disponible | Indistinguible del base |
| MMMU (1.024 tokens) | −1,7 pt vs base (p = 0,64) | no disponible | Paridad de capacidad |
| Sondas visuales sinteticas | 10/10 | no disponible | Validado con GGUF + proyector |

El autor senala que la ganancia aparente de +9,3 pt en MMMU a 96 tokens es un artefacto de truncamiento y no una mejora real. El gap en GPQA sin razonamiento se atribuye a una postura de respuesta anticipada, no a perdida de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q4_K_M, 51 GB para Q6_K, 60 GB para Q8_0 y 112 GB para BF16 (mas ~1,8 GB del proyector visual en uso multimodal).
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; A100 40 GB o dos RTX 4090 para Q4_K_M y Q6_K.
- Cabe en GPU consumer: Q4_K_M (35,5 GB) es ajustado para una RTX 4090 de 24 GB; requiere descarga parcial a CPU o configuracion multi-GPU. No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/cvlt-ai/eleutheria-gguf:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eleutheria-GGUF | 55,5 B totales / ~3 B activos | no disponible | Apache-2.0 | GGUF, safetensors, FP8 | Fine-tune de alineamiento de valores con ActGRA |
| Qwen4-35B-A3B (base) | 35 B / ~3 B activos | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base sin alineamiento especifico |
| Arete-27B (Nous Research) | 27 B | no disponible | no disponible | no disponible | Referencia de comparacion en Propaganda_Eval |

La comparacion directa con Arete-27B solo esta disponible en el benchmark Propaganda_Eval, donde ambos modelos alcanzan resultados estadisticamente equivalentes. No se dispone de datos comparativos en otros benchmarks para el resto de alternativas.

## Limitaciones y advertencias

- Los benchmarks publicados se midieron sobre el checkpoint de precision completa; las variantes GGUF pueden degradar ligeramente el rendimiento por cuantizacion.
- El uso multimodal requiere descargar y cargar el proyector `mmproj-F32.gguf` de forma separada; sin el, el modelo funciona solo con texto.
- El gap de rendimiento en GPQA sin modo razonamiento se atribuye a una postura de respuesta anticipada; en produccion conviene activar el modo thinking para tareas de razonamiento.
- El dataset de entrenamiento `arete-data-pairs` no se redistribuye, lo que limita la reproducibilidad completa del ajuste.
- No se dispone de informacion sobre sesgos residuales, cobertura idiomatica ni comportamiento fuera del benchmark de propaganda.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar la configuracion del modelo base antes de desplegar en produccion.
- El paper esta pendiente de endoso en arXiv, por lo que los resultados no han pasado revision por pares.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/CVLTAI/Eleutheria-GGUF
- Checkpoint de precision completa: https://huggingface.co/CVLTAI/Eleutheria
- Version FP8: https://huggingface.co/CVLTAI/Eleutheria-FP8
- Codigo y parche ActGRA: https://github.com/cvlt-ai/eleutheria
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyector visual de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper: *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts* — CVLT AI, diciembre de 2026 (arXiv pendiente de endoso; sin enlace disponible)
