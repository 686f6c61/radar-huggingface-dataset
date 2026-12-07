# DeepLearnPhysics/panda-v2-instance.next-aiss_ft_pilarnet-m-1k

## Resumen

`panda-v2-instance.next-aiss_ft_pilarnet-m-1k` es un modelo de segmentación de instancias para nubes de puntos tridimensionales procedentes de detectores de física de partículas, en concreto del detector Panda V2. Lo desarrolla el grupo DeepLearnPhysics y se distribuye a través de Hugging Face con la librería `pimm` (particle-imaging-models). No es un modelo de lenguaje: es un modelo de visión 3D orientado a reconstruir trazas y vértices de eventos en detectores de centelleo líquido, un problema central en experimentos de física de neutrinos y búsqueda de materia oscura.

El modelo parte del codificador `panda-v2.next-aiss`, preentrenado sobre el conjunto NEXT-AISS, y se adapta mediante LoRA de rango 16 junto con la cabeza de segmentación, afinado sobre 1.000 eventos etiquetados de PILArNet-M. Los pesos publicados corresponden al mejor checkpoint de validación del entrenamiento `panda-v2-lar-n1000-from-next`, evaluado sobre el split de test del artículo asociado. El total de parámetros es de 60.427.164 (unos 60,4 millones), con un repositorio de solo 0,2 GB en formato safetensors.

La relevancia del modelo radica en que traslada técnicas de representación a nivel de sensor entre física de altas energías y física nuclear, tal y como describe el artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv 2609.00611). Es una pieza de infraestructura para pipelines de reconstrucción de eventos, no una herramienta de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para nubes de puntos 3D (codificador Panda V2 con adaptadores LoRA y cabeza de segmentación de instancias); detalles internos no disponibles |
| Parametros totales | 60.427.164 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria de inferencia | pimm |
| Tamano del repositorio | 0,2 GB |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo es una red de segmentación de instancias sobre nubes de puntos, construida sobre el codificador `panda-v2.next-aiss`. El codificador se preentrenó sobre el conjunto NEXT-AISS, un corpus de eventos de detectores de centelleo, y posteriormente se adaptó al dominio de PILArNet-M mediante LoRA de rango 16. En la fase de afinado se entrenaron conjuntamente los adaptadores LoRA y la cabeza de segmentación sobre 1.000 eventos etiquetados, manteniendo congelados el resto de pesos del codificador. El checkpoint publicado es el de mejor validación de la ejecución `panda-v2-lar-n1000-from-next`.

No se dispone de información sobre el número total de tokens o eventos vistos durante el preentrenamiento, la composición exacta del dataset NEXT-AISS, ni sobre si se aplicaron técnicas de RLHF, DPO u otras variantes de alineación (no aplicables en este dominio). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal; el único detalle técnico explícito es el uso de FlashAttention como backend por defecto y la posibilidad de conmutar a atención estándar de PyTorch.

## Capacidades

- Segmentación de instancias en nubes de puntos 3D: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Reconstrucción de trazas y vértices en eventos de detectores de centelleo líquido (tipo Panda V2).
- Transferencia de representación entre dominios de física: el codificador preentrenado en NEXT-AISS se adapta a PILArNet-M con un ajuste fino ligero (LoRA rango 16).
- Inferencia sobre lotes de eventos (`model(batch)`) con salida estructurada por punto.
- No soporta tool calling, function calling, razonamiento multi-step ni capacidades de agente: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reconstrucción de eventos en experimentos de neutrinos: el modelo recibe la nube de puntos de un evento y devuelve instancias por punto, lo que permite separar trazas individuales en detectores de centelleo líquido con geometría tipo Panda V2.
- Análisis de datos de PILArNet-M: al estar afinado sobre 1.000 eventos de este conjunto, es adecuado para tareas de segmentación en ese dominio concreto y como punto de partida para ajustes posteriores.
- Transferencia a nuevos detectores: el esquema de preentrenamiento en NEXT-AISS más LoRA permite reajustar el modelo a otros conjuntos con pocos eventos etiquetados, reduciendo el coste de anotación.
- Prototipado rápido en investigación: con 60 millones de parámetros y 0,2 GB de pesos, se puede cargar en una GPU de consumo para iterar sobre pipelines de reconstrucción sin infraestructura dedicada.
- Generación de etiquetas pseudo-reales para aumentar datasets: las salidas de instancia y confianza permiten filtrar por umbral y producir candidatos para revisión humana.
- Comparación de estrategias de representación: sirve como línea base para evaluar codificadores preentrenados frente a entrenamiento desde cero en tareas de segmentación de nubes de puntos.
- Integración en pipelines de análisis offline: la API de `pimm` permite encadenar el modelo con transformaciones de evaluación definidas en `configs/panda/v2/pilarnet-m/instance-panda-v2m1-1a-transfer-lora.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que los pesos corresponden al mejor checkpoint de validación del run `panda-v2-lar-n1000-from-next` y que fueron evaluados sobre el split de test del artículo, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 60,4 millones de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 0,24 GB; en float16, unos 0,12 GB. El consumo real depende del tamaño del lote de puntos y de las activaciones intermedias, no cuantificadas en la información disponible.
- GPU recomendadas: cualquier GPU con soporte de FlashAttention (por ejemplo, A100, H100, RTX 4090, RTX 3090). En GPUs sin FlashAttention debe pasarse `attention_backend="torch"` a `pimm.from_pretrained`.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el factor limitante es la memoria para lotes grandes de puntos.
- Opciones de despliegue: la librería `pimm` con `pimm.from_pretrained(..., device="cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación de instancias en nubes de puntos para física de partículas) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado para eventos de detectores de centelleo tipo Panda V2 y PILArNet-M; su rendimiento fuera de ese dominio no está caracterizado.
- Afinado sobre solo 1.000 eventos etiquetados, lo que puede limitar la generalización a configuraciones de detector o condiciones de ruido distintas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos, pero al ser un modelo de física de partículas el concepto de sesgo social no aplica; sí puede haber sesgos de selección en los datos de entrenamiento (NEXT-AISS, PILArNet-M) que afecten a la cobertura de topologías de eventos.
- Riesgo de falsos positivos y negativos en la asignación de instancias; conviene aplicar umbrales de confianza y validación humana en producción.
- Requiere FlashAttention para el backend por defecto; en GPUs sin soporte hay que cambiar el backend, con posible impacto en velocidad.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- Dependencia de la librería `pimm` y de las transformaciones de evaluación específicas del repositorio para preparar las entradas correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.next-aiss_ft_pilarnet-m-1k
- Codificador base: https://huggingface.co/DeepLearnPhysics/panda-v2.next-aiss
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
- Dataset NEXT-AISS: https://huggingface.co/datasets/DeepLearnPhysics/next-aiss
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
