# hdae/karume-birefnet-hr

## Resumen

`hdae/karume-birefnet-hr` es una conversión no oficial del checkpoint de segmentación de alta resolución BiRefNet_HR al formato contenedor de Karume, un runtime de inferencia WebGPU. Lo publica el usuario `hdae` y no tiene relación ni respaldo del autor original del modelo base, ZhengPeng7. El modelo resuelve el problema de eliminación de fondo y segmentación dicotómica de imágenes (DIS), devolviendo una máscara alfa de 8 bits del mismo tamaño que la imagen de entrada.

La distribución incluye dos variantes con resolución fijada en el grafo (`1024` como predeterminada y `2048`), ambas en cuantización `f16` sin pérdida respecto al checkpoint original. La arquitectura subyacente es BiRefNet (arXiv:2401.03407), un transformer de segmentación binocular de referencia con atención de ventana desplazada y decodificador de alta resolución. El repositorio ocupa 6,0 GB y está pensado para ejecutarse en navegador, Node con implementación WebGPU y Deno, no en `transformers`.

Su relevancia actual es de nicho pero clara: permite llevar segmentación de alta calidad a aplicaciones web sin servidor, a costa de un formato propietario y de la dependencia del ecosistema Karume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (transformer de segmentación binocular con atención de ventana desplazada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | `f16` (sin cuantización; pesos del checkpoint original) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Contenedor Karume (`.krm`, secuencia de partes con grafo embebido); no compatible con `transformers` |
| Resoluciones de entrada | 1024 × 1024 (modelo `1024`) y 2048 × 2048 (modelo `2048`) |
| Salida | Máscara alfa de 8 bits a resolución original |
| Tamaño del repositorio | 6,0 GB |
| Versión del exportador | `karume/0.14.0` (manifiesto `karume/6`) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación binocular de referencia que combina un backbone con atención de ventana desplazada (estilo Swin) y un decodificador de alta resolución con módulos de agregación multi-escala (ASPP) y convoluciones deformables. El checkpoint `BiRefNet_HR` fue entrenado por ZhengPeng7 con imágenes a 2048 × 2048 para inferencia de mayor resolución, sobre el subconjunto DIS-TR del dataset DIS5K, y validado en DIS-TEs y DIS-VD.

La conversión a Karume no introduce reentrenamiento ni ajuste fino. El grafo es el `forward` original con reescrituras que el autor declara equivalentes: plegado de ventanas, desplazamiento de ventana, padding espacial y fusiones de parches (bit-exactas), más tres cambios equivalentes salvo redondeo en coma flotante (BatchNorm de inferencia convertida en afín por canal, pooling de imagen del ASPP como suma en dos etapas y conmutación de una convolución 1×1 con el upsampling bilineal posterior). El pipeline incluye preprocesado (redimensionado a la resolución del modelo y normalización) y postprocesado (sigmoide, escalado de la máscara a la resolución original y redondeo a 8 bits); la decodificación de PNG/JPEG queda fuera y la composición final es responsabilidad del usuario.

## Capacidades

- Segmentación dicotómica de imágenes y eliminación de fondo con una única llamada: píxeles de entrada, máscara alfa de 8 bits de salida.
- Resolución de entrada fijada por el grafo: cada modelo (`1024` o `2048`) declara su objetivo de redimensionado y no puede cambiarse en tiempo de llamada.
- Preprocesado y postprocesado integrados en el pipeline `birefnet/2`.
- Ejecución en navegador (WebGPU), Node (con implementación WebGPU) y Deno.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No expone modo thinking ni salida de texto.

## Casos de uso

- Eliminación de fondo en aplicaciones web del lado del cliente: el modelo se ejecuta con WebGPU en el navegador y devuelve la máscara alfa sin enviar la imagen a un servidor, lo que reduce latencia y evita problemas de privacidad.
- Edición de fotos en herramientas tipo SaaS: el pipeline entrega la máscara y el usuario decide si compone sobre color plano, genera un RGBA o aplica decontaminación de color.
- Generación de miniaturas y recortes de producto: el modelo `1024` cubre la mayoría de casos con menor coste de memoria y tiempo; el `2048` se reserva para bordes finos (pelo, telas, vegetación).
- Procesamiento por lotes en Node o Deno: integración en pipelines de backend que decodifican con cualquier librería y llaman al pipeline Karume para obtener la máscara.
- Segmentación de alta resolución en flujos de diseño gráfico: el modelo `2048` preserva detalle en los bordes que el `1024` pierde tras el redimensionado.
- Aplicaciones de realidad aumentada o superposición de capas: la máscara alfa permite componer el sujeto sobre fondos virtuales en tiempo de ejecución.
- Prototipado rápido de segmentación sin infraestructura GPU dedicada: al correr sobre WebGPU, se puede probar en un portátil con GPU integrada compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente a la del modelo base (`ZhengPeng7/BiRefNet_HR`) para evaluaciones y capacidades.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 6,0 GB, repartidos entre los dos modelos (`1024` y `2048`) en `f16`; la memoria en inferencia depende del modelo elegido y del tamaño de la imagen, y el `2048` consume más que el `1024` según la propia model card.
- GPU recomendadas: no disponible. El requisito es una implementación de WebGPU operativa (navegador con WebGPU, Node con implementación WebGPU o Deno).
- Cabe en GPU de consumo: no disponible; depende de la implementación WebGPU y del modelo seleccionado.
- Opciones de despliegue: runtime Karume (`jsr:@karume/models/birefnet`, pipeline `birefnet/2`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hdae/karume-birefnet-hr` | Conversión Karume de BiRefNet_HR | 1024 y 2048 | MIT | Hugging Face, runtime Karume |
| `ZhengPeng7/BiRefNet_HR` | Checkpoint original BiRefNet | 2048 | MIT | Hugging Face, PyTorch/transformers |
| `ZhengPeng7/BiRefNet` | BiRefNet estándar | 1024 | MIT | Hugging Face, PyTorch/transformers |
| Otros modelos de eliminación de fondo (p. ej. U2-Net, RMBG) | Segmentación de fondo | variable | variable | no disponible en la información proporcionada |

La diferencia clave frente al checkpoint original es el formato y el runtime: esta conversión gana ejecución en navegador vía WebGPU pero pierde compatibilidad con el ecosistema PyTorch y `transformers`. Los datos de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ZhengPeng7; el autor recomienda leer la model card original antes de usar el modelo.
- Formato propietario: el contenedor `.krm` con grafo embebido no es legible por `transformers`; solo lo consume un pipeline que implemente `birefnet/2`.
- Resolución fijada en el grafo: no se puede cambiar en tiempo de llamada; hay que elegir el modelo `1024` o `2048` según el caso.
- Licencia del modelo MIT, pero los datos de entrenamiento originales (DIS5K) tienen términos de uso que restringen su uso a fines no comerciales de investigación o educativos; hay que verificar la compatibilidad con el caso de uso propio.
- La decodificación de PNG/JPEG no forma parte del pipeline; la composición de la máscara sobre la imagen tampoco.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la model card remite a la del modelo base.
- Sin benchmarks publicados en esta distribución; el rendimiento debe contrastarse con la documentación del checkpoint original.
- Dependencia de WebGPU: sin una implementación WebGPU operativa, el modelo no se puede ejecutar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hdae/karume-birefnet-hr
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Paper de BiRefNet: https://arxiv.org/abs/2401.03407
- Dataset DIS5K (página del proyecto): https://xuebinqin.github.io/dis/index.html
- Repositorio DIS (términos de uso): https://github.com/xuebinqin/DIS
- Términos de uso del dataset DIS5K: https://github.com/xuebinqin/DIS/blob/b6764e20381f6f42a70f83fa3324181529ed1403/DIS5K-Dataset-Terms-of-Use.pdf
