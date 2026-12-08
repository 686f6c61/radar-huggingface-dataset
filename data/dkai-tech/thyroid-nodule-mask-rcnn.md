# DKAI-Tech/thyroid-nodule-mask-rcnn

## Resumen

Thyroid-nodule-mask-rcnn es un modelo de deteccion y segmentacion de instancias para nodulos tiroideos en imagenes de ecografia en modo B (B-mode ultrasound). Lo desarrolla DKAI-Tech y se distribuye con licencia Apache 2.0. Resuelve, en una sola pasada, la localizacion (bounding box) y la segmentacion a nivel de pixel (mascara de instancia) de nodulos tiroideos, evitando cascadas de modelos separados.

Tecnicamente es un Mask R-CNN con backbone ResNet-50 y FPN, implementado sobre torchvision. El modelo parte de pesos preentrenados en COCO y se ajusta en una pipeline de entrenamiento en varias fases: fine-tune sobre ThyroidXL, entrenamiento mixto con TN3K (cajas y mascaras) y TN5000 (solo cajas), y una fase final de refinamiento de mascaras a nivel de imagen que corresponde a este checkpoint.

Es relevante porque ofrece metricas de validacion altas (AP50 de 0,975 y F1 de 0,949 sobre el split de validacion de ThyroidXL con umbral 0,95) y una comprobacion externa sobre listas de test bloqueadas de TN3K y TN5000. Aun asi, no esta aprobado como dispositivo medico y su uso previsto es la investigacion y la evaluacion de pipelines, no el diagnostico clinico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (Faster R-CNN + rama de mascara) con backbone ResNet-50 + FPN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada: imagen RGB con lado mayor <= 800 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint.pt (diccionario PyTorch; para inferencia se carga la clave "model" del state_dict) |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador de dos etapas basado en Mask R-CNN. La primera etapa (Faster R-CNN) genera propuestas de regiones sobre las caracteristicas extraidas por ResNet-50 y la piramide de caracteristicas FPN; la segunda etapa clasifica cada region (dos clases: fondo y nodulo), refina la caja y predice una mascara binaria de 28x28 logits que se reescala a la region de la caja. La entrada es una imagen RGB de ecografia con el lado mayor limitado a 800 px, con un preprocesado especifico: mascara del campo ecografico, anulacion de margenes y normalizacion de grises del campo, definido en `hf_model_config.json`.

El entrenamiento sigue cuatro fases documentadas: inicializacion desde pesos COCO de Mask R-CNN, fine-tune sobre ThyroidXL (semilla 42), fine-tune mixto sobre un manifiesto combinado de ThyroidXL, TN3K (cajas y mascaras) y TN5000 (solo cajas) para ampliar la variedad de apariencia ecografica, y un fine-tune final desde el `best.pt` mixto con perdida de mascara a nivel de imagen sobre las imagenes con supervision de mascara. Se aplica early stopping sobre AP50 de validacion en ThyroidXL y los pesos exportados corresponden a la epoca 7. No se documenta el numero de tokens ni el volumen exacto de imagenes de entrenamiento; la validacion de ThyroidXL cuenta con 1.118 imagenes.

## Capacidades

- Deteccion de nodulos tiroideos: predice cajas delimitadoras alineadas a los ejes en pixeles (formato xyxy) con puntuacion de confianza.
- Segmentacion de instancias: genera una mascara binaria por nodulo detectado, con logits de 28x28 reescalados a la region de la caja.
- Deteccion y segmentacion conjuntas en una sola pasada, sin cascada de modelos separados.
- Salida multi-instancia: puede devolver varios nodulos por imagen, cada uno con caja, confianza y mascara.
- Umbral de operacion recomendado congelado en 0,95 (derivado de un barrido de umbrales que maximiza F1 en validacion).
- Preprocesado especifico de ecografia integrado (mascara de campo, anulacion de margenes, normalizacion de grises).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Triaje automatizado en investigacion clinica: el modelo puede procesar lotes de ecografias tiroideas y priorizar imagenes con nodulos detectados, usando el umbral 0,95 para minimizar falsos positivos (0,026 falsos positivos por imagen en validacion).
- Preanotacion de datasets: genera cajas y mascaras de instancia que un anotador humano revisa y corrige, acelerando la creacion de corpus de segmentacion tiroidea con supervision de mascara.
- Evaluacion de pipelines de imagen medica: sirve como linea base reproducible para comparar preprocesados, backbones o estrategias de aumento en tareas de deteccion de nodulos.
- Analisis morfometrico de nodulos: las mascaras de instancia permiten calcular area, perimetro y relaciones geometricas del nodulo para estudios de correlacion con caracteristicas ecograficas.
- Control de calidad de adquisicion: al detectar y segmentar nodulos con alta precision en validacion (0,973), puede usarse para verificar que un protocolo de captura produce imagenes con nodulos bien visibles y bien encuadrados.
- Investigacion en generalizacion entre dominios: con resultados externos en TN3K (AP50 de 0,837) y TN5000 (AP50 de 0,907), es util para estudiar la transferencia entre distintos escaneres y poblaciones.
- Integracion en herramientas de anotacion asisteda: el script `inference.py` y la configuracion `hf_model_config.json` permiten incorporar el modelo a interfaces de revision con umbral ajustable.

