# florent-bonnin/dummy-model

## Resumen

`florent-bonnin/dummy-model` es un modelo publicado en Hugging Face por el usuario florent-bonnin con la etiqueta de arquitectura CamemBERT y pipeline `fill-mask`. Por el nombre y el contenido de la model card (generada automaticamente y sin rellenar), se trata de un artefacto de prueba o dummy, no de un modelo entrenado con fines de produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refuerza esa interpretacion.

El dato tecnico mas fiable disponible es el recuento real de parametros en safetensors: 110.655.493, cifra compatible con la variante base de CamemBERT (RoBERTa adaptado al frances), que ronda los 110 millones de parametros. La libreria declarada es `transformers` y el formato de pesos es safetensors, con un tamano de repositorio de 0,4 GB.

La relevancia practica es escasa: no hay model card completada, no se declaran idiomas, licencia ni datos de entrenamiento, y no se han publicado resultados de evaluacion. Se documenta aqui como ficha de referencia para quien encuentre el repositorio y necesite saber que contiene y que no puede asumirse de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CamemBERT (transformer encoder tipo RoBERTa adaptado a frances; inferido de la etiqueta `camembert`) |
| Parametros totales | 110.655.493 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CamemBERT base suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (solo se declara safetensors en el repo) |
| Idiomas soportados | no disponible (la arquitectura CamemBERT esta orientada al frances, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Libreria | transformers |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta `camembert` y el pipeline `fill-mask`. CamemBERT es una familia de modelos encoder basados en RoBERTa entrenados sobre el corpus OSCAR en frances; el recuento de 110,6 millones de parametros encaja con la variante base. Al tratarse de un modelo de tipo masked language modeling, su objetivo es predecir tokens enmascarados, no generar texto autoregresivamente.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La model card es la plantilla automatica de Hugging Face con todos los campos marcados como `[More Information Needed]`. No debe asumirse que el modelo haya sido entrenado desde cero: es plausible que sea una copia o un checkpoint de prueba de CamemBERT, pero no se confirma.

## Capacidades

- Relleno de mascaras (fill-mask): predice el token adecuado en una posicion enmascarada de una frase.
- Representaciones contextuales de tokens, utiles como encoder para tareas downstream (clasificacion, NER, similitud) si se anade una cabeza de tarea.
- Capacidad multilingue: no declarada; por la arquitectura cabria esperar frances, pero no se confirma.
- Tool calling / function calling: no soportado (no es un modelo instructivo ni generativo).
- Razonamiento multi-paso y agentes: no soportado.
- Generacion de texto libre: no soportada de forma nativa (es un encoder, no un decoder).
- Vision, audio, thinking mode: no soportado.

## Casos de uso

- Pruebas de integracion de pipelines de `transformers`: sirve para validar que un entorno de inferencia carga un modelo `fill-mask` con safetensors y devuelve predicciones, sin coste de descarga elevado (0,4 GB).
- Test de humo en CI/CD: usar el modelo como fixture en tests automatizados que comprueben la compatibilidad de la version de `transformers` o del runtime de inferencia.
- Relleno de huecos en textos franceses (si se confirma la arquitectura CamemBERT): completar palabras enmascaradas en frases para tareas de correccion o sugerencia, siempre que se valide la calidad previamente.
- Extraccion de embeddings para prototipos: obtener representaciones de frases en un pipeline de clasificacion o clustering, sabiendo que es un modelo base sin fine-tuning especifico.
- Docencia y demostraciones: ilustrar el funcionamiento de un encoder tipo RoBERTa y del pipeline `fill-mask` en un cuaderno de ejemplo.
- Benchmark de infraestructura: medir latencia y throughput de un modelo de 110 M de parametros en distintas GPUs o runtimes (ONNX, TorchScript) como linea base.
- No se recomienda su uso en produccion con usuarios finales: no hay garantias de calidad, licencia ni evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M x 4 bytes), mas activaciones y overhead del runtime; en la practica, menos de 2 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,22 GB para pesos; cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `pipeline("fill-mask")`, TorchServe, ONNX Runtime, o conversion a GGUF para llama.cpp (aunque el soporte de fill-mask en llama.cpp es limitado). vLLM y TGI estan orientados a modelos generativos y no son la via natural para un encoder de este tipo.
- Latencia y throughput: no disponibles; para un modelo de este tamano se espera latencia de milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas para este repositorio concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| florent-bonnin/dummy-model | 110,6 M | no disponible | fill-mask | no disponible | Hugging Face |
| CamemBERT base (camembert-base) | ~110 M | 512 tokens | fill-mask / encoder | MIT | Hugging Face |
| RoBERTa base | ~125 M | 512 tokens | fill-mask / encoder | MIT | Hugging Face |
| DistilCamemBERT | ~68 M | 512 tokens | fill-mask / encoder | MIT | Hugging Face |

La comparativa se basa en la arquitectura inferida; no hay datos de rendimiento del modelo evaluado que permitan comparar calidad. Para uso real en frances, `camembert-base` o `distilcamembert` son opciones con licencia clara y documentacion completa.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado.
- Nombre "dummy": sugiere que es un artefacto de prueba; no hay evidencia de que haya sido entrenado o validado.
- Riesgo de alucinacion y sesgos: no evaluable por falta de datos; al ser un encoder de fill-mask, el riesgo se manifiesta como predicciones estereotipadas o incorrectas en las mascaras.
- Limitaciones de idioma: no se declara el idioma; si es CamemBERT, el rendimiento fuera del frances sera bajo.
- Sin garantias de produccion: 0 descargas, 0 likes y ausencia de tests hacen desaconsejable su uso en sistemas reales.
- Fecha de creacion futura (2026-12-10): inconsistente con la fecha actual; conviene verificar la integridad del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florent-bonnin/dummy-model
- Paper de referencia citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- CamemBERT (arquitectura inferida, referencia): https://huggingface.co/almanach/camembert-base
- Documentacion de `transformers` para fill-mask: https://huggingface.co/docs/transformers/tasks/masked_language_modeling
