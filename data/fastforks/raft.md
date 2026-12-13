# fastforks/raft

## Resumen

RAFT (Recurrent All-Pairs Field Transforms) es un modelo de estimación de flujo óptico publicado originalmente por Teed y Deng en 2020. Dada una pareja de imágenes RGB consecutivas, predice el movimiento por píxel entre ambas (dx, dy en píxeles). Esta ficha corresponde al paquete `fastforks/raft`, un contenedor de tarjeta de modelo (no aloja pesos) que descarga los pesos de referencia de torchvision, los verifica mediante SHA-256 y ofrece una implementación sin dependencia de torchvision con dos backends: `portable` y `kernels`.

La relevancia de este paquete no está en el algoritmo en sí (que es el RAFT V2 de torchvision, entrenado desde cero con su receta de referencia), sino en la infraestructura de despliegue: kernels CUDA propios que aceleran la inferencia entre 5,4x y 5,8x respecto a la implementación original y reducen el pico de memoria de forma drástica (de unos 7 GiB a unos 0,3 GiB en resolución 1080x1920). Está pensado para pipelines de visión por computador en producción donde el flujo óptico es un componente intermedio.

El modelo es de propósito específico: no es un modelo de lenguaje ni un modelo generativo multimodal, sino un estimador denso de movimiento. Se distribuye en cuatro variantes (large, large-kitti, large-things y small) con pesos bajo licencia BSD-3-Clause asumida a partir del código, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RAFT: pirámide de correlación all-pairs a 1/8 de resolución + ConvGRU con 12 iteraciones de refinamiento; upsampling con máscara convexa aprendida (raft-small usa bilineal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de cualquier H x W >= 128, con padding a múltiplo de 8) |
| Tipos de cuantizacion | fp32 (original) y fp16 (probado en backend portable y kernels) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código BSD-3-Clause; pesos sin licencia separada declarada por los autores, registrada como "other" / "see-model-card"; uso comercial permitido según la evidencia recogida |
| Formato de pesos | `.pth` (PyTorch), descargados desde los enlaces de torchvision y verificados por SHA-256 |

## Arquitectura y entrenamiento

RAFT combina tres componentes: un extractor de características convolucional para cada imagen, una pirámide de correlación all-pairs calculada a 1/8 de resolución que captura similitudes entre todos los pares de píxeles, y un ConvGRU que itera 12 veces refinando el campo de flujo. El upsampling final usa una máscara convexa aprendida en las variantes large y bilineal en raft-small. Es una arquitectura puramente convolucional y recurrente, sin atención transformer ni mecanismos de contexto textual.

Los pesos son los V2 de torchvision, entrenados desde cero con la receta de referencia de optical flow. La secuencia de entrenamiento indicada es FlyingChairs (Freiburg) seguida de Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). Las variantes se diferencian por el conjunto de ajuste: `raft-large` y `raft-large-things` usan la combinación C+T (Chairs + Things), mientras que `raft-large-kitti` añade ajuste sobre KITTI (C+T+SKHT+K). No se documenta uso de RLHF ni DPO, algo esperable en un modelo de regresión densa.

La innovación práctica del paquete es el backend `kernels`: kernels CUDA específicos para la correlación all-pairs y el ConvGRU que reducen el tiempo de inferencia a 83,4 ms en 1080x1920 para raft-large (frente a 480 ms del original fp32 y 283 ms del portable) y el pico de memoria asignada a 332 MiB (frente a 7164 MiB del original). El backend portable mantiene compatibilidad sin kernels personalizados.

## Capacidades

- Estimación densa de flujo óptico: movimiento por píxel (dx, dy) entre dos fotogramas RGB consecutivos.
- Entrada de resolución arbitraria con H y W >= 128, con padding automático a múltiplo de 8.
- Cuatro variantes especializadas: `raft-large` (general), `raft-large-kitti` (ajustada a escenas de conducción), `raft-large-things` (ajustada a escenas sintéticas) y `raft-small` (menor coste computacional).
- Ejecución en fp16 con backend portable y kernels, con verificación de integridad de pesos por SHA-256.
- Compatibilidad con `torch.compile` (reduce a 195 ms en 1080x1920 para raft-large) y exportación a ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión de tarea única.

## Casos de uso

