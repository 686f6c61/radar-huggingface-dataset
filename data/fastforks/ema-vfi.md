# fastforks/ema-vfi

## Resumen

EMA-VFI es un modelo de interpolación de fotogramas de vídeo (video frame interpolation, VFI) presentado por Zhang et al. en CVPR 2023 y empaquetado para su uso práctico por el proyecto fastforks. Dado un par de imágenes RGB consecutivas, el modelo sintetiza el fotograma intermedio correspondiente a un instante `timestep` arbitrario en el intervalo [0, 1]. Resuelve el problema clásico de aumentar la tasa de fotogramas (por ejemplo, convertir 30 fps en 60 o 120 fps) sin depender de captura de alta velocidad, algo relevante para postproducción, restauración de metraje antiguo y generación de vídeo con IA.

La arquitectura es híbrida CNN-Transformer: dos etapas de atención por ventanas (a 1/16 y 1/32 de la resolución) hacen que cada fotograma atienda al otro, y el mapa de atención proporciona simultáneamente rasgos de apariencia y de movimiento (desplazamientos de píxel ponderados por atención). Dos cabezas estiman el flujo hacia cada fotograma y una máscara de fusión, y una U-Net refina la mezcla de ambos fotogramas deformados. El repositorio de Hugging Face es únicamente una model card: no aloja pesos, sino que fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256.

El proyecto ofrece cuatro variantes: `ema-vfi` y `ema-vfi-small` entrenadas para el fotograma central (timestep fijo 0,5) y `ema-vfi-t` y `ema-vfi-small-t` para cualquier instante en [0, 1]. Está marcado como "experimental" y su utilidad actual es la de un componente de bajo nivel dentro de pipelines de vídeo, no la de un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN + Transformer con atención inter-fotograma por ventanas (1/16 y 1/32), cabezas de flujo bidireccional, máscara de fusión y refiner U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de dos imágenes; cualquier H x W >= 32, rellenado a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (probado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos de las cuatro variantes; uso comercial permitido) |
| Formato de pesos | `.pkl` (checkpoints PyTorch originales de los autores, no alojados en el repo) |
| Variantes | `ema-vfi`, `ema-vfi-small`, `ema-vfi-t`, `ema-vfi-small-t` |
| Backends | `portable`, `kernels` (kernels CUDA propios) |
| Salida | Fotograma RGB en [0, 1] en el instante `timestep` (0,5 por defecto) |
| Hardware de referencia | RTX 5060 Ti 16 GB |

## Arquitectura y entrenamiento

EMA-VFI combina un backbone convolucional con dos etapas de atención Transformer por ventanas a resoluciones reducidas (1/16 y 1/32 de la imagen de entrada). En cada etapa, un fotograma atiende al otro y el mapa de atención resultante se reutiliza para dos fines: extraer rasgos de apariencia y derivar rasgos de movimiento en forma de desplazamientos de píxel ponderados por atención. A partir de ahí, dos cabezas estiman el flujo óptico hacia el primer y el segundo fotograma, junto con una máscara de fusión; una U-Net refina después la combinación de ambos fotogramas deformados para producir el fotograma interpolado.

En cuanto a datos, las variantes de tiempo fijo (`ema-vfi`, `ema-vfi-small`) se entrenan con tripletes de Vimeo-90K según el `train.py` del repositorio original. Para las variantes de tiempo arbitrario (`_t`), la model card indica que se evalúan en benchmarks 4x/8x pero no explicita sus datos de entrenamiento; el paper menciona séptuplos de Vimeo-90K. No se documentan en la información disponible fases de RLHF, DPO ni preferencias humanas, algo esperable en un modelo de regresión de píxeles. La innovación técnica central es precisamente el uso compartido del mapa de atención inter-fotograma para apariencia y movimiento, que evita módulos separados de estimación de flujo.

## Capacidades

- Interpolación de fotogramas de vídeo a partir de dos imágenes RGB consecutivas.
- Interpolación en tiempo arbitrario en [0, 1] con las variantes `_t` (0 = primer fotograma, 1 = segundo).
- Interpolación de fotograma central fijo (0,5) con las variantes no `_t`.
- Entrada de resolución variable: cualquier H x W >= 32, rellenada a múltiplo de 32.
- Ejecución en fp16 con dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT (según las tablas de rendimiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni texto: es un modelo puramente image-to-image.
- No dispone de modo thinking, visión de alto nivel, audio ni capacidades multilingües.

## Casos de uso

- **Aumento de tasa de fotogramas en postproducción**: convertir material rodado a 24/30 fps en 60/120 fps insertando fotogramas intermedios; las variantes `_t` permiten además posiciones no centrales para ritmos irregulares.
- **Cámara lenta de calidad**: generar fotogramas intermedios para secuencias de slow-motion sin recurrir a interpolación óptica clásica, usando `ema-vfi` para el punto medio y `_t` para múltiples subdivisiones.
- **Restauración de metraje antiguo**: recuperar fluidez en vídeo de archivo de baja tasa de fotogramas antes de un reescalado o remasterización, aprovechando la entrada de resolución arbitraria.
- **Generación de vídeo con IA**: como módulo de post-proceso que suaviza la salida de modelos texto-a-vídeo o imagen-a-vídeo que producen pocos fotogramas por segundo.
- **Pipelines de visión por computador**: aumentar la densidad temporal de datasets de vídeo para tareas de detección o seguimiento, generando fotogramas sintéticos entre muestras etiquetadas.
- **Prototipado en investigación**: evaluar interpolación con atención inter-fotograma frente a métodos de flujo óptico, gracias a los backends `portable` y `kernels` y a la verificación SHA-256 de pesos.
- **Despliegue en GPU de consumo**: procesar vídeo 1080x1920 en una RTX 5060 Ti 16 GB con latencias de 84-233 ms por fotograma según variante y backend.

## Benchmarks y rendimiento

Rendimiento medido en interpolación sintética a 1080x1920 sobre RTX 5060 Ti 16 GB (fp16):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `ema-vfi` | 296 | 233 | 185 | 1,6x | 1659 / 2082 |
| `ema-vfi-small` | 121 | 89,4 | 84,4 | 1,4x | 1614 / 1792 |
| `ema-vfi-small-t` | 114 | 89,4 | 84,3 | 1,4x | 1614 / 1792 |
| `ema-vfi-t` | 287 | 233 | 207 | 1,4x | 2827 / 3184 |

Con `torch.compile` y TensorRT se obtienen mejoras adicionales a 1080x1920:

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) |
|---|---|---|---|---|
| `ema-vfi` | 233 | 165 | 124 | 185 |
| `ema-vfi-small` | 89,4 | 59,6 | 43,7 | 84,4 |
| `ema-vfi-small-t` | 89,4 | 59,8 | 43,4 | 84,3 |
| `ema-vfi-t` | 233 | 165 | 125 | 207 |

