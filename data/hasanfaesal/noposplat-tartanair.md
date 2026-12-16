# hasanfaesal/NoPoSplat-TartanAir

## Resumen

NoPoSplat-TartanAir es un modelo feed-forward de 3D Gaussian Splatting (3DGS) sin poses, desarrollado por el usuario hasanfaesal como ajuste fino del modelo base NoPoSplat (Ye et al., ICLR 2025 Oral) sobre trayectorias robóticas 6-DoF del dataset TartanAir. A partir de dos fotogramas RGB de 256×256 sin pose conocida, el modelo predice Gaussianas 3D canónicas en aproximadamente 85 ms sobre una A100, lo que permite síntesis de vistas novedosas y estimación relativa de pose de cámara 6-DoF sin recurrir a COLMAP.

El modelo resuelve el cuello de botella clásico de los pipelines de reconstrucción 3D basados en Structure-from-Motion: la dependencia de un paso previo de estimación de poses y calibración. Al ser feed-forward, elimina esa etapa y reduce el coste computacional por escena a decenas de milisegundos, lo que lo hace relevante para robótica, drones y sistemas de percepción que necesitan reconstrucción densa en línea.

El repositorio ocupa 18,3 GB e incluye checkpoints de entrenamiento, mallas de evaluación y ficheros `.ply` de Gaussianas. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `image-to-3d`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feed-forward pose-free 3D Gaussian Splatting (NoPoSplat), basada en transformer con predicción directa de Gaussianas canónicas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 2 fotogramas RGB de 256×256 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión 3D, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints `.ckpt` (PyTorch) y ficheros `.ply` de Gaussianas 3D |

## Arquitectura y entrenamiento

NoPoSplat es un modelo feed-forward que, dadas dos imágenes sin pose, regresa un conjunto de Gaussianas 3D en un espacio canónico y, de forma implícita, la pose relativa entre ambas cámaras. La arquitectura se apoya en un backbone transformer con mecanismos de atención cruzada entre las dos vistas; el ajuste fino sobre TartanAir especializa el modelo para trayectorias 6-DoF de robótica aérea e industrial, con movimientos más agresivos que los del dataset original RE10K.

El entrenamiento parte del checkpoint NoPoSplat (RE10K) y se continúa sobre el dataset `theairlabcmu/tartanair`. La model card documenta checkpoints a 2.000, 4.000 y 5.000 pasos, así como una evaluación sobre 60 pares deterministas (180 vistas objetivo) en cuatro trayectorias retenidas de TartanAir, con huecos de 15, 35 y 65 fotogramas. El autor advierte de que los checkpoints heredados de la raíz (`checkpoints/` y `splats/` de una ejecución v1 en H100) están obsoletos por un bug de marco de coordenadas que provocaba colapso silencioso a NaN; los pesos verificados son los de `v2/checkpoints/`, con 0 de 1.145 tensores NaN.

## Capacidades

- Síntesis de vistas novedosas (novel view synthesis) a partir de dos imágenes RGB sin pose.
- Estimación relativa de pose de cámara 6-DoF sin COLMAP ni calibración previa.
- Reconstrucción 3D densa en forma de Gaussianas 3D exportables a `.ply`.
- Inferencia feed-forward de un solo paso, con latencia aproximada de 85,4 ms por escena en A100-SXM4-40GB.
- Generalización zero-shot a entornos no vistos (verificado en la trayectoria `office2/Easy/P000`, 100 % no vista).
- Manejo de movimiento 6-DoF agresivo (régimen Hard de TartanAir).
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multimodal textual.

## Casos de uso

