# Arsenicc/Dawn-Paper-Release

## Resumen

DAWN (Dawn-Paper-Release) es un modelo de traducción de imagen térmica a imagen visible (colorización) diseñado específicamente para fotogramas aéreos capturados por drones en condiciones de luz diurna. Lo desarrolla un equipo del School of Computer Science and Engineering de la MIT World Peace University (Pune, India), formado por Chaitanya Dumbre, Rachit Udaseen y Trupti Baraskar. El modelo resuelve el problema de recuperar información cromática plausible a partir de una única banda térmica, una tarea con aplicaciones directas en teledetección, vigilancia aérea y análisis de imágenes multiespectrales.

La innovación principal es la representación de la luminosidad como una rejilla bilateral afín (bilateral grid) sobre la intensidad térmica, de modo que la red solo predice los coeficientes de la rejilla y un mapa de croma de baja resolución, en lugar de generar píxeles RGB directamente. El núcleo es un transformer de 7,8 millones de parámetros que opera sobre características de un DINOv3 ViT-S+/16 adaptado con LoRA. La salida se renderiza en CIELAB a 640 × 512.

La variante DAWN-Flow entrena la misma red como rectified flow, lo que permite generar ocho muestras con dos pasos de Euler cada una y derivar mapas de incertidumbre por píxel a partir de su dispersión. El modelo se publica bajo licencia Apache 2.0 y el repositorio incluye los checkpoints del paper, semillas adicionales, ablaciones y una línea base pix2pix.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sobre características DINOv3 ViT-S+/16 con adaptadores LoRA; cabeza de color con rejilla bilateral afín y mapa de croma de baja resolución; renderizado en CIELAB |
| Parámetros totales | 7,8 M (transformer y cabeza de color; no incluye el backbone DINOv3) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoints de PyTorch con transformer, cabeza de color, adaptadores LoRA con pesos EMA, estadísticas de tokens, configuración y estado del optimizador) |

## Arquitectura y entrenamiento

DAWN combina un backbone DINOv3 ViT-S+/16, adaptado mediante LoRA, con un transformer ligero de 7,8 millones de parámetros. La red no genera la imagen de color directamente: representa la luminosidad como una rejilla bilateral afín parametrizada por la intensidad térmica y predice únicamente los coeficientes de esa rejilla junto con un mapa de croma de baja resolución. La imagen final se reconstruye en el espacio CIELAB a 640 × 512 píxeles. Esta formulación reduce drásticamente el número de parámetros necesarios frente a enfoques generativos píxel a píxel.

El entrenamiento emplea pérdidas de alineamiento y de color sobre las características del backbone, además de un esquema de calentamiento de EMA y de rampa de condicionamiento. La variante DAWN-Flow se entrena como rectified flow, lo que permite muestrear ocho realizaciones con dos pasos de Euler y estimar incertidumbre por píxel a partir de la dispersión entre muestras. Los checkpoints publicados incluyen los pesos EMA y el estado del optimizador, pero no el backbone DINOv3, que se descarga vía timm bajo su propia licencia.

## Capacidades

- Traducción de imagen térmica (infrarroja) a imagen visible en color para fotogramas aéreos de dron en luz diurna.
- Representación de luminosidad mediante rejilla bilateral afín sobre la intensidad térmica.
- Predicción de croma de baja resolución y renderizado en CIELAB a 640 × 512.
- Generación de múltiples muestras estocásticas (DAWN-Flow) con dos pasos de Euler por muestra.
- Estimación de incertidumbre por píxel en luminosidad y croma a partir de la dispersión entre muestras.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Vigilancia aérea con drones: convertir fotogramas térmicos diurnos en imágenes visibles para facilitar la interpretación humana de escenas y la identificación de vehículos o infraestructuras.
- Teledetección y cartografía: generar capas de color plausibles a partir de capturas térmicas para su integración en sistemas de información geográfica.
- Análisis forense de imágenes: reconstruir una aproximación cromática de escenas capturadas únicamente en infrarrojo, con mapas de incertidumbre que indican qué zonas son menos fiables.
- Control de calidad en pipelines de visión: usar la dispersión de las ocho muestras de DAWN-Flow (correlación de Spearman ρ = 0,77 con el error real) para priorizar fotogramas que requieren revisión manual.
- Investigación en colorización: servir como línea base reproducible para experimentos de traducción térmico-visible, con checkpoints de semillas y ablaciones publicados.
- Aumento de datos: generar pares térmico-visible sintéticos para entrenar otros modelos de detección o segmentación sobre imágenes aéreas.
- Despliegue en sistemas embarcados de dron: el reducido tamaño del transformer (7,8 M de parámetros, 11 ms por fotograma en RTX 5090) permite integrarlo en flujos de procesamiento en tiempo casi real.

