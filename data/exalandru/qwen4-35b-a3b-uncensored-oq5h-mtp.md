# exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5h-mtp es una cuantizacion de 5 bits en formato oQ (oMLX Quantized) del modelo Qwen4 35B A3B, un transformer de mezcla de expertos (MoE) con vision, desarrollado originalmente por Alibaba Qwen y modificado por OpenUncensored para eliminar los rechazos mediante ablacion direccional. Esta version concreta la publica el usuario exalandru e incluye la cabeza MTP (multi-token prediction) actualizada de Qwen del 7 de diciembre de 2026, que habilita decodificacion especulativa.

El modelo base combina 35B parametros totales con solo 3B activos por token, lo que permite una inferencia mucho mas rapida que un denso del mismo tamano, y anade una torre de vision para tareas image-text-to-text. La cuantizacion oQ5h es de precision mixta y esta calibrada con imatrix sobre un dataset de codigo multilingue, con lo que preserva la calidad en las capas sensibles mientras reduce el peso en disco a 41,8 GB.

Es relevante ahora porque ofrece, en un unico checkpoint de 5 bits, tres cosas dificiles de combinar: contexto de 1M tokens, capacidad vision-language y una cabeza MTP funcional que acelera la decodificacion entre 1,4x y 2,1x. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion clasica), torre de vision y cabeza MTP |
| Parametros totales | 56,82B en el checkpoint cuantizado (35B en el modelo base segun nomenclatura; el recuento incluye tabla n-gram y cabeza MTP) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ5h (precision mixta: 5-bit afín con pesos sensibles a 6-bit y 8-bit; normas y router en BF16) |
| Idiomas soportados | no disponible (el dataset de calibracion es multilingue con codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx, formato oQh de oMLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un experto compartido, combinado con capas DeltaNet (atencion lineal) y atencion clasica. Incluye una torre de vision de 0,45B parametros en BF16, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP de 0,86B para decodificacion especulativa. La ablacion direccional aplicada por OpenUncensored modifica los escritores residuales de las capas 8 a 33 para eliminar los rechazos.

Los datos de entrenamiento originales del modelo base no se detallan en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion oQ5h se calibro con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) usando oMLX v0.8.5, y la cabeza MTP se recuantizo con oMLX v0.8.6rc1. La innovacion principal es la cabeza MTP actualizada, que permite decodificacion especulativa con ganancias de 1,4x a 2,1x sin alterar la salida.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable via `reasoning_effort: off`).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante torre de vision integrada.
- Generacion de codigo y matematicas, con calibracion de cuantizacion orientada a codigo multilingue.
- Decodificacion especulativa mediante cabeza MTP, con velocidad de decodificacion mejorada.
- Capacidades multilingues (idiomas exactos no disponibles).
- Comportamiento sin rechazos (uncensored/abliterated) verificado con 1/100 rechazos en JBB-Behaviors para esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 1M tokens permite procesar informes extensos con figuras y tablas en una sola pasada, algo inviable en modelos de 128K.
- Generacion de codigo en produccion: la calibracion imatrix sobre codigo multilingue y la velocidad de decodificacion con MTP lo hacen adecuado para asistentes de programacion en local sobre Apple Silicon.
- Procesamiento de imagenes medicas o tecnicas: la torre de vision en BF16 preserva la calidad de representacion visual para tareas de descripcion y extraccion de informacion.
- Investigacion sobre alineacion y seguridad: la version uncensored permite estudiar comportamientos sin rechazos en entornos controlados, con la advertencia de que requiere supervision humana.
- Despliegue en estaciones de trabajo Mac: el formato oQh y la libreria mlx permiten ejecutar un MoE de 35B en un M3 Ultra con 41,8 GB en disco.
- Traduccion y generacion multilingue de codigo: el dataset de calibracion multilingue sugiere buen rendimiento en mezclas de idiomas y lenguajes de programacion.
- Prototipado rapido de aplicaciones vision-language: la decodificacion especulativa reduce la latencia en iteraciones interactivas.

## Benchmarks y rendimiento

Los unicos datos disponibles son la tasa de rechazos y el MMLU parcial del modelo base, ademas de la velocidad de decodificacion.

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ5h (esta cuantizacion) |
|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off / on) | 97 / 99 | 2 / 1 | 1 / 100 (thinking off) |
| MMLU (300 preguntas, thinking off) | 70 (dato truncado en la model card) | no disponible | no disponible |
| Decodificacion (tok/s, M3 Ultra, greedy) | no disponible | no disponible | 143 con MTP (frente a 81 sin especulacion) |

No se han publicado resultados de MMLU, HumanEval o GSM8K para esta cuantizacion concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 41,8 GB en disco (38,95 GiB); en inferencia se necesita espacio adicional para KV cache, que puede cuantizarse a 8-bit afín.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra medido); para CUDA no hay datos de compatibilidad con oMLX.
- Cabe en consumer GPU: no disponible para GPUs NVIDIA consumer; en Apple Silicon requiere al menos 48 GB de memoria unificada.
- Opciones de despliegue: oMLX 0.8.5 o superior (obligatorio para el formato oQh), con Trust Remote Code activado.
- Latencia y throughput: 143 tok/s de decodificacion en M3 Ultra con MTP y KV cache en 8-bit; 81 tok/s sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp (este) | 35B MoE (3B activos) | 1M | Si | Apache 2.0 | oQh (mlx) |
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp | 35B MoE (3B activos) | 1M | Si | Apache 2.0 | oQh (mlx) |
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 35B MoE (3B activos) | 1M | Si | Apache 2.0 | oQh (mlx) |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1M | Si | Apache 2.0 | safetensors BF16 |

Las versiones oQ4h, oQ6h y oQ8h del mismo autor ofrecen el mismo modelo con distinto equilibrio precision/tamano; el oQ5h es el punto intermedio. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: la ablacion elimina los rechazos, lo que implica riesgo de generar contenido danino; requiere filtros externos y supervision en produccion.
- La model card de OpenUncensored advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; a 5-6 bits el riesgo existe pero la verificacion muestra 1/100 rechazos.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Requiere oMLX 0.8.5 o superior y Trust Remote Code activado, lo que limita su portabilidad a otros runtimes.
- Idiomas soportados no especificados; el rendimiento fuera de ingles y chino no esta documentado.
- El dato de MMLU del modelo base esta truncado en la model card (70), sin valor completo verificable.
- El recuento de parametros del checkpoint (56,82B) incluye tabla n-gram y cabeza MTP, por lo que no debe interpretarse como el tamano del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Version oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Version oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
