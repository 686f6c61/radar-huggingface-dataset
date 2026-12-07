# DeepLearnPhysics/panda-v2-semseg.pilarnet-m

## Resumen

panda-v2-semseg.pilarnet-m es un modelo de segmentación semántica por punto (point cloud) desarrollado por DeepLearnPhysics para física de partículas. Se construye sobre el encoder `panda-v2.pilarnet-m`, preentrenado en el conjunto PILArNet-M, al que se añade una cabeza MLP de segmentación (`DefaultSegmentorV2`) y se adapta mediante LoRA de rango 16, con ajuste fino sobre 1 millón de eventos etiquetados del mismo dataset. Los pesos publicados corresponden al mejor checkpoint de validación del run `panda-v2-lar-semseg-mlp-lora-n1m`, evaluado en el split de test del artículo asociado.

El modelo resuelve la asignación de una clase semántica a cada punto de una nube de puntos procedente de detectores de partículas (típicamente tiempo de proyección en detectores de argón líquido). Con 55.982.744 parámetros totales (alrededor de 56 M), es un modelo compacto orientado a inferencia eficiente en entornos científicos, no a generación de lenguaje.

Su relevancia radica en formar parte de la línea "Panda Diplomacy" de modelos fundacionales de representación a nivel de sensor para física de altas energías y nuclear, publicada en el preprint arXiv 2609.00611. La librería de referencia es `pimm` (particle-imaging-models), lo que condiciona su formato de uso y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder `panda-v2.pilarnet-m` (point cloud) con cabeza MLP de segmentación (`DefaultSegmentorV2`) y adaptadores LoRA de rango 16 |
| Parametros totales | 55.982.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo por punto, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Dataset de entrenamiento | DeepLearnPhysics/PILArNet-M |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es una red de segmentación sobre nubes de puntos. El backbone es el encoder `panda-v2.pilarnet-m`, preentrenado sobre PILArNet-M, al que se le acopla una cabeza MLP que produce puntuaciones de clase por cada punto de la nube. La adaptación se realizó con LoRA de rango 16 sobre el encoder y ajuste fino conjunto con la cabeza sobre 1 millón de eventos etiquetados de PILArNet-M. El checkpoint publicado es el mejor en validación del run `panda-v2-lar-semseg-mlp-lora-n1m`, y es el que se reporta en el split de test del artículo.

No se detalla en la información disponible la composición exacta del dataset, el número de tokens (no aplica, al no ser un modelo de lenguaje) ni si hubo etapas de RLHF o DPO (no aplicables). Sí se menciona que el modelo usa FlashAttention por defecto y que, en GPUs sin soporte, debe pasarse `attention_backend="torch"` a `pimm.from_pretrained`. Los transformadores de evaluación de referencia están en `configs/panda/v2/pilarnet-m/semseg-panda-v2m1-0a-lora.py` del repositorio `particle-imaging-models`.

## Capacidades

- Segmentación semántica por punto: asigna una clase a cada punto de una nube de puntos de un evento de detector.
- Inferencia sobre lotes de eventos (`model(batch)` devuelve puntuaciones por punto).
- Adaptación LoRA: los pesos incluyen adaptadores de rango 16, lo que permite reutilizar el encoder preentrenado con bajo coste de ajuste.
- Compatibilidad con FlashAttention y con backend `torch` alternativo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües.
- No se documentan capacidades de visión genérica, audio ni modo thinking.

## Casos de uso

- Segmentación de eventos en detectores de argón líquido: el modelo clasifica cada punto del evento (por ejemplo, trazas de partículas frente a ruido o categorías de interacción), lo que permite reconstruir la topología del evento en pipelines de análisis de física de altas energías.
- Etiquetado automático de grandes volúmenes de datos experimentales: con 56 M de parámetros y 0,2 GB de pesos, se puede ejecutar sobre lotes de eventos en GPUs de consumo para preetiquetar datos y reducir la carga de anotación manual.
- Aceleración de la reconstrucción en línea: al ser un modelo compacto, es viable integrarlo en flujos de adquisición o filtrado de trigger, descartando o priorizando eventos según su contenido semántico.
- Base para ajuste fino con LoRA en nuevos detectores o dominios: al estar entrenado con adaptadores de rango 16, sirve como punto de partida para reentrenar la cabeza y los adaptadores con datos de otro experimento, manteniendo congelado el encoder.
- Comparación de metodologías de segmentación: los pesos corresponden al checkpoint evaluado en el test del artículo, por lo que son adecuados para reproducir resultados y comparar con otras arquitecturas de segmentación sobre PILArNet-M.
- Docencia y prototipado en física computacional: el tamaño reducido y la API de `pimm` permiten montar un ejemplo funcional de segmentación de nubes de puntos en pocas líneas, útil para cursos y pruebas de concepto.
- Validación cruzada de etiquetas: usar las predicciones como segunda opinión frente a etiquetas existentes para detectar eventos mal anotados en el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que estos pesos son los evaluados en el split de test del artículo arXiv 2609.00611, pero no reproduce las métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55.982.744 parámetros en safetensors y un repo de 0,2 GB, la inferencia en precisión nativa requiere del orden de unos pocos GB de VRAM, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible. La model card menciona que en GPUs sin FlashAttention debe usarse `attention_backend="torch"`, lo que implica soporte tanto para GPUs con FlashAttention como sin ella.
- GPU de consumo: por tamaño (56 M de parámetros, 0,2 GB de pesos) es plausible que quepa en GPUs de consumo, pero no se confirma en la información disponible.
- Opciones de despliegue: la vía documentada es la librería `pimm` (`pimm.from_pretrained(..., device="cuda")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación semántica por punto en física de partículas ni sus métricas, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo específico de dominio: entrenado sobre PILArNet-M y pensado para nubes de puntos de detectores de partículas; no es transferible sin ajuste a otros dominios de visión 3D.
- Licencia no disponible: no se indica la licencia en la información proporcionada, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar el repositorio antes de usarlo en producción.
- Dependencia de la librería `pimm`: el uso requiere esta librería y los transformadores de evaluación concretos del repositorio `particle-imaging-models`; no hay pipeline estándar de Hugging Face (`pipeline: no disponible`).
- Requisito de backend de atención: en GPUs sin FlashAttention hay que pasar `attention_backend="torch"`, lo que puede afectar al rendimiento.
- Riesgo de sesgo y alucinación: no se documentan sesgos ni tasas de error; al ser un modelo discriminativo por punto, el riesgo relevante es la clasificación errónea de puntos, no la generación de contenido inventado.
- Sin métricas publicadas en la información disponible: no se pueden anticipar precisiones, recall ni robustez frente a ruido del detector sin consultar el artículo.
- Idiomas: no aplica; no es un modelo de lenguaje.
- Advertencia de reproducibilidad: los pesos corresponden a un checkpoint concreto de un run concreto; cambios en los transformadores de evaluación pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-semseg.pilarnet-m
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Repositorio de la librería: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
