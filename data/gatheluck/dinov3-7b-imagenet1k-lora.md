# gatheluck/dinov3-7b-imagenet1k-lora

## Resumen

DINOv3 ViT-7B/16 LoRA para clasificación en ImageNet-1K es un conjunto de adaptadores LoRA y cabezas clasificadoras entrenados sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de Meta con 7.000 millones de parámetros. Lo publica el usuario gatheluck como material de reproducibilidad del experimento recogido en la Figura 3 del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un modelo de lenguaje: es un artefacto de visión por computador para clasificación de imágenes en 1.000 clases.

El repositorio contiene tres semillas independientes del mismo entrenamiento (seeds 0, 1 y 2), cada una con 320 tensores LoRA en BF16 sin fusionar (rango y alpha 16, aplicados a las cuatro proyecciones de atención de los 40 bloques del transformer) más el peso y el sesgo de la cabeza lineal de 1.000 clases. El tamaño total del repo es de 0,2 GB, coherente con pesos de adaptador y no con los pesos completos del backbone.

Su relevancia es acotada pero concreta: proporciona una referencia verificable de accuracy top-1 en el split de validación de ILSVRC 2012 (87,90 ± 0,03 %) bajo un protocolo de evaluación fijo (redimensionado bicúbico con lado corto 256 y recorte central único de 224 × 224), lo que permite comparar baselines de visión bajo condiciones controladas. La licencia es la DINOv3 de Meta, con sus restricciones de uso, y el modelo base es de acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) con adaptadores LoRA sobre las proyecciones de atención; cabeza lineal de clasificación |
| Parametros totales | 7.000 millones en el backbone (ViT-7B); los adaptadores LoRA son de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 en evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license_name: dinov3), con restricciones de uso |
| Formato de pesos | safetensors (320 tensores LoRA + peso y sesgo del clasificador por semilla) |

## Arquitectura y entrenamiento

El backbone es un ViT-7B/16 de DINOv3, un transformer de visión con parches de 16 × 16 y 40 bloques. Sobre él se entrenan adaptadores LoRA de rango 16 y alpha 16 en las cuatro proyecciones de atención de cada bloque, manteniendo congelado el modelo base. La cabeza de clasificación es lineal y se aplica sobre la característica CLS final normalizada con L2. Cada fichero de pesos contiene 322 tensores: los 320 LoRA más el peso y el sesgo del clasificador de 1.000 clases.

El entrenamiento se completó en la época 50 bajo el calendario abreviado descrito en el artículo, y se repitió con tres semillas (0, 1 y 2) para estimar la variabilidad. La evaluación se realizó sobre las 50.000 imágenes de validación de ILSVRC 2012 con una única vista (recorte central de 224 × 224). No se detalla en la información disponible la composición exacta del dataset de entrenamiento más allá de ImageNet-1K, ni si hubo aumento de datos adicional, destilación o ajuste fino posterior. La verificación de release consistió en recargar cada fichero y comparar los logits con el checkpoint original sobre tres imágenes reales por semilla, con coincidencia exacta en los 1.000 logits en los nueve pares comparados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante cabeza lineal sobre la característica CLS.
- Extracción de representaciones visuales del backbone DINOv3 (útil para transferencia a otras tareas, aunque el release está orientado a clasificación).
- Reproducibilidad multi-semilla: tres adaptadores independientes con métricas de validación publicadas.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No soporta visión-lenguaje: no hay componente lingüístico ni respuesta en lenguaje natural.
- Capacidades multilingües: no aplica.

## Casos de uso

