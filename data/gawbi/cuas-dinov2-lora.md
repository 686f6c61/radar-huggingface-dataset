# gawbi/cuas-dinov2-lora

## Resumen

`gawbi/cuas-dinov2-lora` es un adaptador LoRA sobre el modelo de visión `facebook/dinov2-small` (ViT-S/14, 22,3 M de parámetros congelados), desarrollado por el usuario gawbi como parte de un proyecto académico de visión para vigilancia anti-dron. El adaptador añade 278.912 parámetros entrenables (un 1,25 % del total) repartidos entre matrices LoRA de rango 8 en las proyecciones query y value de las 12 capas de atención y una cabeza de proyección 384→256→128 que produce embeddings L2-normalizados de 128 dimensiones.

El problema que aborda es la clasificación de apariencia de pequeños recortes de 32×32 píxeles en imágenes térmicas e infrarrojas: distinguir drones de aves, aviones y helicópteros. No es un clasificador autónomo, sino el codificador de apariencia de un Track Transformer causal que consume sus embeddings como tokens cada 0,1 segundos. Su relevancia es metodológica: demuestra que adaptar con LoRA un backbone fundacional congelado supera a un CNN entrenado desde cero y a un DINOv2 completamente congelado en una tarea de nicho con datos escasos.

El modelo se entrenó con pérdida de contraste supervisada (SupCon) sobre recortes extraídos de un único dataset público (Svanström et al., 2021) y se distribuye como cinco ficheros `foldK.pt` de validación cruzada, cada uno de aproximadamente 1,1 MB. La licencia es Apache-2.0 y el pipeline declarado es `image-feature-extraction`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (DINOv2) congelado + adaptadores LoRA + cabeza de proyección MLP |
| Parámetros totales | 22.335.488 (22,3 M) |
| Parámetros activos | 278.912 entrenables (1,25 %); LoRA 147.456 + cabeza 131.456 |
| Longitud de contexto | no aplica (modelo de visión; entrada 32×32 reescalada a 112×112, 64 parches de 14 px + token CLS) |
| Tipos de cuantización | no disponible (pesos en `state_dict` PyTorch de precisión nativa) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), 52 tensores por fichero, ~1,1 MB por fold |

## Arquitectura y entrenamiento

La base es DINOv2 ViT-S/14: 12 capas de atención, parches de 14 píxeles y 384 dimensiones de embedding, con los 22.056.576 pesos del backbone completamente congelados. Sobre ella se aplican adaptadores LoRA de rango r=8 y α=16 en las proyecciones query y value de las 12 capas (W′ = W + (α/r)·B·A, con B inicializada a cero), y una cabeza 384→256→128 con activación GELU cuya salida se L2-normaliza para dar un vector unitario de 128 dimensiones. La entrada son recortes de 32×32 en RGB con valores en [0,1], reescalados a 112×112.

El entrenamiento usa pérdida SupCon con temperatura τ=0,1, lotes de 128 recortes equilibrados por clase (32 por clase), aumentación de datos (volteo horizontal, brillo y contraste, ruido, pequeños desplazamientos y cambios de escala) y optimizador AdamW con lr 5e-4 (OneCycle), weight decay 1e-4, 6 épocas de 100 pasos. El conjunto son recortes de 32×32 extraídos a 10 Hz siguiendo la trayectoria de ground truth de las etiquetas restauradas, combinando imágenes térmicas y visibles. Se generaron cinco ficheros correspondientes a cinco folds de validación cruzada, cada uno entrenado solo con clips de entrenamiento de los folds restantes (entre 46.162 y 46.872 recortes por fold). El entrenamiento se ejecutó en un Apple M5 con backend MPS el 2 de diciembre de 2026.

## Capacidades

- Extracción de embeddings visuales de 128 dimensiones a partir de recortes de 32×32 (térmicos o visibles), pensados para alimentar un modelo de seguimiento posterior.
- Discriminación de cuatro clases de apariencia: dron, ave, avión y helicóptero.
- Funciona como encoder de apariencia dentro de un Track Transformer causal que consume un token cada 0,1 s.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de visión.
- No tiene capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Vigilancia anti-dron en investigación: el encoder transforma cada recorte de un objetivo detectado en un embedding de 128 dimensiones que un Track Transformer usa para decidir si el objeto es un dron, un ave, un avión o un helicóptero, mejorando la precisión a nivel de pista frente a un CNN desde cero (0,840 frente a 0,778 de balanced accuracy en la media de 6 semillas).
- Filtrado de falsos positivos en sistemas de detección aérea: al integrarse como segundo estadio tras un detector, reduce las alarmas provocadas por aves en escenarios de sensores térmicos, donde la silueta es ambigua.
- Procesamiento de imágenes térmicas e infrarrojas de bajo coste: el modelo acepta recortes de solo 32×32 píxeles, lo que permite trabajar con sensores de baja resolución o con recortes muy pequeños de un frame mayor.
- Investigación académica sobre adaptación eficiente: sirve como referencia reproducible para estudiar el efecto de LoRA frente a fine-tuning completo o backbone congelado en tareas de visión con datasets pequeños (cinco folds y seis semillas publicados).
- Clasificación de tráfico aéreo en clips cortos: combinado con el Track Transformer, permite etiquetar secuencias de vídeo de aeronaves y drones en conjuntos de datos de vigilancia para tareas de anotación asistida.
- Prototipado de pipelines de seguimiento multiobjeto: al ser un adaptador ligero (1,1 MB por fold) se puede cargar y descargar rápidamente en entornos de experimentación con recursos limitados, incluidos portátiles con GPU de consumo.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden balanced accuracy de 4 clases (azar = 0,25) sobre 650 clips, usando la trayectoria de ground truth como referencia y el mismo Track Transformer en todos los casos.

