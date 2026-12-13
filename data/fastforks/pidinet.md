# fastforks/pidinet

## Resumen

PiDiNet es un detector de bordes y contornos basado en redes de diferencia de píxeles (pixel difference networks), publicado originalmente por Su et al. en ICCV 2021. El repositorio `fastforks/pidinet` no contiene pesos propios: es una model card que documenta la integración de los pesos originales del autor (lllyasviel/Annotators, correspondientes a ControlNet 1.1) dentro del framework fastforks, que descarga los checkpoints y los verifica mediante SHA-256. Se trata de un preprocesador de ControlNet para la tarea de detección de bordes, equivalente al `PidiNetDetector` de `controlnet_aux` y al nodo "PiDiNet Soft-Edge Lines" de ComfyUI.

El modelo es extremadamente ligero: 0,7 millones de parámetros, lo que lo convierte en una pieza de preprocesado de coste casi despreciable dentro de un pipeline de generación de imagen condicionada. La innovación central del trabajo original son las convoluciones de diferencia, que se re-parametrizan en convoluciones depthwise simples en tiempo de inferencia, manteniendo la expresividad del entrenamiento con un coste computacional mínimo.

Es relevante ahora porque los pipelines de ControlNet y de generación de imagen condicionada (ComfyUI, diffusers, A1111) necesitan extractores de control fiables y rápidos; PiDiNet ofrece mapas de bordes suaves a resolución completa con latencias de pocos milisegundos incluso en GPU de consumo, y el trabajo de fastforks añade backends portables y acelerados con kernels, además de benchmarks reproducibles. La licencia es de solo uso en investigación, lo que condiciona su adopción en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de diferencia de píxeles (PiDiNet), convoluciones de diferencia re-parametrizadas a convoluciones depthwise |
| Parametros totales | 0,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de cualquier H x W >= 32, con padding a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | LicenseRef-research-only (solo uso en investigación; sin licencia de pesos separada declarada por los autores) |
| Formato de pesos | `.pth` (PyTorch, checkpoint original `table5_pidinet.pth`); los pesos no se alojan en este repositorio |

## Arquitectura y entrenamiento

PiDiNet emplea convoluciones de diferencia, que calculan diferencias entre píxeles vecinos mediante kernels con pesos restringidos, en lugar de convoluciones estándar. Durante el entrenamiento la red mantiene esa estructura; en inferencia se re-parametriza a convoluciones depthwise equivalentes, lo que reduce el coste sin pérdida de precisión. El checkpoint utilizado corresponde al modelo BSDS500 de la tabla 5 del paper original (Su et al., ICCV 2021), según el nombre del fichero `table5_pidinet.pth`.

No se documenta en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste por preferencias (no aplicable en un detector de bordes). El autor de la model card indica que los datos de entrenamiento no están declarados para estos checkpoints. La integración de fastforks añade backends `portable` y `kernels`, verificación de integridad por SHA-256 y comprobación de paridad frente al código original (diferencia máxima absoluta <= 0,002 en CPU fp32; media <= 0,02 y p99 <= 0,25 en GPU fp16).

## Capacidades

