# fastforks/anysplat

## Resumen

AnySplat es un modelo de reconstruccion 3D feed-forward que genera representaciones Gaussian Splatting a partir de multiples imagenes de una misma escena, sin necesidad de poses de camara ni calibracion previa. Desarrollado originalmente por Jiang et al. (arXiv 2505.23716) en el marco del proyecto InternRobotics, el modelo combina un backbone VGGT-1B con cabeceras especificas para estimar camaras, profundidad y Gaussianas por pixel, fusionando todas las vistas en una unica escena 3D.

La version aqui descrita es el paquete `fastforks/anysplat`, una reimplementacion de inferencia del modelo original publicada por el proyecto fastforks. Este repositorio no aloja pesos: actua como model card que referencia los pesos de los autores (`lhjiang/anysplat`) y verifica su integridad mediante SHA-256. La libreria `fastforks` ofrece backends `portable` y `kernels` con aceleracion opcional, ademas de soporte para `torch.compile` y TensorRT.

El modelo es relevante porque elimina dos pasos tradicionalmente costosos en pipelines de reconstruccion 3D (estimacion de poses y calibracion de camaras), permitiendo reconstruir escenas a partir de conjuntos de imagenes no estructurados. Su licencia CC-BY-NC-4.0 restringe el uso comercial, lo que lo posiciona como herramienta de investigacion mas que como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VGGT-1B (agregador fine-tuned) + cabeceras de camara y profundidad + cabecera DPT Gaussiana |
| Parametros totales | no disponible (inicializado desde VGGT-1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa multiples vistas; probado con 7 vistas fuente) |
| Tipos de cuantizacion | fp16, fp32 (no se documentan cuantizaciones de 8 o 4 bits) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC-BY-NC-4.0 (pesos); codigo MIT AND LicenseRef-VGGT |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Salidas | depth, confidence, world_points, intrinsics, cam_to_world, gaussians |
| Backends | portable, kernels |
| Tamano de entrada | cualquier H x W >= 1 (redimensionado/padding interno); probado hasta 3000x4000 |

## Arquitectura y entrenamiento

AnySplat emplea un backbone VGGT-1B preentrenado como agregador multi-vista. Sobre el se montan tres cabeceras: una cabecera de camara que predice intrinsics y extrinsics por vista, una cabecera de profundidad que estima mapas de profundidad y confianza, y una cabecera DPT Gaussiana que produce por pixel los parametros de una Gaussiana 3D (opacidad, escala, rotacion y armonicos esfericos de grado 4). Las Gaussianas de todas las vistas se fusionan por voxel en una unica escena accesible como `result.gaussians` y exportable a PLY.

Segun el paper (arXiv 2505.23716), el entrenamiento utiliza una mezcla de datasets publicos multi-vista; el repositorio de fastforks incluye configuraciones para CO3Dv2, DL3DV y ScanNet++. El modelo se inicializa desde VGGT-1B y se afina de extremo a extremo. La inferencia es puramente forward: no incluye renderer, de modo que la salida es la representacion Gaussiana y los mapas auxiliares, no imagenes renderizadas.

## Capacidades

- Reconstruccion 3D feed-forward de escenas a partir de multiples imagenes, sin requerir poses ni calibracion.
- Estimacion conjunta de camaras (intrinsics y cam_to_world) cuando no se proporcionan.
- Prediccion de mapas de profundidad y confianza por vista.
- Generacion de nubes de puntos 3D (`world_points`) y Gaussianas 3D exportables a PLY.
- Funciona tanto en regimen de multi-view stereo con camaras conocidas como en regimen no posado.
- Acepta entradas de cualquier resolucion (redimensionado/padding interno).
- Aceleracion mediante `torch.compile` y TensorRT, con backend `kernels` optimizado.
- No dispone de capacidades de texto, codigo, tool calling ni agentes: es un modelo puramente visual/3D.

## Casos de uso

- Reconstruccion de escenas a partir de fotografias no calibradas: util para digitalizacion de espacios donde no se dispone de metadatos EXIF fiables ni de un pipeline de Structure-from-Motion previo.
- Generacion de activos 3D para investigacion en vision por computador: produce Gaussianas 3D y nubes de puntos listas para experimentar con renderizado o evaluacion downstream.
- Benchmarking de metodos de reconstruccion: al ofrecer salidas de profundidad y camaras comparables, sirve como referencia en estudios de MVS o de estimacion de poses.
- Prototipado de pipelines image-to-3D: la API devuelve `result.gaussians` y permite `save("scene.ply")`, lo que facilita integrar la salida en herramientas de visualizacion 3D.
- Analisis de escenas en entornos de investigacion con restricciones de hardware: el backend `portable` en fp16 consume aproximadamente 4 GiB en una RTX 5060 Ti, lo que permite experimentar en GPU de consumo.
- Evaluacion de tecnicas de aceleracion: el repositorio documenta comparativas entre backend original, `portable`, `kernels`, `torch.compile` y TensorRT, util para estudiar trade-offs de latencia y memoria.
- Reconstruccion de alta resolucion: probado hasta 3000x4000 con 6,5 GiB de pico asignado, adecuado para escenas con detalle fino en investigacion.