| Codificador de apariencia | kNN por frame | Track Transformer 1 s | Track Transformer pista completa |
|---|---|---|---|
| CNN pequeño desde cero | 0,717 ± 0,047 | 0,731 ± 0,072 | 0,786 ± 0,071 |
| DINOv2 congelado + cabeza | 0,675 ± 0,051 | 0,724 ± 0,057 | 0,787 ± 0,045 |
| DINOv2 + LoRA (este modelo) | 0,763 ± 0,050 | 0,798 ± 0,060 | 0,842 ± 0,056 |

Media de 6 semillas sobre pista completa: LoRA − CNN = +0,062 [IC 95 % +0,042, +0,083] (0,778 → 0,840); DINOv2 congelado − CNN = +0,007 [−0,019, +0,032]. En los 601 clips rodados por los autores originales la mejora es +0,059 [+0,034, +0,084]; en los 49 clips de YouTube es +0,200 [+0,095, +0,298]. La comparación LoRA − CNN con bootstrap emparejado (2.000 remuestreos) da +0,058 [IC 95 % +0,026, +0,089] y es positiva en los 5 folds.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el backbone ViT-S/14 más el adaptador; los adaptadores suman solo 278.912 parámetros (1,1 MB por fold).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha entrenado y validado en Apple M5 con backend MPS, lo que indica que hardware de consumo es adecuado.
- Cabe en GPU de consumo: sí, en cualquier RTX 20xx o superior, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (el código de referencia está en `cuas/embed/foundation.py` del repositorio VVS); compatible con `transformers` 5.x en los nombres de capa (`q_proj`, `v_proj`); en `transformers` 4.x hay que renombrar las claves a `query` y `value`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gawbi/cuas-dinov2-lora | 22,3 M (278.912 entrenables) | 32×32 → 112×112 | Embedding de apariencia anti-dron | Apache-2.0 | Hugging Face |
| facebook/dinov2-small | 22,1 M | 224×224 (parches 14) | Features visuales generales | Apache-2.0 | Hugging Face |
| DINOv2-small congelado + cabeza (línea base del autor) | 22,1 M + cabeza | 32×32 → 112×112 | Embedding de apariencia anti-dron | Apache-2.0 | No publicada como modelo independiente |
| CNN pequeño desde cero (línea base del autor) | no disponible | 32×32 | Clasificación de 4 clases | no disponible | No publicada como modelo independiente |

El adaptador mejora al DINOv2 congelado con la misma cabeza en +0,055 de balanced accuracy a nivel de pista (0,842 frente a 0,787), y al CNN desde cero en +0,056 (0,842 frente a 0,786). Frente a DINOv2-small original, la diferencia clave es la especialización en recortes térmicos de 32×32 y la proyección a 128 dimensiones, a cambio de perder generalidad visual.

## Limitaciones y advertencias

- Posible aprendizaje de sesgos de fuente: los clips visibles de aviones y helicópteros incluyen vídeos de YouTube, y la mejora es mucho mayor en esos 49 clips (+0,200) que en los 601 rodados por los autores (+0,059). El propio autor señala que el codificador podría estar aprendiendo diferencias de calidad o compresión de la fuente en lugar de la apariencia del objetivo.
- Entrenamiento y evaluación sobre un único dataset (Svanström et al., 2021); no se ha validado con otros sensores, ubicaciones o condiciones meteorológicas.
- La evaluación usa recortes de la trayectoria de ground truth; no se ha medido el efecto del LoRA sobre pistas generadas por un detector real.
- El adaptador no es un clasificador: por sí solo produce embeddings; las métricas de identificación requieren el Track Transformer, que no se ha publicado.
- Riesgo de alucinación no aplica al no generar texto, pero sí existe riesgo de clasificación errónea en objetivos pequeños, ocluidos o con baja relación señal-ruido.
- Uso previsto limitado a investigación en identificación de objetivos; el autor excluye explícitamente aplicaciones de puntería o interceptación.
- Licencia Apache-2.0 permite uso comercial, pero la base DINOv2 también es Apache-2.0; conviene verificar la licencia del dataset de origen (CC0 según la model card).
- Compatibilidad de nombres de capa: en `transformers` 4.x el `load_state_dict` con `strict=False` falla en la comprobación de claves inesperadas y requiere renombrar `q_proj`/`v_proj` a `query`/`value`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gawbi/cuas-dinov2-lora
- Dataset de etiquetas: https://huggingface.co/datasets/gawbi/cuas-labels
- Repositorio de código: https://github.com/gawbi/VVS
- Modelo base: https://huggingface.co/facebook/dinov2-small
- DINOv2 (paper): Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision," TMLR 2024
- LoRA (paper): Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models," ICLR 2022
- SupCon (paper): Khosla et al., "Supervised Contrastive Learning," NeurIPS 2020
- Dataset original: Svanström et al., "A dataset for multi-sensor drone detection," Data in Brief 39, 2021 (CC0)
