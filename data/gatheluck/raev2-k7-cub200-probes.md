# gatheluck/raev2-k7-cub200-probes

## Resumen

`raev2-k7-cub200-probes` es un conjunto de sondas (probes) de clasificación de imágenes publicado por el usuario gatheluck en Hugging Face, derivado del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16). No se trata de un modelo generativo ni de un LLM, sino de un artefacto de evaluación de representaciones visuales: sondas lineales o ligeras entrenadas sobre las características congeladas de DINOv3 para la tarea de clasificación de aves del dataset CUB-200.

El nombre sugiere un contexto de experimentación reproducible (prefijo `raev2`) con una configuración concreta (`k7`) sobre el benchmark CUB-200, probablemente dentro de un estudio comparativo de métodos de evaluación de embeddings visuales. El repositorio es de tamaño prácticamente nulo (0.0 GB), lo que es coherente con pesos de sondas de clasificación de muy pocos parámetros, no con un modelo completo.

Su relevancia es acotada: sirve como referencia reproducible para quien quiera replicar o comparar resultados de probing sobre DINOv3 en CUB-200. No es un modelo para desplegar en producción ni para tareas generales de visión. El acceso está restringido (gated) y la licencia es la de DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre backbone DINOv3 ViT-L/16 (transformer ViT) |
| Parametros totales | no disponible (repo de 0.0 GB; coherente con sondas ligeras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | DINOv3 (license: other, gated) |
| Formato de pesos | no disponible (repo vacío o sin pesos publicados visibles) |

## Arquitectura y entrenamiento

El artefacto se apoya en DINOv3 ViT-L/16, un Vision Transformer de Meta AI entrenado con auto-supervisión (self-distillation con DINO) sobre un corpus de imágenes a gran escala (LVD-1689M). Las sondas (`probes`) son cabezas de clasificación entrenadas sobre las representaciones congeladas del backbone para la tarea CUB-200 (200 clases de aves), un protocolo estándar de evaluación de calidad de embeddings visuales.

No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición exacta del dataset más allá de CUB-200, ni si se aplicaron técnicas como fine-tuning parcial, regularización o aumento de datos. El sufijo `k7` probablemente indica una configuración experimental concreta (por ejemplo, número de capas, folds o semillas), pero no se detalla en la información disponible.

## Capacidades

- Clasificación de imágenes en 200 clases de aves (CUB-200) mediante sondas sobre DINOv3.
- Extracción de representaciones visuales de alta calidad vía el backbone DINOv3 ViT-L/16.
- Evaluación reproducible de la calidad de embeddings visuales (protocolo de probing).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modalidades adicionales (audio, vídeo).
- No incluye modo thinking ni decodificación especulativa.

## Casos de uso

- Evaluación de representaciones visuales: usar las sondas como línea base para medir la calidad de los embeddings de DINOv3 en CUB-200 y comparar con otros backbones.
- Investigación en transferencia visual: analizar cuánta información semántica de grano fino (especies de aves) retienen las features congeladas de un ViT-L/16.
- Reproducibilidad de benchmarks: replicar resultados de probing publicados en estudios de evaluación de modelos de visión.
- Selección de backbone: comparar DINOv3 frente a alternativas (CLIP, SigLIP, ViT supervisados) en una tarea de clasificación fina antes de decidir un backbone para un pipeline.
- Docencia y experimentación: ejemplo mínimo de cómo se construyen y evalúan sondas lineales sobre features congeladas.
- Auditoría de sesgos de dataset: estudiar el comportamiento del modelo en las clases de CUB-200 para detectar desequilibrios o confusiones sistemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone DINOv3 ViT-L/16 requiere típicamente entre 4 y 8 GB en fp16 para una imagen, y las sondas añaden un coste despreciable.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el backbone en fp16 (RTX 3060/4060 en adelante); A100/H100 no necesarias para inferencia puntual.
- Cabe en GPU de consumo: sí, siempre que se disponga de al menos 8 GB de VRAM para el backbone ViT-L/16.
- Opciones de despliegue: PyTorch/TorchScript para el backbone y las sondas; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-cub200-probes | Sondas sobre DINOv3 ViT-L/16 | no disponible | imagen | DINOv3 (gated) | Hugging Face, gated |
| DINOv3 ViT-L/16 (base) | ViT auto-supervisado | ~300M (ViT-L) | imagen | DINOv3 | Hugging Face |
| CLIP ViT-L/14 | ViT contrastivo | ~428M | imagen + texto | MIT (variantes) | Hugging Face |
| SigLIP ViT-L/16 | ViT contrastivo | ~400M | imagen + texto | Apache 2.0 (variantes) | Hugging Face |

La comparación es orientativa: las sondas no son un modelo autónomo, sino un artefacto de evaluación sobre DINOv3. No se dispone de métricas comparativas publicadas para este repositorio concreto.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones de DINOv3 en Hugging Face antes de descargar.
- Licencia DINOv3 (no comercial por defecto en muchas configuraciones): verificar términos antes de cualquier uso comercial.
- Ámbito muy limitado: solo clasificación de aves en CUB-200; no es un modelo de propósito general.
- Riesgo de sobreajuste al dataset CUB-200 y de sesgos propios de ese corpus (especies, distribución geográfica, calidad de imágenes).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en clases visualmente similares.
- Repositorio de 0.0 GB: posiblemente no contiene pesos publicados; verificar contenido antes de asumir disponibilidad.
- Sin documentación sobre entrenamiento, hiperparámetros ni métricas: dificulta la reproducibilidad.
- No apto para producción como servicio de clasificación general sin un backbone y pipeline adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-cub200-probes
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset CUB-200: no disponible en la información proporcionada
- Paper DINOv3: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
