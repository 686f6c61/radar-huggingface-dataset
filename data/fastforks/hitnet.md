# fastforks/hitnet

## Resumen

HITNet es un modelo de estimación de disparidad estéreo (stereo matching) basado en la propagación y refinamiento de hipótesis de parches inclinados (slanted tile hypotheses) de grueso a fino, publicado por Tankovich et al. en 2021. La implementación de referencia procede de Google Research, y esta ficha corresponde al paquete `fastforks/hitnet`, un repositorio de solo model card que no aloja pesos: fastforks descarga los checkpoints originales desde un espejo de terceros y los verifica con SHA-256.

El modelo resuelve la correspondencia densa entre un par de imágenes rectificadas izquierda/derecha y devuelve un mapa de disparidad en píxeles para la vista izquierda, tarea que se usa como paso previo para reconstrucción 3D, medición de profundidad y SLAM. Incluye dos variantes con configuraciones de disparidad máxima distintas: `hitnet-eth3d` (imágenes en gris, disparidad máxima 128) y `hitnet-middlebury-d400` (media resolución, disparidad máxima 400).

Es relevante para desarrolladores porque el paquete fastforks aporta dos backends de ejecución (`portable` y `kernels`) con kernels CUDA optimizados, y publica medidas detalladas de latencia y memoria en GPU: en 994x1482 el backend `kernels` ejecuta `hitnet-eth3d` en 15,4 ms con 623 MiB asignados, frente a 68,0 ms y 866 MiB en `portable`. La licencia de los pesos no está declarada por los autores, lo que constituye el principal obstáculo para uso comercial en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HITNet: propagación y refinamiento jerárquico de hipótesis de parches inclinados (coarse-to-fine); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; input de cualquier H x W >= 8, redimensionado o rellenado internamente |
| Tipos de cuantizacion | fp16 y fp32 en backend torch; TensorRT fp16 (u otra precisión explícita); no se documentan formatos GGUF o int8 |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | `other` / ver model card; código Apache-2.0; pesos sin licencia declarada por los autores |
| Formato de pesos | gráficos `.pb` originales (eth3d.pb, middlebury_d400.pb); exportables a ONNX y motor TensorRT |

## Arquitectura y entrenamiento

HITNet sigue el esquema de Tankovich et al. (2021): en lugar de construir un volumen de coste 3D clásico, propaga y refina hipótesis de superficies representadas como parches inclinados a lo largo de una jerarquía de resolución creciente (de grueso a fino). El resultado es un mapa de disparidad denso para la vista izquierda a partir de un par estéreo rectificado. Los datos de entrenamiento no están detallados en la información disponible: la model card indica explícitamente que los autores no los especifican.

Las innovaciones destacables desde el punto de vista de despliegue son internas al paquete fastforks, no al modelo en sí: se ofrecen backends `portable` (PyTorch) y `kernels` (kernels CUDA propios publicados en el repositorio `fastforks/kernel-libs`), con soporte de `torch.compile` y TensorRT. Los límites de disparidad difieren por variante: 128 para ETH3D y 400 para Middlebury a media resolución.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Salida de mapa de disparidad en píxeles para la vista izquierda, convertible en profundidad con la línea base y la distancia focal de la cámara.
- Dos variantes especializadas: `hitnet-eth3d@1` para imágenes en gris con disparidad máxima 128 y `hitnet-middlebury-d400@1` para media resolución con disparidad máxima 400.
- Procesamiento de entradas de cualquier tamaño H x W >= 8, con redimensionado o relleno interno; tamaños probados de hasta 3000x4000 (eth3d) y 1988x2880 (middlebury-d400) en fp16 sobre RTX 5060 Ti de 16 GB.
- Ejecución en los backends `portable` y `kernels`, con `torch.compile` y TensorRT.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- **Reconstrucción 3D y fotogrametría**: a partir de un par estéreo calibrado, el modelo genera el mapa de disparidad que alimenta el cálculo de nube de puntos; la variante Middlebury con disparidad máxima 400 es la indicada para escenas con gran rango de profundidad.
- **Medición de profundidad en robótica y AGV**: la latencia de 30,8 ms a 1080x1920 con el backend `kernels` permite estimación de profundidad casi en tiempo real en tareas de navegación y evitación de obstáculos.
- **Pipelines de visión para vehículos y drones**: el modelo admite entradas 12 MP (3000x4000) en 181,7 ms con el backend `kernels` y 4.814 MiB asignados, adecuado para cámaras de alta resolución embarcadas.
- **Control de calidad industrial y medición sin contacto**: con 15,4 ms por par a 994x1482 en `kernels`, se pueden inspeccionar piezas en línea comparando la disparidad medida con la geometría esperada.
- **Captura de contenido para AR/VR**: en pares de imágenes a 720x1280, la variante eth3d ejecuta en 14,5 ms con 392 MiB, lo que permite generar mapas de disparidad en tiempo real en estaciones de trabajo con GPU de consumo.
- **Investigación en visión por computador**: la disponibilidad de dos variantes, resultados de precisión sobre datasets públicos y una implementación de referencia permite usar el modelo como línea base reproducible en experimentos de matching estéreo.

