# cogniflex/sienna-image

## Resumen
Sienna Image es un clasificador de imágenes binario desarrollado por Cogniflex que estima la probabilidad de que una imagen haya sido generada por inteligencia artificial. Está pensado como el modelo más pequeño, rápido y ligero de la familia Cogniflex, y sirve como línea base frente a sus hermanos mayores Sepia Image y Sepia Image Lite. La versión actual (v2.0) está afinada a partir de `timm/resnet18.a1_in1k` y cuenta con 11.186.625 parámetros totales, lo que la hace apta para inferencia en CPU.

El modelo resuelve un problema concreto: la detección de imágenes generadas por IA (y por extensión, deepfakes) en entornos donde el cómputo es limitado. Alcanza un AUROC de 0.888 en el benchmark Sepia Image y un TPR del 58,3 % con un 5 % de falsos positivos. Es relevante ahora porque la proliferación de generadores de imagen (FLUX, Midjourney, modelos sintéticos de 2026) exige detectores rápidos, calibrados y con fuentes de datos permisivas que puedan desplegarse a escala.

La model card advierte explícitamente que este modelo marca aproximadamente una de cada cinco imágenes reales como generadas por IA con el umbral por defecto, por lo que recomienda usar Sepia Image o Sepia Image Lite cuando la precisión sea crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone `timm/resnet18.a1_in1k`, clasificación de imagen) |
| Parámetros totales | 11.186.625 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen redimensionada a 224x224) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (v2.0); `.pth` en la rama v1.0 |

## Arquitectura y entrenamiento
Sienna Image es una red convolucional ResNet-18 de 11M de parámetros, derivada directamente del checkpoint `timm/resnet18.a1_in1k`. La salida del modelo es un único logit que representa la evidencia de que la imagen procede de un generador de IA; la probabilidad calibrada se obtiene aplicando `sigmoid(logit * logit_scale + logit_bias)`, con los dos factores de calibración guardados en `config.json`. Las imágenes se redimensionan completas a 224x224 sin recorte, aplicando la transformación estándar resuelta por `timm.data`.

La versión 2.0 se afinó sobre 142.146 imágenes de fuentes exclusivamente permisivas (CC0, CC BY, CDLA-Permissive, Apache-2.0 y MIT), con datos de generadores como Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, y bancos de imágenes reales como commoncatalog-cc-by, PD12M, megalith-cc0 y StockImages-CC0. La model card señala que la mejora de rendimiento frente a v1.0 (AUROC 0.588 → 0.888) procede casi por completo de los datos de entrenamiento, no del cambio de arquitectura, y que el detector facial que requería la versión anterior ya no es necesario.

## Capacidades
- Clasificación binaria de imágenes en tiempo real: devuelve la probabilidad de que una imagen haya sido generada por IA.
- Detección de deepfakes y contenido sintético.
- Inferencia muy rápida en CPU (p50 de 45 ms con 2 hilos en una pasada de forward).
- Robustez a transformaciones: JPEG recomprimido, redimensionado al 50 %, recorte y capturas de pantalla simuladas (AUROC se mantiene entre 0.870 y 0.890).
- Salida calibrada: un único logit transformable a probabilidad calibrada mediante escalado y sesgo de `config.json`.
- No dispone de soporte multilingüe, tool calling, capacidades de agente, ni modo de razonamiento: es un clasificador de imagen puro.

## Casos de uso
- Moderación de contenido en plataformas sociales: filtrar imágenes sospechosas de ser generadas por IA antes de revisión humana, aprovechando los 45 ms por imagen en CPU para procesar millones de piezas diarias.
- Detección de deepfakes en foros y redes: aplicar el modelo sobre imágenes subidas a hilos de Reddit, Tumblr o Bluesky, escenario en el que el benchmark reporta AUROC de 0.859-0.899.
- Verificación periodística: primera pasada rápida sobre material recibido en una redacción para priorizar qué imágenes revisar manualmente con modelos más precisos.
- Filtrado de datasets de entrenamiento: eliminar muestras sintéticas contaminantes de corpus de imágenes antes de usarlos para entrenar modelos generativos propios.
- Protección de marketplace y clasificados: detectar fotografías de producto generadas por IA que puedan inducir a error al comprador, con despliegue en servidor CPU sin GPU dedicada.
- Automatización en pipelines de subida: integrar el modelo en un servicio de ingesta que etiqueta automáticamente cada imagen con un score de sospecha antes de persistirla.
- Investigación académica sobre generadores: usar el modelo como detector de referencia para estudiar qué generadores son más difícilmente distinguibles de fotografía real.

## Benchmarks y rendimiento
Resultados declarados por el autor en el benchmark Sepia Image (16.616 imágenes no vistas en entrenamiento, con recorte aleatorio, redimensionado y recompresión JPEG comunes a imágenes reales y sintéticas):

| Slice | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| All (16.616 imágenes) | 0.888 | 33,2 % | 58,3 % |
| Core (7.866, 18 generadores no vistos en entrenamiento) | 0.909 | 42,8 % | 66,8 % |
| Wild (3.943, Reddit) | 0.899 | 36,7 % | 62,1 % |
| Social (4.245, Reddit, Tumblr, Bluesky) | 0.859 | 20,0 % | 45,4 % |
| Fresh (562, modelos actuales emparejados con fotos reales) | 0.740 | 12,8 % | 27,8 % |

