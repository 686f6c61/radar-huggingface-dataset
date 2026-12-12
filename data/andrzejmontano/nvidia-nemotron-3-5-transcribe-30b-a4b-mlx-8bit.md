# andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-8bit

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B es un modelo de reconocimiento automatico del habla (ASR) y comprension de audio desarrollado por NVIDIA. Este repositorio concreto es una cuantizacion comunitaria en formato MLX de 8 bits, publicada por el usuario andrzejmontano, pensada para ejecutarse en Apple Silicon. No es una version oficial de NVIDIA: los pesos son una conversion de precision mixta del checkpoint original en BF16, distribuida bajo la misma licencia OpenMDW 1.1.

El modelo original es un sistema offline de voz y audio que cubre transcripcion en 40 idiomas, transcripcion con atribucion de hablante (diarizacion) y marcas de tiempo por palabra, traduccion de voz y comprension de audio, con grabaciones de hasta una hora de duracion. La arquitectura combina un encoder de audio, un encoder de hablante y un backbone de lenguaje con mezcla de expertos (MoE) en el que solo se activa una fraccion de los parametros por token, ademas de mezcladores Mamba-2 y cabezas CTC de alineamiento.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ASR de gran tamano en hardware de consumo de Apple, algo imposible con el checkpoint BF16 original de 67,5 GB. Al mantener intactos el encoder de audio, el encoder de hablante y las cabezas de alineamiento, el comportamiento de transcripcion y diarizacion se mantiene fiel al original, con desviaciones pequenas atribuibles a la cuantizacion de las proyecciones de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre backbone de lenguaje con mixers Mamba-2, encoder de audio y encoder de hablante (model_type: nemo_speechlm) |
| Parametros totales | 11.666.674.981 (pesos safetensors del repositorio cuantizado) |
| Parametros activos | no disponible (el nombre indica A4B, es decir, aproximadamente 4B activos en el modelo original) |
| Longitud de contexto | no disponible; admite grabaciones de audio de hasta una hora |
| Tipos de cuantizacion | MLX affine, 8 bits, group size 64, escala y sesgo por grupo; solo se cuantizan las proyecciones de expertos enrutados (gate_and_up_projs / down_projs) |
| Idiomas soportados | 40 idiomas: cs, nl, en, fr, de, hi, it, ko, pl, pt, ru, sk, es, bg, hr, da, et, fi, hu, ja, lv, lt, ro, sl, sv, th, tr, uk, ar, bn, zh, el, he, id, mt, mr, tl, ta, te, vi |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), archivo unico model.safetensors de 38,8 GB; incluye quant_recipe.json y sidecar nemotron35_middleware.safetensors |

## Arquitectura y entrenamiento

El modelo original es un sistema multimodal de voz y audio. Su pila combina un encoder de audio, un encoder de hablante y un backbone de lenguaje basado en mezcla de expertos con elementos de Mamba-2 en los mixers, junto con expertos compartidos y cabezas dedicadas CTC y de diarizacion para producir marcas de tiempo por palabra y atribucion de hablante. El modelo procesa audio de forma offline, lo que le permite manejar grabaciones completas de hasta una hora en una sola pasada.

