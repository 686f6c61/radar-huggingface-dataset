# gatheluck/vjepa21-vitg-coco2017-lora

## Resumen

V-JEPA 2.1 ViT-g/16 para detección de objetos en COCO 2017 con LoRA es un conjunto de tres checkpoints de adaptación de bajo rango (LoRA) entrenados por el equipo Vision Model Baselines sobre el codificador de vídeo-imagen V-JEPA 2.1 de Meta. El modelo no es un detector autónomo: cada fichero contiene únicamente los parámetros entrenados de una semilla concreta, que deben cargarse sobre los pesos base oficiales de V-JEPA 2.1 obtenidos por separado. La tarea implementada es detección de objetos en el split de validación de COCO 2017, con una puntuación reportada de 46,8154 ± 0,0351 de bbox AP (media y desviación típica muestral sobre tres semillas).

El interés de esta publicación es metodológico: sirve como referencia reproducible de adaptación paramétricamente eficiente de un backbone de representación visual auto-supervisado a una tarea densa de detección, con resultados estables entre semillas (variación inferior a 0,07 puntos de AP). El repositorio ocupa 0,1 GB y contiene tres ficheros safetensors de pesos LoRA más la configuración de arquitectura y documentación de evaluación.

La relevancia actual radica en que V-JEPA 2.1 es un modelo de representación visual basado en predicción en el espacio latente, no un modelo generativo de texto, y esta ficha debe leerse en esa clave: no hay capacidades de lenguaje, tool calling ni generación de texto. Es un artefacto de investigación para evaluación de baselines de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-g/16 (Vision Transformer gigantic, parche 16) con cabezas de detección: feature pyramid, region proposal network y ROI heads; adaptación LoRA en proyecciones QKV y de salida |
| Parametros totales | no disponible (el repositorio solo contiene los parámetros LoRA entrenados; el backbone base se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen con lado corto redimensionado a 800 px y límite de 1333 px en el lado largo) |
| Tipos de cuantizacion | no disponible (los pesos publicados son BF16; la model card menciona exportación BF16 nativa) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | MIT (solo sobre los parámetros y documentación del equipo; el encoder V-JEPA 2.1 base y los datos de COCO quedan sujetos a sus propios términos) |
| Formato de pesos | safetensors (custom state dictionaries, no adaptadores PEFT estándar) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer ViT-g/16 de V-JEPA 2.1, un modelo de representación visual entrenado con predicción en espacio latente (joint-embedding predictive architecture). Sobre él se añaden cabezas de detección tipo Faster R-CNN: feature pyramid, region proposal network y region of interest heads. La adaptación se realiza con LoRA de rango 16 y alpha 16 aplicado a las proyecciones QKV y de salida de 40 bloques de atención. Cada semilla contiene 80 pares LoRA A/B sin fusionar más 22 tensores de las cabezas de detección, lo que da un total de 182 tensores por fichero (verificable con `len(state) == 182`).

El entrenamiento se realizó sobre COCO 2017 con tres semillas independientes, inicializando y entrenando los parámetros de forma independiente al equipo. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un detector). La evaluación reportada es bbox AP de COCO 2017 en validación, promediada sobre umbrales IoU de 0,50 a 0,95 en escala 0-100, con 91 slots de clase usando los IDs originales de COCO. Se verificó que los parámetros BF16 nativos y exportados producen cajas, puntuaciones y etiquetas idénticas en orden post-NMS sobre tres imágenes de evaluación por semilla, aunque esta prueba no repite la evaluación completa original.

## Capacidades

- Detección de objetos en imágenes: salida de cajas delimitadoras, puntuaciones de confianza y etiquetas de clase sobre 91 categorías de COCO.
- Representación visual auto-supervisada subyacente (V-JEPA 2.1) reutilizable como backbone para otras tareas densas tras adaptación.
- Adaptación paramétricamente eficiente mediante LoRA, lo que permite entrenar con recursos reducidos respecto al ajuste completo.
- Reproducibilidad entre semillas: tres checkpoints con variación de AP inferior a 0,07 puntos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo thinking, visión generativa, audio o vídeo generativo.

