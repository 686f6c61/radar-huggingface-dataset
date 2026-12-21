# fl-audit-anon/fl-unlearning-audit

## Resumen

`fl-audit-anon/fl-unlearning-audit` no es un modelo generativo al uso, sino un archivo de investigacion reproducible que acompana al manuscrito *Auditing Federated Unlearning in Medical Imaging: Known-Answer Controls for Membership Evidence and a Parameter-Space Diagnostic*. Contiene el codigo, los registros de ejecucion y los pesos de los experimentos realizados sobre un modelo ViT-B/16 con adaptadores LoRA entrenado de forma federada (FedAvg) para clasificacion de imagenes medicas.

El archivo permite reproducir todas las tablas y figuras del articulo, asi como auditar procedimientos de *machine unlearning* federado: verificacion de evidencia de pertenencia mediante ataques de *membership inference*, diagnosticos en el espacio de parametros, controles de respuesta conocida y comparativas frente a referencias emparejadas. Los experimentos cubren seis conjuntos de datos (PathMNIST, DermaMNIST, BloodMNIST, OrganAMNIST, CAMELYON17-WILDS e ISIC 2019) y 18 federaciones auditadas con tres semillas.

Es relevante ahora porque la eliminacion de datos en modelos entrenados de forma federada es un requisito regulatorio creciente (por ejemplo, derecho al olvido en datos clinicos), y este repositorio aporta un marco metodologico con controles positivos y negativos para evaluar si un procedimiento de *unlearning* elimina de verdad la influencia de un cliente retirado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (`vit_base_patch16_224` de `timm`) con adaptadores LoRA, entrenado con FedAvg |
| Parametros totales | no disponible (el repositorio incluye pesos de ViT-B/16 con LoRA, pero no se declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, imagenes de 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | archivos `.pt` empaquetados en ZIP (`mediforget_weights_core.zip`, `mediforget_weights_rounds.zip`, `mediforget_weights_check.zip`) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer ViT-B/16 preentrenado (`vit_base_patch16_224`, descargado via `timm` desde Hugging Face Hub) al que se inyectan adaptadores LoRA. El entrenamiento es federado con agregacion FedAvg: cada cliente entrena localmente sus adaptadores y el servidor agrega las actualizaciones por ronda. Los clientes se definen segun la procedencia de los datos; en ISIC 2019, por ejemplo, las tres colecciones de origen (`bcn`, `ham10000`, `msk`) actuan como tres clientes distintos.

Sobre esa base federada se implementan y auditan varios procedimientos: retraining completo, *unlearning* por eliminacion de adaptadores, MediForget, FedEraser (reentrenamiento repetido con actualizaciones por ronda y calibracion posterior) y una regla de borrado proyectivo. El repositorio incluye ademas una etapa de *repair* con barrido de presupuesto (1 y 5) y de ratio de borrado. La evaluacion combina ataques de *membership inference* (incluido LiRA), medidas en el espacio de parametros, referencias emparejadas reentrenadas desde el modelo inicial del original y federaciones de respuesta conocida como controles positivos. Todo el codigo se ejecuto con Python 3.13 sobre una unica GPU NVIDIA RTX 5000 Ada.

## Capacidades

- Clasificacion de imagenes medicas en seis conjuntos: PathMNIST, DermaMNIST, BloodMNIST, OrganAMNIST, CAMELYON17-WILDS e ISIC 2019.
- Entrenamiento federado reproducible con FedAvg y registro por cliente (`contribution/tracing.py`).
- Procedimientos de *machine unlearning* federado: eliminacion de adaptadores, MediForget, FedEraser y borrado proyectivo.
- Auditoria de privacidad mediante *membership inference* (ataque base y LiRA) con caches de probabilidades por muestra.
- Diagnosticos en el espacio de parametros y controles de respuesta conocida (federaciones DermaMNIST e ISIC 2019).
- Generacion automatica de tablas y figuras del manuscrito a partir de los registros almacenados, sin intervencion manual.
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Reproduccion de resultados de investigacion: ejecutar los scripts de `mediforget/audit/` sobre los registros almacenados regenera todas las tablas y figuras del manuscrito sin GPU ni datos, lo que permite verificar cada numero publicado.
- Auditoria de privacidad en modelos clinicos federados: usar los ataques de *membership inference* y las caches de probabilidades para medir cuanto recuerda un modelo de un cliente retirado antes y despues del *unlearning*.
- Validacion de procedimientos de borrado antes de produccion: comparar retraining completo, eliminacion de adaptadores, MediForget y FedEraser con referencias emparejadas para decidir que metodo cumple los requisitos de eliminacion de datos.
- Diseno de controles positivos: las federaciones de respuesta conocida (DermaMNIST e ISIC 2019) sirven de plantilla para calibrar la sensibilidad de un ataque de pertenencia en un despliegue propio.
- Investigacion en aprendizaje federado con LoRA: reutilizar `fedlib/` y `fedmed_core/` como base para experimentos de FedAvg con adaptadores de bajo rango en imagenes medicas.
- Formacion y revision metodologica: el codigo y los registros documentados permiten auditar el flujo completo (trazabilidad por cliente, retraining, unlearning, repair y evaluacion) en un contexto academico o de revision regulatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la estructura de los registros y los scripts que generan las tablas del manuscrito, pero no incluye cifras de rendimiento, exactitud ni metricas de ataque en el texto proporcionado.

## Requisitos de hardware

- Entorno de referencia: Python 3.13 sobre una unica GPU NVIDIA RTX 5000 Ada (48 GB de VRAM).
- Parte A (tablas, figuras y manuscrito desde registros): no requiere GPU, ni pesos, ni conjuntos de datos; solo el archivo `mediforget_code.zip` (16 MB).
- Pesos: `mediforget_weights_core.zip` (1,4 GB), `mediforget_weights_rounds.zip` (3,5 GB) y `mediforget_weights_check.zip` (39 MB); el repositorio completo ocupa 5,0 GB.
- VRAM estimada para inferencia con ViT-B/16 en 224x224: no disponible de forma explicita; el modelo base ronda los 86 M de parametros, por lo que cabe en GPU de consumo, aunque no se documenta una estimacion en el repositorio.
- Opciones de despliegue: scripts Python propios (`train.py`, `verification/evaluator.py`, `scripts/run_sensitivity_grid.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Dependencias externas: `pdflatex` y `bibtex` para compilar el manuscrito; descarga de pesos preentrenados de `timm` desde Hugging Face Hub en el primer uso.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de proposito general y no se han identificado en la informacion proporcionada alternativas comparables de *machine unlearning* federado en imagenes medicas con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo listo para inferencia generica: es un archivo de investigacion con codigo, registros y pesos de experimentos; no incluye pipeline de produccion ni model card de uso.
- Los conjuntos de datos no se distribuyen: MedMNIST v2, CAMELYON17-WILDS e ISIC 2019 deben descargarse por separado, y el acceso a ISIC 2019 puede requerir registro en el challenge.
- Los resultados dependen de los registros almacenados y de las semillas fijadas (tres semillas por federacion); no se documenta generalizacion fuera de los seis conjuntos evaluados.
- Al tratarse de un trabajo anonimo (`fl-audit-anon`), el estado de revision del manuscrito y la version definitiva de los resultados no se indican en la model card.
- Licencia MIT: permite uso comercial y modificacion, pero la responsabilidad sobre el uso clinico de los modelos derivados recae en el usuario; no se documentan garantias ni validacion clinica.
- Los pesos se empaquetan en archivos ZIP de varios GB y se descomprimen en las carpetas de ejecucion; hay que gestionar espacio en disco y rutas correctamente.
- El repositorio no declara sesgos, tasas de alucinacion ni limitaciones de idioma porque el modelo no procesa texto; no hay documentacion de sesgos en los conjuntos de imagenes medicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fl-audit-anon/fl-unlearning-audit
- MedMNIST v2: https://medmnist.com
- CAMELYON17-WILDS: https://wilds.stanford.edu
- ISIC 2019 Challenge: https://challenge.isic-archive.com/landing/2019/
- Manuscrito y estilo TMLR: incluidos en `mediforget/audit/tmlr/` del archivo `mediforget_code.zip` (no se proporciona URL externa)