## Benchmarks y rendimiento

No se han publicado resultados de precisión numéricos completos en la información disponible: la sección de accuracy de la model card aparece truncada, por lo que no es posible presentar la comparación de precisión frente al código original.

Rendimiento y memoria medidos en estéreo sintético a 994x1482 (RTX 5060 Ti 16 GB, sm_120):

| Variante | Portable (ms) | Kernels (ms) | Aceleración | Memoria portable: asignada / reservada (MiB) | Memoria kernels: asignada / reservada (MiB) |
|---|---|---|---|---|---|
| `hitnet-eth3d` | 68,0 | 15,4 | 4,4x | 866 / 1088 | 623 / 770 |
| `hitnet-middlebury-d400` | 177 | 37,5 | 4,7x | 1701 / 2134 | 1207 / 1496 |

Rendimiento en Middlebury 2014 (mitad de resolución, 994x1482):

| Variante | Original fp32 (ms) | Original fp16/portable (ms) | Memoria original asignada (MiB) |
|---|---|---|---|
| `hitnet-eth3d` | 234 | 182 | 2433 |
| `hitnet-middlebury-d400` | 637 | 483 | 6831 |

Rendimiento a tamaño fijo, formato tiempo (ms) / memoria asignada / memoria reservada (MiB):

| Variante | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|---|
| `hitnet-eth3d` | portable | 18,1 / 221 / 336 | 40,2 / 659 / 1004 | 92,6 / 1134 / 2438 | 579,4 / 6558 / 11110 |
| `hitnet-eth3d` | kernels | 5,2 / 140 / 470 | 14,5 / 392 / 482 | 30,8 / 836 / 1004 | 181,7 / 4814 / 5758 |
| `hitnet-middlebury-d400` | portable | 35,8 / 602 / 838 | 108,8 / 1067 / 2222 | 251,7 / 2392 / 3814 | OOM |
| `hitnet-middlebury-d400` | kernels | 11,7 / 266 / 966 | 33,1 / 759 / 978 | 74,2 / 1695 / 2248 | 426,2 / 9604 / 12664 |

Comparativa `torch.compile` y TensorRT a 994x1482:

| Variante | Portable | torch.compile | TensorRT fp16 | Kernels | Preparación: compile / ONNX+engine | Memoria pico: portable / compile / kernels / TensorRT |
|---|---|---|---|---|---|---|
| `hitnet-eth3d` | 68,0 ms | 27,7 ms | 31,1 ms | 15,4 ms | 39,1 s / 136 s | 866 / 719 / 623 / 912 MiB (asignada) |
| `hitnet-middlebury-d400` | 177 ms | 71,5 ms | 74,9 ms | 37,5 ms | 55,4 s / 166 s | 1701 / 1296 / 1207 / 1985 MiB (asignada) |

Arranque y primera llamada: tiempo de carga entre 0,15 y 0,57 s según variante y backend; primera llamada entre 0,19 y 3,51 s según variante y backend.

## Requisitos de hardware

