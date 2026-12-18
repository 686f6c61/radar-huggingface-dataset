# gawbi/cuas-dinov2-lora

## Resumen

`gawbi/cuas-dinov2-lora` es un conjunto de adaptadores LoRA y una cabeza de proyección entrenados sobre el modelo base congelado `facebook/dinov2-small` (ViT-S/14, 12 capas, 22,3 M de parámetros) para actuar como codificador de apariencia en tareas de identificación de objetivos aéreos en entornos de contramedidas anti-dron (C-UAS). El modelo recibe recortes de 32×32 píxeles (RGB, térmico o visible) reescalados a 112×112 y devuelve un vector unitario de 128 dimensiones normalizado en L2, pensado para alimentar un clasificador posterior basado en trayectorias (un Track Transformer causal).

Lo relevante es la eficiencia: solo se entrenan 278.912 parámetros (el 1,25 % del total de 22,3 M) mediante LoRA de rango 8 en las proyecciones query y value de las 12 capas de atención, más una cabeza 384→256→128 con activación GELU. El entrenamiento usa pérdida contrastiva supervisada (SupCon, τ = 0,1) sobre recortes de drones, aves, aviones y helicópteros. Se publican cinco ficheros, uno por fold de validación cruzada, cada uno de aproximadamente 1,1 MB.

El modelo está orientado a investigación en identificación de blancos aéreos con sensores de vigilancia (térmicos y visibles). No incluye capacidad de puntería ni de intercepción, y su utilidad práctica depende de un pipeline de detección y seguimiento externo no incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (DINOv2-small) congelado + LoRA (r=8, α=16) en query y value de 12 capas + cabeza MLP 384→256→128 (GELU) |
| Parametros totales | 22.335.488 (22,3 M) incluyendo el modelo base congelado |
| Parametros activos | No es MoE. Parámetros entrenables: 278.912 (1,25 % del total); LoRA: 147.456; cabeza: 131.456 |
| Longitud de contexto | No aplica (modelo de visión; entrada de 32×32 reescalada a 112×112, 8×8 parches de 14 px + token CLS) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), un fichero por fold (`fold0.pt` a `fold4.pt`), ~1,1 MB cada uno; requiere `peft` y el modelo base `facebook/dinov2-small` |

## Arquitectura y entrenamiento

La arquitectura parte de `facebook/dinov2-small`, un Vision Transformer ViT-S/14 de 12 capas y 22.056.576 parámetros congelados. Sobre él se aplican adaptadores LoRA de rango 8 y α = 16 en las proyecciones `q_proj` y `v_proj` de las 12 capas de atención, y una cabeza de proyección 384→256→128 con GELU cuya salida se normaliza en L2. La entrada son recortes de 32×32 píxeles (RGB, valores 0–1) reescalados a 112×112, que se dividen en 8×8 parches de 14 píxeles más el token CLS; la salida es el embedding de 128 dimensiones del token CLS proyectado.

El entrenamiento usa pérdida contrastiva supervisada (SupCon, τ = 0,1) sobre recortes de 32×32 extraídos a 10 Hz siguiendo la trayectoria de verdad fundamental de un conjunto de datos de detección de drones multi-sensor (Svanström et al., 2021, CC0). Los lotes son de 128 recortes con 32 por clase para equilibrar clases, con aumentos de volteo horizontal, brillo/contraste, ruido y pequeñas traslaciones y cambios de escala. Se optimiza con AdamW, lr 5e-4 con OneCycle, weight decay 1e-4, 6 épocas × 100 pasos, sobre Apple M5 (MPS). Se publican cinco folds de validación cruzada, cada uno entrenado solo con los clips de entrenamiento de los folds restantes (entre 46.162 y 46.872 recortes por fold).

## Capacidades

