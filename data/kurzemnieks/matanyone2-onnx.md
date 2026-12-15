# kurzemnieks/matanyone2-onnx

## Resumen

MatAnyone 2 es un modelo de *video matting* (segmentación alfa de primer plano en vídeo) desarrollado por el S-Lab de la Universidad Tecnológica de Nanyang, presentado en CVPR 2026 bajo el título "MatAnyone 2: Scaling Video Matting via a Learned Quality Evaluator". El modelo construye sobre MatAnyone y Cutie (Ho Kei Cheng et al.) y añade un evaluador de calidad aprendido para escalar el rendimiento del matting en vídeo.

Esta ficha corresponde a una exportación no oficial a ONNX realizada por el usuario kurzemnieks, pensada para el compositor gratuito ReComp, que ejecuta los grafos con ONNX Runtime (DirectML en Windows). Los pesos son los originales del release v1.0.0 de MatAnyone 2 (`matanyone2.pth`, 141.429.115 bytes), convertidos a formato ONNX sin modificar los pesos.

La relevancia de esta exportación es práctica: permite ejecutar un modelo de matting de vídeo de alta calidad en hardware de consumo con DirectML, sin depender de PyTorch, con grafos de altura y anchura libres (múltiplos de 16) y memoria GPU acotada mediante el troceado en bandas de la lectura de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de matting de vídeo con memoria (basada en MatAnyone y Cutie); grafos ONNX separados en encode, mask_encode, affinity, read_tail y decode |
| Parámetros totales | no disponible (pesos originales `matanyone2.pth` de 141.429.115 bytes; no se indica el número de parámetros) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; la memoria de vídeo mantiene el primer fotograma permanente y los cuatro últimos fotogramas de memoria, con un fotograma de memoria cada 5 fotogramas) |
| Tipos de cuantización | float32 (grafos publicados); float16 no publicado (diferencias de hasta 0,06 a 0,97) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | S-Lab License 1.0 (solo uso no comercial) |
| Formato de pesos | ONNX (opset 17, decode 18) |

## Arquitectura y entrenamiento

MatAnyone 2 es un modelo de segmentación/matting de vídeo con memoria, heredero de MatAnyone y Cutie. La exportación ONNX descompone la inferencia en cinco grafos: `ma2_encode` (extracción de características multiescala `f8`, `f4`, `f2`, `f1`, más `pix_feat` 1x256xhxw, `key` 1x64xhxw, `shrinkage` 1x1xhxw y `selection` 1x64xhxw), `ma2_mask_encode` (codificación de la máscara con memoria sensorial y resumen de objeto), `ma2_affinity` (lectura de memoria mediante similitud L2 anisotrópica, softmax top-30 y readout sobre una banda de B píxeles de consulta), `ma2_read_tail` y `ma2_decode` (que produce `alpha` 1x1xHxW en rango 0..1). La lectura de memoria se trocea en bandas para acotar la memoria GPU a cualquier resolución.

Los grafos tienen altura y anchura libres (múltiplos de 16), con `h = H/16` y `w = W/16`. La exportación requirió parches que no modifican los pesos: los redimensionados por área se convierten en average pooling, los redimensionados por factor de escala toman el tamaño de la forma trazada, `_get_aux_mask` usa un AND lógico en lugar de una escritura indexada, la codificación posicional se construye con un concat, y el sumarizador de objeto, las convoluciones de grupo, el FFN de píxel y la atención multi-cabeza se reescriben con los mismos pesos para mantener libres altura y anchura. No se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO en el entrenamiento original.

## Capacidades

- Matting de vídeo: genera un canal alfa (`alpha` 1x1xHxW, rango 0..1) por fotograma para separar primer plano y fondo.
- Segmentación de imagen y vídeo con memoria temporal: mantiene el primer fotograma permanente y los cuatro últimos fotogramas de memoria, con un fotograma de memoria cada 5 fotogramas.
- Memoria sensorial y memoria de objeto para consistencia temporal entre fotogramas.
- Resolución flexible: altura y anchura libres en múltiplos de 16.
- Inferencia con memoria GPU acotada mediante bandas en `ma2_affinity`.
- Ejecución con ONNX Runtime (DirectML en Windows), sin PyTorch.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Composición y edición de vídeo en ReComp: el modelo se ejecuta con ONNX Runtime y DirectML en Windows para extraer alfa de primer plano en tiempo real, aprovechando que los grafos admiten resoluciones variables en múltiplos de 16.
- Rotoscopia de alta resolución: a 1920x1088 rinde unos 230 ms por fotograma en una RTX 5090 con DirectML, lo que permite procesar planos de vídeo de forma práctica sin depender de PyTorch.
- Producción de vídeo en 1440p: a 2560x1440 rinde unos 530 ms por fotograma en RTX 5090, adecuado para pipelines de postproducción por lotes.
- Sustitución de fondos en vídeo: el canal alfa por fotograma permite componer el primer plano sobre fondos nuevos manteniendo la consistencia temporal gracias a la memoria de fotogramas.
- Integración en herramientas de edición open source: al ser grafos ONNX con entradas y salidas documentadas, se pueden integrar en compositores o pipelines personalizados que usen ONNX Runtime.
- Procesado por lotes de clips de resolución 1280x1088: a unos 160 ms por fotograma en RTX 5090, es viable procesar secuencias largas en modo offline.
- Prototipado de investigación en matting: la exportación sirve como referencia reproducible (commit `0079197acd6d16a741f71558809c06c586c579e0` y pesos con sha256 verificable) para comparar implementaciones ONNX frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye una verificación numérica de equivalencia entre la exportación ONNX y PyTorch:

