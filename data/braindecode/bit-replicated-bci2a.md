# braindecode/bit-replicated-bci2a

## Resumen

BIT (replicated on BCI2a) es un checkpoint de replicación supervisada del modelo BIT, publicado por el proyecto braindecode dentro de NeuralBench, una iniciativa de evaluación estandarizada de modelos de EEG y neurotecnología. El modelo se ha entrenado desde cero sobre el conjunto BCI Competition IV-2a, una tarea clásica de imaginería motora con señales EEG de cuatro clases, y se distribuye como checkpoint de PyTorch Lightning.

Se trata de un modelo de pequeño tamaño (6.954.976 parámetros totales) orientado específicamente a la decodificación de señales cerebrales, no a procesamiento de lenguaje o visión general. Su relevancia no reside en el rendimiento absoluto —cercano al azar en el protocolo cross-subject estándar— sino en su valor como referencia reproducible y pública para comparar implementaciones de investigación en BCI bajo un protocolo común (mismo preprocesado, mismos splits, misma métrica).

La ficha describe el checkpoint tal y como se publica: sus especificaciones técnicas, el protocolo de entrenamiento y evaluación, los resultados obtenidos y las precauciones a tener en cuenta al interpretarlo o reutilizarlo en entornos de investigación o prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de red neuronal para EEG, proponiblemente transformer/CNN segun el PR braindecode#2154; la model card no detalla la arquitectura) |
| Parametros totales | 6.954.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido NLP; ventana de señal: `start=2.5 s`, `duration=3.0 s`, `sfreq=50.0 Hz` (150 muestras por ventana) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch fp32) |
| Idiomas soportados | No aplica (modelo de EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 27,86 MB, SHA256 `8ef5da5ce4aac27692b4f70595f3af58553af903231394522306212b84f18338`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a una replicación supervisada de BIT (`braindecode/braindecode#2154`) entrenada con NeuralBench sobre BCI Competition IV-2a (Tangermann et al., tarea `motor_imagery`). El modelo se ha inicializado aleatoriamente desde cero, sin cargar pesos preentrenados de ningún modelo upstream.

El protocolo de entrenamiento especifica: split cross-subject mediante `SklearnSplit` por `subject` con `val=0.2` y `test=0.2`; ventana de señal `sfreq=50 Hz`, `start=2.5 s`, `duration=3.0 s`; hasta 60 épocas con early stopping (paciencia 15) sobre `val/bal_acc`; y seed 35 como checkpoint mejor de una ejecución con tres seeds (`33, 34, 35`) en `wave2b/bit_bci2a`. No se mencionan técnicas de RLHF, DPO ni otras innovaciones específicas de decodificación (como decodificación especulativa).

El trabajo de referencia del modelo original es "BIT: A cross-species neural foundation model for end-to-end speech decoding" (ICLR 2026, arXiv:2511.21740), aunque este repositorio implementa una adaptación supervisada al problema de imaginería motora en EEG humano.

## Capacidades

- Clasificación de señales EEG en la tarea de imaginería motora del dataset BCI Competition IV-2a (cuatro clases).
- Procesamiento de ventanas de señal de 3,0 s a 50 Hz de frecuencia de muestreo.
- Inferencia a nivel de ventana individual con métricas estándar (accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC).
- Entrenamiento reproductible: el repositorio incluye el fichero `config.yaml` completo de NeuralBench/`exca` para regenerar el experimento.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en decodificación de imaginería motora: punto de partida reproducible para experimentar con arquitecturas BIT bajo un protocolo cross-subject estandarizado (ventana de 3 s, 50 Hz, splits por sujeto), útil para benchmarks académicos.
- Evaluación comparativa de modelos BCI: sirve como referencia "desde cero" (sin pretraining) frente a modelos preentrenados o fine-tuned, aislando el efecto de la inicialización y del pretraining en tareas de motor imagery.
- Reproducción de experimentos de NeuralBench: el `config.yaml` y los hashes de commits permiten regenerar exactamente los resultados reportados para validar nuevas implementaciones de frameworks de EEG.
- Selección de arquitecturas para pipelines BCI: dado el tamaño reducido (6,95 M parámetros), el modelo cabe fácilmente en entornos de cómputo modestos y sirve como baseline ligero para comparar contra modelos mayores en tareas de imagineria motora.
- Formación y docencia: ejemplo didáctico de flujo end-to-end (preprocesado, splitting cross-subject, métricas balanced) con artefactos auditables (checkpoint, config, hashes).
- Integración en prototipos de neurotecnología: puede ser punto de partida para experimentar con clasificación de señales cerebrales en entornos controlados, siempre que se asuma su rendimiento limitado (cerca del azar en el split actual).

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint (seed 35) y la media de tres seeds:

| Metrica | Seed 35 | Media ± STD (n=3) |
|---|---:|---:|
| `test/acc` | 0,3967 | 0,3854 ± 0,0146 |
| `test/bal_acc` | 0,3967 | 0,3854 ± 0,0146 |
| `test/f1_score_macro` | 0,3877 | 0,3728 ± 0,0168 |
| `test/f1_score_micro` | 0,3967 | 0,3854 ± 0,0146 |
| `test/auroc` | 0,6644 | 0,6525 ± 0,0163 |
| `test/auprc` | 0,3970 | 0,3810 ± 0,0198 |
| `test/loss` | 1,3147 | 1,3315 ± 0,0263 |
| `val/bal_acc` | 0,3993 | 0,4204 ± 0,0183 |

Nota importante: los resultados de la model card corresponden a un protocolo cross-subject desde cero, no comparables con configuraciones within-subject o dependientes del sujeto. La propia model card advierte que modelos entrenados desde cero sin pesos publicados suelen rendir cerca del azar (para 4 clases, ~25 % de accuracy aleatoria). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,95 M parámetros en fp32, el checkpoint ocupa 27,86 MB y la inferencia cabe en cualquier GPU consumer reciente o incluso en CPU.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100), aunque el modelo es tan pequeño que no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, ampliamente (incluso en iGPU y CPU).
- Opciones de despliegue: PyTorch / PyTorch Lightning (formato nativo `best.ckpt`), exportación a TorchScript u ONNX recomendada para producción; no se distribuye GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BIT (replicated BCI2a, este repo) | 6,95 M | Ventana EEG 3 s / 50 Hz | MIT | Hugging Face (braindecode) | Entrenado desde cero, protocolo cross-subject |
| BIT original (ICLR 2026) | No disponible | Tareas de speech decoding | No disponible | No disponible | Referencia paper arXiv:2511.21740; no entrenado para motor imagery |
| Otros modelos NeuralBench / braindecode | No disponible | No disponible | No disponible | Repositorio braindecode | No se dispone de datos comparativos concretos en la información proporcionada |

