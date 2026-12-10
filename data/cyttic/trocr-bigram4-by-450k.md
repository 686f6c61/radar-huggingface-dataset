# cyttic/trocr-bigram4-BY-450k

## Resumen

trocr-bigram4-BY-450k es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder), desarrollado por el usuario cyttic y publicado en Hugging Face bajo licencia MIT. Se trata de un fine-tuning del modelo cyttic/exp2-frozen-benyehuda-cont, orientado presumiblemente al reconocimiento de texto en hebreo (el sufijo "BY" y el nombre del modelo base apuntan a un conjunto de datos de ese idioma), aunque la model card no lo confirma explícitamente.

El modelo cuenta con 299.495.168 parámetros (aproximadamente 300 millones) y un repositorio de 3,6 GB en formato safetensors. Es un modelo de nicho con muy poca tracción en la comunidad (17 descargas, 0 likes en el momento de la consulta), lo que sugiere que se trata de un experimento de investigación más que de un artefacto listo para producción.

Su relevancia es limitada pero concreta: demuestra que un TrOCR fine-tuneado puede alcanzar un CER de 0,0154 y un WER de 0,0479 en su conjunto de evaluación, cifras competitivas para tareas de transcripción de texto impreso. Sin embargo, la ausencia de documentación sobre el dataset, los idiomas y los casos de uso previstos obliga a tratar cualquier despliegue con cautela y validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parámetros totales | 299.495.168 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, cuantización no documentada) |
| Idiomas soportados | no disponible (indicios de hebreo por el modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador visual procesa la imagen del texto y un decodificador autorregresivo genera la secuencia de caracteres. El nombre "bigram4" sugiere algún tipo de modificación o configuración específica en el decodificador relacionada con bigramas, aunque la model card no detalla esta innovación. El modelo base es cyttic/exp2-frozen-benyehuda-cont, del cual hereda la mayor parte de los pesos.

El entrenamiento se realizó con el Trainer de Transformers durante 3 épocas, con un total de 84.000 pasos, batch efectivo de 16 (batch de 8 con acumulación de gradiente de 2), learning rate de 2e-05, optimizador AdamW fused con betas (0,9; 0,999) y scheduler lineal con 8.400 pasos de warmup. La pérdida de validación descendió de 1,7101 en el paso 2.000 hasta 0,3969 en el paso 84.000, con una mejora sostenida del CER (de 0,2032 a 0,0154) y del WER (de 0,4148 a 0,0479). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en OCR).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de texto, generando la transcripción como secuencia de texto.
- Conversión de imagen a texto (pipeline image-text-to-text) mediante el procesador y el modelo de Transformers.
- Transcripción de texto impreso con alta precisión en el conjunto de evaluación del autor (CER de 0,0154, WER de 0,0479).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües explícitas ni modos especiales (thinking, visión general, audio).
- No se documenta capacidad de manejar layouts complejos, tablas o escritura manuscrita.

## Casos de uso

- Digitalización de documentos impresos: el modelo puede transcribir imágenes de páginas escaneadas a texto plano, aprovechando su bajo CER en el conjunto de evaluación para reducir la corrección manual posterior.
- Extracción de texto de facturas y recibos: integrado en un pipeline de preprocesado de imágenes, permite obtener los campos textuales de documentos estructurados antes de aplicar reglas o un modelo de extracción de entidades.
- Automatización de archivos históricos: para corpus digitalizados con tipografía impresa, el modelo sirve como primer paso de transcripción masiva, con revisión humana posterior dado el carácter experimental del artefacto.
- Procesamiento de formularios y boletines: la transcripción de texto impreso en formularios administrativos puede alimentar sistemas de gestión documental, siempre que se valide el idioma y el formato concreto.
- OCR en aplicaciones de accesibilidad: conversión de capturas o imágenes de texto a voz mediante un pipeline que combine el modelo con un sintetizador de voz.
- Evaluación comparativa de arquitecturas TrOCR: como punto de referencia en experimentos de investigación sobre fine-tuning de TrOCR, dado que la model card incluye la curva completa de entrenamiento y métricas por paso.
- Prototipado de lectura de matrículas o señalética: con un fine-tuning adicional sobre el dominio concreto, el modelo podría adaptarse a la transcripción de texto corto en imágenes controladas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que no aplican a un modelo de OCR. El model-index declara una lista de resultados vacía. Los únicos datos disponibles son las métricas del conjunto de evaluación del autor:

