# fastforks/flowseek

## Resumen

FlowSeek es un modelo de estimación de flujo óptico (optical flow) desarrollado por Matteo Poggi y Fabio Tosi (2025), portado y empaquetado para la librería `fastforks` por el usuario `fastforks`. Resuelve el problema de calcular el movimiento por píxel entre dos fotogramas RGB consecutivos, devolviendo un campo de flujo (dx, dy en píxeles) de la primera imagen a la segunda. Es relevante porque combina un estimador de flujo clásico tipo RAFT con un modelo de profundidad monocular congelado (Depth Anything V2 Small) para inyectar contexto geométrico y bases de movimiento de cámara, lo que mejora la calidad del flujo en escenas con movimiento rígido de cámara.

La arquitectura parte de SEA-RAFT (encoders ResNet18, regresión inicial de flujo, bloque de actualización ConvNeXt, 4 iteraciones) y añade las características de Depth Anything V2 Small junto con 8 bases de movimiento derivadas de la profundidad relativa. El tamaño disponible es la variante T (small); las variantes M y L usan Depth Anything V2 Base, cuyos pesos son no comerciales, y no se incluyen. El repositorio `fastforks/flowseek` es solo una model card: no aloja pesos, sino que descarga los pesos de los autores y los verifica mediante SHA-256.

El modelo está pensado para investigación y prototipado (tier experimental) y se distribuye con backends `portable` y `kernels`. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su ámbito es exclusivamente la visión por computador, en concreto la estimación de movimiento denso entre pares de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (ResNet18 encoders, regresion inicial de flujo, bloque de actualizacion ConvNeXt, 4 iteraciones) + Depth Anything V2 Small congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de dos imagenes) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Codigo: Apache-2.0 AND BSD-3-Clause; pesos: no se declara licencia separada (ver model card) |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores |

## Arquitectura y entrenamiento

FlowSeek se construye sobre SEA-RAFT: dos encoders ResNet18 extraen características de cada imagen, se realiza una regresion inicial de flujo y un bloque de actualizacion ConvNeXt refina el resultado durante 4 iteraciones (con `iters=12` para la variante FlowSeek (S) del paper). La innovacion principal es la incorporacion de un Depth Anything V2 Small congelado: sus caracteristicas se concatenan con las de matching, y su profundidad relativa genera 8 bases de movimiento (los campos de flujo que producirian traslaciones y rotaciones de camara). Un tercer encoder transforma esas bases en contexto adicional. Cada imagen se redimensiona a 518 x 518 para Depth Anything, independientemente del tamano de entrada.

El entrenamiento sigue el protocolo de los autores: preentrenamiento en TartanAir, luego FlyingChairs, FlyingThings3D (parte de SceneFlow) y finalmente una mezcla de FlyingThings3D, Sintel, KITTI 2015 y HD1K (TSKH). Depth Anything V2 Small fue entrenado por sus autores con imagenes sinteticas y reales pseudo-etiquetadas. No se especifica en la informacion disponible si hubo RLHF/DPO (no aplica a este tipo de modelo) ni el numero exacto de tokens o muestras de entrenamiento.

## Capacidades