- Navegación de drones y robots aéreos: el modelo estima la pose relativa entre dos fotogramas consecutivos sin COLMAP, lo que permite alimentar un bucle de odometría visual con latencias de decenas de milisegundos y sin infraestructura de calibración.
- Inspección industrial de células de soldadura: la evaluación en `carwelding/Easy/P001` muestra mejora de AUC@20° de 33,6 % (zero-shot) a 67,0 % (step 4000), lo que lo hace adecuado para reconstruir escenas de fábrica con movimientos de cámara no controlados.
- Gemelos digitales rápidos de interiores: con dos capturas de un operario se obtiene un `.ply` de Gaussianas visibles en PlayCanvas SuperSplat, útil para documentación de espacios de oficina o almacenes.
- Percepción en robots de servicio: al no requerir poses previas, el modelo se integra en pipelines donde la cámara no está calibrada o cambia de configuración entre sesiones.
- Simulación y aumentación de datos: las Gaussianas predichas permiten renderizar vistas sintéticas intermedias para aumentar datasets de entrenamiento de detectores o planificadores.
- Localización relativa en entornos desconocidos: la transferencia zero-shot confirmada en `office2` (AUC@20° de 83,2 % frente a 50,9 % del baseline) respalda su uso en despliegues donde el entorno no aparece en el conjunto de entrenamiento.
- Evaluación comparativa de métodos 3DGS: el repositorio incluye un índice de evaluación determinista (`v2/eval/evaluation_index_tartanair.json`) que sirve como banco de pruebas reproducible para comparar variantes.

## Benchmarks y rendimiento

Evaluación sobre 60 pares deterministas (180 vistas objetivo) en 4 trayectorias retenidas de TartanAir, con huecos de 15, 35 y 65 fotogramas, en A100-SXM4-40GB (~85,4 ms/escena, ~3,4 GB de VRAM pico en inferencia).

| Checkpoint | Pasos | Aligned PSNR ↑ | Aligned SSIM ↑ | Aligned LPIPS ↓ | Pose AUC@5° ↑ | Pose AUC@10° ↑ | Pose AUC@20° ↑ |
|---|---|---|---|---|---|---|---|
| `re10k.ckpt` (zero-shot baseline) | 0 | 15,38 | 0,520 | 0,500 | 6,1 % | 21,6 % | 40,0 % |
| `epoch_124-step_2000.ckpt` | 2.000 | 17,34 | 0,593 | 0,456 | 38,8 % | 57,4 % | 69,3 % |
| `epoch_249-step_4000.ckpt` | 4.000 | 17,37 | 0,592 | 0,451 | 40,2 % | 57,8 % | 70,9 % |
| `epoch_312-step_5000.ckpt` | 5.000 | 17,40 | 0,599 | 0,451 | 38,3 % | 54,8 % | 68,3 % |

Desglose por escena (extracto):

| Escena (régimen) | Modelo | Aligned PSNR ↑ | Aligned SSIM ↑ | Aligned LPIPS ↓ | Mediana e_R (°) ↓ | Mediana e_t (°) ↓ | AUC@20° ↑ |
|---|---|---|---|---|---|---|---|
| `office/Easy/P001` | re10k_zeroshot | 18,45 | 0,717 | 0,371 | 3,77 | 21,19 | 27,3 % |
| `office/Easy/P001` | tartanair_step4000 | 22,11 | 0,779 | 0,293 | 1,33 | 1,41 | 76,4 % |
| `office/Hard/P000` | re10k_zeroshot | 11,74 | 0,463 | 0,619 | 5,43 | 6,45 | 55,1 % |
| `office/Hard/P000` | tartanair_step5000 | 13,13 | 0,541 | 0,593 | 3,44 | 5,70 | 58,0 % |
| `carwelding/Easy/P001` | re10k_zeroshot | 14,36 | 0,342 | 0,532 | 3,60 | 18,26 | 33,6 % |
| `carwelding/Easy/P001` | tartanair_step4000 | 15,61 | 0,423 | 0,481 | 2,31 | 3,46 | 67,0 % |
| `office2/Easy/P000` (entorno no visto) | re10k_zeroshot | 16,95 | 0,559 | 0,478 | 3,51 | 6,16 | 50,9 % |
| `office2/Easy/P000` (entorno no visto) | tartanair_step4000 | 19,33 | 0,661 | 0,432 | 0,00 | 0,56 | 83,2 % |
| `office2/Easy/P000` (entorno no visto) | tartanair_step5000 | 19,45 | 0,667 | 0,426 | 0,00 | 1,58 | 83,0 % |

## Requisitos de hardware

