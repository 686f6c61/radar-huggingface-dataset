# luisagreda-aidev/zenith-medfound

## Resumen

Zenith-MedFound es una familia de modelos fundacionales de visión artificial para imagen médica desarrollada por Luis Eduardo Agreda González (1Quant Labs, Caracas, Venezuela). Su propuesta central es radical: modelos de clasificación de imagen médica con menos de un megabyte de parámetros (entre 250.716 y 1.231.007 parámetros) que cubren las 12 modalidades del benchmark MedMNIST+ (blood, derma, retina, entre otras) con un backbone compartido de resolución continua y arquitectura de "celdas neuronales algebraicas con bucles" (looped algebraic neural cells).

El modelo resuelve el problema del despliegue de IA médica en entornos con recursos muy limitados (edge, CPU sin GPU, dispositivos de bajo consumo), ofreciendo checkpoints en `.safetensors` y `.pt`, además de 36 modelos ONNX independientes en FP32, INT8 dinámico y `.onnx.gz` para actualizaciones OTA. La compresión declarada frente a MedViTV2-L (162,9 M de parámetros) llega a 548x en el checkpoint `v5` de 297K y a 1.352x en el artefacto ONNX INT8 de 470,6 KB.

Es relevante porque combina una huella mínima con verificación formal en Lean 4 (66 teoremas, 0 `sorry`) y benchmarks de inferencia en CPU (30,93 FPS con batch 1 para `Zenith v5` FP32 en ONNX Runtime), lo que lo sitúa en una categoría poco habitual: modelos fundacionales médicos diseñados explícitamente para hardware sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de bucles con celdas algebraicas (looped algebraic neural cells); backbone multigrid de resolución continua; variante alternativa ConvNeXtMedFound |
| Parametros totales | 250.716 (`convnext_medfound_251k`), 296.487 (`zenith_medfound_v5_297k`), 1.231.007 (`zenith_medfound_v55_1m2_dr`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen; entrada 224x224 en los ONNX) |
| Tipos de cuantizacion | FP32, INT8 dinámico (ONNX Runtime); pesos PyTorch en `.safetensors` y `.pt` |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa texto, solo imagen) |
| Licencia | MIT |
| Formato de pesos | `.safetensors`, `.pt`, `.onnx`, `.onnx.gz` |

## Arquitectura y entrenamiento

Zenith-MedFound se basa en un backbone multigrid de resolución continua compartido entre las 12 modalidades de MedMNIST+, con cabeceras de clasificación específicas por conjunto de datos. La variante principal, `ZenithMedFoundV5`, emplea celdas neuronales algebraicas con bucles (15 capas de evaluación en `base_dim=26`), mientras que `ConvNeXtMedFound` sirve como ablación emparejada con `base_dim=20`. Los modelos ONNX exportan los kernels D4 plegados con una diferencia máxima absoluta inferior a 5e-5 respecto al FP32 de PyTorch.

El entrenamiento se realizó estrictamente sobre el 100 % de las particiones oficiales `train` de MedMNIST+, con 518.175 imágenes en resoluciones de 28², 64², 128² y 224², sin fuga de `val` ni `test`. La model card distingue dos fases: una Fase 1 de preentrenamiento conjunto de 12 modalidades (checkpoints publicados en este repositorio, con AUC medio de validación de 0,9227 a 0,9279 en zero-shot) y una Fase 2 de especialización por dataset que debe reproducirse ejecutando `finetune_assault.py --save_ckpt` desde el repositorio de GitHub. La variante `v5.5` incorpora Domain Randomization (+DR). La verificación formal en Lean 4 cubre 66 teoremas sin `sorry`, según los badges del repositorio.

## Capacidades

- Clasificación de imágenes médicas en 12 modalidades de MedMNIST+: `bloodmnist` (8 clases), `dermamnist` (7 clases), `retinamnist` (5 clases) y el resto de conjuntos del benchmark.
- Inferencia en CPU sin GPU mediante ONNX Runtime (30,93 FPS con batch 1 y 35,56 FPS con batch 8 para `Zenith v5` FP32).
- Cuantización INT8 dinámica para despliegue OTA con artefactos de 470,6 KB (v5) y 1.254,3 KB (v5.5).
- Verificación formal de propiedades matemáticas en Lean 4 (66 teoremas).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni procesamiento de audio o vídeo.

## Casos de uso