Esta conversion MLX no reentrena ni modifica la arquitectura: aplica cuantizacion afin de MLX (mx.quantize) a 8 bits con group size 64 unicamente sobre las proyecciones de los expertos enrutados del backbone de lenguaje (incluido el bloque MTP), que suponen aproximadamente 61 GB de los 67,5 GB del checkpoint BF16. El resto de componentes (encoder de audio, encoder de hablante, mixers Mamba-2, expertos compartidos, embeddings y LM head, cabezas CTC y de diarizacion, y el conector) permanecen en BF16. El resultado es un archivo de 38,8 GB. La herramienta de conversion fue mlx 0.32.0 y se verifico el error de desquantizacion contra los tensores originales en el momento de la conversion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla (ASR) en 40 idiomas, incluidos espanol, ingles, aleman, frances, chino, japones, arabe, hindi y coreano.
- Transcripcion con atribucion de hablante (diarizacion de hablantes) gracias al encoder de hablante y a la rama de diarizacion del sidecar.
- Marcas de tiempo a nivel de palabra mediante la cabeza CTC y el tokenizer de alineamiento incluido.
- Traduccion de voz (speech translation) segun la descripcion del modelo original.
- Comprension de audio (audio understanding) mas alla de la mera transcripcion.
- Procesamiento de grabaciones de hasta una hora de duracion en modo offline.
- Soporte multilingue amplio con 40 idiomas declarados en la model card.
- No se indica soporte de tool calling, function calling ni comportamiento de agente en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones de hasta una hora y generar transcripciones con marcas de tiempo por palabra, lo que facilita la busqueda y el corte de fragmentos en herramientas de documentacion colaborativa.
- Subtitulado y accesibilidad: la salida con timestamps por palabra permite generar subtitulos sincronizados para videos y contenido educativo, cubriendo audiencias en 40 idiomas.
- Diarizacion de entrevistas y podcasts: la atribucion de hablante integrada permite separar interlocutores en entrevistas, juicios orales o podcasts sin necesidad de un pipeline externo de diarizacion.
- Investigacion cualitativa y transcripcion de campo: investigadores que trabajan con grabaciones largas en varios idiomas pueden transcribir y etiquetar hablantes en un solo paso sobre un Mac con memoria unificada suficiente.
- Traduccion de contenido audiovisual: la capacidad de traduccion de voz permite generar versiones en otros idiomas de material ya grabado, util en medios y localizacion.
- Procesamiento local y privado: al ejecutarse en Apple Silicon con MLX, permite transcribir audio sensible (sanitario, legal) sin enviar datos a la nube, cumpliendo requisitos de privacidad.
- Analisis de audio para comprension: la capacidad de audio understanding permite extraer informacion semantica de grabaciones mas alla del texto literal, por ejemplo para clasificar o resumir contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para esta conversion MLX 8-bit en la informacion disponible. La model card indica que los numeros de benchmark del modelo original se midieron sobre pesos BF16 y remite a la model card original para consultarlos; no se reproducen aqui para no inventar cifras.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon; el checkpoint en formato MLX no se ejecuta en CUDA.
- Memoria unificada libre recomendada para esta variante de 8 bits: 64 GB (pesos de 38,8 GB mas margen para la longitud del audio).
- Variantes alternativas del mismo autor: 4 bits con 23,4 GB de pesos y minimo sugerido de 32 GB; 6 bits con 31,1 GB y minimo sugerido de 48 GB.
- No cabe en GPUs de consumo tipo RTX 4090 ni en tarjetas CUDA, ya que el formato MLX no es compatible con esos entornos.
- Opciones de despliegue: stacks de inferencia basados en MLX que implementen la arquitectura nemo_speechlm y entiendan la receta de cuantizacion. No es compatible de forma directa con vLLM, SGLang-Omni ni Transformers, que esperan el checkpoint BF16.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (BF16 original) | 30B totales, ~4B activos | hasta 1 hora de audio | 40 | OpenMDW 1.1 | BF16, CUDA (vLLM, SGLang-Omni, Transformers) |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B MLX 8-bit (este repo) | 11,67B en safetensors cuantizados | hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX 8-bit, Apple Silicon |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B MLX 4-bit | no disponible | hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX 4-bit, Apple Silicon |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B MLX 6-bit | no disponible | hasta 1 hora de audio | 40 | OpenMDW 1.1 | MLX 6-bit, Apple Silicon |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; las diferencias se limitan al tamano de pesos, el consumo de memoria y el error de cuantizacion esperado.

## Limitaciones y advertencias

- Esta version no es una publicacion oficial de NVIDIA; es una cuantizacion comunitaria y cualquier problema de conversion debe atribuirse al autor de la misma.
- La cuantizacion de las proyecciones de expertos introduce desviaciones pequenas respecto a BF16; la model card advierte de posibles diferencias en la calidad de transcripcion.
- El formato MLX no es compatible con vLLM, SGLang-Omni ni Transformers; requiere stacks de inferencia especificos para MLX y Apple Silicon.
- El sidecar nemotron35_middleware.safetensors es necesario para diarizacion y marcas de tiempo por palabra; eliminarlo rompe esas funcionalidades.
- Requiere 64 GB de memoria unificada en la variante de 8 bits, lo que excluye muchos Macs de gama media.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni robustez ante acentos o ruido en la informacion proporcionada.
- El uso comercial esta sujeto a la licencia OpenMDW 1.1; debe revisarse el texto completo antes de desplegar en produccion.
- La model card no documenta limites de contexto en tokens ni comportamiento con audios superiores a una hora.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-8bit
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Variante MLX 4-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-4bit
- Variante MLX 6-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-6bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
