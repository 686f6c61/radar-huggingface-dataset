# lovetech-ai/line-segmenter-vit

## Resumen

`lovetech-ai/line-segmenter-vit` es un modelo de segmentación de imagen especializado en la detección de líneas de texto y diacríticos en documentos históricos impresos, incluyendo tipografías blackletter y fraktur. Lo desarrolla lovetech-ai y se construye sobre el encoder DINOv3 ViT-L/16 (`timm/vit_large_patch16_dinov3.lvd1689m`) afinado en `lovetech-ai/historical-print-encoder`, con un decodificador propio denominado AxialStrip combinado con BiGRUs de fila y columna.

El modelo se distribuye como un ensamblado de tres miembros ViT-L (306,86M, 310,25M y 306,86M parámetros) y está pensado como modelo profesor (teacher) para destilar modelos CNN más rápidos, como `lovetech-ai/line-segmenter` (23,9M parámetros, Apache-2.0). Su relevancia radica en que resuelve dos problemas clásicos de la segmentación de líneas en libros históricos: las particiones erróneas en los bordes de teselas horizontales (reducidas unas 5 veces gracias a la inferencia en tiras de ancho completo con RoPE continuo, hasta 3.072 px) y la omisión accidental de puntos vocálicos y signos de puntuación.

La licencia es la Meta DINOv3 License, lo que condiciona su uso comercial. El repositorio ocupa 3,7 GB y los pesos se empaquetan en `.safetensors` en fp32 sin pérdida (aproximadamente 1,22 GB por miembro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HPE-AxialStrip: `vit_large_patch16_dinov3` (RoPE, pirámide de 4 tomas en bloques [5, 11, 17, 23]) + decodificador AxialStrip 1/1 con fusión de skip y BiGRU de fila/columna |
| Parametros totales | 3 miembros: 306,86M (`m1`), 310,25M (`m2`), 306,86M (`m3`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ancho máximo de tira de inferencia `max_strip_w = 3.072 px` |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 `.safetensors`) |
| Idiomas soportados | multilingüe (documentos impresos históricos, incluidas tipografías blackletter y fraktur) |
| Licencia | Meta DINOv3 License (`dinov3-license`, `license: other`) |
| Formato de pesos | `.safetensors` fp32 sin pérdida (~1,22 GB por miembro; patch_embed congelado, 24 bloques ViT y decodificador fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `vit_large_patch16_dinov3.lvd1689m`, un ViT-L/16 con embeddings posicionales rotatorios 2D continuos (RoPE), afinado en el encoder propio `lovetech-ai/historical-print-encoder`. Sobre las características semánticas de cuatro bloques del ViT (5, 11, 17 y 23) se acopla un decodificador AxialStrip a resolución 1/1 que combina una pirámide de detalle en escala de grises de 1/1 a 1/8, convoluciones horizontales multi-escala (3×3, 1×7 y 1×15) y BiGRUs de fila y columna estabilizadas en FP32 a escalas 1/16 y 1/8. El ensamblado combina tres miembros de linajes SSL distintos: `m1` (pesos `w1`, `p56`), `m2` (`w2`, `p64`) y `m3` (`w1`, `p56`, con SSL de linaje cruzado).

La innovación principal es la inferencia en tiras de ancho completo (hasta 3.072 px) aprovechando el RoPE continuo de DINOv3, lo que elimina las costuras horizontales de teselas cuadradas que provocaban particiones de línea. Además, se aplica una ponderación desacoplada de la clase `omit` (`calibrated_omit=False`) que reduce en 73 veces la omisión accidental de puntos vocálicos y puntuación, alcanzando un 49,8 % de recall de omisión sobre reglas, bordes y transparencias reales. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica en un modelo de segmentación).

## Capacidades

- Segmentación de líneas de texto en columnas de libros históricos impresos, con inferencia en tiras de ancho completo de hasta 3.072 px sin costuras horizontales.
- Reconocimiento y atribución de diacríticos (puntos vocálicos, signos de puntuación) en tipografías blackletter y fraktur.
- Detección y supresión de ruido documental: reglas, bordes y transparencias de verso (clase `omit`).
- Funciona como modelo profesor para destilación: generación de objetivos suaves (soft targets) y probabilidades de alta calidad para entrenar modelos más pequeños.
- Capacidad multilingüe sobre documentos impresos históricos (el tag de idioma es `multilingual`; no se detallan idiomas concretos).
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo puramente de visión y segmentación.

## Casos de uso

- Digitalización de libros históricos: el modelo segmenta líneas y diacríticos en columnas de ancho completo (hasta 3.072 px) sin particiones por costuras, lo que reduce errores de corte antes de pasar las líneas a un motor OCR.
- Pipeline OCR para tipografías blackletter y fraktur: al preservar puntos vocálicos y puntuación (atribución de diacríticos con 25/1.914 errores en `marks_dev` y 30/1.624 en `marks_test`), mejora la tasa de caracteres correctos en textos góticos donde los OCR genéricos fallan.
- Generación de datos de entrenamiento por destilación: sus probabilidades en fp32 sirven como soft targets para entrenar el modelo CNN `lovetech-ai/line-segmenter` (23,9M), que iguala su precisión con 10×–17× más throughput.
- Investigación en segmentación documental: como techo de referencia (teacher) para comparar arquitecturas ViT frente a CNN en benchmarks de libros históricos.
- Archivística y bibliotecas digitales: procesamiento por lotes de colecciones con reglas, bordes y transparencias de verso, donde la calibración de la clase `omit` evita falsos positivos.
- Evaluación de calidad de digitalizaciones: detectar líneas mal segmentadas o diacríticos perdidos en escaneos existentes antes de reindexar el corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark / metrica | Ens-Super (3× ViT-L) | Ens-Super-Hybrid (50% Ens-Super + 50% W4) |
|---|---|---|
| fly-test (35 libros no vistos, 1.624 columnas, 68.644 líneas) — Clean-Line Rate agrupado | 93,53 % | 93,69 % |
| fly-test — Work-Macro Clean-Line Rate | 89,90 % | 90,00 % |
| fly-test — Strict Pixel-Exact Line Rate | 87,84 % | 87,90 % |
| synth_hist_bench_v1 (240 columnas, 5.649 líneas, 2.094 glifos en contacto, 183 fuentes) — Clean-Line Rate | 95,95 % | no disponible |
| synth_hist_bench_v1 — Work-Macro Clean-Line Rate | no disponible | 96,40 % |

Datos adicionales de la model card: en `fly_test` se registran 45 particiones de línea (frente a 47 de `R3` y 50 de `W2`), `RD=95` y 49,8 % de recall de omisión (1.608/3.230). En atribución de diacríticos: 25/1.914 (3/286 errores humanos) en `marks_dev` y 30/1.624 (6/269 humanos) en `marks_test`. El modelo destilado CNN `lovetech-ai/line-segmenter` alcanza 93,65 %–93,66 % en `fly_test` sellado con 0,2756 % de wCER OCR.

## Requisitos de hardware

- VRAM estimada: cada miembro ViT-L ocupa ~1,22 GB en fp32; el ensamblado completo de 3 miembros requiere aproximadamente 3,7 GB de pesos más activaciones. No hay datos publicados de VRAM pico con tiras de 3.072 px.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño (ViT-L de ~307M por miembro) es viable en GPU de gama alta con suficiente memoria para tiras anchas.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos (3,7 GB en fp32) es compatible con GPUs de consumo de 8–16 GB, pero no se especifica el pico de activaciones a ancho completo.
- Opciones de despliegue: `timm` (librería declarada), con dependencia de DINOv3; el autor recomienda usar `lovetech-ai/line-segmenter` para inferencia rápida en producción sin dependencia de ViT-L/timm/DINOv3.
- Latencia y throughput: no disponible; el autor indica que el modelo destilado CNN es 10×–17× más rápido que el ensamblado ViT-L.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto / ancho | Licencia | Rendimiento fly-test |
|---|---|---|---|---|---|
| `lovetech-ai/line-segmenter-vit` (Ens-Super) | 3× ~307–310M | ViT-L/16 DINOv3 + AxialStrip/BiGRU | tiras hasta 3.072 px | Meta DINOv3 License | 93,53 % clean / 89,90 % WM / 87,84 % strict |
| `lovetech-ai/line-segmenter` (destilado) | 23,9M | CNN + BiGRU | no disponible | Apache-2.0 | 93,65 %–93,66 % clean, 0,2756 % wCER OCR |
| `HPE Ens-R2` (versión anterior del autor) | no disponible | ViT-L/16 con teselas 768×768 | teselas 768×768 | no disponible | 92,66 % clean aprox. (+0,87 pp para Ens-Super) |
| `HPE R3` / `W2` (variantes citadas) | no disponible | ViT-L/16 | no disponible | no disponible | 47 y 50 particiones de línea (frente a 45 de Ens-Super) |

La comparativa se limita a variantes del mismo autor; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia Meta DINOv3 License (`license: other`): impone condiciones de uso y atribución (ver `LICENSE` y `NOTICE`); no es una licencia permisiva tipo Apache-2.0, por lo que conviene revisar las restricciones para uso comercial en producción.
- Sesgos conocidos: no disponible; el modelo está entrenado sobre libros históricos impresos y puede degradarse en documentos manuscritos, modernos o con layouts no representados.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de falsos positivos y negativos en la delimitación de líneas y diacríticos; las métricas strict pixel-exact (87,84 %–87,90 %) indican que aún hay margen de error a nivel de píxel.
- Limitaciones de contexto: la inferencia en tiras está acotada a `max_strip_w = 3.072 px`; columnas más anchas requerirían partición. No se detallan idiomas concretos pese al tag `multilingual`.
- Coste computacional: el ensamblado de 3 ViT-L es 10×–17× más lento que el CNN destilado; para producción se recomienda `lovetech-ai/line-segmenter`.
- Dependencia de runtime: requiere `timm` y soporte de DINOv3, lo que complica el despliegue frente a alternativas CNN.
- Benchmarks no verificados: todos los resultados del model-index figuran con `verified: false` y proceden de datasets propios del autor (`fly_test`, `synth_hist_bench_v1`), lo que limita la comparación directa con terceros.
- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia externa de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/line-segmenter-vit
- Modelo destilado recomendado para producción: https://huggingface.co/lovetech-ai/line-segmenter
- Encoder base afinado: https://huggingface.co/lovetech-ai/historical-print-encoder
- Backbone DINOv3: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia: `LICENSE` en el repositorio del modelo (Meta DINOv3 License)
- Atribución: `NOTICE` en el repositorio del modelo