Resoluciones máximas probadas (portable, fp16): `ema-vfi` y `ema-vfi-t` hasta 1988x2880 (7,4 GiB pico asignado); `ema-vfi-small` y `ema-vfi-small-t` hasta 3000x4000 (8,9 GiB pico asignado). No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, VFIM) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,6-2,8 GiB asignados en 1080x1920 según variante en backend portable; hasta ~7,4-8,9 GiB en resoluciones 4K/6K.
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia documentado; por consumo de memoria, cualquier GPU con 8 GB o más debería ejecutar las variantes en 1080p, y 16 GB permiten resoluciones altas.
- Cabe en GPU de consumo: sí, incluidas RTX 3060/4060/5060 y superiores con al menos 8 GB para 1080p.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` (kernels CUDA propios); soporte de `torch.compile` y exportación a ONNX + TensorRT. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 84-233 ms por fotograma a 1080x1920 en portable/kernels; 43-125 ms con TensorRT fp16. El tiempo de compilación en frío es de ~67-91 s (compile o build de engine ONNX/TensorRT).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMA-VFI (este) | Híbrido CNN-Transformer, VFI | no disponible | Dos imágenes H x W >= 32 | Apache-2.0 | Pesos en Google Drive de los autores, verificación SHA-256 vía fastforks |
| RIFE | CNN, VFI | no disponible | Dos imágenes | MIT (según proyecto original) | Pesos públicos en GitHub |
| FILM | CNN, VFI | no disponible | Dos imágenes | Apache-2.0 (según proyecto original) | Pesos públicos en GitHub |
| IFRNet | CNN, VFI | no disponible | Dos imágenes | no disponible | Pesos públicos |

La comparación cuantitativa de calidad (PSNR/SSIM) no está disponible en la información proporcionada; los datos de rendimiento anteriores solo permiten comparar latencias entre variantes de EMA-VFI, no frente a RIFE, FILM o IFRNet.

## Limitaciones y advertencias

- Modelo marcado como "experimental" por el propio proyecto: no se garantiza estabilidad de API ni de resultados en producción.
- Solo interpola entre dos fotogramas; no genera secuencias completas ni acepta condicionamiento textual.
- Las variantes sin sufijo `_t` solo producen el fotograma central (0,5); para tiempos arbitrarios hay que usar las variantes `_t`.
- No se documentan sesgos, pero al ser un modelo de regresión de píxeles puede fallar en oclusiones, movimientos rápidos, desenfoque de movimiento y cambios de iluminación, produciendo artefactos o ghosting.
- Riesgo de alucinación visual: puede inventar contenido en regiones ocluidas o con poco detalle.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que el paquete original es de "research-use" y recomienda revisar las cadenas de licencia antes de otros usos.
- Los pesos no se alojan en Hugging Face: dependen de enlaces de Google Drive de los autores, lo que introduce un punto de fallo externo.
- El repositorio de Hugging Face no contiene pesos, solo la model card y los hashes SHA-256.
- No hay información sobre idiomas ni capacidades multilingües porque el modelo no procesa texto.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/ema-vfi
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original EMA-VFI (MCG-NJU): https://github.com/MCG-NJU/EMA-VFI
- Commit de referencia del código original: https://github.com/MCG-NJU/EMA-VFI/tree/75b6f6a889e6
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia del código original: https://github.com/MCG-NJU/EMA-VFI/blob/75b6f6a889e695df875e103374040d47a4cfac7c/LICENSE
- README original con checkpoints: https://github.com/MCG-NJU/EMA-VFI/blob/75b6f6a889e695df875e103374040d47a4cfac7c/README.md
- Carpeta de checkpoints de los autores: https://drive.google.com/drive/folders/16jUa3HkQ85Z5lb5gce1yoaWkP-rdCd0o
- Pesos `ema-vfi`: https://drive.usercontent.google.com/download?id=1XCNoyhA1RX3m8W-XJK8H8inH47l36kxP&export=download&confirm=t
- Pesos `ema-vfi-small`: https://drive.usercontent.google.com/download?id=1xam35ckjkepfIK0o8BwqX5-NgwPoR-Dx&export=download&confirm=t
- Pesos `ema-vfi-small-t`: https://drive.usercontent.google.com/download?id=1mVC3gZVHibbwvDsw2Z1yuBkMjmDCZyG6&export=download&confirm=t
- Pesos `ema-vfi-t`: https://drive.usercontent.google.com/download?id=1mL4ht5DYFMA1CYiGDFbej-ufh5QoqfwN&export=download&confirm=t