No se han encontrado comparativas numéricas publicadas frente a otros modelos BCI en la información disponible.

## Limitaciones y advertencias

- Rendimiento limitado: accuracy 0,3967 en test (4 clases) está cerca del azar en un split cross-subject; no debe usarse como modelo productivo sin ajuste o fine-tuning.
- Protocolo específico: los resultados solo son válidos bajo el protocolo NeuralBench (preprocesado y splits estandarizados). Cualquier cambio en el pipeline invalida la comparación.
- Entrenado desde cero: al no cargar pesos preentrenados, el modelo no aprovecha las ventajas de los foundation models de EEG o de speech.
- Sin soporte de texto ni multimodalidad: no es un modelo de lenguaje; no debe integrarse en pipelines NLP ni de visión.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre rendimiento ni idoneidad en entornos clínicos o de producción.
- Riesgo de sobreajuste a la tarea y dataset específicos (BCI Competition IV-2a, 4 clases, imaginería motora): no se garantiza generalización a otros datasets, tareas o sujetos.
- Sin datos sobre sesgos, idiomas (no aplica) ni limitaciones por contexto natural (no es modelo NLP); la principal advertencia es interpretar sus métricas como referencia de investigación, no como capacidad real.
- La ficha del modelo no documenta detalles arquitectónicos (tipo de capas, mecanismos de atención, etc.), lo que limita la reproducibilidad independiente más allá del `config.yaml`.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/bit-replicated-bci2a
- Repositorio braindecode y PR: https://github.com/braindecode/braindecode (issue/PR #2154)
- Paper BIT (ICLR 2026): https://arxiv.org/abs/2511.21740 (DOI: 10.48550/arXiv.2511.21740)
- Dataset BCI Competition IV-2a (Tangermann et al.): referencia citada en la model card, sin URL directa proporcionada.
- NeuralBench / neuraltrain: repositorio del ecosistema braindecode (referenciado en la model card).