## Casos de uso

- Evaluación de baselines de detección: usar los tres checkpoints para medir la varianza entre semillas de una adaptación LoRA sobre V-JEPA 2.1 y comparar con otros backbones en el mismo protocolo (COCO 2017 val, bbox AP).
- Investigación en adaptación eficiente: estudiar cómo un backbone de predicción latente se transfiere a detección con solo 80 pares LoRA por semilla, midiendo la contribución de cada bloque de atención.
- Reproducción de resultados: cargar cada semilla sobre los pesos base oficiales y replicar el AP reportado con la guía de evaluación del repositorio.
- Punto de partida para fine-tuning en dominios específicos: reutilizar los pesos LoRA como inicialización y adaptar las cabezas de detección a un dataset propio con categorías distintas.
- Análisis de robustez de detectores: comparar predicciones entre semillas sobre el mismo conjunto de imágenes para cuantificar la estabilidad de cajas y puntuaciones post-NMS.
- Docencia y experimentación: ejemplo completo de pipeline de detección con backbone ViT-g/16, LoRA y cabezas Faster R-CNN, con configuración de arquitectura incluida en `task_config.json`.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| COCO 2017 val bbox AP (media 3 semillas) | 46,8154 ± 0,0351 | Media y desviación típica muestral |
| Semilla 0 | 46,81127 | SHA-256 `f8959e66...` |
| Semilla 1 | 46,78253 | SHA-256 `fc917f6f...` |
| Semilla 2 | 46,85235 | SHA-256 `7e5788a3...` |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K no aplican; no hay comparación numérica con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone ViT-g/16 completo, que no se incluye en el repositorio.
- GPU recomendadas: no disponible; por el tamaño del backbone ViT-g/16 se requiere probablemente una GPU de datacenter (A100, H100) o una consumer de gama alta con suficiente VRAM, pero no se confirma en la documentación.
- ¿Cabe en consumer GPU?: no disponible.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` sobre la arquitectura definida en `task_config.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (V-JEPA 2.1 ViT-g/16 + LoRA) | no disponible (solo LoRA + cabezas) | imagen 800 px lado corto, 1333 px lado largo | Detección COCO 2017 | MIT (parámetros propios) | Hugging Face |
| V-JEPA 2.1 base (Meta) | no disponible en la información | no disponible | Representación visual auto-supervisada | Términos propios de Meta | GitHub facebookresearch/vjepa2 |
| Otros detectores COCO (p. ej. Faster R-CNN, DETR) | no disponible en la información | no disponible | Detección COCO | variable | variable |

La comparación numérica con alternativas no está disponible en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- No es un detector autónomo: requiere cargar los pesos base oficiales de V-JEPA 2.1 por separado; los ficheros son state dictionaries personalizados, no adaptadores PEFT estándar.
- La licencia MIT cubre solo los parámetros y documentación del equipo; el encoder base, el software y los datos de COCO tienen sus propios términos.
- Entrenado exclusivamente sobre COCO 2017 con 91 slots de clase; el rendimiento en dominios o categorías fuera de COCO no está evaluado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y cajas imprecisas en objetos pequeños u ocluidos, no cuantificado en la información disponible.
- La verificación BF16 nativo vs exportado se hizo sobre tres imágenes por semilla, no sobre la evaluación completa; no garantiza equivalencia global.
- Sin soporte de texto, idiomas, tool calling ni agentes; no debe presentarse como modelo de lenguaje.
- No se documentan sesgos demográficos ni geográficos del detector en la información proporcionada.
- Uso comercial: permitido por MIT para los parámetros propios, sujeto a los términos del backbone base y de COCO.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-lora
- Repositorio base V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
- Guía de evaluación: https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/CVPR_ADAPTATION.md
- Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Colección de papers: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
- Ficheros de pesos: `weights/seed-0.safetensors`, `weights/seed-1.safetensors`, `weights/seed-2.safetensors`
- Configuración de arquitectura: `task_config.json`
- Aviso legal y créditos: `NOTICE`