- Detección de bordes y contornos suaves a partir de una imagen RGB de entrada.
- Generación de mapas de línea/edge `[H, W]` en el rango [0, 1], a la resolución de entrada (1 indica línea).
- Preprocesador para ControlNet (line art, HED, PiDiNet, TEED/Anyline); M-LSD además devuelve segmentos de línea recta.
- Entrada de cualquier tamaño H x W >= 32, con padding a múltiplo de 32.
- Backends `portable` (PyTorch estándar) y `kernels` (acelerado), con soporte de `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.

## Casos de uso

- Preprocesado para ControlNet en generación de imagen condicionada: se extrae el mapa de bordes de una imagen de referencia y se usa como condición para Stable Diffusion u otros modelos, aprovechando la latencia de 13,1 ms a 1080x1920 en el backend portable.
- Nodos de ComfyUI ("PiDiNet Soft-Edge Lines"): integración directa en flujos de trabajo de generación de imagen para obtener control de contorno suave sin dependencias pesadas.
- Line art para ilustración y cómic: el mapa de bordes sirve como base para coloreado automático o para pipelines de entintado asistido, dado que el modelo produce líneas suaves en lugar de bordes duros.
- Extracción de contornos en visión por computador clásica: detección de bordes en imágenes de alta resolución (probado hasta 1080x1920) con 0,3 GiB de memoria pico, útil en preprocesado de datasets o en tareas de segmentación asistida.
- Prototipado rápido en GPU de consumo: cabe en tarjetas modestas (RTX 5060 Ti 16 GB en los benchmarks) y con fp16 el consumo de memoria es mínimo, lo que permite iterar en local sin infraestructura dedicada.
- Aceleración en producción con TensorRT: el modelo alcanza 4,50 ms a 1024x1024 con TensorRT fp16, adecuado para servicios de preprocesado de imagen con requisitos de baja latencia.
- Investigación en detección de bordes: la paridad verificada con el código original y los benchmarks reproducibles lo hacen útil como referencia o baseline en experimentos académicos.

## Benchmarks y rendimiento

Precisión en BSDS500 (frontera ODS / OIS / AP en %):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `pidinet` | BSDS500 test (200 imágenes) | 59,29 / 59,92 / 60,81 | no disponible | 59,29 / 59,90 / 60,81 | no disponible |
| `pidinet` | BSDS500 test (primeras 75 imágenes) | 58,79 / 59,59 / 60,31 | 58,79 / 59,61 / 60,31 | 58,79 / 59,55 / 60,31 | 58,79 / 59,61 / 60,31 |

Velocidad y memoria (RTX 5060 Ti 16 GB, sm_120; entrada sintética 1080x1920):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `pidinet` | 35,9 | 13,1 | 12,3 | 1,1x | 339 / 368 | 328 / 372 | 328 / 392 |

Carga y primera llamada:

| Modelo | Carga original (s) | Portable (s) | Kernels (s) | Primera llamada original (s) | Portable (s) | Kernels (s) |
|---|---|---|---|---|---|---|
| `pidinet` | 0,28 | 0,16 | 0,17 (1024x1024) | 0,06 | 0,01 | 0,62 (1024x1024) |

`torch.compile` y TensorRT:

| Modelo | Entrada | Portable | Compile | TensorRT fp16 | Kernels | Compile (primera llamada en frío) | ONNX + build engine | Memoria pico portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `pidinet` | 1024x1024 | 6,59 ms | 5,66 ms | 4,50 ms | 6,37 ms | 12,4 s | 20,4 s | 186 / 228 | 166 / 190 | 186 / 228 | 187 / 200 |
| `pidinet` | 1080x1920 | 13,1 ms | 10,6 ms | 9,04 ms | 12,3 ms | 16,1 s | 22,6 s | 328 / 372 | 216 / 246 | 328 / 392 | 307 / 312 |

## Requisitos de hardware

- VRAM estimada: 0,3 GiB de memoria pico a 1080x1920 en fp16; 186 MiB a 1024x1024. Cabe holgadamente en cualquier GPU con al menos 1-2 GB libres.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB. Para TensorRT se requiere GPU NVIDIA compatible.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna (RTX 3060, 4060, 4090, etc.) e incluso en GPUs de gama baja.
- Opciones de despliegue: el paquete fastforks con backends `portable` y `kernels`; exportación a ONNX y TensorRT; integración en ComfyUI y en `controlnet_aux`. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: 13,1 ms por imagen a 1080x1920 (portable), 12,3 ms (kernels), 9,04 ms (TensorRT fp16); 6,59 ms a 1024x1024 (portable) y 4,50 ms (TensorRT). La carga del modelo es de 0,16-0,28 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|
| PiDiNet (esta ficha) | 0,7 M | Detector de bordes | Solo investigación | Imagen H x W >= 32 | Pesos en lllyasviel/Annotators; integración en fastforks |
| HED | no disponible en la información | Detector de bordes | no disponible | Imagen | Incluido en controlnet_aux |
| TEED / Anyline | no disponible en la información | Detector de bordes | no disponible | Imagen | Incluido en controlnet_aux |
| M-LSD | no disponible en la información | Detección de líneas rectas | no disponible | Imagen | Incluido en controlnet_aux |

La información disponible solo detalla PiDiNet; los datos de los modelos comparables (HED, TEED, M-LSD) no se recogen en la model card más allá de su presencia como preprocesadores alternativos en `controlnet_aux`, por lo que no se dispone de cifras de parámetros, licencia o rendimiento para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia de solo uso en investigación: la licencia del código es LicenseRef-research-only y los autores no declaran una licencia de pesos separada; el uso comercial no está permitido según la evidencia recogida en la model card.
- El repositorio no aloja pesos: es solo una model card; la disponibilidad depende de los enlaces externos a lllyasviel/Annotators y de la verificación SHA-256.
- No se documentan datos de entrenamiento para estos checkpoints, lo que limita la evaluación de sesgos y de generalización a dominios distintos de BSDS500.
- Riesgo de artefactos en imágenes con texturas densas o ruido: los detectores de bordes basados en diferencias de píxeles pueden producir mapas ruidosos o fragmentados en escenas complejas.
- Sin capacidades de texto, tool calling ni agentes: es exclusivamente un extractor de bordes de una sola pasada.
- La cuantización documentada se limita a fp16 y fp32; no hay soporte declarado de 8 o 4 bits.
- La paridad con el código original en GPU fp16 admite diferencias de hasta 0,25 en el percentil 99, lo que puede ser relevante en aplicaciones que requieran reproducibilidad exacta.
- El modelo no incluye componentes de seguridad, moderación ni filtrado de contenido.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/pidinet
- Pesos originales (lllyasviel/Annotators): https://huggingface.co/lllyasviel/Annotators
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original controlnet_aux (commit b1aac318b15c): https://github.com/huggingface/controlnet_aux
- Licencia del código original: https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/pidi/LICENSE
- Licencia del repositorio PiDiNet original: https://github.com/hellozhuo/pidinet/blob/master/LICENSE
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/pidinet/card.toml