- Baseline de clasificación en ImageNet-1K: usar los adaptadores como referencia reproducible de top-1 (87,90 ± 0,03 %) para comparar nuevas técnicas de adaptación eficiente de parámetros sobre un backbone ViT-7B congelado.
- Investigación en LoRA para visión: analizar el efecto del rango, las proyecciones objetivo y la semilla sobre la accuracy, dado que se publican tres semillas con métricas y hashes SHA-256 verificables.
- Evaluación de protocolos: servir como punto de control fijo para medir el impacto de cambios en el preprocesado (resolución, número de recortes) frente al protocolo nativo de una sola vista.
- Extracción de características para transferencia: emplear el backbone DINOv3 con los adaptadores como inicialización en tareas de clasificación de dominios distintos, reentrenando la cabeza.
- Verificación de pipelines de despliegue: comparar los logits de un runtime propio con los del release sobre imágenes de validación para validar conversiones de claves y precisión numérica.
- Docencia y divulgación: ilustrar el flujo completo de adaptación LoRA sobre un modelo de visión de gran escala con artefactos pequeños (0,2 GB) y métricas auditables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ImageNet-1K validación, top-1 (seed 0) | 87,874 % |
| ImageNet-1K validación, top-1 (seed 1) | 87,894 % |
| ImageNet-1K validación, top-1 (seed 2) | 87,934 % |
| Media ± desviación estándar (muestral) | 87,90 ± 0,03 % |
| Conjunto de evaluación | 50.000 imágenes ILSVRC 2012, una vista, recorte central 224 × 224 |
| Preprocesado | Redimensionado bicúbico, lado corto 256, recorte central 224 × 224 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, transferencia lineal a otros datasets, robustness o métricas de eficiencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone ViT-7B completo, que debe obtenerse por separado del repositorio gated de Meta.
- El repo de adaptadores ocupa 0,2 GB; los pesos del backbone no están incluidos.
- GPU recomendadas: no disponible. Un ViT de 7.000 millones de parámetros en BF16 requiere del orden de decenas de GB de memoria, por lo que previsiblemente no cabe en GPU de consumo sin cuantización o sharding; no se confirma en la información disponible.
- Opciones de despliegue: no se documentan en la model card. La integración requiere cargar el backbone nativo, aplicar los LoRA sin fusionar con los nombres de clave originales y usar la cabeza lineal sobre la CLS normalizada con L2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-imagenet1k-lora | 7B (backbone) + LoRA r16 | 224 × 224 | 87,90 ± 0,03 % top-1 ImageNet-1K | DINOv3 License | Adaptadores públicos; backbone gated |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | 224 × 224 (según config) | no disponible en esta ficha | DINOv3 License | Gated en Hugging Face |
| Otros clasificadores ViT de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparables de otros modelos bajo el mismo protocolo de evaluación, por lo que la comparativa cuantitativa queda limitada al propio backbone y a las tres semillas publicadas.

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje: no genera texto ni responde preguntas; cualquier uso conversacional es inviable.
- Evaluación de una sola vista con recorte central: los resultados no son directamente comparables con protocolos multi-recorte o de mayor resolución.
- El backbone no se distribuye en este repo: requiere solicitar acceso al repositorio gated de Meta en la revisión fijada; sin él los adaptadores no son utilizables.
- Los LoRA no están fusionados: cargarlos en runtimes de terceros puede requerir conversión de claves y puede alterar los resultados si no se respetan nombres, dimensiones y orden de clases.
- Licencia DINOv3 con restricciones de uso: es necesario revisar los términos antes de cualquier uso comercial; la licencia no es permisiva tipo Apache o MIT.
- Riesgo de sobreajuste al dominio ImageNet-1K: el rendimiento en otros dominios no está documentado.
- Sesgos: no se documentan análisis de sesgo demográfico, geográfico o de clase; ImageNet-1K presenta desequilibrios conocidos en su distribución de clases.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Sin datos de cuantización, latencia ni throughput: la planificación de producción requiere mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora
- Modelo base (gated): https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revisión fijada del modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Protocolo del experimento: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LORA_v2.md
- Repositorio VisionModelBaselines: https://github.com/gatheluck/VisionModelBaselines
- Pesos seed 0: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora/blob/main/weights/seed-0.safetensors
- Pesos seed 1: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora/blob/main/weights/seed-1.safetensors
- Pesos seed 2: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora/blob/main/weights/seed-2.safetensors
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora/blob/main/LICENSE
- Aviso de créditos: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-lora/blob/main/NOTICE
