# MGFlow/MGFlow

## Resumen

MGFlow es un método de post-entrenamiento para generación visual en un solo paso, presentado por el equipo MGFlow (publicación anónima en revisión para ICLR 2027) bajo el título "Unifying Distributional Training for One-Step Visual Generation". El release incluye checkpoints, distribuciones de referencia y activos de evaluación para dos ramas: generación condicionada por clase en ImageNet a 256×256 con las arquitecturas JiT y pMF en tamaños B, L y H, y generación texto-a-imagen a 512×512 construida sobre FLUX.2 [klein] 4B.

El modelo aborda el problema de la generación en un único paso (one-step generation) unificando el entrenamiento distribucional mediante flujos con mezclas gaussianas como distribución de referencia. Tras el post-entrenamiento con MGFlow, tanto los modelos de ImageNet como los de texto-a-imagen generan imágenes en un solo paso de evaluación, lo que reduce drásticamente el coste de inferencia frente a los modelos de difusión de múltiples pasos.

La relevancia actual reside en que propone un marco común para el post-entrenamiento distribucional aplicable a arquitecturas y dominios distintos (clas-condicional y T2I), con checkpoints públicos de inicialización y post-entrenados, estadísticas de evaluación y pesos de encoder congelados. El repositorio ocupa 76 GB y la licencia es específica por componente (mgflow-component-wise), por lo que su uso comercial requiere revisar el archivo LICENSE.md.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JiT y pMF (ImageNet, 256×256); FLUX.2 [klein] 4B (T2I, 512×512) |
| Parámetros totales | 4B en la rama T2I (FLUX.2 [klein] 4B); no disponible para JiT/pMF B, L, H |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mgflow-component-wise (licencia específica por activo; ver LICENSE.md) |
| Formato de pesos | no disponible (el repo contiene directorios de checkpoints; no se detalla el formato) |

## Arquitectura y entrenamiento

El release cubre dos familias. Para ImageNet se publican seis checkpoints de inicialización preentrenados (JiT y pMF en tamaños B, L y H) y doce checkpoints post-entrenados, correspondientes a cada combinación de arquitectura y tamaño con dos configuraciones: W2 (K=1+4) y KL (K=1+4+16). Para texto-a-imagen se publican dos checkpoints de FLUX.2 [klein] 4B: uno de imagen sola y otro conjunto imagen-texto. La innovación central es el post-entrenamiento distribucional con mezclas gaussianas como referencia, que permite generar en un solo paso tras el entrenamiento, en lugar de requerir decodificación iterativa de múltiples pasos.

El entrenamiento de la rama T2I utiliza el dataset de referencia MGFlow-T2I, compuesto por imágenes sintéticas de COCO y GenEval emparejadas con sus prompts. El repositorio incluye además siete archivos de estadísticas de evaluación para ImageNet, distribuciones de referencia gaussianas y pesos de encoder congelados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de imágenes condicionada por clase en ImageNet a resolución 256×256 con JiT y pMF (B, L, H).
- Generación texto-a-imagen a 512×512 con FLUX.2 [klein] 4B, en variante de imagen sola y variante conjunta imagen-texto.
- Generación en un solo paso tras el post-entrenamiento MGFlow, sin bucle de difusión iterativo.
- Post-entrenamiento distribucional con dos configuraciones de referencia (W2 con K=1+4 y KL con K=1+4+16).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidades especiales: generación one-step, checkpoints de inicialización y post-entrenados, estadísticas de evaluación y encoders congelados incluidos en el release.

## Casos de uso

- Investigación en generación one-step: comparar JiT y pMF en B, L y H con las configuraciones W2 y KL usando los checkpoints post-entrenados y las estadísticas de evaluación incluidas, para reproducir los experimentos del paper.
- Evaluación condicionada por clase en ImageNet: emplear los checkpoints a 256×256 para medir FID y otras métricas frente a los siete archivos de estadísticas de evaluación publicados.
- Generación texto-a-imagen de bajo coste: desplegar el checkpoint FLUX.2 [klein] 4B post-entrenado para producir imágenes 512×512 en un solo paso, reduciendo la latencia frente a pipelines de difusión multi-paso.
- Prototipado de pipelines T2I: usar la variante imagen-texto conjunta para estudiar el efecto del post-entrenamiento sobre la alineación prompt-imagen en dominios COCO y GenEval.
- Reproducción de referencia: cargar las distribuciones gaussianas de referencia y los pesos de encoder congelados para replicar el protocolo de post-entrenamiento distribucional en nuevas arquitecturas.
- Estudio de eficiencia inferencial: comparar el coste de un solo paso de MGFlow frente a métodos iterativos en el mismo hardware, usando los checkpoints de inicialización como línea base.
- Docencia y experimentación académica: el release anónimo para revisión ICLR facilita el acceso a artefactos completos de un método de post-entrenamiento sin necesidad de reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint T2I de 4B parámetros sugiere requisitos en el rango de decenas de GB en precisión completa, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (76 GB) incluye todos los checkpoints y activos, no solo un modelo desplegable.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI para este release).
- Latencia y throughput estimados: no disponible; la generación en un solo paso es la única indicación cualitativa de eficiencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGFlow (T2I) | 4B (FLUX.2 [klein] 4B) | 512×512 | Post-entrenamiento distribucional, one-step | mgflow-component-wise | Hugging Face (release anónimo) |
| FLUX.2 [klein] 4B (base) | 4B | 512×512 (según release) | Difusión multi-paso | no disponible en esta ficha | no disponible en esta ficha |
| JiT / pMF (ImageNet) | no disponible | 256×256 | Clas-condicional, one-step tras MGFlow | mgflow-component-wise | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID u otras métricas) en la información proporcionada para contrastar MGFlow con alternativas.

## Limitaciones y advertencias

- Release anónimo para revisión en ICLR 2027: los artefactos pueden cambiar antes de la publicación final.
- Licencia específica por componente (mgflow-component-wise): el uso comercial exige revisar LICENSE.md y las notas de upstream, ya que la rama T2I deriva de FLUX.2 [klein] 4B.
- Idiomas soportados no documentados; la rama T2I se entrena con prompts de COCO y GenEval, lo que limita la generalización a otros dominios e idiomas.
- Dataset T2I sintético: las imágenes de entrenamiento son generadas, con posible sesgo y artefactos heredados del generador original.
- No hay información sobre cuantización, formato de pesos ni requisitos de hardware, lo que dificulta planificar el despliegue en producción.
- Riesgo de alucinación visual y de desalineación prompt-imagen no cuantificado en la información disponible.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual multi-paso.
- El tamaño del repo (76 GB) incluye múltiples checkpoints y activos de evaluación; no debe confundirse con el tamaño de un único modelo desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MGFlow/MGFlow
- Dataset MGFlow-T2I: https://huggingface.co/datasets/MGFlow/MGFlow-T2I
- Licencia: https://huggingface.co/MGFlow/MGFlow/blob/main/LICENSE.md
- Página del proyecto: https://mgflow-repo.github.io
