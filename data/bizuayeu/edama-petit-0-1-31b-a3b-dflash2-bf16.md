# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16

## Resumen

`edama-petit-0.1-31b-a3b-DFlash2-BF16` es un modelo borrador (drafter) para decodificacion especulativa basado en la arquitectura DFlash2, desarrollado por el usuario de Hugging Face Bizuayeu como proyecto comunitario independiente. Su funcion no es generar respuestas por si mismo, sino proponer bloques de hasta 7 tokens que el modelo objetivo `edama-petit-0.1-31b-a3b` (de Third Intelligence) verifica uno a uno, de modo que la salida final contiene exactamente los mismos tokens que sin el borrador; solo cambia la velocidad de generacion.

El modelo tiene 494 millones de parametros en BF16 (989 MB) y lee los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo. En pruebas sobre una GPU NVIDIA GB10 con el objetivo cuantizado a NVFP4, acelera la generacion de 58,9 a 83,5 tok/s de media (1,42x), con picos de 1,67x en matematicas. Es relevante porque demuestra una via practica de acelerar modelos de razonamiento de ~31B en hardware de consumo profesional sin alterar la calidad de las respuestas.

Es un modelo exclusivamente compatible con `edama-petit-0.1-31b-a3b`, entrenado desde cero con pesos BF16 y publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas, 32 cabezas, hidden size 2.688, ventana deslizante de 2.048 |
| Parametros totales | 494 M (494.438.144 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; el objetivo si es A3B) |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el borrador; el contexto efectivo depende del modelo objetivo |
| Tipos de cuantizacion | BF16 (pesos publicados); el objetivo medido usa NVFP4 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 989 MB) |

## Arquitectura y entrenamiento

El borrador sigue la arquitectura `DFlash2DraftModel`, con 5 capas transformer, 32 cabezas de atencion, dimension oculta de 2.688 y atencion de ventana deslizante de 2.048 tokens. Propone bloques de 8 posiciones (7 tokens de borrador por ronda) y consume los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo `edama-petit-0.1-31b-a3b`. No incluye embedding ni cabeza de salida propios: reutiliza los del modelo objetivo. Su forma sigue el diseno del drafter DFlash2 de leventct para Nemotron Cascade 3, pero los pesos se entrenaron desde cero.

