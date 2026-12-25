# anurag325/retinavasc-efficientnet-b0

## Resumen

RetinaVasc EfficientNet-B0 es un clasificador de imagen oftalmológica entrenado para detectar signos visibles de retinopatía hipertensiva en fotografías de fondo de ojo. Lo desarrolla el usuario de Hugging Face anurag325 y se distribuye en formato ONNX con un peso de unos 15 MB, exportado desde un EfficientNet-B0 de la librería timm inicializado con pesos de ImageNet y ajustado con una única salida logit.

El modelo resuelve una tarea de cribado con clases muy desbalanceadas (alrededor del 3 % de positivos en ODIR-5K), devolviendo una puntuación de ranking y un mapa Grad-CAM calculado dentro del propio grafo. Su relevancia es metodológica: demuestra cómo exportar un clasificador médico ligero con explicabilidad integrada y calibración Platt, aunque el propio autor lo etiqueta como modelo de investigación y no como dispositivo médico. La arquitectura es una CNN EfficientNet-B0 con entrada de 1 x 3 x 224 x 224 píxeles; no dispone de ventana de contexto textual ni de capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, timm) con una unica salida logit |
| Parametros totales | no disponible (pesos ONNX de ~15 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen, entrada 1 x 3 x 224 x 224) |
| Tipos de cuantizacion | no disponible (solo se distribuye el export ONNX indicado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other / odir-5k-no-stated-licence |
| Formato de pesos | ONNX (`retinavasc_b0.onnx`, ~15 MB) |
| Entrada | Tensor 1 x 3 x 224 x 224 normalizado con media y desviacion de ImageNet |
| Salidas | `prob` (n) y `cam` (n x 224 x 224, Grad-CAM escalado min-max a [0, 1]) |
| Metrica principal | ROC-AUC |
| Dataset de entrenamiento | ODIR-5K (6.304 fotos de 3.330 pacientes tras control de calidad, split por paciente) |

## Arquitectura y entrenamiento

El modelo parte de un EfficientNet-B0 de timm con pesos preentrenados en ImageNet y se ajusta con una sola salida logit para la etiqueta "H" de ODIR-5K (retinopatía hipertensiva diagnosticada a partir de la imagen). El export a ONNX (`scripts/export_onnx.py`) calcula Grad-CAM en forma cerrada sobre la última capa convolucional dentro del grafo, con una coincidencia de 6e-7 respecto a la implementación de Grad-CAM en PyTorch. El preprocesado consistente en recortar el borde negro (canal rojo por encima de 15, apertura 5 x 5, bounding box más 4 píxeles), redimensionar el lado corto a 224 con remuestreo bilineal de Pillow y recorte central a 224.

El entrenamiento se realizó sobre ODIR-5K (challenge ODIR-2019 de la Universidad de Pekín, vía Kaggle), con 6.304 fotografías de 3.330 pacientes y un split por paciente. Solo el 3 % de las imágenes son positivas (103 pacientes positivos). Se incluye un calibrador Platt (`calibrator.json`, ajustado únicamente sobre el split de validación) con la fórmula `p = 1 / (1 + exp(-(0.5314 * logit(score) - 2.8250)))`. No se informa de número de tokens, RLHF, DPO ni técnicas de aumento de datos más allá del pipeline descrito.

## Capacidades

- Clasificación binaria de retinopatía hipertensiva visible en fotografías de fondo de ojo, con una puntuación de ranking y no una probabilidad bruta.
- Explicabilidad integrada: devuelve un mapa Grad-CAM de 224 x 224 normalizado a [0, 1] en la misma pasada de inferencia.
- Calibración Platt opcional para transformar el score en una probabilidad comparable con la tasa base del 3 %.
- Ejecución local en navegador mediante la demo Space asociada, sin subida de imágenes.
- Inferencia en formato ONNX, sin dependencias de PyTorch en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni generación de texto.

## Casos de uso

- Cribado preliminar en investigación oftalmológica: ordenar un lote de fotografías de fondo de ojo por score para priorizar la revisión de casos sospechosos en estudios poblacionales con recursos limitados.
- Análisis de cohortes retrospectivas: procesar los fondos de ojo de un estudio clínico y usar el score como variable continua en modelos de riesgo cardiovascular.
- Auditoría visual de predicciones: inspeccionar el mapa Grad-CAM para comprobar que el clasificador atiende a regiones vasculares relevantes antes de aceptar un resultado.
- Validación de pipelines de preprocesado retinal: servir de caso de prueba para comprobar que el recorte de borde negro y el redimensionado se implementan igual que en entrenamiento.
- Despliegue en entorno web o embebido: los 15 MB del ONNX permiten ejecutar la inferencia en el navegador con la demo Space o en dispositivos de baja capacidad.
- Estudio de transferencia entre hospitales: la evaluación en JSIEC sin reentrenamiento lo hace útil como referencia para medir el desplazamiento de dominio en imágenes de otra institución.
- Docencia y divulgación sobre clasificadores médicos con explicabilidad: ejemplo reproducible con código, pesos ONNX y calibración documentada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| ODIR-5K held-out test (905 fotos, 476 pacientes, 15 positivos) | AUROC 0,843 [IC 95 % 0,727; 0,936] (semilla 42) |
| Baseline de edad y sexo | AUROC 0,509 |
| Misma receta con otras dos semillas | AUROC 0,757 y 0,737 |
| Promedio de las tres semillas | AUROC 0,835 [0,742; 0,923] |
| Calibración Platt (esta ejecución) | Brier score 0,111 a 0,026; AUROC sin cambios |
| JSIEC, otro hospital, sin reentrenamiento (15 fotos de retinopatía hipertensiva severa) | AUROC 0,816 frente a las otras 985; 0,993 frente a ojos normales; 0,689 frente a enfermedades de aspecto similar |

Los intervalos de confianza provienen de un bootstrap a nivel de paciente en ODIR-5K y a nivel de imagen en JSIEC, donde no hay identificadores de paciente. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque no son aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por lote pequeño; el ONNX pesa unos 15 MB y la entrada es de 1 x 3 x 224 x 224.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo no aprovecha aceleradores de gran escala.
- Cabe en GPU de consumo y también en CPU; la demo Space oficial lo ejecuta en navegador.
- Opciones de despliegue: ONNX Runtime, ejecución en navegador, y exportación a otros formatos desde el repositorio de código; no se informa de soporte de vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RetinaVasc EfficientNet-B0 | Retinopatía hipertensiva en fondo de ojo | no disponible (~15 MB ONNX) | no aplica | AUROC 0,843 en test ODIR-5K; 0,816 en JSIEC | other / odir-5k-no-stated-licence | Hugging Face y GitHub del autor |
| Clasificadores EfficientNet-B0 genericos con ImageNet | Clasificación general de imagen | no disponible | no aplica | no evaluado en retinopatía | Apache-2.0 (timm) | timm |
| Soluciones de participantes de ODIR-2019 | Varias enfermedades retinianas | no disponible | no aplica | no disponible | variable | Kaggle |
| Otros modelos de retinopatía hipertensiva | Clasificación de fondo de ojo | no disponible | no aplica | no disponible | variable | no disponible |

No hay en la información proporcionada comparativas directas con modelos equivalentes; la única referencia disponible es el baseline de edad y sexo de ODIR-5K (AUROC 0,509).

## Limitaciones y advertencias

- La etiqueta corresponde a retinopatía hipertensiva visible en la foto, no a hipertensión sistémica; el modelo no mide ni predice presión arterial.
- Es un modelo de investigación, no un dispositivo médico; no debe usarse para diagnóstico clínico.
- Pocos positivos: 15 pacientes positivos en validación y otros 15 en test, lo que provoca variación entre semillas (AUROC de test entre 0,737 y 0,843).
- Falta de especificidad: en JSIEC, casos de oclusión de la vena retiniana central puntúan tan alto como los positivos reales.
- Las probabilidades calibradas son bajas para todos los casos por la tasa base del 3 %; deben compararse con esa tasa.
- ODIR-5K no declara licencia; hay que revisar sus términos antes de reutilizar los pesos, y la licencia del propio modelo es "other" con identificador odir-5k-no-stated-licence.
- Riesgo de alucinación no aplica en sentido textual, pero sí existe riesgo de falsos positivos en enfermedades de aspecto similar (AUROC 0,689 frente a enfermedades parecidas en JSIEC).
- Sin capacidades multilingües ni de contexto textual; el modelo solo acepta imágenes de fondo de ojo con el preprocesado documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anurag325/retinavasc-efficientnet-b0
- Demo Space: https://huggingface.co/spaces/anurag325/retinavasc-demo
- Repositorio con código y evaluación: https://github.com/Anurag-YadavIIH/retinal-cardiovascular-risk
- Pesos ONNX: https://github.com/Anurag-YadavIIH/retinal-cardiovascular-risk/blob/main/docs/web/retinavasc_b0.onnx
- Dataset ODIR-5K (ODIR-2019, Universidad de Pekín, vía Kaggle): no disponible como enlace directo en la información proporcionada.