## Benchmarks y rendimiento

Validacion de ThyroidXL (n = 1.118, umbral de score 0,95):

| Metrica | Valor |
|---|---:|
| AP50 (IoU 0,5) | 0,975 |
| Precision | 0,973 |
| Recall | 0,927 |
| F1 | 0,949 |
| Falsos positivos por imagen | 0,026 |
| Dice medio de mascara | 0,844 |
| IoU medio de mascara | 0,776 |

Calidad de segmentacion en validacion de ThyroidXL (checkpoint de la epoca 7):

| Metrica | Valor |
|---|---:|
| Dice medio de mascara | 0,885 |
| Dice mediano de mascara | 0,917 |
| IoU medio de mascara | 0,811 |

Generalizacion entre datasets (umbral de score 0,9):

| Dataset | Imagenes | AP50 | F1 | Dice medio |
|---|---:|---:|---:|---:|
| TN3K test bloqueado | 614 | 0,837 | 0,803 | 0,762 |
| TN5000 test oficial | 1.000 | 0,907 | 0,879 | no disponible (solo deteccion) |

Deteccion estilo COCO (validacion de ThyroidXL, epoca 7):

| Metrica | Valor |
|---|---:|
| AP50 | 0,975 |
| AP @[0,5:0,95] | 0,639 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB y el backbone es ResNet-50, por lo que la inferencia cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo, una GPU con 8 GB o mas deberia ser suficiente para inferencia en precision completa, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente si (ResNet-50 + FPN es un modelo compacto), aunque no se aportan medidas oficiales.
- Opciones de despliegue: inferencia de referencia con PyTorch y torchvision mediante `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia interna, el propio autor reporta resultados cruzados frente a los datasets TN3K y TN5000, pero no frente a otros modelos de segmentacion de nodulos tiroideos.

| Modelo | Parametros | Contexto | AP50 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thyroid-nodule-mask-rcnn (DKAI-Tech) | no disponible | no aplica | 0,975 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No esta aprobado como dispositivo medico ni validado para diagnostico clinico directo; requiere validacion independiente y revision regulatoria antes de cualquier uso clinico.
- El rendimiento varia segun el escaner y el protocolo de adquisicion; la model card indica que el rendimiento varia entre escaneres (texto truncado en la informacion disponible).
- El uso comercial y clinico del checkpoint no esta afirmado por el autor, pese a la licencia Apache 2.0 del artefacto.
- Los usuarios deben obtener y cumplir las licencias de los datasets de entrenamiento (ThyroidXL, TN3K, TN5000), que pueden imponer restricciones adicionales.
- El umbral de score recomendado es 0,95; usar otros umbrales sin reajustar puede degradar precision y recall de forma significativa.
- El preprocesado debe replicarse de forma exacta (mascara de campo, anulacion de margenes, normalizacion de grises) para obtener resultados comparables; el script de inferencia requiere apuntar `PYTHONPATH` al codigo de entrenamiento original.
- Solo dos clases (fondo y nodulo): no distingue subtipos, malignidad ni caracteristicas ecograficas especificas.
- No procesa texto ni ofrece capacidades multimodales mas alla de la imagen.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de detecciones espurias fuera de distribucion; el autor reporta 0,026 falsos positivos por imagen en validacion, que puede aumentar en dominios distintos.

## Enlaces

- Hugging Face: https://huggingface.co/DKAI-Tech/thyroid-nodule-mask-rcnn
- Dataset ThyroidXL: https://huggingface.co/datasets/VNPT-AI/ThyroidXL
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