## Benchmarks y rendimiento

Resultados sobre 781 fotogramas de test de DroneVehicle alineados por caja. PSNR y SSIM sobre L\*. Tiempo por fotograma en RTX 5090 (batch 1, bf16).

| Método | L\* PSNR (dB) ↑ | CIEDE2000 ↓ | SSIM ↑ | LPIPS ↓ | Color ↑ | ms ↓ |
|---|---|---|---|---|---|---|
| pix2pix | 18,56 | 10,92 | 0,427 | **0,405** | **0,89** | **1,24** |
| DAWN-Flow | 20,01 ± 0,05 | 8,37 ± 0,06 | 0,556 ± 0,000 | 0,535 ± 0,001 | 0,64 ± 0,01 | 15,65 |
| DAWN | **20,48 ± 0,05** | **7,84 ± 0,03** | **0,559 ± 0,000** | 0,547 ± 0,003 | 0,68 ± 0,01 | 11,02 |
| oracle fit | 24,45 | 3,62 | no disponible | no disponible | no disponible | no disponible |

El oracle fit corresponde a la rejilla y el mapa de croma ajustados a las fotografías de test, un techo aproximado de la representación. La dispersión de DAWN-Flow ordena los fotogramas por su error (Spearman ρ = 0,77) pero lo subestima aproximadamente cinco veces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el transformer y la cabeza de color suman 7,8 M de parámetros, pero el backbone DINOv3 ViT-S+/16 se descarga aparte y condiciona el consumo real.
- GPU recomendadas: RTX 5090 para los tiempos publicados (11,02 ms por fotograma en DAWN, 15,65 ms en DAWN-Flow con ocho muestras); no se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: probable dado el reducido tamaño del transformer, aunque no se confirma en la información disponible.
- Opciones de despliegue: PyTorch (torch y torchvision con CUDA 12.8), instalación del paquete vía `pip install -e .` desde el repositorio de GitHub y script `scripts/infer.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,02 ms por fotograma en DAWN y 15,65 ms en DAWN-Flow (batch 1, bf16, RTX 5090).

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | L\* PSNR | CIEDE2000 | Licencia |
|---|---|---|---|---|---|
| DAWN | 7,8 M (sin backbone) | Rejilla bilateral + DINOv3 con LoRA | 20,48 | 7,84 | Apache 2.0 |
| DAWN-Flow | 7,8 M (sin backbone) | Rectified flow + DINOv3 con LoRA | 20,01 | 8,37 | Apache 2.0 |
| pix2pix (U-Net) | no disponible | GAN condicional píxel a píxel | 18,56 | 10,92 | no disponible en la información |

No se dispone de datos de otros modelos de colorización térmico-visible comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en fotogramas térmicos de dron en luz diurna; su comportamiento fuera de ese dominio no está documentado.
- La incertidumbre de DAWN-Flow subestima el error real aproximadamente cinco veces, aunque su ordenación relativa es útil (ρ = 0,77).
- El oracle fit (24,45 dB PSNR, 3,62 CIEDE2000) marca un techo aproximado de la representación: existe un margen amplio hasta la fotografía real.
- pix2pix obtiene mejor LPIPS (0,405 frente a 0,547) y mejor puntuación de color (0,89 frente a 0,68), por lo que DAWN no domina en todas las métricas perceptuales.
- Los checkpoints no incluyen el backbone DINOv3, que se descarga vía timm bajo su propia licencia; es necesario revisar esa licencia por separado.
- No se han publicado análisis de sesgos, robustez ante condiciones nocturnas, niebla u oclusión, ni evaluaciones fuera de DroneVehicle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del backbone DINOv3 y de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Arsenicc/Dawn-Paper-Release
- Repositorio de código: https://github.com/NotArsenic/Dawn-Paper-Release
- Implementación de referencia de pix2pix: https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix
