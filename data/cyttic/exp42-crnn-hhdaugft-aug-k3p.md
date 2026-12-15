# cyttic/exp42-crnn-hhdaugft-aug-k3p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k3p` es un modelo de reconocimiento optico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, desarrollado por el usuario `cyttic` en el contexto del proyecto experimental "Pinkas pilot" (exp42). El modelo se ha obtenido mediante fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, sobre 83 lineas reales del dataset Pinkas correspondientes a 3 paginas de adaptacion, con aumento de datos activado en tiempo de entrenamiento.

El modelo resuelve la transcripcion automatica de lineas manuscritas en documentos historicos del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Con 5.329.926 parametros y pesos en formato safetensors, es un modelo ligero orientado a investigacion y experimentacion, no a despliegue generalista. Su relevancia actual es acotada: se trata de un checkpoint experimental de bajo perfil (0 descargas, 0 likes en el Hub) que documenta una iteracion concreta de un pipeline de OCR historico.

No se dispone de informacion sobre arquitectura detallada, longitud de contexto (no aplica a un CRNN de lineas), idiomas soportados ni cuantizaciones publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de texto, no de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |
| Dataset de entrenamiento | Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0) |
| Checkpoint base | `cyttic/optionb-crnn-hhdonly-aug-s42` |
| Semilla | 42 |
| Datos de adaptacion | 83 lineas reales de 3 paginas |
| Aumento de datos | activado (`exp42_pinkas/pinkas_augment.py`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estandar para reconocimiento de texto en linea: un extractor de caracteristicas convolucional seguido de una capa recurrente y una cabeza CTC que permite alinear secuencias de longitud variable sin segmentacion previa a nivel de caracter. La model card no detalla el numero de capas convolucionales, el tipo de celda recurrente (LSTM/GRU), la dimension oculta ni el vocabulario de salida.

El entrenamiento consiste en un fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` sobre 83 lineas reales del corpus Pinkas procedentes de 3 paginas de adaptacion, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. No se documenta el numero total de tokens, la composicion completa del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables en un modelo CTC de OCR). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero sus contenidos no se han proporcionado.

## Capacidades

- Reconocimiento optico de texto manuscrito (OCR/HWR) a nivel de linea sobre documentos historicos del corpus Pinkas.
- Decodificacion greedy de secuencias CTC (indicada en la model card).
- Robustez parcial frente a variaciones de contraste: las paginas de desarrollo se evaluaron con "contrast-stretched".
- Aumento de datos integrado en el pipeline de entrenamiento (`pinkas_augment.py`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo "thinking".
- Capacidades multilingues: no disponible (el corpus Pinkas es de manuscritos historicos; no se especifican idiomas).

## Casos de uso

- Transcripcion de lineas manuscritas en corpus historicos: el modelo puede procesar lineas segmentadas de documentos del dataset Pinkas y producir transcripciones alineadas mediante CTC, util en proyectos de digitalizacion de archivos.
- Investigacion en OCR historico: sirve como checkpoint de referencia para comparar estrategias de aumento de datos y fine-tuning sobre el corpus Pinkas (83 lineas de adaptacion, 3 paginas).
- Pipeline de evaluacion reproducible: al incluir `dev_predictions.tsv` y `results.json`, permite reproducir metricas CER/WER sobre las 3 paginas de desarrollo (CER 0.1998, WER 0.5823 con decodificacion greedy).
- Experimentos de adaptacion de dominio: el checkpoint base `optionb-crnn-hhdonly-aug-s42` y este fine-tune permiten estudiar el efecto de pocas lineas reales con aumento de datos en un modelo CRNN.
- Prototipado de bajo coste: con 5,3 M de parametros, es viable ejecutarlo en CPU o GPU consumer para pruebas de concepto de transcripcion de lineas.
- Generacion de datos sinteticos o aumentados: el script de aumento (`pinkas_augment.py`) puede reutilizarse para expandir conjuntos de lineas manuscritas en tareas de investigacion.

## Benchmarks y rendimiento

Unicos datos publicados en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1998 |
| WER (Word Error Rate) | 0.5823 |
| Lineas de desarrollo | 108 |
| Paginas de desarrollo | 3 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se han publicado datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,3 M de parametros en FP32 el peso ocupa aproximadamente 21 MB, por lo que la huella en memoria es minima.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (p. ej. RTX 3060, RTX 4090) es sobrada, y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: no se documentan; al ser safetensors de un CRNN CTC, requeriria un runtime propio (PyTorch) o exportacion a ONNX/TorchScript no publicada. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia interna del mismo autor, el checkpoint base es `cyttic/optionb-crnn-hhdonly-aug-s42`; no se han publicado metricas de ese checkpoint en la model card para comparar directamente.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k3p` | 5.329.926 | no aplica | 0.1998 | MIT | Hub (0 descargas) |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (base) | no disponible | no aplica | no disponible | no disponible | Hub |
| Otros modelos CRNN de OCR historico | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER 0.1998 y WER 0.5823 sobre 108 lineas de desarrollo indican una tasa de error alta para uso en produccion; el modelo es experimental.
- Entrenamiento con muy pocos datos: 83 lineas reales de 3 paginas de adaptacion; riesgo alto de sobreajuste y de baja generalizacion a otras paginas, manos o estilos.
- Sesgos conocidos: no documentados, pero el corpus Pinkas es especifico de manuscritos historicos, por lo que el modelo no es extrapolable a otros dominios sin reentrenamiento.
- Riesgo de alucinacion: en OCR CTC no aplica el concepto clasico de alucinacion generativa, pero si errores de transcripcion sistematicos y sustituciones de caracteres.
- Limitaciones de contexto o idioma: no se especifican idiomas; el modelo procesa lineas, no documentos completos, y no tiene ventana de contexto larga.
- Restricciones de licencia: licencia MIT para el modelo; el dataset Pinkas es CC-BY-4.0 y requiere atribucion a Rabaev, Kurar Barakat y El-Sana (Zenodo 2019).
- Caveats para produccion: 0 descargas y 0 likes en el Hub, sin pipeline declarado, sin cuantizaciones publicadas y sin documentacion de integracion; no se recomienda su uso en produccion sin evaluacion propia.
- El tamano del repositorio figura como 0.0 GB en los metadatos del Hub, lo que puede indicar un empaquetado incompleto o pesos de muy bajo peso; conviene verificar la integridad de `model.safetensors` antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la informacion disponible; referencia citada en la model card como "The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0)".
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
