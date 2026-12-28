# mantelmoritz/CorridorKey-Facecam-Alpha

## Resumen

CorridorKey Facecam Alpha es un modelo de segmentación de imagen especializado en alpha matting y chroma key para cámaras frontales (facecam) sobre fondo verde, desarrollado por el usuario mantelmoritz. Su propósito es generar una máscara alfa (matte) a partir de un único fotograma sRGB, permitiendo recortar la figura del hablante en herramientas de emisión como OBS sin necesidad de un pipeline externo de keying.

El modelo es extremadamente ligero: 107.465 parámetros, con pesos en formato safetensors y un checkpoint PyTorch equivalente. Está diseñado para inferencia por fotograma en tiempo real, con tiempos medidos de 2,18 ms por fotograma a 1080p60 en una RTX 5070 Ti mediante D3D11, lo que lo hace apto para filtros en directo en OBS. Incluye una etapa opcional de despill (eliminación de derrame verde) con fuerza configurable.

El autor publica además dos variantes: una orientada a cabello fino (hair variant) y otra entrenada con fotogramas consecutivos (motion model), que mejoran ligeramente la precisión en bordes de pelo y movimiento. La licencia es MIT y el modelo se distribuye con un script de inferencia autónomo (`predict.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para matting por fotograma (detalles de capas no disponibles) |
| Parametros totales | 107.465 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo procesa un fotograma sRGB de entrada y devuelve una máscara alfa a la misma resolución espacial. Según la model card, la red opera un fotograma por paso de inferencia y funciona de forma autónoma, sin requerir los pesos de CorridorKey 2.0 salvo para generar nuevas máscaras de referencia. Los detalles concretos de la arquitectura (número de capas, canales, bloques de atención o convolución) no están documentados en la información disponible.

El entrenamiento se realizó sobre el dataset `mantelmoritz/CorridorKey-Facecam-Pairs`, compuesto por pares de fotogramas y máscaras de referencia. El autor menciona 14 clips sintéticos de validación y 6 clips reales para comparar variantes, además de un benchmark basado en CorridorKey 1.0. La variante motion se entrenó con fotogramas consecutivos y funciones de pérdida adicionales (coincidencia del cambio de alfa entre fotogramas, anclaje al modelo previo y mayor peso en bordes en movimiento). No se especifica el número total de tokens, horas de GPU ni composición detallada del dataset.

## Capacidades

- Generación de máscara alfa (alpha matte) a partir de un fotograma sRGB, a resolución original de la imagen.
- Segmentación de primer plano sobre fondo verde (chroma key) para cámaras frontales.
- Despill opcional de color verde con fuerza configurable (valor por defecto 0,65), que solo afecta a píxeles con alfa inferior a 0,98.
- Salida en dos formatos: máscara alfa de 16 bits (`frame_alpha.png`) y RGBA con color directo y alfa de 8 bits (`frame_rgba.png`).
- Inferencia por fotograma en CUDA o CPU, con tiempos de milisegundos por fotograma.
- Integración con el filtro de OBS mediante checkpoints `.pt` en el directorio `checkpoints/`.
- Variantes especializadas: hair variant (cabello fino) y motion model (entrenado con fotogramas consecutivos).
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingüismo.

## Casos de uso

- Filtro de cámara en directo en OBS: el modelo se integra como filtro de recorte (Freistellung) y procesa cada fotograma en aproximadamente 2 ms a 1080p60, permitiendo eliminar el fondo verde en emisiones sin hardware dedicado de keying.
- Retransmisiones a 4K60: el mismo test en RTX 5070 Ti reporta 6,96 ms por fotograma a 4K60, lo que deja margen para mantener la tasa de refresco en emisiones de alta resolución.
- Producción de vídeo con croma: el script `predict.py` genera máscaras alfa de 16 bits y composiciones RGBA para postproducción, útil cuando se necesita un matte de mayor profundidad de bits que el keying estándar.
- Recorte de cabello fino en primer plano: la hair variant reduce el error medio absoluto en bordes de pelo de 0,03463 a 0,03345 en seis clips reales, adecuada para escenas con rizos o pelo suelto.
- Escenas con movimiento de cabeza: el motion model reduce el error en el cambio de alfa entre fotogramas de 0,01680 a 0,01672, útil en grabaciones donde el hablante se mueve con frecuencia.
- Automatización de pipelines de vídeo: al ser un modelo de 107.465 parámetros con inferencia en CPU o CUDA, puede ejecutarse en lotes sobre carpetas de fotogramas para generar máscaras de forma desatendida.
- Prototipado de efectos de composición: la salida RGBA con despill configurable permite integrar la figura sobre fondos negros o blancos sin retoques manuales.

## Benchmarks y rendimiento

| Metrica | v1 | Hair variant |
|---|---:|---:|
| Error medio absoluto de alfa en bordes (ventanas de pelo, 6 clips reales) | 0,03463 | 0,03345 |
| Error en el cambio de alfa entre fotogramas (mismas ventanas) | 0,01727 | 0,01680 |
| Error medio absoluto de alfa en bordes (fotograma completo) | 0,04048 | 0,03994 |
| Error de borde en 14 clips sintéticos de validación | 0,07257 | 0,07199 |
| Error temporal en 14 clips sintéticos | 0,01706 | 0,01710 |

| Metrica (motion model, 6 clips reales) | Error de borde | Error en cambio de alfa |
|---|---:|---:|
| Hair model previo | 0,03345 | 0,01680 |
| Fotogramas extra solo | 0,03286 | 0,01739 |
| Coincidencia del cambio de alfa | 0,03282 | 0,01732 |
| Anclaje al modelo previo | 0,03327 | 0,01683 |
| Mayor peso en bordes en movimiento | 0,03307 | 0,01672 |
| Repetición con semilla distinta | 0,03294 | 0,01675 |

| Rendimiento (D3D11, RTX 5070 Ti) | v1 | Hair variant |
|---|---:|---:|
| Mediana por fotograma a 1080p60 | 2,07 ms | 2,08 ms |
| Mediana por fotograma a 4K60 | 6,96 ms | 7,04 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 107.465 parámetros el modelo ocupa menos de 1 MB en pesos, por lo que la VRAM dominante es la del fotograma de entrada y las activaciones intermedias.
- GPU recomendadas: RTX 5070 Ti (mediciones del autor); cualquier GPU CUDA moderna debería ser suficiente.
- Cabe en GPU de consumo: sí, con margen amplio; también funciona en CPU con `--device cpu`.
- Opciones de despliegue: script `predict.py` con PyTorch y safetensors; integración como filtro de OBS mediante checkpoints `.pt`; no se documentan servidores de inferencia como vLLM, TGI o llama.cpp (no aplican a este tipo de modelo).
- Latencia y throughput: 2,07-2,08 ms por fotograma a 1080p60 y 6,96-7,04 ms a 4K60 en RTX 5070 Ti con D3D11.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| CorridorKey Facecam Alpha | 107.465 | Alpha matting para facecam en croma | MIT | Hugging Face, integración OBS |
| CorridorKey 2.0 (nikopueringer) | no disponible | Generación de máscaras de referencia | no disponible | Hugging Face |
| CorridorKey 1.0 (referencia del benchmark) | no disponible | Alpha matting de referencia | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a CorridorKey 2.0 o CorridorKey 1.0 en la información proporcionada; el autor solo indica que CorridorKey 1.0 se usó como referencia offline en una comprobación cualitativa.

## Limitaciones y advertencias

- El modelo está especializado en croma verde para cámaras frontales; no se documenta su comportamiento con fondos de otro color o escenas generales.
- Pérdida de detalle en cabello fino: la model card señala que algunos rizos finos desaparecen en la máscara predicha.
- La variante hair mejora el error en bordes, pero empeora en tela translúcida (según la comprobación con el benchmark de CorridorKey 1.0).
- El motion model solo aporta mejoras marginales y en una de las pruebas el error en el cambio de alfa empeora respecto al modelo previo.
- El despill solo modifica el canal verde y no actúa sobre píxeles con alfa igual o superior a 0,98; puede dejar derrame en zonas semitransparentes.
- No se documentan sesgos ni comportamiento multilingüe porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial, pero no se especifican garantías ni condiciones adicionales más allá de las del propio texto MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es de publicación reciente y carece de validación externa.
- Los benchmarks proceden exclusivamente del autor y se basan en un conjunto reducido de clips (6 reales y 14 sintéticos), por lo que la generalización a otras cámaras y condiciones de iluminación no está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha
- CorridorKey 2.0: https://huggingface.co/nikopueringer/CorridorKey2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/mantelmoritz/CorridorKey-Facecam-Pairs
- Métricas de la hair variant: `metrics/hair/windows.json`, `metrics/hair/v1/bridge60.json`, `metrics/hair/hair/bridge60.json` (en el repositorio)
- Métricas del motion model: `metrics/adjacent/hair/real.json`, `metrics/adjacent/control/real.json`, `metrics/adjacent/delta/real.json`, `metrics/adjacent/anchor/real.json`, `metrics/adjacent/motion/real.json`, `metrics/adjacent/repeat/real.json` (en el repositorio)
