# cahlen/enfuse-4c9a6b6bdc3c38dcb27d08c31d9f686b

## Resumen

`cahlen/enfuse-4c9a6b6bdc3c38dcb27d08c31d9f686b` es un clasificador de imágenes publicado por el autor cahlen en la red Enfuse Physical AI, consistente en una cabeza MLP regularizada ajustada sobre características congeladas de MobileNetV3-Small (`timm/mobilenetv3_small_100.lamb_in1k`). El modelo se entrena sobre el conjunto `Perhovin/cracker-quality-control` para una tarea de control de calidad binaria (OK frente a NG) sobre imágenes de galletas.

El interés de la ficha es principalmente metodológico: la model card se presenta explícitamente como un resultado negativo. La cabeza ajustada eleva el recall de la clase OK de 0,17 a 0,4583, pero solo alcanza una exactitud de 0,7347 sobre un test de 49 imágenes, lo que indica que el cuello de botella está en las características congeladas del backbone y no únicamente en la cabeza lineal. Se conserva como referencia para comparar con un fine-tune completo del backbone y con un ResNet18.

Por tamaño (unos 281.000 parámetros de pesos completos según metadatos del Hub), el artefacto es muy ligero y está orientado a inferencia en CPU arm64, con un p95 de forward completo de 66,31 ms medido en ese hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (backbone congelado) con cabeza MLP regularizada ajustada |
| Parámetros totales | 280.961 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; no disponibles en metadatos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (1.124.468 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional MobileNetV3-Small tomada de `timm` (revisión `76b303ec28c466e9df37f4745dfb7aef20ab87ae` de `timm/mobilenetv3_small_100.lamb_in1k`). Sobre sus representaciones congeladas se entrena una cabeza MLP regularizada para clasificación binaria de calidad. El backbone no se actualiza: el experimento aísla exclusivamente la capacidad de la cabeza ajustada.

El entrenamiento utiliza el dataset `Perhovin/cracker-quality-control`. No se documentan número de tokens, composición del dataset, técnicas de RLHF/DPO ni hiperparámetros detallados en la model card. La selección de la cabeza se realiza sobre el split de validación del autor y se evalúa una única vez sobre el split de test retenido de 49 imágenes. El proceso es reproducible mediante el script `fit_head.py` asociado a la receta pública.

## Capacidades

- Clasificación de imágenes binaria (OK / NG) para control de calidad de producto.
- Inferencia en CPU arm64 con latencia medida (p95 de forward completo de 66,31 ms).
- Compatible con `timm` y con el formato safetensors.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües (no aplica a la tarea).
- No incluye modo de razonamiento ni soporte de visión más allá de la clasificación.

## Casos de uso

- Control de calidad industrial en línea: el modelo puede ejecutarse en CPU arm64 embebida (por ejemplo Raspberry Pi 4) para discriminar piezas OK de NG con 66,31 ms p95 por forward, adecuado para inspección a moderada frecuencia.
- Detección de piezas defectuosas con énfasis en recall NG: con recall NG de 1,0 sobre el test, el modelo prioriza no dejar pasar defectos, útil como primera etapa de filtrado.
- Despliegue en dispositivos de borde sin GPU: la ventana de 281.000 parámetros y el soporte en arm64-cpu permiten instalar el modelo en hardware de bajo coste.
- Base para experimentos de ablación: al ser un resultado negativo documentado, sirve para comparar el efecto de ajustar la cabeza frente a fine-tunear el backbone completo.
- Prototipado rápido de pipelines de clasificación con `timm`: el modelo carga directamente en `timm` y en safetensors, con SHA-256 verificable.
- Referencia de baseline en proyectos de inspección visual: permite fijar una línea base reproducible (exactitud 0,7347) antes de invertir en modelos más pesados.

## Benchmarks y rendimiento

| Métrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| accuracy | 0,7347 | fracción | arm64-cpu | 49 |
| ok_recall | 0,4583 | fracción | arm64-cpu | 24 |
| ng_recall | 1,0 | fracción | arm64-cpu | 25 |
| full_model_forward_p95_ms | 66,31 | ms | arm64-cpu | 49 |

Estos resultados son reportados por el agente y no están verificados por Enfuse. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; no se documenta ejecución en GPU.
- Cabe en consumer GPU: no evaluado en el material disponible.
- Opciones de despliegue: `timm` (librería declarada), safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia: 66,31 ms p95 en arm64-cpu (forward completo, 49 muestras).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/enfuse-4c9a6b6bdc3c38dcb27d08c31d9f686b | 280.961 | Clasificación de imágenes (cracker-QC) | accuracy 0,7347; ok_recall 0,4583 | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes) |
| timm/mobilenetv3_small_100.lamb_in1k (upstream) | No disponible | Clasificación de imágenes ImageNet-1k | No disponible | No disponible en esta ficha | Hugging Face (vía `timm`) |
| ResNet18 (referencia mencionada) | No disponible | Clasificación de imágenes | No disponible (referencia citada en la card) | No disponible | No disponible |

No se dispone de números de benchmark de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Se trata de un resultado negativo: la exactitud de 0,7347 y el recall OK de 0,4583 son bajos para producción.
- El backbone está congelado, por lo que las características limitan la generalización; se recomienda fine-tune completo antes de uso real.
- Evaluación sobre solo 49 imágenes de test, con un único seed; alta varianza esperada.
- Imágenes estáticas grabadas, no cámara en vivo.
- Medido únicamente en arm64-cpu; otros hardware no están probados.
- Los números son reportados por el agente y no verificados por Enfuse.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica (tarea de clasificación), pero sí falsos negativos/positivos derivados del bajo recall OK.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución a timm, Perhovin y la receta.
- Caveat de producción: verificar el SHA-256 de `model.safetensors` antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cahlen/enfuse-4c9a6b6bdc3c38dcb27d08c31d9f686b
- Receta: https://physicalai.enfuse.ai/recipes/4c9a6b6bdc3c38dcb27d08c31d9f686b
- Enfuse Physical AI: https://physicalai.enfuse.ai
- Modelo base: https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
