# Fish-in-Quagmire/agile3d-spconv

## Resumen

El repositorio `agile3d-spconv`, publicado por el usuario Fish-in-Quagmire, contiene pesos para **AGILE3D** (Attention Guided Interactive Multi-object 3D Segmentation, ICLR 2024), un modelo de segmentación 3D interactiva de instancias sobre nubes de puntos de escena completa. El modelo procesa la nube de puntos del entorno completo con un único pase del backbone disperso 3D (`SpUNet`) y, a partir de ahí, refina en cada ronda de interacción la segmentación de todos los objetos de primer plano mediante un decodificador ligero de 3 capas tipo Click-Scene Transformer con competición mutua global entre instancias.

La particularidad del repositorio es que reimplementa AGILE3D sobre `Pointcept` y `spconv`, eliminando por completo la dependencia de `MinkowskiEngine` del código original. Incluye dos juegos de pesos: uno reentrenado desde cero sobre ScanNet v2 `train` (`iseg-agile3d-val.pth`, 40,59 M de parámetros, 488 MB) y una conversión sin pérdidas del checkpoint oficial (`checkpoint1099.converted.pth`, 39,29 M de parámetros, 157 MB). Ambos se han evaluado sobre ScanNet v2 `val` con protocolos multiobjeto, donde la reimplementación supera modestamente al checkpoint oficial.

El modelo resuelve el problema de la segmentación interactiva multiobjeto en 3D, habitual en robótica, realidad aumentada y anotación asistida de entornos escaneados. Frente a enfoques de segmentación objeto a objeto, la formulación multiobjeto con `mutex=True` reparte los clics entre instancias y reduce las interacciones necesarias para alcanzar un umbral de IoU (por ejemplo, 2,98 clics para NoC@80 en la reimplementación frente a 3,81 del checkpoint oficial).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone disperso 3D `SpUNet` (`SpUNet-v1m1-fpn` con 6 canales color + normal en el peso reentrenado; `SpUNetRes16UNet34C` con 3 canales color en el peso oficial convertido) + decodificador Click-Scene Transformer de 3 capas con competición mutua (`mutex=True`) |
| Parámetros totales | 40,59 M (`iseg-agile3d-val.pth`); 39,29 M (`checkpoint1099.converted.pth`) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada de nube de puntos 3D de escena completa, no texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo multimodal sobre nube de puntos, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); librería `pytorch`; exportación a GGUF u otros formatos no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AGILE3D: un backbone convolucional disperso (en las implementaciones de `spconv` es una U-Net disparsa, `SpUNet`) codifica la nube de puntos de la escena completa una sola vez por escena o por reescaneo. Posteriormente, cada ronda de interacción introduce clics y ejecuta 3 capas de Click-Scene Transformer, con atención entre los clics y el contexto de la escena, y aplica una competición mutua global entre todas las instancias de primer plano (`mutex=True`) para evitar solapamientos. El diseño, descrito en el paper ICLR 2024 de Yue et al., permite segmentar todos los objetos a la vez en lugar de evaluar cada objeto de forma independiente.

Los datos de entrenamiento disponibles son ScanNet v2 `train` para la reimplementación; no se detalla el número de tokens, la composición de instancias, ni si se aplicaron RLHF o DPO (el modelo no es de lenguaje y no tiene tal etapa). La conversión del checkpoint oficial `checkpoint1099.pth` se ha realizado mediante `convert_agile3d_ckpt.py`, un reordenamiento determinista de tensores para pasar de `MinkowskiEngine` a `spconv`, lo que mantiene la paridad numérica. La innovación destacable del repositorio es precisamente la eliminación de `MinkowskiEngine`, junto con el protocolo de evaluación en dos modos: escena completa (`InteractiveSegSceneTester`) y por objeto (`InteractiveSegTester`).

## Capacidades

- Segmentación 3D interactiva de instancias sobre nubes de puntos de escena completa.
- Segmentación multiobjeto simultánea mediante competición global entre instancias (`mutex=True`).
- Refinamiento iterativo por clics: soporta presupuestos de hasta 200 clics de entrenamiento y 1000 de evaluación.
- Codificación única de la escena: el backbone se ejecuta una vez y las interacciones posteriores solo actualizan el decodificador ligero.
- Compatibilidad con voxelización a 5 cm (configuración estándar) y alineamiento fino a la resolución original mediante mapeo inverso.
- Entrada basada en color y normal de superficie (6 canales) en el peso reentrenado, o solo color (3 canales) en el convertido.
- No dispone de capacidad de texto, razonamiento lingüístico, tool calling, agentes ni multilingüismo.

## Casos de uso

- Anotación asistida de escenas 3D: los clics guían la segmentación de todos los objetos de la escena a partir de una sola pasada del backbone, reduciendo el número de clics necesarios para etiquetar un escaneo completo.
- Robótica de manipulación: tras un escaneo, el modelo segmenta los objetos de la mesa de trabajo con clics mínimos (menos de 3 clics para NoC@80 en el protocolo de escena) y proporciona máscaras listas para planificar agarres.
- Realidad aumentada: permite seleccionar objetos del entorno con interacción táctil o gestual sobre una reconstrucción previa, manteniendo la coherencia entre instancias gracias a `mutex=True`.
- Interfaz de segmentación en herramientas de modelado o edificios escaneados: soporta repetición de escaneos sin recomputar el backbone, útil para usuarios que corrigen máscaras en varias iteraciones.
- Benchmark y evaluación de referencia: los dos checkpoints permiten reproducir la comparativa oficial ScanNet v2 `val` (mIoU_avg@1-20, NoC@50 a NoC@90) sobre 312 escenas y 4.364 objetos de primer plano.
- Integración en pipelines de `Pointcept`/`spconv`: la reimplementación elimina la dependencia de `MinkowskiEngine`, lo que simplifica el despliegue en entornos con CUDA actuales.
- Investigación sobre competición multiobjeto: la variante `InterObject3D` linkeada en el repositorio sirve como línea base binaria frente al enfoque multiobjeto.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados sobre ScanNet v2 `val` (312 escenas, voxelización a 5 cm). Protocolo 1: escena completa, 1 clic inicial por objeto, luego 1 clic en el error más profundo por ronda (`clicks_per_round=1`, presupuesto total `20 × M`).