- Estimacion de flujo optico denso entre dos imagenes RGB consecutivas: salida por pixel de (dx, dy) en pixeles.
- Acepta entradas de cualquier tamano H x W >= 128, redimensionadas o con padding interno.
- Integracion de profundidad relativa mediante Depth Anything V2 Small para aportar contexto geometrico.
- Generacion de 8 bases de movimiento derivadas de traslaciones y rotaciones de camara.
- Backends `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y TensorRT (fp16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Estabilizacion de video: calcular el flujo entre fotogramas consecutivos para compensar movimiento de camara y aplicar warping o recorte dinamico; el modelo aporta bases de movimiento de camara que mejoran la estimacion en escenas rigidas.
- Interpolacion de fotogramas: usar el flujo directo e inverso entre dos fotogramas para sintetizar frames intermedios en pipelines de aumento de tasa de refresco.
- Seguimiento de objetos y puntos: el campo de flujo denso permite propagar puntos de interes o mascaras entre fotogramas sin detector adicional.
- Analisis de movimiento en conduccion autonoma: estimar movimiento aparente de la escena entre frames de camara para tareas de odometria visual o deteccion de obstaculos en movimiento.
- Postproduccion y VFX: generar mapas de flujo para motion blur, retiming o composicion con warping de alta calidad.
- Investigacion en vision: servir como baseline reproducible de SEA-RAFT + Depth Anything para experimentos de flujo optico en benchmarks Sintel, KITTI y HD1K.
- Robotica y navegacion: estimar desplazamiento relativo entre imagenes consecutivas de una camara monocular en robots con recursos limitados, gracias a la variante T y al backend `kernels`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (EPE, Fl-all, etc.) en la informacion disponible. Los datos proporcionados son de velocidad y memoria en una RTX 5060 Ti 16 GB con entrada 1080x1920:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|
| `flowseek-t` | 650 | 457 | 396 | 255 | 1.8x | 6123 / 6252 | 1100 / 1154 |
| `flowseek-t-things` | 650 | 458 | 395 | 254 | 1.8x | 6123 / 6312 | 1100 / 1154 |
| `flowseek-t-things-notartan` | 651 | 458 | 395 | 254 | 1.8x | 6123 / 6312 | 1100 / 1154 |

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `flowseek-t` | 0.87 | 0.18 | 0.28 | 0.63 | 0.46 | 0.38 |
| `flowseek-t-things` | 0.78 | 0.18 | 0.67 | 0.46 | 0.47 | 0.40 |
| `flowseek-t-things-notartan` | 0.81 | 0.18 | 0.37 | 0.46 | 0.46 | 0.38 |

| Modelo | Entrada | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compile cold (s) | ONNX + engine (s) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|
| `flowseek-t` | 1080x1920 | 396 | 258 | 168 | 255 | 54.2 | 107 | 11328 / 11350 |
| `flowseek-t-things` | 1080x1920 | 395 | 258 | 168 | 254 | 54.6 | 102 | 11330 / 11352 |
| `flowseek-t-things-notartan` | 1080x1920 | 395 | 258 | 168 | 254 | 54.3 | 97.5 | 11328 / 11350 |

## Requisitos de hardware

- VRAM estimada para inferencia: con backend `kernels` en fp16, unos 1100 MiB asignados (1154 reservados) a 1080x1920; con backend `portable`, unos 6123 MiB asignados (6252 reservados) a la misma resolucion.
- GPU recomendadas: RTX 5060 Ti 16 GB es la hardware de referencia de los benchmarks; cualquier GPU NVIDIA con al menos 12 GB es adecuada para `portable` a 1080x1920. Para `kernels` basta con 2-4 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y RTX 5060 Ti 16 GB.
- Opciones de despliegue: PyTorch con backend `portable`, backend `kernels` (kernels CUDA de `fastforks/kernels`), `torch.compile` y TensorRT (fp16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 168 ms con TensorRT fp16, 254-255 ms con `kernels`, 258 ms con `torch.compile`, 395-396 ms con `portable` y 457-651 ms con el codigo original, todo a 1080x1920 en RTX 5060 Ti 16 GB. La preparacion de TensorRT requiere entre 97,5 y 107 s de build del engine, y `torch.compile` entre 54,2 y 54,6 s de primera llamada en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowSeek (T) | no disponible | cualquier H x W >= 128; 1080x1920 probado | 168-651 ms segun backend (RTX 5060 Ti) | Codigo Apache-2.0 AND BSD-3-Clause; pesos sin licencia separada | Pesos en enlaces de los autores; card en HF |
| SEA-RAFT | no disponible | no disponible | no disponible | no disponible | Codigo de los autores |
| RAFT | no disponible | no disponible | no disponible | no disponible | Codigo y pesos publicos |
| Depth Anything V2 Small | no disponible | 518 x 518 | no disponible | no disponible (pesos Base no comerciales) | Pesos publicos |

No se dispone de datos de calidad (EPE, Fl-all) ni de parametros para una comparacion cuantitativa rigurosa con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental (tier experimental): no se garantiza estabilidad ni calidad en produccion.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Solo se incluye la variante T; las variantes M y L usan Depth Anything V2 Base, cuyos pesos son no comerciales, y no estan disponibles.
- La licencia de los pesos no se declara de forma separada: la model card indica "see-model-card" y la evidencia de licencia se limita a los strings del codigo original (Apache-2.0 AND BSD-3-Clause, asumidos). Verificar antes de cualquier uso comercial.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero el flujo estimado puede ser incorrecto en regiones ocluidas, texturas repetitivas o movimientos grandes.
- Resolucion interna fija de 518 x 518 para Depth Anything, lo que puede perder detalle en imagenes de alta resolucion.
- El repositorio no aloja pesos: la descarga depende de enlaces externos (Google Drive) y de la verificacion SHA-256; si los enlaces cambian, el modelo no se puede cargar.
- Sin datos publicados de calidad (EPE, Fl-all) en la informacion disponible, por lo que no se puede comparar objetivamente con SEA-RAFT, RAFT u otros estimadores.
- Requiere GPU NVIDIA con CUDA para el backend `kernels`; el backend `portable` es la alternativa en PyTorch.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/flowseek
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de FlowSeek: https://github.com/mattpoggi/flowseek (commit `ba6407370bce`)
- Evidencia de licencia (script de pesos): https://github.com/mattpoggi/flowseek/blob/ba6407370bceeb96244cad4d60d37489f6eb471e/scripts/get_weights.sh
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `flowseek-t`: https://drive.usercontent.google.com/download?id=1IQoyY5PpKSadtiGuhWwVCqvgD3y8CyFd&export=download&confirm=t
- Pesos `flowseek-t-things`: https://drive.usercontent.google.com/download?id=1dnMzlRqX7wziynQvZjafsXjgbfibNAKG&export=download&confirm=t
- Pesos `flowseek-t-things-notartan`: https://drive.usercontent.google.com/download?id=1COOQFkMulzpBm4zMoWsaRGk7E3YcVr2I&export=download&confirm=t