Comparativa con otros detectores en una muestra fija de 6.097 imágenes del benchmark:

| Detector | AUROC | TPR@1% FPR | TPR@5% FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0.953 | 67,8 % | 82,0 % |
| sepia-image-lite v1.0 | 0.929 | 49,4 % | 75,2 % |
| Smaug | 0.902 | 57,3 % | 73,3 % |
| sienna-image v2.0 | 0.878 | 32,5 % | 55,9 % |
| Community Forensics 384 | 0.819 | 28,1 % | 46,2 % |
| sienna-image v1.0 | 0.581 | 3,5 % | 9,7 % |

Calibración por defecto (umbral 0,5 sobre el 20 % del benchmark excluido de calibración): 20,0 % de imágenes reales marcadas como IA y 81,5 % de imágenes IA detectadas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; con 11,2M de parámetros y pesos en safetensors de aproximadamente 22 MB, el modelo cabe holgadamente en cualquier GPU consumer (incluso en menos de 1 GB de VRAM para el forward).
- GPU recomendadas: no disponibles; el modelo no requiere GPU gracias a su latencia de 45 ms p50 por imagen en CPU con 2 hilos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque su ventaja es el despliegue en CPU.
- Opciones de despliegue: librería `timm` (carga vía `timm.create_model("hf-hub:cogniflex/sienna-image@v2.0", pretrained=True)`) y `huggingface_hub` para descarga de `config.json`; no se documentan soportes oficiales para vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos de lenguaje).
- Latencia: p50 de 45 ms por forward en CPU con 2 hilos. Throughput no disponible explícitamente, aunque a partir de la latencia media se infiere del orden de decenas de imágenes por segundo y por proceso.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Peso | Latencia CPU p50 | AUROC | TPR@5% FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0.959 | 83,6 % | Apache-2.0 |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0.938 | 77,1 % | Apache-2.0 |
| sienna-image v2.0 | ResNet-18 | 11M | 22 MB | 45 ms | 0.888 | 58,3 % | Apache-2.0 |
| sienna-image v1.0 | 2 x ResNet-18 | 2 x 11M | 90 MB | 45 ms (sin detector facial) | 0.588 | 10,6 % | Apache-2.0 |
| Smaug | No disponible | No disponible | No disponible | No disponible | 0.902 | 73,3 % | No disponible en la información |
| Community Forensics 384 | No disponible | No disponible | No disponible | No disponible | 0.819 | 46,2 % | No disponible en la información |

Los dos modelos lite de la propia familia (Sepia Image Lite y Sepia Image) superan a Sienna Image en AUROC y TPR, a costa de un mayor consumo de cómputo y tamaño en disco; Sienna Image compite con estos por ser la variante más ligera.

## Limitaciones y advertencias
- Alto ratio de falsos positivos: con el umbral de 0,5 el modelo marca como IA aproximadamente el 18-20 % de las imágenes reales en el conjunto de calibración, según la model card.
- El propio autor recomienda usar Sepia Image o Sepia Image Lite cuando la precisión sea importante; Sienna Image debe considerarse como línea base.
- Rendimiento degradado ante modelos generativos actuales: en el slice "Fresh" (562 imágenes de modelos actuales emparejados con fotos reales) el AUROC cae a 0.740 y el TPR@5%FPR a 27,8 %.
- Sesgos conocidos: no disponibles explícitamente en la información; los datasets incluyen fuentes de Reddit, Tumblr y Bluesky, con posibles sesgos derivados de la distribución de estas plataformas.
- Riesgo de alucinación: no aplica como tal, pero el modelo puede clasificar erróneamente fotografías reales como IA (falsos positivos) o generadores desconocidos como reales (falsos negativos).
- El benchmark se ha utilizado para seleccionar iteraciones de entrenamiento, por lo que el rendimiento en imágenes externas puede ser inferior al reportado.
- Licencia Apache-2.0: uso comercial permitido con atribución y conservación de la licencia; no se han identificado restricciones adicionales en la información disponible.
- No dispone de licencia ni métricas calibradas para contextos muy desbalanceados (por ejemplo, catálogos con >99 % de imágenes reales), donde el autor recomienda subir el umbral de decisión.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogniflex/sienna-image
- Rama v2.0: https://huggingface.co/cogniflex/sienna-image/tree/v2.0
- Rama v1.0: https://huggingface.co/cogniflex/sienna-image/tree/v1.0
- Repositorio Cogniflex: https://github.com/duckysmacky/cogniflex
- Modelo hermano Sepia Image: https://huggingface.co/cogniflex/sepia-image
- Modelo hermano Sepia Image Lite: https://huggingface.co/cogniflex/sepia-image-lite
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Dataset de benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Modelo comparativo Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Modelo comparativo Community Forensics 384: https://huggingface.co/OwensLab/commfor-model-384
- Backbone base: https://huggingface.co/timm/resnet18.a1_in1k