| Modelo | mIoU_avg@1-20 | mIoU@1 | mIoU@5 | mIoU@20 | NoC@80 | NoC@90 |
|---|---:|---:|---:|---:|---:|---:|
| Checkpoint oficial convertido | 0.8557 | 0.6878 | 0.8511 | 0.8829 | 3.81 | 14.79 |
| Reimplementación (`iseg-agile3d-val.pth`) | 0.8705 | 0.7464 | 0.8644 | 0.8931 | 2.98 | 13.84 |
| Diferencia (reimpl. − oficial) | +0.0148 | +0.0585 | +0.0134 | +0.0102 | −0.82 | −0.94 |

Protocolo 2: por objeto (4.364 objetos), 20 rondas con `clicks_per_round="num_targets"`.

| Modelo | mIoU_avg@1-20 | mIoU@1 | mIoU@20 | NoC@80 | NoC@90 |
|---|---:|---:|---:|---:|---:|
| `InterObject3D` reimpl. (2 cm) | 0.7914 | 0.6465 | 0.8069 | 6.37 | 11.51 |
| Agile3D oficial convertido (5 cm) | 0.8509 | 0.6876 | 0.8835 | 5.29 | 10.57 |
| Agile3D reimpl. (5 cm) | 0.8653 | 0.7418 | 0.8922 | 4.66 | 10.02 |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. Los tamaños de peso (157 MB y 488 MB en `.pth`) sugieren que ambos caben en GPUs de consumo de 8-16 GB, aunque el `spconv` sobre nubes de puntos voxelizadas a 5 cm puede consumir memoria adicional proporcional al número de voxeles de la escena.
- GPU recomendadas: no disponibles en la documentación. La evaluación del protocolo de escena del checkpoint oficial indica `--num-gpus 1` y la de la reimplementación `--num-gpus 3`, pero no se especifica el modelo de GPU.
- Consumer GPU: teóricamente asequible por tamaño de pesos; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es `pytorch`, ejecutada a través de `Pointcept` (`tools/test.py`) con `spconv`. No hay mención a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | mIoU_avg@1-20 (ScanNet v2 val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Agile3D reimpl. (`agile3d-spconv`) | 40,59 M | Multiobjeto con `mutex` | 0.8705 (protocolo escena) | MIT | Repositorio HF y `ISeg3D` |
| Agile3D oficial (`checkpoint1099.pth`) | 39,29 M | Multiobjeto con `mutex` | 0.8557 (protocolo escena) | MIT | `github.com/ywyue/AGILE3D` |
| `InterObject3D` reimpl. (`interobject3d-spconv`) | No disponible | Binario objeto por objeto | 0.7914 (protocolo por objeto, 2 cm) | MIT (según ficha del repo) | Repositorio HF del mismo autor |
| Backbones de segmentación 3D no interactiva | No disponible | Segmentación semántica/instancia estática | No comparable | MIT/apache variable | Pointcept u otros |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ScanNet v2; no hay evidencia publicada de generalización a otros dominios (superficies al aire libre, nubes LiDAR de vehículo, escaneos con otros sensores).
- Los resultados de `checkpoint1099.converted.pth` provienen de una conversión determinista de un checkpoint entrenado con `MinkowskiEngine`; si la conversión falla o el orden de canales difiere, los resultados pueden cambiar.
- No hay información sobre sesgos del conjunto de datos de origen ni sobre su representatividad demográfica o geográfica.
- La competición `mutex=True` puede penalizar escenas con objetos solapados o muy ambiguos; no se cuantifica en la ficha.
- No se han publicado resultados sobre robustez a ruido de profundidad, cambios de iluminación ni oclusiones parciales.
- La licencia MIT del repositorio se aplica a los pesos y código publicados; el uso del checkpoint oficial convertido debe cumplir la licencia MIT del proyecto original.
- Cualquier uso comercial requiere revisar la licencia de ScanNet v2 y las condiciones de uso del dataset de entrenamiento, fuera del alcance de esta ficha.
- No hay garantía de rendimiento en entornos sin `spconv` actualizado; el autor no documenta una versión mínima.
- El modelo no admite entrada textual ni explicaciones; la segmentación depende del número y la colocación de clics.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fish-in-Quagmire/agile3d-spconv
- Paper AGILE3D (ICLR 2024): https://github.com/ywyue/AGILE3D (referencia al paper en la model card; arXiv no indicado)
- Código original: https://github.com/ywyue/AGILE3D
- Código de la reimplementación: https://github.com/yzj2019/ISeg3D
- Pointcept: https://github.com/Pointcept/Pointcept
- Repositorio comparativo `InterObject3D`: https://huggingface.co/Fish-in-Quagmire/interobject3d-spconv
- arXiv referenciado en tags: arxiv:2306.00977 (presente en los tags del repositorio)