- Triaje dermatológico en dispositivos de bajo coste: el modelo `dermamnist` (7 clases, 470,5 KB en INT8) puede ejecutarse en CPU de un dispositivo portátil para preclasificar lesiones cutáneas antes de derivar a especialista, gracias a su huella inferior a 1 MB.
- Análisis de frotis sanguíneos en laboratorios rurales: la cabecera `bloodmnist` (8 clases) permite clasificar células sanguíneas en equipos sin GPU, con un throughput de 30,93 FPS que soporta procesamiento por lotes en tiempo casi real.
- Cribado de retinopatía en entornos con conectividad intermitente: el artefacto ONNX INT8 de 470,3 KB para `retinamnist` (5 clases) se actualiza por OTA y funciona sin conexión persistente.
- Investigación reproducible en IA médica: los checkpoints `.safetensors` verificados bit a bit (`max_abs_diff = 0.0`) frente a los `.pt` originales permiten reproducir los resultados de la Fase 1 y ejecutar la Fase 2 de especialización con `finetune_assault.py --save_ckpt`.
- Validación formal de propiedades de red: los 66 teoremas en Lean 4 permiten auditar propiedades algebraicas del modelo en contextos regulados donde se exige verificación formal.
- Despliegue en pipelines de CI/CD de modelos médicos: los 36 ONNX independientes (3 arquitecturas x 12 modalidades) con verificación en ONNX Runtime CPU facilitan pruebas automatizadas de regresión numérica antes de publicar actualizaciones.
- Benchmarking de eficiencia en el borde: la frontera de Pareto declarada frente a MedViTV2-L (hasta 1.352x de compresión) sirve como referencia para comparar alternativas en dispositivos de recursos limitados.

## Benchmarks y rendimiento

| Modelo | Parametros | AUC Val Fase 1 (12 datasets) | AUC Test Fase 2 (single / Ens3) | Compresion vs MedViTV2-L |
|---|---:|---:|---:|---:|
| `zenith_medfound_v5_297k` | 296.487 | 0,9227 | 0,9355 / 0,9394 | 548x |
| `zenith_medfound_v55_1m2_dr` | 1.231.007 | 0,9279 | 0,9454 / 0,9462 | 132x |
| `convnext_medfound_251k` | 250.716 | 0,9278 | 0,9392 / 0,9400 | 648x |

Rendimiento de inferencia declarado en ONNX Runtime CPU: 30,93 FPS con batch 1 y 35,56 FPS con batch 8 para `Zenith v5` FP32. La model card cita resultados de especialización de la Fase 2 como `RetinaMNIST 0,8051` y `DermaMNIST 0,9563`, reproducibles solo ejecutando el script de fine-tuning desde el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en FP32 para los checkpoints de 250K-297K parámetros; alrededor de 5 MB para el checkpoint de 1,23 M. No requiere GPU.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja relevante.
- Cabe en cualquier GPU de consumo y en CPU de dispositivos embebidos; el artefacto ONNX INT8 de 470,6 KB cabe en microcontroladores con memoria suficiente.
- Opciones de despliegue: ONNX Runtime (CPU, verificado), PyTorch nativo, y carga de `.safetensors` mediante la librería `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 30,93 FPS (batch 1) y 35,56 FPS (batch 8) en CPU para `Zenith v5` FP32 en ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Zenith-MedFound v5 | 296.487 | Imagen 224x224 | AUC Val 0,9227 (12 datasets) | MIT | Hugging Face, GitHub |
| Zenith-MedFound v5.5 | 1.231.007 | Imagen 224x224 | AUC Val 0,9279 (12 datasets) | MIT | Hugging Face, GitHub |
| ConvNeXt-MedFound | 250.716 | Imagen 224x224 | AUC Val 0,9278 (12 datasets) | MIT | Hugging Face, GitHub |
| MedViTV2-L (referencia citada) | 162.900.000 | Imagen médica | No disponible en la informacion | No disponible | No disponible |

La comparativa con MedViTV2-L se limita al dato de compresión de huella (548x a 1.352x); no se han publicado en la información disponible resultados de AUC de MedViTV2-L sobre MedMNIST+ para una comparación directa de rendimiento.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imagen médica: no genera texto, no razona lingüísticamente y no soporta tool calling ni agentes.
- Los checkpoints publicados corresponden a la Fase 1 (preentrenamiento conjunto); los pesos especializados de la Fase 2 con mejores AUC por dataset deben reproducirse ejecutando el script de fine-tuning, no están incluidos directamente.
- Entrenado únicamente sobre MedMNIST+ (518.175 imágenes); la generalización a imágenes clínicas fuera de esa distribución no está documentada.
- Etiqueta de idioma `en`: aunque el modelo no procesa texto, la documentación y metadatos están en inglés.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de dominio; no se documentan métricas de calibración ni intervalos de confianza.
- Uso clínico: no se declara validación regulatoria (CE, FDA) ni ensayos clínicos; el uso en diagnóstico real requiere validación adicional.
- Licencia MIT permite uso comercial sin restricciones declaradas, pero la responsabilidad sobre decisiones clínicas recae en el integrador.
- La verificación formal en Lean 4 cubre propiedades matemáticas del modelo, no la corrección clínica de las predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/zenith-medfound
- Preprint (Zenodo DOI): https://doi.org/10.5281/zenodo.25131443
- Repositorio GitHub: https://github.com/luisagreda-aidev/zenith
- Pruebas Lean 4: https://github.com/luisagreda-aidev/zenith/blob/master/formal_lean/ZenithMath/Verification.lean
- Benchmark ONNX CPU: `onnx/edge_cpu_onnx_benchmark.json` (en el repositorio de Hugging Face)
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
