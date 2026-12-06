# dronefreak/mixdehazenet-l-haze4k

## Resumen

MixDehazeNet-L es una red neuronal convolucional para la eliminación de niebla (dehazing) en imágenes individuales. Lo desarrollan los autores del artículo "MixDehazeNet: Mix Structure Block for Image Dehazing Network" (IJCNN 2024), y este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak que reproduce fielmente los pesos originales del repositorio de GitHub de los autores. El checkpoint está entrenado sobre el conjunto sintético Haze4K y resuelve el problema de restaurar escenas con niebla densa, devolviendo una imagen limpia a partir de una entrada con velo atmosférico.

La arquitectura es una U-Net convolucional de cinco etapas construida sobre el marco DehazeFormer, en la que cada bloque Transformer se sustituye por un bloque de estructura mixta (Mix Structure). La variante L tiene 12,42 millones de parámetros y una profundidad de 8-8-16-8-8 bloques. El modelo trabaja en el rango [-1, 1], acepta imágenes de cualquier resolución (el propio modelo rellena internamente) y se distribuye bajo licencia MIT.

Su relevancia es práctica: es un checkpoint pequeño (0,2 GB de repositorio, pesos en safetensors) que cabe en cualquier GPU de consumo y que reproduce exactamente las métricas publicadas por los autores (35,94 dB de PSNR y 0,992 de SSIM en el test de Haze4K), lo que lo convierte en una referencia fiable para tareas de restauración de imagen en pipelines de visión por computador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-L (CNN tipo U-Net de 5 etapas sobre marco DehazeFormer con bloques Mix Structure) |
| Parámetros totales | 12.427.660 (12,42 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada de resolución arbitraria) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch original (`MixDehazeNet-l.pth`) |

## Arquitectura y entrenamiento

MixDehazeNet-L es una U-Net convolucional de cinco etapas que hereda del marco DehazeFormer el patch embedding, la fusión de skips con kernel selectivo y la cabeza de salida con la formulación `K * I - B + I`. La novedad principal es la sustitución de cada bloque Transformer por un bloque de estructura mixta dividido en dos mitades. La primera es un módulo paralelo multi-escala de kernel grande: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 píxeles que se ejecutan en paralelo y se mezclan mediante un MLP. La segunda es un módulo de atención paralela mejorado en el que la atención de píxel simple, la atención de canal y la atención de píxel se ejecutan en paralelo en lugar de en serie, lo que según los autores se adapta mejor a la niebla distribuida de forma desigual.

El entrenamiento se realizó sobre el split de entrenamiento de Haze4K (3.000 pares sintéticos de imagen con niebla e imagen limpia, en interiores y exteriores). El checkpoint corresponde a la época 730 de entrenamiento. Las variantes S, B y L se diferencian únicamente en profundidad (2-2-4-2-2, 4-4-8-4-4 y 8-8-16-8-8 bloques respectivamente). No se dispone de información sobre el número de tokens, composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de restauración de imagen).

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing) con salida en color RGB.
- Restauración de imagen en el rango [-1, 1] con clamp posterior de la salida.
- Procesamiento de imágenes de resolución arbitraria: la red rellena internamente, por lo que no requiere redimensionar la entrada.
- Modelo puramente de imagen a imagen; no genera texto ni realiza razonamiento simbólico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- Sin modo de pensamiento (thinking mode), visión de alto nivel, audio ni otras modalidades.

## Casos de uso

- Restauración de imágenes de vigilancia: aplicar el modelo a fotogramas de cámaras de tráfico o seguridad con niebla para mejorar la visibilidad antes de pasarlos a un detector de objetos o un sistema de reconocimiento de matrículas.
- Preprocesado en pipelines de conducción autónoma: limpiar las imágenes de cámaras del vehículo antes de la etapa de percepción, aprovechando que el modelo acepta cualquier resolución y es ligero (12,42 M de parámetros).
- Fotografía aérea y de dron: recuperar detalle en imágenes capturadas con niebla o calima, un escenario frecuente en teledetección y en inspección de infraestructuras.
- Mejora de imágenes para datasets de entrenamiento: generar versiones despejadas de imágenes con niebla sintética o real para aumentar la calidad de datasets de visión por computador.
- Restauración de imágenes históricas o de archivo: eliminar el velo atmosférico en fotografías antiguas digitalizadas antes de su publicación o archivo.
- Integración en aplicaciones de edición fotográfica: módulo de dehazing dentro de una herramienta de retoque que procese la imagen en local en una GPU de consumo, gracias a su reducido tamaño y a la licencia MIT.
- Evaluación y reproducción de investigación: usar el checkpoint como referencia para comparar nuevas propuestas de dehazing contra las métricas publicadas (35,94 dB PSNR / 0,992 SSIM en Haze4K).

