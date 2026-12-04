# gatheluck/siglip2-giant-coco2017-lora

## Resumen

`gatheluck/siglip2-giant-coco2017-lora` es un conjunto de adaptadores LoRA y cabezas de deteccion de objetos entrenados sobre el modelo base `google/siglip2-giant-opt-patch16-384`, un encoder vision-lenguaje de tipo SigLIP 2. Lo desarrolla el equipo Vision Model Baselines y se publica como material de reproducibilidad asociado al articulo *Revisiting Vision Model Baselines in the Deep Learning Era* (figura 3 y suplemento C.3). El objetivo no es ofrecer un detector listo para produccion, sino permitir reproducir exactamente un resultado experimental concreto: la deteccion de cajas delimitadoras sobre COCO 2017 con un backbone SigLIP 2 Giant adaptado mediante LoRA.

El paquete contiene tres checkpoints finales (semillas 0, 1 y 2), cada uno con 348 tensores en bfloat16 y 54.342.476 bytes, que incluyen las matrices LoRA A/B de atencion (rango 16, alpha 16) sin fusionar, ademas de la piramide de caracteristicas, la red de propuesta de regiones (RPN) y las cabezas ROI ya entrenadas. El resultado reportado es un AP de caja del 49,70 ± 0,09 % en COCO val2017 (IoU 0,50–0,95), media de tres semillas.

Su relevancia es acotada pero clara: sirve como referencia reproducible y verificable para estudiar como se comporta un encoder SigLIP 2 de gran tamano cuando se adapta con LoRA a una tarea densa de deteccion, y como punto de comparacion frente a otros backbones en estudios de baselines de vision. No es un modelo generativo ni un VLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16) sobre atencion de un vision tower SigLIP 2 Giant (ViT, patch 16, 384 px) mas detector Faster R-CNN con SimpleFPN, RPN y cabezas ROI |
| Parametros totales | No disponible (el repo contiene 348 tensores, 54.342.476 bytes en total por checkpoint; el backbone base se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen con lado corto 800 px y tope de lado largo 1.333 px) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | No disponible (tarea de vision; sin evaluacion linguistica) |
| Licencia | MIT (adaptadores y cabezas; el modelo base Google se obtiene por separado bajo su propia licencia) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo combina un vision transformer SigLIP 2 Giant (variante `opt-patch16-384`) con un detector de dos etapas al estilo Faster R-CNN. La adaptacion se realiza con LoRA sobre cuatro proyecciones lineales de atencion por bloque de vision, en los 40 bloques del tower, con rango 16 y alpha 16. Sobre las caracteristicas del backbone se monta una piramide SimpleFPN basada en convoluciones transpuestas, una RPN con cuatro escalas de anclas (32, 64, 128 y 256) y cabezas ROI con RoIAlign de salida 7 y ratio de muestreo 2. La salida del detector tiene 91 clases, de las cuales las etiquetas 1–80 se mapean a las categorias ordenadas de COCO y las 81–90 se excluyen de la evaluacion.

El entrenamiento se ejecuto durante 12 epocas por semilla, con tres semillas independientes (0, 1 y 2), sobre COCO 2017. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de COCO, ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de deteccion). La innovacion principal del release es la reproducibilidad: los tres ficheros se verificaron tensor a tensor contra los originales, y las predicciones (cajas, puntuaciones y etiquetas tras NMS, incluido el orden) coincidieron exactamente en nueve comparaciones sobre las imagenes 139, 285 y 632 de val2017 usando el snapshot fijado del modelo base de Google.

## Capacidades

- Deteccion de objetos con cajas delimitadoras sobre las 80 categorias de COCO 2017.
- Extraccion de caracteristicas visuales de alta calidad mediante el backbone SigLIP 2 Giant adaptado con LoRA.
- Propuesta de regiones (RPN) y clasificacion/regresion de cajas con cabezas ROI entrenadas.
- Reproduccion determinista de resultados experimentales con tres semillas documentadas.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision-lenguaje conversacional: es exclusivamente un detector.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingues ni modo de razonamiento (thinking).