| Medición | Valor |
|---|---|
| Diferencia máxima de alfa (ONNX Runtime DirectML vs PyTorch CPU, float32), 1280x1088 | 0,0021 |
| Diferencia máxima de alfa, tamaño de trabajo 720 | 0,0013 |
| Diferencia con grafos float16 | hasta 0,06 a 0,97 (no publicados) |
| Latencia RTX 5090, DirectML, 1280x1088 | ~160 ms por fotograma |
| Latencia RTX 5090, DirectML, 1920x1088 | ~230 ms por fotograma |
| Latencia RTX 5090, DirectML, 2560x1440 | ~530 ms por fotograma |

La verificación se realizó sobre 20 fotogramas de un plano de 1280x1080 con ONNX Runtime 1.24.4 (DirectML) frente a PyTorch en CPU con float32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,1 GB y los pesos originales pesan unos 141 MB en float32; la memoria adicional depende de la resolución y del tamaño de banda B en `ma2_affinity`, que se trocea precisamente para acotar el consumo.
- GPU recomendadas: los datos publicados corresponden a una RTX 5090 con DirectML, con latencias de 160 a 530 ms por fotograma según resolución. No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, según las mediciones en RTX 5090; no hay datos para otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime (DirectML en Windows), integrado en el compositor ReComp. También es posible usar otros backends de ONNX Runtime, aunque no se documentan.
- Latencia y throughput estimados: entre 160 ms y 530 ms por fotograma en RTX 5090 según resolución (1280x1088 a 2560x1440), lo que equivale aproximadamente a 1,9 a 6,25 fotogramas por segundo en esa GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para modelos de matting de vídeo comparables (como MatAnyone original o Cutie). La única referencia disponible es que MatAnyone 2 construye sobre MatAnyone y Cutie.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatAnyone 2 (ONNX, esta ficha) | no disponible | no aplica (memoria de vídeo) | ~160-530 ms/fotograma en RTX 5090 | S-Lab License 1.0 (no comercial) | Hugging Face (kurzemnieks/matanyone2-onnx) |
| MatAnyone | no disponible | no disponible | no disponible | no disponible | no disponible |
| Cutie | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia S-Lab License 1.0: uso exclusivamente no comercial. Cualquier uso comercial requiere permiso de los autores (© 2023 S-Lab).
- La exportación es no oficial: realizada por kurzemnieks a partir de los pesos originales; los términos de licencia originales siguen aplicándose a los archivos convertidos.
- Los grafos float16 no se publican porque las diferencias frente a PyTorch alcanzan de 0,06 a 0,97, lo que compromete la calidad del alfa.
- La lectura de memoria debe ejecutarse por bandas de píxeles de consulta en `ma2_affinity`; no hacerlo así puede desbordar la memoria GPU en resoluciones altas.
- El host debe gestionar la memoria de vídeo como en `InferenceCore` de MatAnyone 2 (primer fotograma permanente, cuatro últimos fotogramas de memoria, un fotograma de memoria cada 5 fotogramas, memoria sensorial y memoria de objeto); una gestión incorrecta degrada la consistencia temporal.
- Altura y anchura deben ser múltiplos de 16.
- No se han publicado benchmarks de calidad (métricas como SAD, MSE o dtSSD) en la información disponible.
- No hay datos sobre sesgos, idiomas ni comportamiento fuera del dominio de matting de vídeo.
- El modelo no procesa texto ni audio; no debe esperarse ninguna capacidad de razonamiento o generación textual.

## Enlaces

- Hugging Face: https://huggingface.co/kurzemnieks/matanyone2-onnx
- Repositorio original de MatAnyone 2: https://github.com/pq-yang/MatAnyone2 (commit `0079197acd6d16a741f71558809c06c586c579e0`)
- Paper: "MatAnyone 2: Scaling Video Matting via a Learned Quality Evaluator", Peiqing Yang, Shangchen Zhou, Kai Hao, Qingyi Tao; CVPR 2026; S-Lab, Nanyang Technological University (sin URL directa en la información disponible)
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face (S-Lab License 1.0, © 2023 S-Lab)