El entrenamiento uso 90.721 respuestas generadas por el propio `edama-petit` en modo greedy con NVFP4 (94 millones de tokens): 47.748 de chat, 12.087 en japones, 10.845 de codigo, 10.397 de ciencia y 9.644 de matematicas, con un 68 % en modo thinking activado. Los prompts provienen de `nvidia/Nemotron-Post-Training-Dataset-v2` (solo filas CC BY 4.0) y las respuestas se publicaron en `Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-train-data` (265 reservadas para evaluacion). Se realizaron seis ejecuciones consecutivas con NVIDIA Model Optimizer: cinco en una GB10 y la ultima en cuatro GB10, con 5.668 pasos de 32 respuestas y dos pasadas sobre el texto. Se conservo la exportacion con mejor puntuacion en respuestas reservadas.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por ronda que el modelo objetivo verifica, garantizando identidad de tokens en la salida.
- Aceleracion de inferencia greedy en un solo stream sobre el objetivo `edama-petit-0.1-31b-a3b-nvfp4`.
- Compatibilidad con modo thinking activado y desactivado del modelo objetivo.
- Soporte de dominios medidos: matematicas, japones, codigo, ciencia y chat abierto.
- Integracion con el motor TensorFold (rama de desarrollo; issue #11130).
- No genera texto por si mismo, no soporta tool calling ni agentes de forma directa, y no es multilingue fuera de ja/en.

## Casos de uso

- Aceleracion de inferencia local de razonamiento: desplegar `edama-petit-0.1-31b-a3b-nvfp4` en una GB10 con este drafter para pasar de 58,9 a 83,5 tok/s de media en modo greedy, util en entornos de desarrollo con hardware limitado.
- Generacion de codigo asistida en local: el dominio de codigo alcanza 85,9 tok/s frente a 58,7 sin borrador (1,46x), adecuado para autocompletado o generacion de funciones en IDE con latencia reducida.
- Razonamiento matematico interactivo: el mayor incremento medido (98,5 tok/s, 1,67x) lo hace apto para herramientas de resolucion paso a paso donde el usuario espera respuestas largas con thinking.
- Procesamiento por lotes de prompts japoneses: 89,1 tok/s en japones (1,52x) permite acelerar tareas de traduccion o generacion de contenido en ese idioma en un unico stream.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo y su dataset de entrenamiento publicados permiten reproducir experimentos de drafters DFlash2 sobre modelos Qwen3.
- Investigacion en optimizacion de inferencia: sirve como referencia para estudiar el compromiso entre tasa de aceptacion de borradores (3,72 tokens por bloque en estimacion offline) y velocidad real en servidor.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA GB10 (128 GB) con `edama-petit-0.1-31b-a3b-nvfp4`, un stream, greedy, hasta 512 tokens nuevos, 60 prompts no usados en entrenamiento, thinking on y off combinados:

| Dominio | Sin borradores (tok/s) | Copias de prompt (tok/s) | Este drafter + copias (tok/s) | Mejora vs sin borradores |
|---|---|---|---|---|
| Matematicas | 59,0 | 61,6 | 98,5 | 1,67x |
| Japones | 58,8 | 60,7 | 89,1 | 1,52x |
| Codigo | 58,7 | 59,3 | 85,9 | 1,46x |
| Ciencia | 58,9 | 60,1 | 77,3 | 1,31x |
| Chat | 59,0 | 60,3 | 70,0 | 1,19x |
| Total | 58,9 | 60,4 | 83,5 | 1,42x |

Precision de los borradores: estimacion offline sobre 384 respuestas reservadas con 3,72 tokens aceptados por bloque de media (2,87 en chat); la version anterior lograba 3,52 (2,66 en chat). En ejecucion servida, cada ronda aporto 2,78 tokens (2,00 en chat). Con 4 u 8 streams simultaneos no hay ganancia (0,98x y 0,99x).

## Requisitos de hardware

- VRAM del drafter: 989 MB en BF16; debe sumarse la VRAM del modelo objetivo `edama-petit-0.1-31b-a3b` (31B totales, 3B activos en NVFP4).
- GPU medida: NVIDIA GB10 con 128 GB, Linux.
- Windows con tarjeta NVIDIA: se espera que funcione cuando TensorFold integre el cambio, no probado.
- Mac: no soportado (TensorFold no tiene ruta Metal para DFlash2 en esta familia).
- Motor de despliegue: TensorFold en rama de desarrollo (issue #11130); no hay release publicada que lo ejecute todavia.
- Throughput medido: 83,5 tok/s de media en un stream greedy con el objetivo NVFP4; sin ganancia con multiples streams.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Licencia | Estado |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-DFlash2-BF16 | Drafter DFlash2 para edama-petit | 494 M | Apache-2.0 | Publicado, sin motor liberado |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter DFlash2 para Nemotron Cascade 3 | no disponible | no disponible | Referencia de diseno |
| edama-petit-0.1-31b-a3b (objetivo) | Modelo de razonamiento ja/en | 31B (3B activos) | Apache-2.0 | Publicado por Third Intelligence |

No se dispone de datos de rendimiento de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con `edama-petit-0.1-31b-a3b`; no es transferible a otros modelos.
- Entrenado y medido en modo greedy; no se ha medido la velocidad con muestreo (sampling).
- En chat abierto la ganancia es minima (1,19x) y la respuesta de chat mas lenta fue un 5 % mas lenta que sin borradores; respuestas de pocos tokens pueden tardar hasta ~60 ms mas.
- Sin ganancia con 4 u 8 streams concurrentes (0,98x y 0,99x).
- No mejora ni la calidad ni la seguridad de las respuestas del modelo objetivo; hereda sus limitaciones.
- No hay ningun motor publicado que lo ejecute todavia; requiere la rama de desarrollo de TensorFold.
- Soporte de plataformas limitado: solo Linux en GB10 medido; Windows sin probar; Mac no soportado.
- Los prompts de entrenamiento provienen de Nemotron-Post-Training-Dataset-v2 (CC BY 4.0), cuya model card advierte de posibles implicaciones de licencias Qwen y DeepSeek (los archivos enlazados son Apache-2.0 y MIT).
- Proyecto comunitario independiente, no es una publicacion oficial de Third Intelligence.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Dataset de entrenamiento: https://huggingface.co/datasets/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-train-data
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Issue de integracion: https://github.com/ashhart/TensorFold/issues/11130
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Drafter de referencia: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
