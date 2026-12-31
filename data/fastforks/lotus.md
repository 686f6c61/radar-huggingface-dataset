# fastforks/lotus

## Resumen

`fastforks/lotus` es una tarjeta de modelo (sin pesos alojados) que distribuye y verifica las variantes Lotus de estimación de normales de superficie a partir de una única imagen RGB. Lotus, presentado por He et al. en ICLR 2025, reutiliza la UNet de Stable Diffusion 2 ajustada para predecir el latente de normales en un solo paso: la variante Lotus-G (generativa) aplica además un paso de eliminación de ruido sobre un latente ruidoso, mientras que Lotus-D es determinista. El repositorio agrupa las versiones v1.1, con normales alineadas, de las dos familias (`lotus-normal-d-v1-1` y `lotus-normal-g-v1-1`).

El modelo resuelve la predicción de normales monoculares (un vector unitario por píxel en el marco de cámara: x derecha, y abajo, z hacia el observador) con una arquitectura de difusión destilada a un paso, lo que da inferencia rápida sin muestreo iterativo. `fastforks` no aloja los pesos: descarga los ficheros originales de los repositorios de `jingheya` y los valida con huellas SHA-256 publicadas en su `card.toml`.

La relevancia práctica está en el rendimiento y la huella de memoria: con los kernels optimizados, una imagen de 994x1482 se procesa en 105 ms con 2322 MiB de memoria pico asignada, frente a 344 ms y 3835 MiB de la implementación original. Se ha probado hasta 3000x4000 en una GPU de 16 GB (RTX 5060 Ti) con 3,0 GiB de pico asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 2 ajustada (difusión de un paso) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; cualquier H x W >= 1) |
| Tipos de cuantizacion | no disponible; fp16 es la precisión de referencia en las pruebas publicadas |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | openrail++ (restricciones OpenRAIL++-M de Stable Diffusion 2); pesos bajo Apache-2.0; código Apache-2.0 |
| Formato de pesos | safetensors (unet y vae); no alojados en este repositorio |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Tarea (pipeline) | depth-estimation (salida `normals`) |
| Salida | `result.normals` `[B, H, W, 3]`, vectores unitarios en marco de cámara |
| Variantes | `lotus-normal-d-v1-1@1` (determinista), `lotus-normal-g-v1-1@1` (generativa) |
| Backends | `portable`, `kernels` (kernels en `fastforks/kernel-libs`) |
| Librería | `fastforks` |
| Modelos base | `jingheya/lotus-normal-d-v1-1`, `jingheya/lotus-normal-g-v1-1` |
| Nivel | experimental |

## Arquitectura y entrenamiento

Lotus se basa en la UNet de Stable Diffusion 2 ajustada para predecir el latente de normales en un solo paso. En la variante genérica (Lotus-G) el modelo también ejecuta un paso de eliminación de ruido sobre un latente ruidoso; en la determinista (Lotus-D) la predicción es directa, sin componente de muestreo. La versión v1.1 alinea las normales respecto a versiones anteriores.

El entrenamiento parte de la base de Stable Diffusion 2 (subconjuntos de LAION-5B) y se ajusta con datos sintéticos de Hypersim y Virtual KITTI 2, según el artículo de Lotus (arXiv 2409.18124). La salida son normales en el marco de cámara, lo que permite derivar mapas de profundidad o integrar las normales en pipelines de reconstrucción. El repositorio de `fastforks` no redistribuye los pesos: descarga los ficheros de los repositorios de `jingheya` y comprueba su integridad con SHA-256, usando el código original en el commit `b737e12238d2`.

## Capacidades