| Métrica | Valor (paso 84.000, época 3) |
|---|---|
| Loss de validación | 0,3969 |
| CER (Character Error Rate) | 0,0154 |
| WER (Word Error Rate) | 0,0479 |

Evolución de las métricas a lo largo del entrenamiento (selección):

| Paso | Época | Validation loss | CER | WER |
|---|---|---|---|---|
| 2.000 | 0,0714 | 1,7101 | 0,2032 | 0,4148 |
| 14.000 | 0,5 | 0,9230 | 0,0641 | 0,1727 |
| 28.000 | 1,0 | 0,6427 | 0,0322 | 0,0990 |
| 42.000 | 1,5 | 0,5208 | 0,0243 | 0,0746 |
| 56.000 | 2,0 | 0,4493 | 0,0178 | 0,0563 |
| 70.000 | 2,5 | 0,4131 | 0,0173 | 0,0526 |
| 84.000 | 3,0 | 0,3969 | 0,0154 | 0,0479 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para pesos (300 M de parámetros × 4 bytes), más activaciones y memoria del codificador visual; en la práctica, entre 2 y 4 GB según el tamaño de imagen y el batch.
- En FP16/BF16: alrededor de 0,6 GB para pesos, con un consumo total típico de 1,5 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes a gran escala, A10G, L4 o A100 ofrecen mayor throughput.
- Cabe holgadamente en GPU de consumo (GTX 1660, RTX 3050 en adelante), siempre que se ajuste el tamaño de imagen de entrada.
- Opciones de despliegue: Transformers con pipeline image-to-text, TGI (Text Generation Inference) para servir el modelo, o exportación a ONNX para inferencia optimizada. llama.cpp y Ollama no son aplicables a un modelo vision-encoder-decoder de este tipo.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, la resolución de imagen y el batch. Para un modelo de 300 M de parámetros en una GPU moderna, se esperan decenas de imágenes por segundo en batch, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trocr-bigram4-BY-450k | 299,5 M | no disponible | MIT | Hugging Face (17 descargas) | Fine-tune experimental, métricas solo en validación propia |
| microsoft/trocr-base-printed | ~334 M | no disponible | MIT | Hugging Face (muy popular) | TrOCR base oficial de Microsoft para texto impreso, ampliamente validado |
| microsoft/trocr-large-printed | ~558 M | no disponible | MIT | Hugging Face | Versión large de TrOCR, mayor precisión a costa de más cómputo |
| EasyOCR (modelos CRNN) | variable | no disponible | Apache 2.0 | Repositorio propio | Alternativa multilingüe de OCR con detección integrada |

La comparación directa de rendimiento no es posible porque el autor no publica resultados en benchmarks estándar ni comparaciones con los TrOCR oficiales. La principal ventaja de este modelo es su licencia MIT y su tamaño compacto; su principal desventaja es la falta de documentación y validación independiente.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones "More information needed": no se documenta el dataset de entrenamiento, los idiomas ni los usos previstos.
- El idioma de entrenamiento no está confirmado; el nombre del modelo base (benyehuda) sugiere hebreo, por lo que su rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente sin fine-tuning.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir caracteres o palabras que no aparecen en la imagen, especialmente con entradas ruidosas o de baja resolución.
- Métricas reportadas únicamente sobre el conjunto de validación del propio autor, sin conjunto de test independiente ni comparación con líneas base.
- No se documenta el manejo de layouts complejos, tablas, escritura manuscrita ni texto rotado.
- Licencia MIT permite uso comercial, pero al ser un fine-tune de un modelo base de procedencia no documentada en detalle, conviene revisar la licencia y procedencia de dicho modelo base antes de un despliegue comercial.
- Modelo con muy poca adopción (17 descargas, 0 likes): no hay evidencia de la comunidad sobre su robustez en producción.
- No se especifican limitaciones de longitud de contexto ni de resolución de imagen; el comportamiento fuera de la distribución de entrenamiento es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram4-BY-450k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper de TrOCR (TrOCR: Transformer-based Optical Character Recognition with Pre-trained Models): https://arxiv.org/abs/2109.10282
- Repositorio oficial de TrOCR en Hugging Face: https://huggingface.co/microsoft/trocr-base-printed