## Casos de uso

- Reproduccion de experimentos academicos: cargar los tres checkpoints con el snapshot fijado del backbone y verificar el AP reportado para validar pipelines de investigacion en baselines de vision.
- Estudio de adaptacion LoRA en vision: analizar como un adaptador de rango 16 sobre atencion modifica el comportamiento de un ViT de gran tamano en una tarea densa de deteccion.
- Benchmarking de backbones: usar el AP de 49,70 % como referencia fija al comparar SigLIP 2 Giant frente a otros encoders en deteccion sobre COCO.
- Prototipado de deteccion en entornos de investigacion: emplear el detector para generar cajas sobre imagenes de dominio propio y estudiar su transferibilidad, siempre con el codigo fijado del autor.
- Auditoria de reproducibilidad: comprobar la integridad de pesos mediante los SHA-256 publicados y el recuento de 348 tensores en bfloat16.
- Docencia y formacion: ilustrar el flujo completo backbone congelado + LoRA + Faster R-CNN con un ejemplo verificable y de tamano manejable (0,2 GB de repo).

## Benchmarks y rendimiento

| Split de referencia | Metrica | Media ± desviacion muestral (3 semillas) | Replay del paquete |
|---|---|---|---|
| COCO 2017 val2017 | AP de caja a IoU 0,50–0,95 (%) | 49,70 ± 0,09 | AP completo no recalculado desde los paquetes |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otras metricas) por tratarse de un modelo de deteccion. La verificacion disponible se limita a la coincidencia exacta de cajas, puntuaciones y etiquetas tras NMS en tres imagenes por semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone SigLIP 2 Giant, que debe cargarse aparte y es el componente dominante en memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone se espera necesitar GPU de datacenter (A100, H100) o GPUs de consumo con suficiente VRAM para el tower completo.
- Cabe en GPU de consumo: no confirmado; el adaptador y las cabezas ocupan solo unos 54 MB por checkpoint, pero el vision tower completo condiciona el requisito real.
- Opciones de despliegue: carga via PyTorch y Safetensors con el codigo fijado del repositorio `gatheluck/VisionModelBaselines`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | AP COCO val2017 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/siglip2-giant-coco2017-lora | LoRA + Faster R-CNN sobre SigLIP 2 Giant | No disponible (adaptador 54 MB) | Imagen 800 px lado corto | 49,70 ± 0,09 | MIT (adaptador) | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | Vision tower base | No disponible en la informacion | Imagen 384 px patch 16 | No disponible | Licencia Google | Hugging Face |
| Otros baselines del articulo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo listo para produccion: el propio autor indica que el mapeo de nombres capturados a modulos portables esta pendiente de verificar.
- El AP completo no se ha recalculado desde los paquetes; el 49,70 % es el resultado del experimento original, no un replay independiente.
- Requiere el snapshot fijado del backbone de Google en la revision `1c8015dd461630ba471a9e1a382c80dbb8d3a0a0`; usar otra revision puede romper la reproducibilidad.
- Solo cubre las 80 categorias de COCO; las etiquetas 81–90 deben excluirse explicitamente de la evaluacion.
- Riesgo de sesgo heredado del dataset COCO y del backbone SigLIP 2, no evaluado en la informacion disponible.
- No hay evaluacion multilingue ni de robustez fuera de dominio.
- La licencia MIT cubre unicamente los adaptadores y cabezas de este repositorio; el modelo base Google se rige por su propia licencia y debe obtenerse por separado.
- El preprocesado es estricto (normalizacion propia del transform de Faster R-CNN, padding para el backbone); desviarse de el invalida la paridad reportada.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-coco2017-lora
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Guia de reproduccion del articulo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/PAPER_REPRODUCTION_GUIDE.md#figure-3--unified-readout-and-adaptation
- Protocolo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_LORA_v2.md
- Codigo fijado: https://github.com/gatheluck/VisionModelBaselines/tree/7329a77fa924ad5ad48f38d20e016256da8f87d1
- Construccion del modelo: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/downstream/revised_tasks.py