- Los picos de memoria se miden con el asignador de PyTorch: la variante `hitnet-middlebury-d400` necesita hasta 9.604 MiB asignados (12.664 MiB reservados) en una imagen 12 MP con el backend `kernels`; la variante `hitnet-eth3d` baja a 4.814 / 5.758 MiB en el mismo caso.
- La variante `hitnet-middlebury-d400` con backend `portable` agota memoria (OOM) a 12 MP en una GPU de 16 GB.
- GPU de referencia de las pruebas: RTX 5060 Ti 16 GB (sm_120). La model card no incluye pruebas en A100, H100 ni otras GPU de datacenter; no disponible.
- Cabe en GPU de consumo: por los picos medidos (desde 140 MiB a 480x640 hasta 9.604 MiB a 12 MP), las dos variantes caben en GPU con 8-16 GB para resoluciones de hasta 1080x1920.
- Opciones de despliegue: los backends propios `portable` (PyTorch) y `kernels`, además de `torch.compile`, exportación a ONNX y motor TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión estéreo).
- Latencia y throughput: 15,4 ms por par en 994x1482 para `hitnet-eth3d` y 37,5 ms para `hitnet-middlebury-d400` con `kernels`.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos estéreo en la información disponible, por lo que no es posible construir una comparativa cuantitativa con alternativas. Los únicos puntos de comparación disponibles son internos al paquete:

| Aspecto | `hitnet-eth3d@1` | `hitnet-middlebury-d400@1` |
|---|---|---|
| Disparidad máxima | 128 | 400 |
| Entrada descrita | Imágenes en gris (ETH3D) | Media resolución (Middlebury) |
| Tiempo a 994x1482, kernels | 15,4 ms | 37,5 ms |
| Memoria a 12 MP, kernels | 4.814 / 5.758 MiB | 9.604 / 12.664 MiB |
| Licencia | Apache-2.0 asumida; pesos sin licencia declarada | Apache-2.0 asumida; pesos sin licencia declarada |

## Limitaciones y advertencias

- **Licencia de los pesos**: los autores no declaran una licencia separada para los pesos. La model card de fastforks asume que la licencia Apache-2.0 del código los cubre, pero se trata de una suposición, no de un permiso explícito. Los checkpoints se obtienen de un espejo de terceros (PINTO model-zoo) y no de Google, por lo que cualquier uso comercial exige verificar la licencia con la fuente original.
- **Datos de entrenamiento no declarados**: los autores no indican la composición ni el volumen del dataset de entrenamiento.
- **Precisión no documentada en la información disponible**: la sección de accuracy de la model card está truncada, de modo que no se pueden comparar resultados numéricos con el código original.
- **Requisito de entrada específico**: el modelo espera pares estéreo rectificados; sin rectificación previa, los mapas de disparidad no son válidos.
- **Riesgo de OOM**: `hitnet-middlebury-d400` en backend `portable` agota memoria a 12 MP en una GPU de 16 GB.
- **Sin cobertura multilingüe ni de texto**: es un modelo exclusivamente de visión; no aplican capacidades de lenguaje ni de agentes.
- **Riesgo de alucinación**: no aplica en el sentido habitual de modelos generativos de texto, pero las regiones ocluidas o sin textura pueden producir disparidades incorrectas según el protocolo de evaluación del autor, que excluye píxeles ocluidos.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/fastforks/hitnet)
- [Código fastforks](https://github.com/kleinicke/fastforks)
- [Kernels para el backend `kernels`](https://huggingface.co/fastforks/kernel-libs)
- [Definición de la tarjeta y hashes SHA-256 completos](https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/hitnet/card.toml)
- [Documentación de benchmarks y protocolo](https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md)
- [Código original de Google Research (commit f200f2b89d29)](https://github.com/google-research/google-research)
- [Licencia de la implementación original (Apache-2.0)](https://github.com/google-research/google-research/blob/f200f2b89d29484bf0dd0fef0c3979ac8bed9af4/LICENSE)
- [Espejo de pesos PINTO model-zoo](https://s3.ap-northeast-2.wasabisys.com/pinto-model-zoo/142_HITNET/resources.tar.gz)
