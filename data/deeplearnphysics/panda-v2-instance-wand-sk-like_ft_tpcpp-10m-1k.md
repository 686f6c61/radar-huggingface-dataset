# DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_tpcpp-10m-1k

## Resumen

panda-v2-instance.wand-sk-like_ft_tpcpp-10m-1k es un modelo de segmentación de instancias para física de partículas desarrollado por DeepLearnPhysics. Se construye sobre el detector Panda V2 (`panda-detector-v2m1`) y utiliza como codificador el modelo `panda-v2.wand-sk-like`, preentrenado sobre el conjunto WAND SK-like. El modelo está adaptado mediante LoRA de rango 16 y afinado junto con la cabeza de segmentación sobre 1.000 eventos etiquetados del dataset TPCpp-10M.

El modelo resuelve el problema de la segmentación de instancias sobre nubes de puntos generadas por detectores de proyección temporal (TPC), un paso clave en la reconstrucción de eventos en experimentos de física de altas energías y nuclear. Los pesos publicados corresponden al mejor checkpoint de validación del run `panda-v2-sphenix-n1000-from-wand`, evaluado sobre el split de test del artículo asociado.

Con aproximadamente 59,8 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a investigación, no a despliegue conversacional. Su relevancia radica en la transferencia de representaciones aprendidas a nivel de sensor entre dominios de física (de WAND SK-like a TPCpp-10M) con un ajuste eficiente mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector Panda V2 (`panda-detector-v2m1`) con codificador `panda-v2.wand-sk-like` y cabeza de segmentación de instancias |
| Parametros totales | 59.836.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Tamano del repositorio | 0,2 GB |
| Adaptacion | LoRA de rango 16 sobre el codificador, cabeza afinada completa |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Panda V2 para segmentación de instancias sobre nubes de puntos. El codificador `panda-v2.wand-sk-like` fue preentrenado sobre el dataset WAND SK-like, que aporta representaciones a nivel de sensor. Sobre ese codificador se aplica una adaptación LoRA de rango 16 y se afina conjuntamente con la cabeza de segmentación sobre 1.000 eventos etiquetados del dataset TPCpp-10M.

El proceso de entrenamiento corresponde al run `panda-v2-sphenix-n1000-from-wand`, del que se publica el mejor checkpoint de validación. El modelo forma parte del trabajo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611), que aborda el aprendizaje de representaciones a nivel de sensor y su transferencia entre dominios de física de altas energías y nuclear. No se dispone de detalles adicionales sobre composición exacta del dataset, número de tokens o uso de RLHF/DPO, al no ser aplicables a este tipo de modelo.

## Capacidades

- Segmentación de instancias sobre nubes de puntos de detectores TPC: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Inferencia sobre lotes de eventos mediante la API de `pimm` (`pimm.from_pretrained` y llamada directa al modelo).
- Transferencia de representaciones desde el dominio WAND SK-like al dominio TPCpp-10M gracias al preentrenamiento del codificador y la adaptación LoRA.
- Compatibilidad con distintos backends de atención: FlashAttention por defecto, o `attention_backend="torch"` en GPUs sin FlashAttention.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión natural, tool calling ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción de eventos en experimentos TPC: el modelo segmenta las trazas de partículas en nubes de puntos de un detector de proyección temporal, asignando identificadores de instancia por punto, lo que facilita la separación de trayectorias superpuestas.
- Transferencia entre experimentos: al estar preentrenado en WAND SK-like y afinado en TPCpp-10M, sirve como punto de partida para adaptar la segmentación a nuevos detectores con pocos eventos etiquetados (1.000 en este caso).
- Análisis offline de datos de física: integrado en pipelines de `pimm`, permite procesar lotes de eventos y obtener instancias con clase y confianza para su uso en análisis posteriores.
- Evaluación comparativa de métodos de segmentación: los pesos corresponden al checkpoint evaluado en el split de test del artículo, por lo que sirven como referencia reproducible para comparar con otras aproximaciones.
- Prototipado en investigación: su tamaño compacto (0,2 GB, ~60 M de parámetros) permite iterar rápidamente en GPUs de investigación sin infraestructura pesada.
- Estudio de aprendizaje de representaciones a nivel de sensor: útil para investigar cómo se transfieren las representaciones entre dominios de física de altas energías y nuclear, tal como plantea el artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~60 M de parámetros y pesos safetensors, la huella es reducida (del orden de cientos de MB en precisión nativa, sin contar activaciones).
- GPU recomendadas: se menciona el uso de CUDA y FlashAttention; en GPUs sin FlashAttention debe pasarse `attention_backend="torch"`.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, aunque no se aportan cifras oficiales de VRAM.
- Opciones de despliegue: librería `pimm` (con `pimm.from_pretrained`); no se documentan otras opciones como vLLM, llama.cpp u Ollama, no aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de instancias sobre nubes de puntos en física de partículas) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Modelo especializado en física de partículas: no es un modelo de lenguaje ni de propósito general; sus capacidades se limitan a la segmentación de instancias sobre nubes de puntos.
- Afinado sobre solo 1.000 eventos etiquetados de TPCpp-10M: el rendimiento puede degradarse fuera de la distribución de ese conjunto.
- Requiere seguir las transformaciones de evaluación del fichero `configs/panda/v2/tpcpp-10m/instance-panda-v2m1-1a-transfer-lora.py` de `pimm`; un preprocesado distinto puede invalidar los resultados.
- Dependencia de FlashAttention para el backend por defecto; en GPUs sin soporte hay que cambiar de backend, lo que puede afectar al rendimiento.
- Sin datos publicados de sesgos, alucinación o cobertura idiomática, al no ser aplicables a este tipo de modelo.
- Repositorio con pocas descargas (55) y ningún like: ecosistema de validación limitado por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_tpcpp-10m-1k
- Codificador base: https://huggingface.co/DeepLearnPhysics/panda-v2.wand-sk-like
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv:2609.00611): https://arxiv.org/abs/2609.00611
- Dataset WAND SK-like: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
- Dataset TPCpp-10M: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
