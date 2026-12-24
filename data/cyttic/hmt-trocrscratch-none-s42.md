# cyttic/hmt-trocrscratch-none-s42

## Resumen

`cyttic/hmt-trocrscratch-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR en su variante *scratch* (entrenada desde cero) y cabecera de decodificacion CTC. Lo publica el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se compara el efecto de distintas estrategias de *augmentation* sobre el rendimiento en escritura manuscrita en hebreo. La configuracion concreta de esta ficha corresponde a la condicion sin aumento de datos (`none`) y semilla 42.

El modelo tiene 22.421.004 parametros, ocupa 0,1 GB en el repositorio y se distribuye en formato safetensors. Esta entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo, y se evalua sobre el test HHD Option-B con decodificacion voraz y sin modelo de lenguaje. Su licencia es CC BY-NC-SA 4.0, de modo que no permite uso comercial.

Su relevancia es acotada y de caracter experimental: sirve como punto de referencia (baseline) para medir la transferencia de metricas en reconocimiento de manuscrito en hebreo, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder de tipo Transformer) con cabecera CTC, entrenado desde cero (`trocrscratch`) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un Transformer encoder-decoder orientado a imagen de texto, pero en esta variante la decodificacion se realiza con una cabecera CTC (tag `ctc`), lo que implica una salida por secuencia alineada con las caracteristicas de la imagen y decodificacion voraz en evaluacion. La variante `trocrscratch` indica que el backbone no parte de pesos preentrenados de un modelo de lenguaje, sino que se inicializa y entrena desde cero sobre el corpus de manuscritos.

El entrenamiento usa el split de entrenamiento de `cyttic/hhd-optionb-split` tras eliminar los escritores presentes en el conjunto de desarrollo, lo que evita fuga de informacion entre escritores. La configuracion evaluada aplica `augmentation = none` y semilla 42. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO, que por otra parte no son habituales en tareas HTR.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes de linea de texto.
- Decodificacion CTC con estrategia voraz (*greedy*), sin modelo de lenguaje acoplado.
- Salida de secuencia de caracteres (transcripcion) alineada con la imagen.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingues: el modelo esta etiquetado unicamente como `he`.
- No se documentan modos de razonamiento, vision general, audio ni etiquetas think.

## Casos de uso

- Linea base academica en estudios de aumento de datos: el modelo sirve como referencia sin *augmentation* para comparar CER/WER frente a configuraciones con aumento en manuscrito hebreo.
- Digitalizacion de colecciones manuscritas en hebreo en ambito de investigacion: transcripcion automatica de imagenes de linea para archivos y corpus linguisticos, dado que el modelo esta entrenado sobre el corpus HHD.
- Validacion de pipelines de OCR/HTR: integracion como modelo de control en pruebas comparativas de decodificacion CTC frente a modelos con modelo de lenguaje o con pesos preentrenados.
- Experimentos de transferencia de metricas: util para medir si las mejoras observadas con otras estrategias de aumento se trasladan a un conjunto de test distinto.
- Generacion de transcripciones preliminares para anotacion humana: las transcripciones sirven como borrador en flujos de etiquetado supervisado, aun con la tasa de error alta que muestran los resultados.
- Evaluacion de robustez por escritor: al haberse excluido los escritores de desarrollo durante el entrenamiento, el modelo permite analizar el comportamiento frente a escritores no vistos.

## Benchmarks y rendimiento

El autor publica un unico conjunto de metricas en la model card y en `results.json`, correspondientes al test HHD Option-B con decodificacion voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,3880 |
| WER | 0,9839 |
| Conjunto de evaluacion | HHD Option-B (test) |
| Decodificacion | Voraz, sin modelo de lenguaje |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se aportan comparaciones numericas frente a otras configuraciones del estudio en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 M de parametros, el modelo en precision completa (FP32) ocupa aproximadamente 90 MB de pesos; en FP16/BF16, unos 45 MB. La memoria dominante sera la de las activaciones y las imagenes de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente en terminos de pesos; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque para este tamano el cuello de botella sera el preprocesado de imagenes y el numero de peticiones concurrentes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: el repositorio solo incluye safetensors, por lo que no hay conversiones GGUF publicadas; se puede servir con frameworks de PyTorch/Transformers personalizados, o exportar a ONNX si se dispone del codigo de arquitectura, que no se publica en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados en la informacion proporcionada para enfrentar este modelo a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-none-s42 | 22,4 M | No disponible | CER 0,3880 / WER 0,9839 en HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face (descargas: 0) |
| Otras variantes del estudio `htr-metrics-transfer` | No disponible | No disponible | No disponible | No disponible | No disponible |
| TrOCR original (Microsoft) | No disponible en esta busqueda | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tasa de error elevada: CER de 0,3880 y WER de 0,9839 en el conjunto de test indican que cerca del 39 % de caracteres y practicamente la totalidad de las palabras se transcriben de forma incorrecta; el modelo no es util como transcriptor autonomo.
- Sin modelo de lenguaje: la decodificacion voraz CTC sin LM limita la correccion de errores lexicos, lo que explica en parte el WER cercano a 1.
- Monolingue: solo esta entrenado y etiquetado para hebreo.
- Licencia no comercial: CC BY-NC-SA 4.0 prohibe el uso comercial y exige atribucion y compartir bajo la misma licencia; no se permite su uso en productos o servicios con animo de lucro.
- Sin pipeline declarado en el Hub: el campo `pipeline` no esta definido, por lo que el modelo no se carga automaticamente en tareas estandar de Transformers sin configuracion manual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Entrenado excluyendo los escritores de desarrollo: su rendimiento fuera de la distribucion de escritores del corpus HHD no esta caracterizado.
- No se documentan sesgos especificos, pero el corpus de origen (HHD) condiciona el estilo de escritura y la variante ortografica del hebreo reconocida.
- Riesgo de alucinacion textual: en decodificacion CTC sin LM no hay generacion libre, pero la confusion entre caracteres similares del alfabeto hebreo puede producir transcripciones plausibles pero incorrectas, especialmente en nombres propios y cifras.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-none-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Resultados del estudio: `results.json` (referenciado en la model card, no se proporciona URL directa)
- Otros enlaces relevantes: no disponibles en la informacion proporcionada.
