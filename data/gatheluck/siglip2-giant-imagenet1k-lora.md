# gatheluck/siglip2-giant-imagenet1k-lora

## Resumen

SigLIP 2 Giant LoRA para clasificación en ImageNet-1k es un conjunto de adaptadores LoRA y una cabeza de clasificación entrenados sobre el modelo base google/siglip2-giant-opt-patch16-384, un vision transformer de gran tamaño desarrollado por Google. Lo publica el usuario gatheluck como material de reproducibilidad del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para la Figura 3 y el Suplemento C.3. No es un modelo independiente: es un artefacto de adaptación que requiere descargar por separado la torre de visión oficial de Google.

El paquete contiene tres checkpoints finales (semillas 0, 1 y 2) tras 100 épocas de entrenamiento cada uno, con las matrices A/B de LoRA sin fusionar (rango 16, alpha 16) para las proyecciones lineales de atención y la cabeza de tarea entrenada. El objetivo es servir de referencia reproducible para comparar baselines de visión en la era del deep learning, no para uso general en producción.

Su relevancia es metodológica: ofrece pesos verificados byte a byte contra los checkpoints nativos, con semillas múltiples y métricas reportadas, lo que facilita la replicación de resultados. El tamaño del repositorio es de 0,1 GB y la licencia de los adaptadores es MIT, mientras que el modelo base subyacente es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre vision transformer SigLIP 2 Giant (base: google/siglip2-giant-opt-patch16-384) |
| Parametros totales | No disponible (los adaptadores ocupan 18.844.688 bytes por semilla; el modelo base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 tras recorte) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | MIT para adaptadores y cabeza; Apache-2.0 para el modelo base de Google |
| Formato de pesos | safetensors (bfloat16, 322 tensores por checkpoint) |

## Arquitectura y entrenamiento

El modelo base es un vision transformer SigLIP 2 en variante Giant con parches de 16x16 y resolución de 384 píxeles (aunque la evaluación usa recorte a 224x224). Sobre él se aplica LoRA de rango 16 y alpha 16 en cuatro proyecciones lineales de atención por bloque, abarcando 40 bloques del codificador visual. La cabeza de clasificación emite 1.000 logits a partir de la característica MAP-pooled normalizada en L2.

El entrenamiento se realizó durante 100 épocas por semilla, con tres semillas independientes (0, 1 y 2), sobre ImageNet-1k. No se especifica el número de tokens ni la composición exacta del dataset más allá de la referencia a ImageNet. No se menciona RLHF, DPO ni técnicas de alineación, al tratarse de una tarea supervisada de clasificación. La innovación principal es la reproducibilidad: los pesos se verificaron recargándolos y comparándolos tensor a tensor con los checkpoints nativos, y los logits de tres imágenes de validación coincidieron en las nueve comparaciones realizadas.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante la torre SigLIP 2 Giant con adaptadores LoRA.
- Evaluación reproducible con tres semillas y métricas reportadas.
- Carga e inspección de tensores en bfloat16 con safetensors.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni decodificación especulativa.

## Casos de uso

- Reproducción de experimentos académicos: sirve como referencia exacta para replicar la Figura 3 y el Suplemento C.3 del artículo, con semillas fijas y hashes SHA-256 verificables.
- Comparación de baselines de visión: permite contrastar el rendimiento de SigLIP 2 Giant con LoRA frente a otros adaptadores en la misma tarea de clasificación.
- Estudio de adaptación eficiente: al ser LoRA de rango 16 sobre un modelo Giant, es útil para analizar el equilibrio entre parámetros entrenables y precisión en clasificación de imágenes.
- Validación de pipelines de carga: el ejemplo de carga con safetensors y la comprobación de 322 tensores en bfloat16 sirven para verificar infraestructura de inferencia antes de desplegar modelos mayores.
- Docencia e investigación en visión por computador: permite ilustrar cómo se adjuntan adaptadores a una torre congelada y cómo se evalúa la cabeza de clasificación.
- Auditoría de licencias y atribución: el repositorio separa claramente los adaptadores MIT del base Apache-2.0, útil como plantilla para publicaciones con dependencias externas.

## Benchmarks y rendimiento

| Referencia | Métrica | Resultado reportado (media ± SD, 3 semillas) | Validación del release |
|---|---|---|---|
| ILSVRC 2012 validation | Top-1 accuracy (%) | 87,31 ± 0,10 | Tres imágenes por semilla; no se reevaluó la precisión completa de validación |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base completo; los adaptadores ocupan unos 18,8 MB por semilla.
- GPU recomendadas: no disponible; el modelo base Giant con parches de 16 y resolución 384 requiere previsiblemente GPU de datacenter (A100, H100) para inferencia cómoda, aunque no se confirma en la información.
- ¿Cabe en GPU consumer?: no disponible; depende del modelo base, no de los adaptadores.
- Opciones de despliegue: carga con PyTorch y safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificación de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-imagenet1k-lora | No disponible (adaptadores de 18,8 MB) | No aplica | 87,31 % Top-1 en ILSVRC 2012 val | MIT (adaptadores) / Apache-2.0 (base) | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | No disponible en la información | No aplica | No disponible en la información | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA sobre SigLIP 2 | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar la torre de visión oficial de Google en la revisión 1c8015dd461630ba471a9e1a382c80dbb8d3a0a0.
- La carga en la implementación portable no está verificada; solo se comprobó contra la implementación nativa.
- Solo se validaron tres imágenes por semilla; la precisión completa de validación no se reevaluó en el release.
- Riesgo de sesgos heredados de ImageNet-1k y del modelo base, no documentados en la información.
- Riesgo de alucinación no aplica directamente, pero la clasificación puede fallar en clases ambiguas o fuera de distribución.
- Restricciones de licencia: los adaptadores son MIT, pero el uso comercial del modelo base está sujeto a Apache-2.0 y a las condiciones de Google.
- No apto para producción general: es un artefacto de reproducibilidad con cero descargas y sin soporte documentado.
- El preprocesado es específico (redimensionar el lado corto a 256 con bicúbica y recorte central a 224x224) y debe respetarse para obtener resultados comparables.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-lora
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Guía de reproducción del artículo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/PAPER_REPRODUCTION_GUIDE.md#figure-3--unified-readout-and-adaptation
- Protocolo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LORA_v2.md
- Código fijado: https://github.com/gatheluck/VisionModelBaselines/tree/7329a77fa924ad5ad48f38d20e016256da8f87d1
- Construcción del modelo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/downstream/revised_tasks.py
- Documentación del dataset ImageNet: https://www.image-net.org/challenges/LSVRC/2012/2012-downloads.php
