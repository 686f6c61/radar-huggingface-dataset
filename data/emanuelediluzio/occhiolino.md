# emanuelediluzio/occhiolino

## Resumen

Occhiolino es un conjunto de pesos complementarios para inspección visual few-shot sobre un backbone DINOv3 ViT-S/16 congelado. Lo publica el usuario emanuelediluzio como parte de la aplicación homónima, una herramienta local de inspección que aprende un producto a partir de unas pocas fotos y genera mapas de anomalías a nivel de parche. No incluye los pesos de DINOv3, que provienen de Meta bajo su propia licencia.

El repositorio contiene dos ficheros: `base.pt`, una cabeza genérica de defectos de unos 111 000 parámetros que consume la diferencia entre características de parches (bloques 6, 9 y 12) y el parche bueno más cercano, y `lora.pt`, matrices LoRA de rango 8 sobre las proyecciones query y value de los seis últimos bloques (73 728 parámetros). Ambos se entrenaron con los 12 productos del dataset VisA (CC BY 4.0).

Su relevancia es acotada: es un prototipo de investigación con muy pocos pesos descargados y sin mejoras demostradas del LoRA en un dataset nuevo (VIADUCT). Sirve como referencia reproducible para quien quiera añadir detección de defectos few-shot sobre DINOv3 sin reentrenar el backbone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de detección sobre ViT (DINOv3 ViT-S/16 congelado) más adaptador LoRA |
| Parámetros totales | ~111 000 (`base.pt`) + 73 728 (`lora.pt`); el backbone DINOv3 no se distribuye aquí |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; tamaño de imagen no especificado) |
| Tipos de cuantización | No disponible (tensores PyTorch sin cuantizar) |
| Idiomas soportados | No aplica / no disponible (tarea visual) |
| Licencia | DINOv3 License (derivada de Meta); el código del repo GitHub es MIT |
| Formato de pesos | Tensores PyTorch (`base.pt`, `lora.pt`), cargables con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

La arquitectura es un extractor de características visual congelado (DINOv3 ViT-S/16, preentrenado con LVD-1689M) al que se añaden dos módulos ligeros. La cabeza `base.pt` toma, por cada parche, la diferencia entre sus características de los bloques 6, 9 y 12 y las del parche bueno más cercano, y predice anomalía; se usa cuando hay menos de 5 fotos marcadas como defectuosas. El adaptador `lora.pt` aplica LoRA de rango 8 sobre las proyecciones query y value de los seis últimos bloques del transformer.

Ambos módulos se entrenaron con los 12 productos del dataset VisA (Amazon, licencia CC BY 4.0). No se indica en la información disponible el número de tokens, la composición detallada del dataset más allá de VisA, ni si se emplearon técnicas de ajuste por preferencias (RLHF/DPO), algo poco habitual en una tarea de detección de anomalías. El umbral de decisión se fija únicamente con fotos buenas.

## Capacidades

- Detección de anomalías a nivel de parche sobre imágenes y salida de segmentación (pipeline `image-segmentation`).
- Aprendizaje few-shot: aprende un producto a partir de unas pocas fotos, con menos de 5 ejemplos defectuosos para usar la cabeza genérica.
- Inspección visual de productos industriales (defectos superficiales, roturas, manchas, etc.).
- Adaptación opcional por LoRA al dominio concreto mediante fotos etiquetadas.
- Ejecución local en la aplicación Occhiolino (sin servicio externo).
- No soporta texto, tool calling, agentes ni capacidades multilingües; es un modelo puramente visual.
- Modo de decisión binaria por umbral calibrado con imágenes buenas.

## Casos de uso

- Inspección visual en línea en fábrica: la cabeza `base.pt` permite construir un clasificador de defectos por producto con menos de 5 fotos marcadas como defectuosas, lo que reduce el coste de etiquetado inicial. La salida por parche señala las zonas afectadas.
- Control de calidad en lotes pequeños o personalizados: al ejecutarse localmente y aprender de pocas fotos, es viable para talleres donde cada referencia cambia con frecuencia y no compensa entrenar un detector supervisado específico.
- Prototipado de pipelines de visión industrial: sirve como punto de partida reproducible para evaluar DINOv3 como extractor congelado en tareas de anomalía antes de invertir en fine-tuning completo.
- Detección de defectos en cosmética, textil o alimentación empaquetada: los productos de VisA cubren categorías de este tipo y el umbral calibrado con imágenes buenas se ajusta a cada vía de producción.
- Análisis offline de archivos fotográficos: uso en herramientas de revisión posterior con procesamiento local (sin enviar fotos a la nube), adecuado para entornos con restricciones de privacidad o propiedad intelectual del producto.
- Experimento de investigación sobre LoRA en modelos de visión: permite comparar (con resultados modestos) el efecto de un adaptador de rango 8 en las seis últimas capas sobre el rendimiento de detección de defectos on-shelf.
- Integración en una app de escritorio o móvil con PyTorch: los dos ficheros son tensores simples cargables con `torch.load(..., weights_only=True)`, lo que simplifica el empaquetado y la carga.

