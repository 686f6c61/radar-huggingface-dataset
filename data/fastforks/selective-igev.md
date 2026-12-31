# fastforks/selective-igev

## Resumen

Selective-IGEV es una variante del modelo IGEV-Stereo (Wang et al. 2024, proyecto Selective-Stereo) que incorpora unidades recurrentes selectivas: ConvGRU de kernel pequeño (1x1) y grande (3x3) combinados mediante atención sobre un contexto re-ponderado por canal y por posición espacial, con 32 iteraciones de refinamiento. Resuelve el problema de estimación de disparidad a partir de un par de imágenes estéreo rectificadas, devolviendo un mapa de disparidad (en píxeles, vista izquierda) y, por tanto, profundidad.

El repositorio `fastforks/selective-igev` no aloja pesos: es únicamente una model card operativa. La librería `fastforks` descarga los pesos originales de los autores desde enlaces de Google Drive y los valida contra hashes SHA-256. Se distribuyen siete variantes según el conjunto de datos (ETH3D, KITTI 2012, KITTI 2015, Middlebury y SceneFlow), lo que permite elegir el checkpoint ajustado al dominio de captura.

Su relevancia radica en la eficiencia: con los kernels optimizados del backend `kernels` se obtienen aceleraciones de hasta 4,9x frente a la implementación original en fp32 y de 3,3x frente al backend `portable`, con un pico de memoria de 830 MiB frente a 2013 MiB en Middlebury 2014 half (994x1482). Esto lo hace viable para visión estéreo en tiempo real sobre GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estéreo basada en IGEV-Stereo con unidades recurrentes selectivas (ConvGRU 1x1 y 3x3 con atención) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, redimensionada a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (probado); no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión estéreo) |
| Licencia | Código MIT; licencia de pesos no declarada explícitamente por los autores (la ficha asume MIT) |
| Formato de pesos | `.pth` (PyTorch), descargados desde los enlaces originales de los autores |

## Arquitectura y entrenamiento

Selective-IGEV extiende IGEV-Stereo sustituyendo el refinamiento iterativo por unidades recurrentes selectivas: dos ConvGRU en paralelo, uno con kernel 1x1 y otro con kernel 3x3, cuyas salidas se mezclan mediante atención calculada sobre un contexto re-ponderado por canal y espacialmente. El refinamiento se ejecuta durante 32 iteraciones sobre el volumen de coste inicial. La entrada es un par de imágenes izquierda/derecha rectificadas de cualquier tamaño H x W con ambos lados >= 32 y rellenadas a múltiplos de 32; la salida es un mapa de disparidad en píxeles referido a la vista izquierda.

Los pesos se entrenaron sobre el dataset Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa) y posteriormente se ajustaron o entrenaron sobre ETH3D, KITTI 2012, KITTI 2015 y Middlebury, lo que da lugar a los siete checkpoints disponibles. No se documentan el número de tokens, la composición exacta de los datasets ni técnicas de RLHF/DPO (no aplican a un modelo de visión). El backend `kernels` implementa kernels CUDA optimizados frente al backend `portable`, y ambos son alternativos a la implementación original en fp32.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes rectificadas, con salida en píxeles de la vista izquierda.
- Estimación de profundidad derivada de la disparidad (pipeline `depth-estimation`).
- Soporte de resoluciones muy altas: se ha probado hasta 3000x4000 (10,3 GiB de memoria asignada en pico, 14,0 GiB reservada, fp16, RTX 5060 Ti 16 GB).
- Tres backends intercambiables: `original` (fp32, implementación de los autores), `portable` y `kernels` (CUDA optimizado).
- Inferencia con fp16.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Robótica móvil y navegación autónoma: a partir de un par estéreo calibrado y rectificado se obtiene un mapa de disparidad a 298 ms en 994x1482 con el backend `kernels`, suficiente para planificación de trayectorias local y evitación de obstáculos.
- Vehículos y ADAS (KITTI 12/KITTI 15): los checkpoints específicos ajustados a KITTI están entrenados con el formato de escena viaria y la geometría de las cámaras del banco, lo que permite reconstruir distancia a peatones, vehículos y señales en carretera.
- Escaneado 3D de objetos y escenas de interior (Middlebury): el checkpoint `middlebury-finetune` ofrece el mejor ajuste para reconstrucción densa de alta resolución en fotogrametría de corto alcance.
- Inspección industrial y metrología óptica: con entrada hasta 3000x4000 y el backend `portable` o `kernels`, el modelo puede medir desplazamientos y verificar geometrías en líneas de producción con cámaras estéreo de alta resolución.
- Visión estéreo en drones y sistemas embebidos con GPU de consumo: el pico de 830 MiB asignados y la latencia de 298 ms en Middlebury half permiten ejecutar el modelo junto a otros procesos en GPUs de 8-16 GB.
- Reconstrucción de mapas de profundidad para simulación y robótica de investigación (SceneFlow): el checkpoint `sceneflow` es el punto de partida para fine-tuning en dominios sintéticos o con datos propios.
- Realidad aumentada y captura volumétrica: el mapa de disparidad denso por píxel permite generar mallas o nubes de puntos de una escena estática con dos cámaras sincronizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (EPE, D1, etc.) en la información disponible. Los datos publicados son de latencia y memoria:

| Escenario | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Pico memoria kernels (MiB) |
|---|---|---|---|---|
| Middlebury 2014 half, 994x1482 | 2201 | 998 | 298 | 830 / 1072 |
| Sintético, 994x1482 | no disponible | 996 | 297 | 822 / 1072 |

Aceleración con `kernels`: 4,9x respecto a la implementación original en `selective-igev-eth3d-train` y `selective-igev-middlebury-finetune` (2201 ms -> 298 ms), y 3,3-3,4x respecto al backend `portable`. En el escenario sintético, 3,3x respecto a `portable`.

Carga y primera llamada (375x1242, `selective-igev-eth3d-finetune`): carga de 0,36 s (original), 0,34 s (portable) y 0,61 s (kernels); primera llamada de 2,25 s (original), 0,83 s (portable) y 0,19 s (kernels).

## Requisitos de hardware

- VRAM para 994x1482 en fp16: pico asignado de 830 MiB (reservado 1072 MiB) con `kernels`; 1235 MiB (1448 reservado) con `portable`; 2013 MiB (2152 reservado) con la implementación original en fp32.
- VRAM para 3000x4000 en fp16 (`portable`): 10,3 GiB asignados en pico, 14,0 GiB reservados. Con `kernels` no se ha publicado medida a esa resolución.
- GPU recomendada para resolución completa 3000x4000: al menos 16 GB de VRAM; se ha validado en RTX 5060 Ti 16 GB.
- Cabe en GPUs de consumo de gama media para resoluciones tipo KITTI/Middlebury (375x1242 a 994x1482): pico inferior a 2,1 GiB incluso con la implementación original. Una RTX 3060, RTX 4060 Ti o RTX 4090 ejecutarían holgadamente esa carga.
- Despliegue: librería `fastforks` con backends `portable` y `kernels`; los kernels CUDA del backend `kernels` se distribuyen en `fastforks/kernel-libs`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión estéreo).
- Latencia y throughput: 298 ms por par 994x1482 con `kernels` (aproximadamente 3,4 pares/segundo) y 996 ms con `portable` (aproximadamente 1 par/segundo).

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución probada | Latencia (994x1482) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Selective-IGEV (este, `kernels`) | IGEV + ConvGRU selectivo | Hasta 3000x4000 | 298 ms | 830 MiB | Código MIT, pesos no declarados | Pesos en Google Drive, vía fastforks |
| Selective-IGEV (original fp32) | IGEV + ConvGRU selectivo | Hasta 3000x4000 | 2201 ms | 2013 MiB | Igual que arriba | Código de autores en GitHub |
| Otros modelos estéreo (IGEV-Stereo, RAFT-Stereo, CREStereo) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos de precisión ni de rendimiento frente a IGEV-Stereo, RAFT-Stereo o CREStereo en la información proporcionada.

## Limitaciones y advertencias

- Requiere pares estéreo rectificados y calibrados: no hace rectificación ni calibración por sí mismo. Una mala rectificación degrada directamente la disparidad.
- Tamaño de entrada mínimo 32x32 por lado y relleno a múltiplo de 32; los píxeles de relleno deben recortarse de la salida.
- Solo salida de disparidad de la vista izquierda; no se documenta salida de ocultación, confianza ni visión derecha.
- Licencia de pesos ambigua: los autores solo indican MIT para el código y no declaran una licencia separada de los pesos. La ficha asume MIT por herencia del código, pero conviene verificar antes de uso comercial.
- El repositorio no contiene pesos: depende de la disponibilidad de los enlaces de Google Drive de los autores; si desaparecen, los checkpoints no son descargables.
- Riesgo de alucinación y sesgos de los datos de entrenamiento: al entrenarse sobre datos sintéticos de SceneFlow y bancos de conducción, puede generalizar peor en escenas de interior no representativas o con texturas repetitivas.
- Los datos de velocidad publicados corresponden a pruebas puntuales (RTX 5060 Ti 16 GB); no hay mediciones de throughput en lotes ni en otras GPUs.
- No apto para tareas de lenguaje: es un modelo específico de visión estéreo sin capacidades textuales, de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/selective-igev
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Código original de Selective-Stereo: https://github.com/Windsrain/Selective-Stereo
- Licencia de referencia (README de los autores, línea 25): https://github.com/Windsrain/Selective-Stereo/blob/c39acbfef9fbe36fbc01efa4abeafc62bbe2da36/README.md#L25