- Predicción de normales de superficie monoculares a partir de una imagen RGB.
- Salida en vectores unitarios `[B, H, W, 3]` en marco de cámara (x derecha, y abajo, z hacia el observador).
- Dos modos: determinista (Lotus-D) y generativo con eliminación de ruido de un paso (Lotus-G).
- Acepta cualquier tamaño de entrada H x W >= 1, con redimensionado o relleno interno.
- Sin requisito de intrínsecos de cámara para las variantes de normales.
- Ejecución en dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados, hasta 3,3x más rápido que la implementación original).
- Compatible con `torch.compile` (222 ms en 994x1482) y exportación a TensorRT fp16 (107 ms).
- No incluye generación de texto, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Reconstrucción 3D y malla: las normales por píxel en marco de cámara sirven como entrada para integración de superficies o refiinamiento de mallas en pipelines de fotogrametría, con 105 ms por imagen de 994x1482 en el backend `kernels`.
- Aumento de datos para visión artificial: generar mapas de normales sintéticos de escenas Hypersim y Virtual KITTI 2 al estilo del entrenamiento original para tareas de segmentación o detección dependientes de geometría.
- Control de calidad en inspección industrial: detectar superficies anómalas comparando las normales predichas con una referencia geométrica; la variante determinista (Lotus-D) da resultados reproducibles para umbrales fijos.
- Estimación de profundidad en robótica o conducción: integrar las normales para obtener profundidad relativa y alimentar planificación de traysectorias o evitación de obstáculos en tiempo real, aprovechando la latencia de 105 ms y el uso de memoria de 2322 MiB.
- Escenas de alta resolución: procesar imágenes de hasta 3000x4000 en una GPU de 16 GB (3,0 GiB de pico asignado) para cartografía aérea o inspección de edificios.
- Integración en flujos de diseño y CGI: extraer normales de fotografías para el trazado de luz o para el ajuste de materiales en motores de render, usando el backend `portable` o `kernels` según la latencia requerida.
- Investigación en consistencia geométrica: emplear la variante generativa (Lotus-G) para estudiar la alineación de normales y la eliminación de ruido en un paso, con punto de partida el modelo base `jingheya/lotus-normal-g-v1-1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (métricas de error angular, RMSE de profundidad o similares) en la información disponible. Los datos publicados son de velocidad y memoria (backend `portable`, fp16, RTX 5060 Ti 16 GB):

| Modelo | Entrada | Original | Portable | Kernels | Aceleración vs original | Aceleración vs portable | Memoria pico (MiB, asignada/reservada) original | Memoria pico portable | Memoria pico kernels |
|---|---|---|---|---|---|---|---|---|---|
| `lotus-normal-d-v1-1` | 994x1482 | 344 ms | 269 ms | 105 ms | 3,3x | 2,6x | 3835 / 3898 | 2632 / 2938 | 2322 / 2548 |
| `lotus-normal-g-v1-1` | 994x1482 | 344 ms | 269 ms | 105 ms | 3,3x | 2,6x | 3836 / 3898 | 2632 / 2938 | 2322 / 2548 |

| Modelo | Carga (s): original | Carga: portable | Carga: kernels | Primera llamada (s): original | Primera llamada: portable | Primera llamada: kernels |
|---|---|---|---|---|---|---|
| `lotus-normal-d-v1-1` | 2,10 | 0,96 | 1,09 | 0,56 | 0,56 | 0,32 |
| `lotus-normal-g-v1-1` | 10,43 | 1,07 | 1,19 | 1,15 | 0,57 | 0,32 |

| Modelo | Entrada | Portable | torch.compile | TensorRT (fp16) | Kernels | Preparación compile (fría) | Preparación ONNX + engine | Memoria pico portable (MiB) | Memoria pico compile (MiB) | Memoria pico kernels (MiB) | Memoria pico TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `lotus-normal-d-v1-1` | 994x1482 | 269 ms | 222 ms | 107 ms | 105 ms | 63,9 s | 183 s | 2632 / 2938 | 2344 / 2416 | 2322 / 2548 | 4215 / 4242 |
| `lotus-normal-g-v1-1` | 994x1482 | 269 ms | 222 ms | 107 ms | 105 ms | 63,4 s | 183 s | 2632 / 2938 | 2344 / 2416 | 2322 / 2548 | 4213 / 4240 |

## Requisitos de hardware

- VRAM estimada: 2322 MiB asignada (2548 MiB reservada) con el backend `kernels` para 994x1482; 2632 MiB asignada (2938 reservada) con `portable`; 3,0 GiB de pico asignado hasta 3000x4000 en fp16.
- GPU probada: RTX 5060 Ti de 16 GB, suficiente para entradas hasta 3000x4000 en ambos variantes.
- Cabe en GPU de consumo: sí, con al menos ~4 GB de VRAM libres para las resoluciones probadas; no se especifican mínimos oficiales.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), PyTorch con `torch.compile`, exportación ONNX y TensorRT fp16 (107 ms por 994x1482; construcción del engine: 183 s; memoria ~4215 MiB con engine y torch).
- Latencia y throughput: 105 ms por imagen de 994x1482 con `kernels` (9,5 imágenes/s); 269 ms con `portable`; 222 ms con `torch.compile`; 107 ms con TensorRT. No se proporcionan cifras de throughput en lotes.
- Tiempo de carga: 0,96-1,09 s (portable/kernels) frente a 2,10 s (original) en Lotus-D y 10,43 s (original) en Lotus-G.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. El catálogo de `fastforks` cita otros estimadores de profundidad (`metric3d-vit-large`, `da3metric-large`, `unidepth-v2-vitl14`, `unik3d-vitl`, `depth-pro`, `MoGe`, `zoedepth-nk`, `da3mono-large`), pero no se ofrecen sus parámetros, contexto ni rendimiento para una comparación directa; además, aquellos devuelven mapas de profundidad y Lotus devuelve normales, lo que limita la comparación funcional.

## Limitaciones y advertencias

- Licencia: el repositorio declara `openrail++` y los pesos son Apache-2.0, pero al derivar de Stable Diffusion 2 se aplican además las restricciones de uso de CreativeML OpenRAIL++-M (anexo A), que condicionan la redistribución de los pesos. Hay que revisar los términos antes de uso comercial.
- El paquete original se registra como de uso de investigación (`research-use package`); verificar las condiciones antes de producción.
- Naturaleza del repositorio: es solo una tarjeta de modelo, sin pesos; la integridad depende de la descarga desde los repositorios de `jingheya` y de la verificación SHA-256.
- Nivel experimental declarado en la propia tarjeta.
- No hay datos publicados de precisión cuantitativa (error angular, robustez a iluminación, texturas sin rasgos) ni evaluación de sesgos.
- Riesgo de alucinación geométrica en superficies ambíguas, reflectantes o sin textura: no se documentan análisis de fallos.
- La salida son normales, no profundidad métrica; su uso para medidas en metros requiere integración adicional.
- No se especifican tamaños nativos de entrenamiento ni comportamiento fuera de la distribución de Hypersim y Virtual KITTI 2.

## Enlaces

- Tarjeta de modelo: https://huggingface.co/fastforks/lotus
- Pesos de la variante determinista: https://huggingface.co/jingheya/lotus-normal-d-v1-1
- Pesos de la variante generativa: https://huggingface.co/jingheya/lotus-normal-g-v1-1
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original (Lotus): https://github.com/EnVision-Research/Lotus (commit `b737e12238d2`)
- Artículo de Lotus: https://arxiv.org/abs/2409.18124
- Licencia de Stable Diffusion 2 (OpenRAIL++-M): https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
