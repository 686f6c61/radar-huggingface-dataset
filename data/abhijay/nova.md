# abhijay/NOVA

## Resumen

NOVA (Non-aligned View Assessment) es un modelo de evaluación de calidad de imagen sin referencia alineada, diseñado específicamente para medir la calidad de vistas sintetizadas en tareas de *novel view synthesis* (NVS). Lo desarrolla un equipo de investigación encabezado por Abhijay Ghildyal junto con Rajesh Sureddi, Nabajeet Barman, Saman Zadtootaghaj y Alan C. Bovik, y se presentó en WACV 2026. A diferencia de las métricas IQA tradicionales, NOVA no requiere que la imagen de referencia esté perfectamente alineada con la sintetizada: basta con una vista cercana de la misma escena, lo que lo hace práctico para evaluar pipelines de renderizado neural.

El modelo se construye sobre un codificador DINOv2 ViT-B/14 afinado con LoRA (fusionado en los pesos finales) mediante aprendizaje contrastivo supervisado. La puntuación de calidad se obtiene como la distancia coseno entre los embeddings medios (mean-pooled) de la vista sintetizada y la vista de referencia; a menor distancia, mejor calidad. El repositorio incluye dos checkpoints: uno afinado con artefactos reales de NVS (recomendado) y otro entrenado con distorsiones sintéticas que reproduce los resultados del paper.

Es relevante ahora porque la evaluación objetiva de NVS sigue siendo un cuello de botella: las métricas clásicas como PSNR o SSIM exigen alineación pixel a pixel y penalizan en exceso pequeños desplazamientos de cámara. NOVA aborda ese problema con un enfoque aprendido y tolerante al desalineamiento, empaquetado como métrica lista para usar con `pyiqa`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-B/14, `vit_base_patch14_dinov2.lvd142m`) con LoRA fusionado |
| Parametros totales | no disponible (backbone ViT-B, ~86 M típicos de ViT-B/14; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada redimensionada a 518x518 px) |
| Tipos de cuantizacion | no disponible (pesos en `state_dict` float32 de PyTorch) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch (`.pth`), compatible con `timm` |

## Arquitectura y entrenamiento

NOVA emplea como columna vertebral un ViT-B/14 preentrenado con DINOv2 (`vit_base_patch14_dinov2.lvd142m`), configurado con `num_classes=0` para extraer características. Sobre ese backbone se aplica un ajuste fino con LoRA que después se fusiona en los pesos exportados, de modo que el `state_dict` final contiene únicamente el backbone afinado; las cabezas de entrenamiento y la copia congelada del profesor se eliminan. El objetivo de entrenamiento es aprendizaje contrastivo supervisado: se busca que las representaciones de una vista sintetizada y su referencia (alineada o no) queden próximas cuando la calidad es alta y alejadas cuando hay artefactos.

La inferencia es determinista y sencilla: se redimensionan ambas imágenes a 518x518, se normalizan con las medias y desviaciones estándar de ImageNet, se extraen las características con `forward_features` y se promedia sobre los tokens. La puntuación final es `1 - similitud coseno` entre los embeddings, de manera que valores más bajos indican mejor calidad. El checkpoint `NOVA_NVS` se afina sobre artefactos reales de NVS, mientras que `NOVA_baseline` se entrena con distorsiones sintéticas y sirve para reproducir los resultados del paper. El sufijo hexadecimal de cada fichero corresponde a los primeros 8 dígitos de su SHA-256.

## Capacidades

- Extracción de características de imagen mediante un ViT-B/14 tipo DINOv2.
- Evaluación de calidad de imagen sin referencia alineada (referencia cercana o no alineada).
- Puntuación por distancia coseno entre embeddings medios de dos imágenes.
- Integración directa con la librería `pyiqa` como métrica `nova` y `nova-baseline`.
- Uso standalone con `timm`, `torch` y `huggingface_hub`, sin dependencia de `pyiqa`.
- Aplicable a evaluación de *novel view synthesis* y, por extensión, a comparación de imágenes perceptual.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales de lenguaje.

## Casos de uso

- Evaluación de pipelines de novel view synthesis: comparar la vista renderizada con una vista de referencia cercana de la misma escena para puntuar la calidad sin necesidad de alineación pixel a pixel.
- Control de calidad en renderizado neural: integrar NOVA en un pipeline de entrenamiento o inferencia para monitorizar la degradación perceptual de las vistas generadas a lo largo de las épocas.
- Selección de modelos de NVS: usar la puntuación como criterio objetivo para elegir entre distintos métodos de síntesis de vistas en un mismo conjunto de escenas.
- Benchmarking interno de datasets: puntuar pares sintetizado/referencia en un conjunto de validación para detectar escenas problemáticas o artefactos sistemáticos.
- Investigación en IQA: emplear el backbone DINOv2 afinado como extractor de características para experimentos de calidad perceptual.
- Filtrado de datos de entrenamiento: descartar vistas sintetizadas de baja calidad antes de incorporarlas a un dataset de entrenamiento, usando el umbral de distancia coseno.
- Comparación perceptual entre imágenes: reutilizar el embedding para medir similitud semántica entre pares de imágenes más allá de la métrica PSNR/SSIM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-B/14 en float32 ocupa del orden de 350 MB de pesos; con activaciones a 518x518 el consumo típico ronda 1-2 GB de VRAM, aunque el autor no publica cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y gamas medias como RTX 3060.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: inferencia directa con PyTorch + `timm`, o a través de `pyiqa` (`pyiqa.create_metric('nova', device='cuda')`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Referencia alineada | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA | IQA aprendida para NVS (DINOv2 ViT-B/14) | No requiere alineación | MIT | Hugging Face + `pyiqa` |
| PSNR / SSIM | Métricas clásicas pixel a pixel | Requiere alineación estricta | Estándar abierto | Implementaciones ubicuas |
| LPIPS | Similitud perceptual aprendida | Requiere alineación | BSD-2 | `pip` (paquete `lpips`) |
| BRISQUE / NIQE | IQA sin referencia | No usa referencia | Libre uso académico | Diversas implementaciones |

NOVA se diferencia de PSNR, SSIM y LPIPS en que tolera referencias no alineadas, lo que lo hace más adecuado para NVS; frente a BRISQUE o NIQE, incorpora una referencia (aunque sea cercana), lo que suele aportar mayor sensibilidad a artefactos específicos de la escena.

## Limitaciones y advertencias

- Modelo especializado en evaluación de calidad de imágenes NVS; no es un modelo generativo ni de lenguaje.
- La puntuación depende de la calidad y proximidad de la vista de referencia; referencias muy alejadas pueden degradar la correlación con la percepción humana.
- Riesgo de sesgo hacia las distribuciones de escenas y artefactos presentes en los datos de entrenamiento; el checkpoint `NOVA_NVS` se afina sobre artefactos reales y el `baseline` sobre distorsiones sintéticas, con comportamientos potencialmente distintos.
- No se documentan evaluaciones multilingües ni de sesgo social, al no procesar texto ni personas de forma específica.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del backbone DINOv2 subyacente y de `timm` antes de desplegar en producción.
- No se publican cifras de latencia, throughput ni VRAM oficiales; las estimaciones de hardware son orientativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Hugging Face: <https://huggingface.co/abhijay/NOVA>
- Paper (arXiv): <https://arxiv.org/abs/2511.08155>
- Código: <https://github.com/stootaghaj/NOVA>
- Página del proyecto: <https://stootaghaj.github.io/nova-project>
