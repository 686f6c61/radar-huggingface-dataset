# gatheluck/raev2-k7-imagenet1k-finetune

## Resumen

RAEv2 K7 (DINOv3-L) es un modelo de clasificación de imágenes derivado de DINOv3-L, publicado por el equipo Vision Model Baselines de gatheluck. No es un modelo generativo ni un codificador de representaciones de propósito general: es un backbone DINOv3-L afinado durante 100 épocas para clasificación top-1 sobre ImageNet-1K, con una cabeza lineal de 1.000 salidas que opera sobre una lectura concreta de las características de parche del transformer.

La innovación principal reside en la lectura K7, descrita en Singh et al. ("Improved Baselines with Representation Autoencoders"). En lugar de usar la salida de la última capa, el modelo promedia las características de parche de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero) y añade la media espacial de la capa 23. Sobre ese vector agregado se aplica normalización L2 y un clasificador lineal. El release no incluye decodificador RAEv2 ni transformer de difusión: solo los parámetros de visión afinados y la cabeza de tarea.

El modelo es relevante como referencia reproducible de fine-tuning de DINOv3-L sobre ImageNet-1K, con tres semillas y métricas de dispersión publicadas (88,07 ± 0,04 % top-1, n = 3). Su utilidad práctica es acotada: sirve como baseline de clasificación y como punto de partida para experimentos de lectura de capas, no como modelo multimodal ni como generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3-L) con lectura multi-capa K7 y cabeza lineal |
| Parametros totales | no disponible (repo de 1,8 GB, coherente con ViT-L/16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224) |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/fp16, sin GGUF ni ONNX publicados) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | safetensors (tres ficheros, uno por semilla) |

## Arquitectura y entrenamiento

El backbone es DINOv3-L, un Vision Transformer con parches de 16 × 16 y atención global, preentrenado por Meta sobre LVD-1689M. Sobre ese backbone, el equipo de gatheluck aplicó un protocolo de fine-tuning de 100 épocas (BASIC5_FINETUNE_v1) para clasificación en ImageNet-1K. La lectura K7 agrega características de siete capas intermedias y finales, lo que aporta información multi-escala sin necesidad de un decodificador.

El release contiene únicamente los parámetros vision afinados y la cabeza de tarea guardados por el rango 0. Se excluyen explícitamente imágenes, anotaciones, estado del optimizador y software. Los pesos compartidos entre módulos aparecen una sola vez bajo su nombre canónico, y los buffers deben inicializarse desde el mismo backbone DINOv3 base (facebook/dinov3-vitl16-pretrain-lvd1689m). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo puramente discriminativo.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante cabeza lineal sobre la lectura K7.
- Extracción de características de parche multi-capa (capas 11, 13, 15, 17, 19, 21 y 23) reutilizables para otras tareas de visión.
- Evaluación reproducible con tres semillas independientes y métricas de dispersión publicadas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni decodificador RAEv2.

## Casos de uso

- Baseline de clasificación en ImageNet-1K: sirve como referencia numérica (88,07 % top-1) para comparar nuevos métodos de fine-tuning o de lectura de capas sobre DINOv3-L.
- Investigación sobre lectura multi-capa: permite estudiar el efecto de promediar capas 11 a 23 frente a usar solo la última capa, con pesos ya entrenados y verificados.
- Extracción de embeddings para recuperación visual: las características de parche agregadas pueden alimentar índices de similitud en pipelines de búsqueda de imágenes, aunque requiere adaptar la cabeza.
- Prototipado de clasificadores de dominio específico: el backbone afinado puede servir de inicialización para fine-tuning en datasets propios con pocas épocas.
- Validación de pipelines de exportación: los checksums y la coincidencia exacta de logits en las tres primeras imágenes de validación permiten verificar la integridad de despliegues.
- Docencia y reproducción de experimentos: el protocolo BASIC5_FINETUNE_v1 y los tres seeds hacen el resultado replicable en entornos académicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 ImageNet-1K (media, n = 3) | 88,07 ± 0,04 % |
| Seed 0 | 88,114 % |
| Seed 1 | 88,050 % |
| Seed 2 | 88,036 % |
| Conjunto de validación | 50.000 imágenes ImageNet-1K |

Los resultados provienen de las ejecuciones originales de entrenamiento, no de una reevaluación completa de los parámetros exportados del rango 0. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un ViT-L/16 en fp16 requiere del orden de 1,2-1,5 GB para pesos, más activaciones según el tamaño de lote.
- GPU recomendadas: A100, H100 o RTX 4090 para lotes grandes; RTX 3090 o 4080 suficientes para inferencia en lote pequeño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 (DINOv3-L) finetune | no disponible (ViT-L) | 224 × 224 | 88,07 % | DINOv3 License | Hugging Face |
| DINOv3-L base (facebook) | no disponible (ViT-L) | 224 × 224 | no disponible en esta ficha | DINOv3 License | Hugging Face |
| Otros baselines Vision Model Baselines | no disponible | 224 × 224 | no disponible | DINOv3 License | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto, imágenes ni respuestas; cualquier uso generativo es inadecuado.
- Entrenado exclusivamente en ImageNet-1K: las 1.000 clases limitan su aplicación directa a dominios fuera de esa taxonomía.
- Riesgo de sesgo heredado del dataset ImageNet y del preentrenamiento DINOv3 (LVD-1689M), no auditado en esta ficha.
- Riesgo de sobreajuste a las clases de ImageNet; la precisión fuera de distribución no está documentada.
- La licencia DINOv3 impone restricciones de uso comercial que deben revisarse en el fichero LICENSE y en NOTICE antes de desplegar en producción.
- Los pesos exportados corresponden al rango 0 y la verificación solo cubrió tres imágenes de validación; no hay garantía de equivalencia exacta en todo el conjunto.
- No se incluyen imágenes, anotaciones ni estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- No hay cuantizaciones publicadas ni soporte documentado para despliegue en edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-imagenet1k-finetune
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de fine-tuning BASIC5_FINETUNE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Paper RAEv2 (Singh et al.): https://raev2.github.io/
- DINOv3 base en Hugging Face: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- ImageNet: https://image-net.org/
