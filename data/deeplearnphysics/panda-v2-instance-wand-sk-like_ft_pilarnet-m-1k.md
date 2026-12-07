# DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_pilarnet-m-1k

## Resumen

panda-v2-instance.wand-sk-like_ft_pilarnet-m-1k es un modelo de segmentación de instancias para física de partículas desarrollado por DeepLearnPhysics. Se trata de un modelo de visión sobre nubes de puntos (point clouds) que procesa eventos del detector Panda V2 (denominado `panda-detector-v2m1` en el ecosistema del autor) y produce, para cada punto del evento, un identificador de instancia, una clase y una confianza. El problema que resuelve es la separación de trazas y depósitos de energía superpuestos en eventos de alta multiplicidad, una tarea central en la reconstrucción de sucesos en experimentos de física de altas energías.

El modelo parte del encoder `panda-v2.wand-sk-like`, preentrenado sobre el conjunto WAND SK-like, y se adapta mediante LoRA de rango 16, tras lo cual se afina junto con la cabeza de segmentación sobre 1.000 eventos etiquetados de PILArNet-M. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-lar-n1000-from-wand`, evaluado sobre el split de test del artículo asociado. El repositorio ocupa 0,2 GB y contiene 60.427.164 parámetros en formato safetensors.

La relevancia actual del modelo radica en su enfoque de aprendizaje de representaciones a nivel de sensor ("sensor-level representation learning") aplicado transversalmente a física de altas energías y física nuclear, y en su publicación como pesos abiertos listos para inferencia mediante la librería `pimm` del propio autor. No obstante, la información pública disponible es escasa: no se detallan licencia, idiomas, ni resultados numéricos de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de instancias sobre nubes de puntos; encoder `panda-v2.wand-sk-like` con adaptación LoRA de rango 16 y cabeza de segmentación) |
| Parametros totales | 60.427.164 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada en forma de nubes de puntos por evento; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; datos de física de partículas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `pimm`) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un segmentador de instancias sobre nubes de puntos construido sobre el encoder `panda-v2.wand-sk-like`, preentrenado en el conjunto WAND SK-like. Sobre ese encoder se aplica una adaptación LoRA de rango 16, y posteriormente se afina el conjunto encoder adaptado más la cabeza de segmentación sobre 1.000 eventos etiquetados de PILArNet-M. El resultado es un modelo que, dado un evento del detector Panda V2, devuelve identificadores de instancia por punto, clases y confianzas mediante el método `postprocess`.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset más allá de las dos fuentes citadas (WAND SK-like y PILArNet-M), ni si se emplearon técnicas de RLHF/DPO (poco probables en este dominio). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. Sí se menciona que la inferencia puede ejecutarse con backend de atención FlashAttention o, en GPUs sin soporte, con `attention_backend="torch"`.

## Capacidades

- Segmentación de instancias sobre nubes de puntos de eventos del detector Panda V2: asignación de un identificador de instancia por punto.
- Clasificación por punto, con etiquetas de clase y puntuaciones de confianza.
- Transferencia de representaciones desde un dominio de preentrenamiento (WAND SK-like) a un dominio de destino (PILArNet-M) mediante LoRA de rango 16.
- Inferencia en GPU con backend FlashAttention o backend `torch` alternativo.
- Integración con la librería `pimm` para carga del modelo, ejecución y postprocesado.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo, visión natural, audio ni modo de razonamiento.

## Casos de uso

- Reconstrucción de eventos en experimentos de física de partículas: el modelo separa trazas y depósitos superpuestos en eventos del detector Panda V2, proporcionando identificadores de instancia por punto que alimentan etapas posteriores de reconstrucción y análisis.
- Etiquetado automático de datos experimentales: dado un flujo de eventos sin etiquetar, el modelo genera instancias y clases con confianza, lo que permite preetiquetar grandes volúmenes para revisión humana.
- Transferencia a nuevos detectores o configuraciones: el esquema de preentrenamiento más LoRA permite adaptar el encoder a nuevos conjuntos de datos con un coste de ajuste reducido, como demuestra el ajuste sobre 1.000 eventos de PILArNet-M.
- Control de calidad y monitorización de detectores: la comparación entre instancias predichas y la geometría esperada del detector puede señalar eventos anómalos o mal calibrados.
- Investigación en aprendizaje de representaciones a nivel de sensor: el modelo sirve como base para estudiar la transferencia entre física de altas energías y física nuclear, según el enfoque del artículo asociado.
- Prototipado rápido en análisis de nubes de puntos científicos: la carga directa con `pimm.from_pretrained` y el postprocesado integrado permiten incorporar el modelo en cuadernos de análisis sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,4 millones de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 0,24 GB, y en 16 bits alrededor de 0,12 GB, a lo que hay que sumar memoria para activaciones y nubes de puntos del evento.
- GPU recomendadas: no especificadas; el modelo soporta FlashAttention, lo que sugiere GPUs modernas compatibles (familias Ampere o posteriores, como A100, H100 o RTX 4090). En GPUs sin FlashAttention debe usarse `attention_backend="torch"`.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (el repositorio ocupa 0,2 GB), aunque el consumo real depende del tamaño de los eventos y del backend de atención.
- Opciones de despliegue: librería `pimm` (carga con `pimm.from_pretrained`, ejecución con `model(batch)` y `model.postprocess(output)`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de instancias sobre nubes de puntos en física de partículas) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribución.
- El modelo está especializado en eventos del detector Panda V2 y en los dominios de WAND SK-like y PILArNet-M; su generalización a otros detectores o distribuciones de datos no está documentada.
- El ajuste se realizó sobre solo 1.000 eventos etiquetados, lo que puede limitar la robustez frente a configuraciones poco representadas.
- No se documentan sesgos, tasas de alucinación ni métricas de error en la información disponible; al ser un modelo de segmentación, el riesgo principal es la asignación incorrecta de instancias o clases, no la generación de texto.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje natural.
- En GPUs sin FlashAttention es necesario configurar el backend `torch`, lo que puede afectar al rendimiento.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no puede evaluarse su calidad relativa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.wand-sk-like_ft_pilarnet-m-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.wand-sk-like
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo asociado (arXiv): https://arxiv.org/abs/2609.00611
- Dataset WAND SK-like: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