## Benchmarks y rendimiento

Evaluación sobre 8 productos de VIADUCT (FhG, no usados en entrenamiento), umbral fijado solo con fotos buenas:

| Configuración | Métrica | Resultado |
|---|---|---|
| Sistema completo con `base.pt`, sin defectos etiquetados | AUROC de imagen | 87.1 |
| Sistema completo con `base.pt`, sin defectos etiquetados | Piezas defectuosas no detectadas | 36.0 % |
| Sistema completo con `base.pt`, sin defectos etiquetados | Piezas buenas rechazadas | 8.3 % |
| `lora.pt` (fotos completas, sin cabeza genérica), 0 defectos etiquetados | AUROC (congelado → LoRA) | 85.4 → 86.8 (+1.4, IC 95 %: [-1.3, +3.6]) |
| `lora.pt`, 19-20 defectos etiquetados | Piezas no detectadas: 19.7 → 21.7 (+2.0, [-0.3, +5.9]) | |
| `lora.pt`, 19-20 defectos etiquetados | Piezas buenas rechazadas: 11.4 → 9.1 (-2.3, [-5.5, +1.0]) | |

Conclusión del autor: no se demuestra beneficio del LoRA en un dataset nuevo, поэтому la aplicación no lo usa por defecto. No hay benchmarks comparativos con MMLU, HumanEval, GSM8K ni similares por tratarse de un modelo visual.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño del backbone (ViT-S/16) y los módulos añadidos (menos de 200 000 parámetros adicionales), la inferencia cabe en GPUs de consumo, pero no hay cifras publicadas.
- GPU recomendadas: no especificadas. Cualquier GPU con soporte PyTorch y memoria suficiente para un ViT-S/16 a la resolución de entrada debería servir; no hay recomendación del autor (A100, H100, RTX 4090, etc.).
- GPU de consumo: no confirmada; el autor describe ejecución local en la app, lo que apunta a portátiles o equipos de escritorio, pero no publica requisitos mínimos.
- Despliegue: inferencia en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican o no están soportados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la información disponible modelos comparables evaluados en las mismas condiciones. Como referencia estructural, la cabeza `base.pt` se puede comparar con otras aproximaciones de detección de anomalías basadas en DINO/CNN congelado (por ejemplo, PatchCore o enfoques de memoria de parches), pero no hay cifras compartidas en los datos proporcionados. Alternativas de detección de anomalías genéricas: no disponible en esta ficha.

## Limitaciones y advertencias

- Es un prototipo de investigación; el propio autor advierte que los resultados varían mucho de un producto a otro y que debe medirse sobre fotos propias.
- No debe usarse como único criterio en piezas críticas para la seguridad.
- El LoRA no aporta mejora demostrada fuera del dominio de entrenamiento; su beneficio queda dentro del intervalo de confianza.
- El modelo base DINOv3 no se distribuye en este repositorio y hay que descargarlo de Meta aceptando su licencia, con las restricciones que esta imponga al uso comercial.
- La licencia de los pesos (DINOv3 License) puede limitar usos comerciales; conviene revisar el texto completo antes de producción.
- Sesgos conocidos: no disponibles en la información proporcionada. Al estar entrenado con VisA, el rendimiento puede degradarse en categorías fuera de ese conjunto.
- El umbral dependiente de fotos buenas puede provocar alta tasa de falsos negativos (36 % en VIADUCT) y de falsos positivos (8.3 %) según el producto.
- No hay números de descargas ni validación comunitaria (0 descargas, 0 likes en el momento del registro), lo que reduce la evidencia sobre calidad y mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emanuelediluzio/occhiolino
- Repositorio de la aplicación (GitHub): https://github.com/emanuelediluzio/occhiolino
- Modelo base DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Dataset VisA (Amazon): https://github.com/amazon-science/spot-diff
- Dataset VIADUCT (FhG): https://fordatis.fraunhofer.de/handle/fordatis/363