- VRAM pico en inferencia: aproximadamente 3,4 GB según la model card (A100-SXM4-40GB, ~85,4 ms/escena).
- GPU de referencia: NVIDIA A100-SXM4-40GB. El autor menciona además una ejecución previa en H100 para la versión v1 descartada.
- Cabe en GPU de consumo: con ~3,4 GB de VRAM pico, el modelo es compatible con tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), siempre que el framework de inferencia no añada sobrecoste por lotes grandes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3DGS). El repositorio de código del autor (GitHub `hasanfaesal/NoPoSplat`) y los `.ply` cargables en PlayCanvas SuperSplat son las vías de uso descritas.
- Latencia y throughput: ~85,4 ms por escena en A100-SXM4-40GB; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Pose requerida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoPoSplat-TartanAir (este) | 3DGS feed-forward ajustado a TartanAir | 2 imágenes 256×256 | No | Apache 2.0 | Hugging Face |
| NoPoSplat (RE10K) | 3DGS feed-forward base | 2 imágenes 256×256 | No | Apache 2.0 (según base) | Hugging Face (`botaoye/noposplat`) |
| Métodos 3DGS clásicos (p. ej. 3D Gaussian Splatting original) | 3DGS con optimización por escena | Múltiples vistas + poses | Sí (COLMAP) | no disponible en esta ficha | Repositorios académicos |

El ajuste sobre TartanAir mejora el baseline RE10K en todas las métricas de pose y síntesis evaluadas: AUC@20° pasa de 40,0 % a 70,9 % en el checkpoint de 4.000 pasos, y el PSNR alineado de 15,38 a 17,40. Frente a los métodos 3DGS clásicos, la ventaja estructural es la ausencia de poses y de optimización por escena, a costa de una resolución de entrada fija de 256×256.

## Limitaciones y advertencias

- Entrada restringida a dos imágenes RGB de 256×256; no se documenta soporte para resoluciones mayores ni para más de dos vistas.
- Los checkpoints de la raíz del repositorio (`checkpoints/` y `splats/` de la ejecución v1 en H100) están obsoletos por un bug de marco de coordenadas que provocaba colapso a NaN. Solo deben usarse los de `v2/checkpoints/`.
- El modelo está especializado en trayectorias de TartanAir (robótica aérea e industrial); su generalización a dominios muy distintos (interiores domésticos, escenas con objetos deformables) no está verificada en la información disponible.
- Riesgo de deriva en huecos de fotogramas grandes: los benchmarks cubren hasta 65 fotogramas de separación, y el error de traslación mediano empeora en el régimen Hard (`office/Hard/P000`, 5,70° con step 5000).
- No hay información sobre sesgos, idiomas ni capacidades de lenguaje porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset TartanAir tienen sus propias condiciones que conviene revisar antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros más allá de la evaluación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir
- Modelo base NoPoSplat (RE10K): https://huggingface.co/botaoye/noposplat
- Dataset TartanAir: https://huggingface.co/datasets/theairlabcmu/tartanair
- Código en GitHub: https://github.com/hasanfaesal/NoPoSplat
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Visor interactivo SuperSplat (escena `office_Easy_P001`): https://playcanvas.com/supersplat/editor?load=https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir/resolve/main/v2/splats/office_Easy_P001_frame_120_145.ply
- Visor interactivo SuperSplat (escena `office_Hard_P000`): https://playcanvas.com/supersplat/editor?load=https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir/resolve/main/v2/splats/office_Hard_P000_frame_120_145.ply
- Visor interactivo SuperSplat (escena `carwelding_Easy_P001`): https://playcanvas.com/supersplat/editor?load=https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir/resolve/main/v2/splats/carwelding_Easy_P001_frame_120_145.ply
- Visor interactivo SuperSplat (escena `office2_Easy_P000`, entorno no visto): https://playcanvas.com/supersplat/editor?load=https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir/resolve/main/v2/splats/office2_Easy_P000_frame_94_119.ply
- Índice de evaluación: https://huggingface.co/hasanfaesal/NoPoSplat-TartanAir/blob/main/v2/eval/evaluation_index_tartanair.json
