# Fish-in-Quagmire/agile3d-spconv

## Resumen

Agile3D es un modelo de segmentación interactiva multiobjeto de nubes de puntos 3D presentado en ICLR 2024 y originalmente publicado por investigadores de ETH Zúrich, Universidad de Bonn y Universidad de Adelaide. Este repositorio de Hugging Face, mantenido por el usuario Fish-in-Quagmire, distribuye pesos reentrenados y convertidos a la librería `spconv` dentro del ecosistema Pointcept, eliminando la dependencia de `MinkowskiEngine`.

El modelo resuelve la segmentación multiobjeto interactiva en una escena 3D completa: codifica el escaneo una sola vez mediante un backbone 3D disperso (`SpUNet-v1m1-fpn`) y, en cada ronda de clics del usuario, emplea un decodificador ligero Click-Scene Transformer de tres capas con competencia mutua global (`mutex=True`) para segmentar simultáneamente todos los objetos del primer plano.

La relevancia práctica reside en que sustituye la inferencia por objeto (un modelo por cada instancia) por un único pase de backbone compartido, reduciendo el coste computacional en escenas con decenas de objetos. El repositorio incluye dos checkpoints: una reproducción propia entrenada desde cero sobre ScanNet v2 `train` (40,59 M parámetros, 488 MB) y el checkpoint oficial convertido a `spconv` (39,29 M parámetros, 157 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone 3D disperso SpUNet (`SpUNet-v1m1-fpn` en el checkpoint de reproducción; `SpUNetRes16UNet34C` en el oficial convertido) + decodificador Click-Scene Transformer de 3 capas con competencia mutua global (`mutex=True`) |
| Parametros totales | 40,59 M (`iseg-agile3d-val.pth`); 39,29 M (`checkpoint1099.converted.pth`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentación sobre nube de puntos, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión 3D, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El backbone es una red convolucional 3D dispersa tipo U-Net sobre voxels (SpUNet), con FPN en la variante de reproducción. La entrada es una nube de puntos de la escena completa voxelizada de forma determinista a 5 cm; el checkpoint reproducido usa 6 canales (`color + normal`) mientras que el oficial convertido usa 3 canales (`color`). El backbone se ejecuta una única vez por escena. Cada ronda interactiva añade el clic del usuario y pasa por un decodificador Click-Scene Transformer de 3 capas que atiende simultáneamente a todos los objetivos del primer plano, con un mecanismo de exclusión mutua global (`mutex=True`) para evitar solapamientos entre instancias.

El checkpoint reproducido (`iseg-agile3d-val.pth`) se entrenó desde cero sobre el split `train` de ScanNet v2; el número de tokens, la composición exacta del dataset y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada. El checkpoint convertido (`checkpoint1099.converted.pth`) proviene del `checkpoint1099.pth` oficial de ywyue/AGILE3D, transformado mediante `convert_agile3d_ckpt.py` con un reordenamiento determinista de tensores para su uso en `spconv`. La innovación técnica principal frente a versiones previas es la eliminación de `MinkowskiEngine` y el reemplazo por `spconv`, manteniendo el protocolo multiobjeto de un solo backbone por escena.

## Capacidades

- Segmentación interactiva de instancias 3D en escenas completas de nube de puntos a partir de clics del usuario.
- Segmentación multiobjeto simultánea: en una sola pasada del decodificador se segmentan todos los objetos del primer plano, con exclusión mutua entre ellos.
- Protocolos de evaluación reproducidos: escena-level (1 clic por objetivo en la primera ronda, presupuesto de 20 clics por objetivo, 312 escenas de ScanNet v2 `val`) y por objetivo (4.364 objetivos del primer plano, igual peso).
- Métricas calculadas: mIoU@1, mIoU@5, mIoU@10, mIoU@20, mIoU_avg@1-20, NoC@50/65/80/85/90, FN/|GT| y FP/|GT|.
- Filtrado de clases de fondo (`wall`/`floor`) en la evaluación; 18 clases semánticas de primer plano.
- Soporte de dos versiones de backbone/feature de entrada: 6 canales (`color + normal`) o 3 canales (`color`).
- No dispone de capacidades de generación de texto, tool calling, agentes, matemáticas, visión 2D, audio ni multilingüe.

## Casos de uso

- Anotación asistida de datasets 3D: un anotador marca un clic por objeto en una escena ScanNet y el modelo segmenta todas las instancias en una sola pasada; esto reduce el coste frente a segmentar instancia por instancia porque el backbone solo se ejecuta una vez por escena.
- Etiquetado de activos inmobiliarios y de interior: a partir de un escaneo LiDAR o RGB-D se generan máscaras 3D de muebles, puertas y ventanas con pocos clics, usando la exclusión mutua para evitar solapamientos.
- Robótica de manipulación: se puede consultar al modelo qué punto de la escena pertenece a un objeto objetivo tras un clic, con protocolos multiobjeto para resolver escenas con varios objetos candidatos.
- Detección de obstáculos en nubes de puntos de vehículos autónomos o drones: segmentación interactiva para curar manualmente escenas difíciles en pipelines de anotación.
- Herramienta de edición 3D interactiva (por ejemplo, para reconstrucción arquitectónica o gemelos digitales): el usuario refina máscaras clic a clic y el decodificador de 3 capas actualiza las máscaras de todos los objetivos.
- Evaluación de modelos de segmentación 3D: el repositorio reproduce una línea base oficial (checkpoint convertido) y una reproducción propia entrenada desde cero, útil para validar reimplementaciones con el protocolo multiobjeto de ScanNet v2 `val`.
- Benchmarking de pipelines de segmentación interactiva: las métricas NoC y mIoU@1-20 permiten medir el número de clics necesarios para alcanzar un umbral de calidad, muy útil para comparar modelos alternativos en un mismo benchmark.

## Benchmarks y rendimiento

Evaluación en ScanNet v2 `val` (312 escenas, 4.364 objetivos de primer plano). Protocolo 1: escena-level multiobjetivo (`InteractiveSegSceneTester`, presupuesto 20 × M clics, 312 escenas con peso igual).

| Modelo | mIoU_avg@1-20 | mIoU@1 | mIoU@5 | mIoU@10 | mIoU@20 | NoC@80 | NoC@90 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Checkpoint oficial convertido | 0,8557 | 0,6878 | 0,8511 | 0,8715 | 0,8829 | 3,81 | 14,79 |
| Reproducción propia | 0,8701 | 0,7452 | 0,8628 | 0,8815 | 0,8945 | 3,02 | 13,96 |

Protocolo 2: multiobjetivo por objetivo (`InteractiveSegTester`, 4.364 objetivos con peso igual, 20 rondas; se incluye `InterObject3D` como referencia de paradigma binario de un solo objeto).

| Modelo | mIoU_avg@1-20 | mIoU@1 | mIoU@5 | mIoU@10 | mIoU@20 | NoC@80 | NoC@90 | FN/\|GT\| | FP/\|GT\| |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `InterObject3D` (reproducción, 2 cm) | 0,7914 | 0,6465 | 0,7931 | 0,8147 | 0,8069 | 6,37 | 11,51 | 0,1420 | 0,1303 |
| Agile3D oficial convertido (5 cm) | 0,8509 | 0,6876 | 0,8422 | 0,8676 | 0,8835 | 5,29 | 10,57 | 0,0854 | 0,1034 |
| Agile3D reproducido (5 cm) | 0,8653 | 0,7441 | 0,8561 | 0,8779 | 0,8921 | 4,63 | 9,99 | 0,0748 | 0,0922 |

En el protocolo escena-level la reproducción mejora al checkpoint oficial convertido en +0,0144 de mIoU_avg, +0,0574 de mIoU@1 y reduce el NoC@80 de 3,81 a 3,02. En el protocolo por objetivo la reproducción pasa de 0,8509 a 0,8653 de mIoU_avg y reduce FN/|GT| de 0,0854 a 0,0748. Según la información del autor, 18 de 18 clases mejoran o igualan en mIoU@1 y mIoU@20, y 17 de 18 en mIoU_avg@1-20.

## Requisitos de hardware

- Memoria en GPU: no se proporcionan mediciones de VRAM. Por el tamaño de los pesos (488 MB en el checkpoint reproducido, 157 MB en el oficial convertido), se espera que la inferencia quepa holgadamente en GPUs de consumo (RTX 3090/4090 de 24 GB), aunque no se dispone de cifras confirmadas.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de evaluación del autor ejecuta con `--num-gpus 3` para el protocolo escena-level del checkpoint reproducido y `--num-gpus 1` para el oficial convertido; esto indica que el primero puede necesitar más memoria por variante de backbone y por protocolo.
- Requisitos del entorno: PyTorch + `spconv` + Pointcept; no requiere `MinkowskiEngine`.
- Opciones de despliegue: Pointcept con `spconv` (los scripts de evaluación del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de visión 3D).
- Latencia y throughput: no disponibles. El diseño ejecuta el backbone una sola vez por escena y el decodificador de 3 capas en cada ronda, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Contexto / escena | Licencia | Disponibilidad | Resultados en ScanNet v2 val |
|---|---|---:|---|---|---|---|---|
| Agile3D (este repo, reproducción) | Segmentación interactiva multiobjeto 3D | 40,59 M | Nube de puntos, 6 ch `color+normal` | Escena completa a 5 cm | MIT | Pesos y código en HF y punto | mIoU_avg@1-20 = 0,8701 (escena-level) |
| Agile3D oficial convertido | Segmentación interactiva multiobjeto 3D | 39,29 M | Nube de puntos, 3 ch `color` | Escena completa a 5 cm | MIT | Pesos en este repo | mIoU_avg@1-20 = 0,8557 (escena-level) |
| InterObject3D (mismo autor) | Segmentación interactiva binaria objeto/fondo | No disponible | Nube de puntos | Escena completa a 2 cm | MIT | HF (`interobject3d-spconv`) | mIoU_avg@1-20 = 0,7914 (protocolo por objetivo) |

No se proporcionan comparaciones con otros modelos fuera de la línea base oficial de Agile3D y del propio benchmark `InterObject3D`.

## Limitaciones y advertencias

- Rendimiento dependiente de clics: no es un modelo de segmentación automática; las métricas asumen interacción humana con 1 clic inicial por objetivo y hasta 20 clics por objetivo.
- Dominio: entrenado y evaluado en ScanNet v2, con objetos de interior y clases definidas; la generalización a exteriores, LiDAR vehicular o otras taxonomías no está documentada.
- Clases de fondo: los resultados publicados filtran `wall` y `floor`; en producción sobre escenas con fondos extensos o particiones grandes estos resultados no aplican directamente.
- Sensibilidad a la voxelización: la evaluación principal usa voxels de 5 cm deterministas; se desconoce el efecto de otras resoluciones (el `InterObject3D` de referencia usa 2 cm).
- Alineación de canal de entrada: los dos checkpoints esperan número de canales distinto (6 vs 3), por lo que no son intercambiables; el `color+normal` requiere normales calculadas de forma consistente.
- Licencia MIT: permisiva y apta para uso comercial, pero el checkpoint oficial convertido deriva de ywyue/AGILE3D y debe atribuirse la cita original en publicaciones.
- Alucinación: el concepto no aplica de forma directa, pero el modelo puede sobre-segmentar o fusionar objetos muy cercanos cuando `mutex=True` actúa; los FP/|GT| reportados (0,0922 en el protocolo por objetivo) son una referencia de ese riesgo.
- Riesgo de sobreajuste a ScanNet: el checkpoint reproducido se entrenó con `train` y se evalúa en `val`; no se informa de un split de test.
- Estado del repositorio: creado el 2026-12-28, con 0 descargas y 1 like, lo que indica un proyecto de investigación reciente y poco validado por la comunidad.
- Idiomas: sin componente de lenguaje; no aplica soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Fish-in-Quagmire/agile3d-spconv
- Paper AGILE3D (ICLR 2024): https://arxiv.org/abs/2306.00977
- Repositorio oficial AGILE3D: https://github.com/ywyue/AGILE3D
- Framework Pointcept: https://github.com/Pointcept/Pointcept
- Código de reproducción `ISeg3D`: https://github.com/yzj2019/ISeg3D
- Modelo comparativo `InterObject3D`: https://huggingface.co/Fish-in-Quagmire/interobject3d-spconv
- Dataset ScanNet: https://www.scan-net.org/