## Benchmarks y rendimiento

Resultados en el test de Haze4K (1.000 pares):

| Métrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 35,94 | 35,94 |
| SSIM | 0,992 | 0,992 |

La evaluación se realizó con el código oficial de los autores: inferencia a resolución completa en el rango [-1, 1], PSNR sobre la salida con clamp y SSIM (pytorch-msssim) sobre imágenes promediadas por pooling con factor `round(min(H, W) / 256)`. El split de test procede del dataset `boxcatofeve/Haze4K` en el Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,42 M de parámetros, el modelo ocupa aproximadamente 50 MB en fp32 y cabe holgadamente en cualquier GPU de consumo (incluso GPUs integradas o CPU para imágenes pequeñas).
- GPU recomendadas: cualquier GPU moderna; para lotes grandes o imágenes de alta resolución se recomiendan RTX 3060/4060 o superiores; A100/H100 no son necesarias pero permiten mayor throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1050, RTX 2050, RTX 3050, RTX 4090, etc.
- Opciones de despliegue: PyTorch nativo (código oficial del repositorio de GitHub), exportación a ONNX o TorchScript para servir con ONNX Runtime o TensorRT; no se distribuye en formato GGUF ni es compatible con llama.cpp u Ollama (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Variante | Parámetros | Test | PSNR / SSIM medidos | Licencia |
|---|---|---|---|---|---|
| MixDehazeNet-L (este repo) | L, Haze4K | 12,42 M | Haze4K | 35,94 / 0,992 | MIT |
| MixDehazeNet-L (RESIDE-ITS) | L, RESIDE-ITS | 12,42 M | SOTS indoor | 42,63 / 0,997 | MIT |
| MixDehazeNet-B (RESIDE-ITS) | B, RESIDE-ITS | 6,25 M | SOTS indoor | 40,90 / 0,996 | MIT |
| MixDehazeNet-S (RESIDE-ITS) | S, RESIDE-ITS | 3,16 M | SOTS indoor | 39,47 / 0,995 | MIT |

Los tres espejos de MixDehazeNet comparten arquitectura y licencia, y difieren en profundidad y conjunto de entrenamiento. No se dispone de datos de otros modelos de dehazing en la información proporcionada para una comparación cruzada con arquitecturas externas.

## Limitaciones y advertencias

- Entrenado sobre niebla sintética (Haze4K); los propios autores advierten de que los modelos entrenados con niebla sintética pueden no transferirse bien a fotografías reales con niebla.
- Riesgo de artefactos o alucinación visual: al ser un modelo generativo de imagen, puede introducir texturas o colores inexistentes en zonas con niebla muy densa.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes; las filas de contexto e idiomas no aplican.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución a los autores originales y al repositorio oficial.
- Es un espejo no oficial: aunque los pesos son idénticos a los originales (verificado con SHA-256 en el config.json), la procedencia oficial es el repositorio de GitHub AmeryXiong/MixDehazeNet.
- El código del modelo no está incluido en el repositorio de Hugging Face; es necesario clonar el repositorio oficial de GitHub para cargar los pesos.
- El módulo `models/__init__.py` del repositorio oficial solo exporta `MixDehazeNet_s`; hay que importar explícitamente la variante L desde `models.MixDehazeNet`.
- Sin datos publicados sobre sesgos, latencia o throughput en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/mixdehazenet-l-haze4k
- Repositorio oficial en GitHub: https://github.com/AmeryXiong/MixDehazeNet
- Artículo (arXiv): https://arxiv.org/abs/2305.17654
- Dataset Haze4K en el Hub: https://huggingface.co/datasets/boxcatofeve/Haze4K
- Espejo MixDehazeNet-S (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-B (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Espejo MixDehazeNet-L (RESIDE-ITS): https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- Espejo MixDehazeNet-S (RESIDE-OTS): https://huggingface.co/dronefreak/mixdehazenet-s-reside-ots
- Librería pytorch-msssim: https://github.com/VainF/pytorch-msssim
