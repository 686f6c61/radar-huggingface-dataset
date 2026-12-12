# andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-4bit

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B es un modelo de reconocimiento automatico del habla (ASR) y comprension de audio de NVIDIA, publicado como checkpoint abierto. Esta ficha describe concretamente la cuantizacion comunitaria en formato MLX de 4 bits realizada por el usuario andrzejmontano, pensada para ejecutarse en Apple Silicon. No es una publicacion oficial de NVIDIA: se trata de una conversion de los pesos originales bajo la misma licencia OpenMDW 1.1.

El modelo base combina un codificador de audio y un backbone de lenguaje con arquitectura Mixture-of-Experts (MoE) y mezcladores Mamba-2, con 30.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (denominacion A4B). Ofrece transcripcion en 40 idiomas, transcripcion con atribucion de hablante (diarizacion), marcas de tiempo a nivel de palabra, traduccion de voz y comprension de audio, con soporte de grabaciones de hasta una hora.

La relevancia de esta version concreta es practica: reduce el checkpoint original de 67,5 GB en BF16 a 23,4 GB cuantizando unicamente las proyecciones de los expertos enrutados del backbone, manteniendo en BF16 el codificador de audio, el codificador de hablante, los mezcladores Mamba-2, los expertos compartidos y las cabeceras de alineacion. Esto permite ejecutar un modelo de esta categoria en Macs con 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone de lenguaje (mezcladores Mamba-2) + codificador de audio + codificador de hablante; model_type nemo_speechlm |
| Parametros totales | 30B en el modelo base (A4B); el checkpoint safetensors de esta conversion declara 7.835.178.277 parametros almacenados |
| Parametros activos | ~4B (denominacion A4B del modelo base) |
| Longitud de contexto | no disponible (soporta grabaciones de hasta una hora) |
| Tipos de cuantizacion | MLX affine 4 bits, group size 64 (solo expertos enrutados); resto en BF16 |
| Idiomas soportados | 40 idiomas: cs, nl, en, fr, de, hi, it, ko, pl, pt, ru, sk, es, bg, hr, da, et, fi, hu, ja, lv, lt, ro, sl, sv, th, tr, uk, ar, bn, zh, el, he, id, mt, mr, tl, ta, te, vi |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), fichero unico de 23,4 GB + sidecar de diarizacion/CTC de 400 MB |

## Arquitectura y entrenamiento

El modelo base es un sistema de audio-lenguaje. El backbone de lenguaje emplea una arquitectura Mixture-of-Experts con proyecciones gate_and_up y down por experto, combinada con mezcladores Mamba-2, expertos compartidos y un bloque MTP (multi-token prediction). A esto se anaden un codificador de audio, un codificador de hablante, cabeceras CTC y de diarizacion, y un conector entre modalidades. La denominacion 30B-A4B indica 30.000 millones de parametros totales con unos 4.000 millones activos por token.

Esta conversion concreta solo cuantiza las proyecciones de los expertos enrutados (gate_and_up_projs y down_projs) del backbone y del bloque MTP, que suponen aproximadamente 61 GB de los 67,5 GB del checkpoint BF16. El resto se conserva en BF16. La cuantizacion se realizo con mlx 0.32.0 mediante mx.quantize en 4 bits con group size 64 y escala y sesgo por grupo, verificando el error de desquantizacion contra los tensores originales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla en 40 idiomas.
- Transcripcion con atribucion de hablante (diarizacion de hablantes).
- Marcas de tiempo a nivel de palabra.
- Traduccion de voz (speech translation).
- Comprension de audio.
- Procesamiento de grabaciones de hasta una hora de duracion.
- Procesamiento offline (no en streaming, segun la descripcion del modelo base).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no documentado para este modelo).

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones de hasta una hora y generar transcripciones con marcas de tiempo por palabra, lo que facilita la revision y la busqueda dentro del texto.
- Diarizacion en entrevistas y podcasts: la cabecera de diarizacion y el sidecar incluido permiten atribuir cada intervencion a su hablante, util para generar transcripciones etiquetadas.
- Subtitulado multilingue: con soporte de 40 idiomas y marcas de tiempo por palabra, se puede usar para generar subtitulos sincronizados en produccion de video.
- Traduccion de contenido audiovisual: la capacidad de speech translation permite generar transcripciones traducidas de material en otros idiomas sin pipeline separado de ASR y traduccion.
- Analisis de llamadas de atencion al cliente: la transcripcion con hablantes y timestamps permite auditar conversaciones, medir tiempos de intervencion y extraer metricas de calidad.
- Investigacion en linguistica y corpus orales: la cobertura de 40 idiomas y la salida alineada a nivel de palabra facilitan la creacion de corpus anotados.
- Procesamiento local en Apple Silicon: al ser un checkpoint MLX 4-bit de 23,4 GB, permite ejecutar ASR y diarizacion en un Mac con 32 GB de memoria unificada sin depender de servicios en la nube, util para datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion. La model card indica que los numeros de benchmark del modelo original se midieron sobre pesos BF16 y remite a la model card original para consultarlos. No se inventan cifras.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (checkpoint en formato MLX; no funciona en CUDA).
- Memoria unificada minima sugerida para esta variante 4-bit: 32 GB (pesos de 23,4 GB mas margen para la longitud del audio).
- Variante 6-bit: 31,1 GB de pesos, 48 GB sugeridos.
- Variante 8-bit: 38,8 GB de pesos, 64 GB sugeridos.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable a este checkpoint; requeriria el BF16 original.
- Despliegue: stacks de inferencia basados en MLX que implementen model_type nemo_speechlm y lean quant_recipe.json. No es compatible como sustituto directo en vLLM, SGLang-Omni ni Transformers, que esperan el checkpoint BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B (MLX 4-bit, esta ficha) | 30B totales, ~4B activos | grabaciones hasta 1 h | 40 | OpenMDW 1.1 | MLX safetensors, 23,4 GB |
| Nemotron-3.5-Transcribe-30B-A4B (BF16 original) | 30B totales, ~4B activos | grabaciones hasta 1 h | 40 | OpenMDW 1.1 | safetensors BF16, 67,5 GB |
| Nemotron-3.5-Transcribe-30B-A4B (MLX 6-bit) | 30B totales, ~4B activos | grabaciones hasta 1 h | 40 | OpenMDW 1.1 | MLX safetensors, 31,1 GB |
| Nemotron-3.5-Transcribe-30B-A4B (MLX 8-bit) | 30B totales, ~4B activos | grabaciones hasta 1 h | 40 | OpenMDW 1.1 | MLX safetensors, 38,8 GB |

No se dispone de datos de rendimiento comparado con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; es una conversion comunitaria. La calidad puede diferir de la del checkpoint BF16.
- La cuantizacion 4-bit de los expertos enrutados introduce pequenas desviaciones respecto a BF16; los benchmarks del modelo original no aplican directamente a esta variante.
- Solo funciona en Apple Silicon; no es compatible con CUDA ni con los flujos vLLM, SGLang-Omni o Transformers descritos en la model card original.
- Modelo offline: no esta disenado para transcripcion en streaming en tiempo real.
- Riesgo de alusiones y errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes: no cuantificado en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada.
- El sidecar nemotron35_middleware.safetensors (400 MB) es necesario para diarizacion y marcas de tiempo por palabra; eliminarlo desactiva esas tareas.
- Uso comercial sujeto a la OpenMDW License Agreement 1.1; revisar los terminos y los avisos de terceros (THIRD_PARTY_NOTICES.md, licenses/) antes de desplegar en produccion.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-4bit
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Variante 6-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-6bit
- Variante 8-bit: https://huggingface.co/andrzejmontano/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-mlx-8bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