- Extracción de características visuales: genera un embedding de 128 dimensiones normalizado L2 a partir de recortes de 32×32 píxeles.
- Discriminación de clases aéreas: entrenado para separar drones, aves, aviones y helicópteros en imágenes térmicas y visibles.
- Robusto a condiciones de sensor: entrenado con recortes térmicos e infrarrojos además de visibles.
- Integración como codificador de apariencia en pipelines de seguimiento: pensado para alimentar un Track Transformer causal con tokens cada 0,1 s.
- No incluye generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento.
- No es un clasificador autónomo: produce embeddings, no etiquetas.

## Casos de uso

- Identificación de drones en vigilancia perimetral: el embedding de 128 dimensiones se usa como entrada a un clasificador o track transformer que distingue drones de aves y aeronaves tripuladas en secuencias de sensores térmicos, aprovechando que el adaptador LoRA mejora la separabilidad de clases frente a un CNN entrenado desde cero (0,840 frente a 0,778 de exactitud equilibrada a nivel de pista).
- Sistemas C-UAS de investigación: como componente de apariencia en un pipeline de detección y seguimiento para estudiar la clasificación de blancos aéreos en entornos con múltiples sensores.
- Clasificación de objetivos en imágenes térmicas de bajo coste: el modelo opera sobre recortes de 32×32 píxeles, lo que permite procesar flujos de sensores de baja resolución con un coste computacional reducido (278.912 parámetros entrenables).
- Prototipado de sistemas de seguimiento multi-objeto: al ser un adaptador ligero sobre DINOv2-small, se integra en pipelines existentes que ya usan DINOv2 como extractor de características sin necesidad de reentrenar el modelo base.
- Evaluación comparativa de codificadores de apariencia: sirve como referencia reproducible (cinco folds, semillas múltiples) para comparar estrategias de adaptación (CNN desde cero, DINOv2 congelado, DINOv2+LoRA) en tareas de clasificación de objetivos aéreos.
- Investigación en aprendizaje contrastivo supervisado aplicado a visión: el código y los datos de entrenamiento están publicados, lo que permite reproducir y extender el experimento SupCon con LoRA sobre modelos fundacionales de visión.
- Detección de aves en entornos aeroportuarios: el modelo separa aves de drones y aeronaves, lo que puede apoyar estudios de riesgo de colisión en pistas y aproximaciones.

## Benchmarks y rendimiento

Los resultados publicados corresponden a exactitud equilibrada de 4 clases (azar = 0,25) evaluada con verdad fundamental de trayectoria sobre 650 clips, usando el mismo Track Transformer causal con cada codificador de apariencia.

| Codificador de apariencia | kNN (fotograma, solo codificador) | Track Transformer 1 s | Track Transformer pista completa |
|---|---|---|---|
| CNN pequeña (entrenada desde cero) | 0,717 ± 0,047 | 0,731 ± 0,072 | 0,786 ± 0,071 |
| DINOv2 congelado + cabeza | 0,675 ± 0,051 | 0,724 ± 0,057 | 0,787 ± 0,045 |
| DINOv2 + LoRA (este modelo) | 0,763 ± 0,050 | 0,798 ± 0,060 | 0,842 ± 0,056 |

Comparación con 6 semillas (pista completa, 650 clips):

| Comparación | Diferencia media entre semillas [IC 95 %] | Semillas con diferencia positiva |
|---|---|---|
| LoRA − CNN (0,778 → 0,840) | +0,062 [+0,042, +0,083] | 6 / 6 |
| DINOv2 congelado − CNN | +0,007 [−0,019, +0,032] | 4 / 6 |
| LoRA − CNN, solo 601 clips del autor original | +0,059 [+0,034, +0,084] | 6 / 6 |
| LoRA − CNN, solo 49 clips de YouTube | +0,200 [+0,095, +0,298] | 6 / 6 |