- Estabilización de vídeo: estimar el flujo entre fotogramas consecutivos para compensar movimiento de cámara y aplicar warping temporal; el backend kernels permite procesar 1080x1920 a ~12 fps en una RTX 5060 Ti.
- Interpolación de fotogramas: usar el flujo bidireccional entre pares de fotogramas para sintetizar frames intermedios en postproducción o streaming de baja tasa.
- Seguimiento de objetos y segmentación por movimiento: el flujo denso alimenta etapas posteriores de tracking o máscaras de movimiento en pipelines de videovigilancia.
- Odometría visual y robótica: la variante `raft-large-kitti` está ajustada a escenas de conducción, adecuada para estimar movimiento relativo entre cámaras en vehículos y robots.
- Análisis de movimiento en vídeo médico o deportivo: cuantificar desplazamientos por píxel en secuencias de alta resolución con memoria contenida (332 MiB en backend kernels).
- Preprocesado en pipelines de difusión de vídeo: generar mapas de flujo como condición auxiliar para modelos generativos de vídeo, con latencia de 83 ms por par en 1080x1920.
- Procesamiento por lotes en GPUs de consumo: el bajo pico de memoria del backend kernels (196-332 MiB) permite ejecutar varias instancias en paralelo en una sola GPU de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como KITTI o Sintel EPE) en la información disponible. Sí se incluyen métricas de rendimiento y memoria medidas por el autor del paquete:

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración vs original | Pico memoria portable (MiB) | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|---|
| raft-large | 480 | 283 | 83,4 | 5,7x | 5721 | 332 |
| raft-large-kitti | 480 | 284 | 84,2 | 5,7x | 5721 | 332 |
| raft-large-things | 481 | 283 | 83,5 | 5,8x | 5721 | 332 |
| raft-small | 196 | 141 | 36,5 | 5,4x | 5601 | 196 |

Medido sobre flujo sintético a 1080x1920 en una RTX 5060 Ti de 16 GB. Con `torch.compile`, raft-large baja a 195 ms (portable). La compilación en frío tarda 41,3 s. TensorRT no es viable en esta GPU: el build a 1080x1920 requiere más de 20 GB de memoria y falla.

## Requisitos de hardware

- VRAM estimada: backend kernels, 196-332 MiB de pico asignado a 1080x1920; backend portable, 5,6-5,7 GiB; implementación original, 7,0-7,2 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia), RTX 4090, A100 y H100 para lotes grandes o resoluciones superiores a 1024x2048.
- Cabe en GPUs de consumo: sí, con el backend kernels cabe en cualquier GPU con 1 GB o más; con el backend portable requiere al menos 8 GB.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; exportación a ONNX; `torch.compile`; TensorRT no soportado en la configuración medida.
- Latencia y throughput: 83,4 ms por par a 1080x1920 con raft-large y backend kernels (~12 fps); 36,5 ms con raft-small (~27 fps). Primera llamada: 0,11 s (kernels) y 0,30 s (portable). Carga del modelo: 1,07 s (kernels) y 0,17 s (portable).

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de correlación | Iteraciones de refinamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAFT (este paquete) | Flujo óptico denso | 1/8 | 12 | BSD-3-Clause (código); pesos "see-model-card" | Hugging Face como tarjeta; pesos en torchvision |
| RAFT original (torchvision) | Flujo óptico denso | 1/8 | 12 | BSD-3-Clause | torchvision |
| FlowNet2 | Flujo óptico denso | Múltiple | No recurrente | BSD-3-Clause | Repositorios de investigación |
| PWC-Net | Flujo óptico denso | Pirámide | Iterativo | MIT | Repositorios de investigación |

No se dispone de datos de benchmarks comparativos de calidad en la información proporcionada, por lo que la comparación se limita a características arquitectónicas y de licencia. Frente al RAFT original de torchvision, este paquete añade los kernels acelerados y elimina la dependencia de torchvision, a costa de una mayor complejidad de instalación.

## Limitaciones y advertencias

- El repositorio es solo una tarjeta de modelo: no contiene pesos. La descarga y verificación de integridad depende de enlaces externos a torchvision.
- La licencia de los pesos no está declarada de forma explícita por los autores; se asume BSD-3-Clause a partir de la licencia del código. Conviene verificar antes de un uso comercial en producción.
- El modelo no está entrenado para texto, código ni razonamiento: cualquier uso fuera de flujo óptico denso no es válido.
- Rendimiento dependiente del dominio: las variantes están ajustadas a dominios concretos (KITTI para conducción, Things para escenas sintéticas); usar la variante inadecuada degrada la calidad del flujo.
- TensorRT no es viable en GPUs de 16 GB a 1080x1920 por el volumen de correlación all-pairs; el despliegue en producción debe planificarse con los backends portable o kernels.
- La compilación con `torch.compile` añade 41 s de preparación en frío, lo que afecta al arranque en entornos serverless.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez ante oclusiones, cambios de iluminación o movimiento rápido, aspectos críticos en flujo óptico.
- Solo se ha probado fp16; no se documenta soporte de int8 ni otras cuantizaciones.

## Enlaces

- Tarjeta del modelo en Hugging Face: https://huggingface.co/fastforks/raft
- Repositorio de código del paquete: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de RAFT en torchvision: https://github.com/pytorch/vision
- Evidencia de licencia: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/torchvision/models/optical_flow/raft.py#L576
- Pesos raft-large: https://download.pytorch.org/models/raft_large_C_T_SKHT_V2-ff5fadd5.pth
- Pesos raft-large-kitti: https://download.pytorch.org/models/raft_large_C_T_SKHT_K_V2-b5c70766.pth
- Pesos raft-large-things: https://download.pytorch.org/models/raft_large_C_T_V2-1bb1363a.pth
- Pesos raft-small: https://download.pytorch.org/models/raft_small_C_T_V2-01064c6d.pth
