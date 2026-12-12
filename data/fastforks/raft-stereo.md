# fastforks/raft-stereo

## Resumen

RAFT-Stereo es un modelo de estimación de disparidad estéreo (stereo matching) publicado originalmente por Lipson et al. en 2021, dentro del ecosistema de investigación de Princeton Vision. Resuelve el problema de calcular un mapa de disparidad denso a partir de un par de imágenes izquierda/derecha rectificadas, lo que permite derivar profundidad por triangulación en sistemas de visión estéreo. La arquitectura combina una pirámide de correlación 1-D "all-pairs" con actualizaciones iterativas mediante GRU multinivel a lo largo de 32 iteraciones.

El repositorio `fastforks/raft-stereo` no aloja pesos: es una model card de integración que apunta a los pesos originales de los autores y verifica su integridad mediante SHA-256. Ofrece tres variantes (ETH3D, Middlebury y SceneFlow) con backends `portable` (PyTorch) y `kernels` (kernels CUDA optimizados), pensados para ejecución en GPU con cuantización fp16.

Su relevancia actual es práctica: el proyecto fastforks envuelve un modelo clásico de investigación con kernels optimizados que reducen el tiempo de inferencia hasta 3,8x respecto a la implementación original en fp32, con un pico de memoria notablemente menor, lo que facilita su uso en pipelines de visión por computador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT-Stereo: pirámide de correlación 1-D all-pairs con actualizaciones GRU multinivel (32 iteraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 (probado); fp32 en implementación original; no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores (uso comercial asumido, verificar) |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores; no alojados en el repo |

## Arquitectura y entrenamiento

RAFT-Stereo es una red de estereomatching basada en el paradigma RAFT (Recurrent All-Pairs Field Transforms) adaptado a disparidad. Extrae características de ambas imágenes, construye una pirámide de correlación 1-D sobre todos los pares y aplica un GRU multinivel que refina iterativamente el campo de disparidad durante 32 iteraciones. El resultado es un mapa de disparidad denso en píxeles respecto a la vista izquierda, a partir de un par estéreo rectificado.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. La model card no detalla el número exacto de tokens ni pasos de entrenamiento (no aplica en este dominio), ni menciona RLHF/DPO, al tratarse de un modelo de regresión visual. La innovación técnica clave es la pirámide de correlación 1-D que reduce el coste respecto a correlaciones 2-D/3-D, combinada con la integración de kernels CUDA optimizados en el backend `kernels` que aceleran la inferencia.

## Capacidades

- Estimación densa de disparidad a partir de pares de imágenes estéreo rectificadas.
- Salida de mapa de disparidad en píxeles (vista izquierda), convertible a profundidad por triangulación.
- Tres variantes de pesos especializadas por dominio: ETH3D, Middlebury y SceneFlow.
- Backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Soporte de fp16 y ejecución en GPU (CUDA).
- Entrada de tamaño arbitrario H x W >= 32, con padding a múltiplo de 32; probado hasta 3000x4000.
- Compatibilidad con `torch.compile` y exportación a TensorRT/ONNX.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D y mapas de profundidad: a partir de un par estéreo calibrado, el modelo genera disparidad que se convierte en nube de puntos o mapa de profundidad para robótica y fotogrametría.
- Vehículos autónomos y ADAS: estimación de profundidad en tiempo real desde cámaras estéreo, con latencias de 57,8 ms a 480x640 en backend `kernels`.
- Robótica de manipulación: percepción de profundidad para agarre y navegación con cámaras estéreo embarcadas, aprovechando la baja huella de memoria (201 MiB a 480x640).
- Inspección industrial y metrología: medición de disparidad en pares de imágenes de alta resolución (hasta 12 MP) para control de calidad dimensional.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por frame en pipelines de reconstrucción en tiempo real.
- Procesamiento por lotes de imágenes satelitales o aéreas: pares estéreo de gran tamaño con la variante adecuada (p. ej. ETH3D para escenas exteriores).

## Benchmarks y rendimiento

Datos de velocidad y memoria de la model card (estéreo, Middlebury 2014 half, 994x1482):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|
| `raft-stereo-eth3d` | 1775 | 1037 | 746 | 273 | 3,8x | 1388 / 1492 | 765 / 802 |

Rendimiento a tamaños fijos (tiempo ms / memoria pico alloc/reserved MiB), backend `kernels`:

| Modelo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|
| `raft-stereo-eth3d` | 57,8 / 201 / 214 | 166,5 / 569 / 590 | 370,4 / 1233 / 1264 | 2138,5 / 7295 / 7436 |

No se han publicado resultados de benchmarks de precisión (EPE, bad-pixel rate) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 201 MiB a 480x640 (kernels), 1233 MiB a 1080x1920, 7295 MiB a 12 MP (3000x4000) en backend `kernels`.
- Probado en RTX 5060 Ti 16 GB (fp16) hasta 3000x4000 con 10,2 GiB pico asignado y 12,5 GiB reservado en backend portable.
- Cabe en GPUs consumer: sí, en RTX 5060 Ti 16 GB y previsiblemente en GPUs con >= 8 GB para resoluciones medias; para 12 MP se recomienda >= 12 GB.
- GPUs recomendadas: RTX 4090, RTX 5060 Ti 16 GB, A100/H100 para lotes grandes o alta resolución.
- Opciones de despliegue: PyTorch (backend `portable`), kernels CUDA del proyecto fastforks (backend `kernels`), `torch.compile`, TensorRT (fp16) y exportación ONNX.
- Latencia: 57,8 ms a 480x640 (kernels); 273 ms a 994x1482; 2,1 s a 12 MP. TensorRT a 994x1482: 333 ms; `torch.compile`: 506 ms.
- Tiempo de carga: 0,25-0,73 s según backend; primera llamada 0,10 s (kernels) a 375x1242.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RAFT-Stereo (este repo) | Estereomatching (RAFT) | no disponible | H x W >= 32, hasta 12 MP | 273 ms a 994x1482 (kernels) | MIT (código) | Pesos vía enlaces de autores |
| CREStereo | Estereomatching (cascada) | no disponible | Resolución variable | no disponible en esta ficha | no disponible | Repo de investigación |
| IGEV-Stereo | Estereomatching (iterativo) | no disponible | Resolución variable | no disponible en esta ficha | no disponible | Repo de investigación |
| STTR | Estereomatching (transformer) | no disponible | Resolución variable | no disponible en esta ficha | no disponible | Repo de investigación |

No se dispone de datos comparativos de precisión en la información proporcionada; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas y calibradas; no funciona con imágenes no rectificadas sin preprocesado.
- Sensible a oclusiones, superficies sin textura, reflejos y cambios de iluminación entre vistas.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni tool calling.
- Los pesos no se alojan en el repositorio; dependen de enlaces externos (Dropbox) que pueden dejar de estar disponibles.
- La licencia de los pesos no está declarada explícitamente por los autores; el uso comercial se asume desde la licencia MIT del código, pero debe verificarse antes de producción.
- El repositorio tiene pocas descargas (16) y nula tracción (0 likes); es una integración de terceros, no el repo oficial.
- No se han publicado métricas de precisión (EPE, bad-pixel) en la información disponible; validar en el dominio objetivo antes de desplegar.
- El rendimiento y la memoria escalan con la resolución; a 12 MP la latencia supera los 2 s y requiere > 7 GiB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/raft-stereo
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Código original RAFT-Stereo: https://github.com/princeton-vl/RAFT-Stereo
- Licencia original (README, L79): https://github.com/princeton-vl/RAFT-Stereo/blob/6e93ed2169bd858dbb43033988563f3b0bb49506/README.md#L79
- Pesos (Dropbox): https://www.dropbox.com/scl/fi/5khx1bhz84dapi8vtwapg/models.zip?rlkey=ggddrn1du1iiq6mgc2dsdpmwi&dl=1
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/raft_stereo/card.toml