Diferencia LoRA − CNN con bootstrap emparejado de 2.000 repeticiones sobre los mismos 650 clips: +0,058 [IC 95 % +0,026, +0,089]. Los cinco folds muestran valores superiores para LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base DINOv2-small (22,3 M de parámetros) y los adaptadores (~1,1 MB por fold) son muy ligeros y caben en cualquier GPU consumer. Una estimación razonable en fp32 ronda los 100 MB de pesos, aunque no se publica una cifra medida.
- GPU recomendadas: el entrenamiento se realizó en Apple M5 (MPS). Para inferencia, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: PyTorch con `peft` y `transformers` (el código de referencia usa `cuas.embed.foundation.FoundationEmbed` del repositorio `gawbi/VVS`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles. El modelo procesa recortes de 32×32 reescalados a 112×112, por lo que la inferencia es de coste bajo, pero no se publican mediciones.
- Nota de compatibilidad: los nombres de capa guardados corresponden a `transformers` 5.x (`q_proj`, `v_proj`); en 4.x los mismos nombres son `query` y `value`, por lo que es necesario renombrar las claves al cargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gawbi/cuas-dinov2-lora` | 22,3 M totales (278.912 entrenables) | Recortes 32×32 → 112×112 | 0,842 exactitud equilibrada (pista completa) | Apache-2.0 | Hugging Face, 5 folds |
| `facebook/dinov2-small` (congelado + cabeza) | 22,1 M congelados + cabeza | Recortes 32×32 → 112×112 | 0,787 exactitud equilibrada (pista completa) | Apache-2.0 | Hugging Face |
| CNN pequeña entrenada desde cero | No disponible | Recortes 32×32 | 0,786 exactitud equilibrada (pista completa) | No disponible | Código del repositorio `gawbi/VVS` |

La comparativa se limita a los tres codificadores evaluados en la model card; no se proporcionan comparaciones con otros modelos fundacionales de visión (por ejemplo, CLIP o SigLIP) ni con detectores específicos de drones.

## Limitaciones y advertencias

- Posible aprendizaje de claves de origen: los clips de aviones y helicópteros en visible provienen parcialmente de vídeos de YouTube. La mejora es mucho mayor en los 49 clips de YouTube (+0,200) que en los 601 clips del autor original (+0,059), lo que sugiere que el codificador podría estar capturando diferencias de calidad o compresión de la fuente además de la clase del objetivo. La duda no queda resuelta del todo.
- Un solo conjunto de datos: entrenamiento y evaluación usan únicamente el conjunto de Svanström et al. (2021); no se ha validado con otros sensores, ubicaciones o condiciones.
- Evaluación con verdad fundamental de trayectoria: los resultados se miden sobre recortes extraídos de trayectorias correctas; no se ha comprobado el efecto de LoRA con trayectorias generadas por un detector real.
- No es un clasificador autónomo: el modelo produce embeddings; las puntuaciones de identificación requieren el Track Transformer, que no está publicado en el repositorio.
- Alcance de uso: identificación de objetivos aéreos para investigación en vigilancia; no incluye puntería ni intercepción.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de falsos positivos o negativos en la clasificación aguas abajo, no cuantificado fuera del conjunto de evaluación.
- Sesgos conocidos: no se documentan análisis de sesgo por condiciones meteorológicas, hora del día, distancia o tipo de sensor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base DINOv2 también es Apache-2.0; el conjunto de datos de Svanström et al. es CC0. No se documentan restricciones adicionales.
- Compatibilidad de versiones: los pesos guardados usan nombres de capa de `transformers` 5.x; en versiones 4.x hay que renombrar las claves (`query`/`value` en lugar de `q_proj`/`v_proj`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gawbi/cuas-dinov2-lora
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/gawbi/cuas-labels
- Repositorio de código: https://github.com/gawbi/VVS
- DINOv2 (Oquab et al., TMLR 2024): https://arxiv.org/abs/2304.07193
- LoRA (Hu et al., ICLR 2022): https://arxiv.org/abs/2106.09685
- SupCon (Khosla et al., NeurIPS 2020): https://arxiv.org/abs/2004.11362
- Conjunto de datos de detección de drones multi-sensor (Svanström et al., Data in Brief 39, 2021): https://doi.org/10.1016/j.dib.2021.107659
