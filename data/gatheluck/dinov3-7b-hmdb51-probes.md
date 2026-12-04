# gatheluck/dinov3-7b-hmdb51-probes

## Resumen

DINOv3-7B action classification probes for HMDB51 es un conjunto de dos cabezales de clasificación (readouts) entrenados sobre el backbone congelado DINOv3-7B de Meta, concretamente la variante `facebook/dinov3-vit7b16-pretrain-lvd1689m`. Lo publica el usuario gatheluck como material de reproducción de un benchmark extendido de su propio blog técnico (VisionModelBaselines, figura 5). No es un modelo generativo ni un modelo de lenguaje: es un artefacto de evaluación de visión por computador para clasificación de acciones en vídeo.

El problema que resuelve es acotado: ofrecer pesos reproducibles de dos estrategias de lectura sobre características congeladas de DINOv3 para el dataset HMDB51, de modo que otros investigadores puedan verificar las cifras reportadas sin reentrenar. Cada probe se entrena durante 50 épocas con semilla 0 y se evalúa sobre 1.530 vídeos del primer split oficial de HMDB51.

Su relevancia es metodológica más que de producto: sirve como referencia de hasta dónde llega un backbone ViT-7B congelado en clasificación de acciones cuando solo se entrena la cabeza, comparando una lectura lineal (LP, 54,90% top-1) frente a una lectura atencional con 32 queries (AP, 65,88% top-1). El repositorio pesa 0,0 GB y contiene únicamente los readouts entrenados, no el encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT (DINOv3-7B, `dinov3-vit7b16`) congelado + readout de clasificación (lineal o atencional con 32 queries) |
| Parametros totales | No disponible (el repo solo contiene los readouts; el backbone DINOv3-7B se distribuye por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; se muestrean 16 fotogramas ordenados por vídeo |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | No disponible (tarea de visión, sin componente lingüístico) |
| Licencia | DINOv3 License (campo `license: other`, `license_name: dinov3`) |
| Formato de pesos | safetensors (`lp-seed-0.safetensors`, `ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El sistema consta de un encoder DINOv3-7B (ViT de Meta, variante `vit7b16` preentrenada con LVD-1689M) que permanece completamente congelado, y dos cabezales entrenados de forma independiente. La lectura lineal (LP) promedia en el tiempo las características CLS oficiales a nivel de fotograma y aplica después una cabeza de clasificación. La lectura atencional (AP) promedia espacialmente las características de parches de cada fotograma y pasa los 16 tokens temporales resultantes a un reader de 32 queries y a la cabeza de clasificación.

Ambos probes se entrenaron durante 50 épocas con semilla 0 sobre los 3.570 vídeos de entrenamiento del primer split oficial de HMDB51 y se evaluaron sobre los 1.530 vídeos de validación. No se reporta uso de RLHF, DPO ni ajuste del backbone. La model card indica que se verificó la coincidencia de membresía de splits con los ficheros oficiales de HMDB51 y que se decodificaron tres vídeos reales de validación comparando los 153 logits contra el checkpoint de origen, con coincidencia total. El resultado AP archivado coincide byte a byte con el fichero de evaluación, aunque el hash de pesos en tiempo de evaluación no estaba disponible.

## Capacidades

- Clasificación de acciones en vídeo sobre HMDB51 (51 clases) a partir de 16 fotogramas ordenados por vídeo.
- Extracción de características congeladas de DINOv3-7B y agregación temporal mediante dos estrategias distintas (media de CLS o reader atencional de 32 queries).
- Evaluación reproducible: configuración de tarea con orden de etiquetas, claves de tensores, formas y checksums en `task_config.json`.
- Carga directa de pesos con `safetensors.torch.load_file`, asignando las claves al modelo de tarea correspondiente.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión generativa, audio ni modo thinking.

## Casos de uso

- Reproducción de benchmarks académicos: cargar `lp-seed-0.safetensors` o `ap-seed-0.safetensors` sobre el backbone DINOv3-7B congelado y verificar las accuracies top-1 reportadas (54,90% y 65,88%) sobre el split oficial de HMDB51.
- Comparación de estrategias de readout: usar ambos probes como línea base para medir cuánto aporta un reader atencional de 32 queries frente a una cabeza lineal sobre las mismas características congeladas.
- Investigación en reconocimiento de acciones: servir de punto de partida para estudiar agregación temporal sobre features de un ViT de gran escala sin coste de reentrenamiento del encoder.
- Validación de pipelines de evaluación de vídeo: emplear `task_config.json` y los checksums para comprobar que la decodificación de fotogramas y el orden de etiquetas coinciden con los del autor.
- Docencia y divulgación técnica: ilustrar en cursos o artículos la diferencia entre probing lineal y atencional sobre backbones congelados con cifras verificables.
- Auditoría de artefactos de investigación: verificar la integridad de pesos y resultados (coincidencia byte a byte del fichero AP) en flujos de revisión por pares o replicación.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (split 1, 1.530 vídeos) | Checkpoint |
|---|---:|---|
| Linear (LP) | 54,90% | `weights/lp-seed-0.safetensors` |
| Attentive (AP) | 65,88% | `weights/ap-seed-0.safetensors` |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (top-5, precisión por clase, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone DINOv3-7B completo, que no se incluye en este repositorio (0,0 GB).
- GPU recomendadas: no disponible. Por el tamaño del backbone (7B parámetros), se requeriría una GPU de clase数据中心 (A100, H100) o equivalente; no confirmado por el autor.
- ¿Cabe en GPU de consumo? No disponible; con 7B parámetros en el encoder, probablemente no en configuraciones de 8-24 GB sin cuantización, pero no hay dato oficial.
- Opciones de despliegue: carga vía `safetensors.torch.load_file` en PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros probes o modelos comparables sobre HMDB51 ni cifras de referencia de terceros.

## Limitaciones y advertencias

- El repositorio contiene únicamente los readouts entrenados; no incluye el backbone DINOv3-7B, que debe obtenerse por separado y congelado.
- Solo cubre HMDB51 (51 clases) y el primer split oficial; no se reporta rendimiento en otros splits ni datasets.
- Las cifras provienen de ejecuciones originales sobre el split completo; el hash de pesos en tiempo de evaluación del probe AP no estaba disponible.
- Licencia DINOv3: uso comercial sujeto a los términos de dicha licencia, que no es de código abierto permisivo; revisar `LICENSE` antes de cualquier despliegue en producción.
- El dataset HMDB51 se distribuye bajo CC BY 4.0 por sus autores, con atribución requerida (ver `NOTICE`).
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera de clasificación de acciones requiere adaptación.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí de clasificación errónea en clases visualmente similares o con movimiento ambiguo.
- Sin datos publicados sobre sesgos demográficos, geográficos o de dominio en el conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-hmdb51-probes
- Backbone base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Benchmark extendido (figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Splits oficiales de HMDB51: https://serre.lab.brown.edu/hmdb51.html