## Benchmarks y rendimiento

### Precision en DTU (640x512, 7 vistas fuente)

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| anysplat | DTU scans 1, 9, 24, 33, 75 | 0.0108 / 99.93 | 0.0108 / 99.93 | 0.0109 / 99.93 | 0.0108 / 99.93 | 0.0108 / 99.93 |

Metricas AbsRel / delta1 (%) sobre pixeles con ground truth, con escalado mediano por imagen.

### Velocidad y memoria (multiview sintetico, 336x518, RTX 5060 Ti 16 GB)

| Variante | Tiempo original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | vs portable |
|---|---|---|---|---|---|---|
| anysplat | no medido | 741 ms | 505 ms | 366 ms | 2,0x | 1,4x |

Memoria pico (MiB, asignada/reservada): original 8931/9394; portable 4032/4452; kernels 4039/4232.

### Arranque y primera llamada (336x518)

| Variante | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| anysplat | 8,32 s | 4,71 s | 4,04 s | 3,07 s | 0,89 s | 0,71 s |

### torch.compile y TensorRT (336x518)

| Variante | Portable | Compile | TensorRT fp16 | Kernels | Preparacion compile | Preparacion ONNX+engine |
|---|---|---|---|---|---|---|
| anysplat | 505 ms | 427 ms | 314 ms | 366 ms | 80,3 s | 215 s |

Memoria pico (MiB): portable 4032/4452; compile 4137/4694; kernels 4039/4232; TensorRT 7629/7674.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GiB en fp16 con backend `portable` o `kernels` para entradas de 336x518; hasta 6,5 GiB asignados para 3000x4000.
- GPU probada: NVIDIA RTX 5060 Ti 16 GB (sm_120). Compatible con cualquier GPU CUDA con suficiente memoria.
- Cabe en GPU de consumo: si, con al menos 8 GB de VRAM para resoluciones moderadas; 16 GB recomendables para resoluciones altas.
- Opciones de despliegue: libreria `fastforks` con backends `portable` y `kernels`; soporte de `torch.compile` y TensorRT (via ONNX).
- Latencia: 366-505 ms por inferencia a 336x518 en RTX 5060 Ti segun backend; 314 ms con TensorRT.
- Throughput: no documentado mas alla de los tiempos por llamada.
- Tiempo de compilacion: 80,3 s para `torch.compile`; 215 s para construccion de motor TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnySplat (fastforks) | no disponible (VGGT-1B) | Multiples vistas, sin limite documentado | Gaussian Splatting feed-forward | CC-BY-NC-4.0 | Pesos en HF (lhjiang/anysplat) |
| VGGT-1B | 1B aprox. | Multiples vistas | Estimacion de camaras y profundidad | CC-BY-NC-4.0 | Pesos publicos |
| DUSt3R | no disponible | Multiples vistas | Reconstruccion por pares | CC BY-NC-SA | Pesos publicos |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial de los pesos. El codigo original es MIT pero incorpora componentes bajo VGGT License, y el checkpoint deriva de VGGT-1B (CC-BY-NC-4.0).
- El repositorio `fastforks/anysplat` no aloja pesos: requiere descargar desde `lhjiang/anysplat` y verificar el SHA-256 manualmente.
- Modelo experimental (tier experimental): no apto para produccion sin validacion adicional.
- Solo inferencia forward: no incluye renderer, por lo que no genera imagenes desde las Gaussianas.
- Sin capacidades de texto, codigo ni agentes; no es un modelo de lenguaje.
- Riesgo de alucinacion geometrica: como todo modelo generativo 3D, puede producir geometria plausible pero incorrecta en regiones con poca cobertura o texturas ambiguas.
- Dependencia de CUDA y PyTorch; no se documenta soporte para CPU mas alla de la verificacion de paridad.
- La precision se ha validado principalmente en DTU; el comportamiento en otros dominios (interiores, escenas dinamicas) no esta documentado en la informacion disponible.
- La cabecera Gaussiana original arrastra una cabecera de licencia Naver CC BY-NC-SA obsoleta; fastforks reimplementa esa cabecera, pero conviene revisar la cadena de licencias antes de cualquier uso.

## Enlaces

- Hugging Face (fastforks): https://huggingface.co/fastforks/anysplat
- Pesos de los autores: https://huggingface.co/lhjiang/anysplat
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Codigo original AnySplat: https://github.com/InternRobotics/AnySplat
- Paper: https://arxiv.org/abs/2505.23716
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion de modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/anysplat/card.toml
- Licencia original: https://github.com/InternRobotics/AnySplat/blob/5f5e208a7dd57d52e43ea0d553a95eab526e8775/LICENSE
