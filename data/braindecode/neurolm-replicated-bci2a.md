# braindecode/neurolm-replicated-bci2a

## Resumen

`braindecode/neurolm-replicated-bci2a` es un checkpoint de replicación supervisada del modelo NeuroLM, una foundation model multimodal que conecta señales EEG con lenguaje natural, entrenado y evaluado dentro del entorno NeuralBench sobre el conjunto BCI Competition IV-2a en una tarea de imaginería motora (`motor_imagery`). Lo publica la organización Braindecode y está asociado al paper "NeuroLM: A Universal Multi-Task Foundation Model for Bridging the Gap between Language and EEG Signals" (ICLR 2025, arXiv:2409.00101).

El checkpoint parte del modelo preentrenado permisivo `VQ.pt` (mirror en `braindecode/neurolm-vq-pretrained`) y se ajusta de forma supervisada con una división cruzada entre sujetos (SklearnSplit por `subject`, val=0.2, test=0.2) sobre ventanas de 3,0 s a 200 Hz que comienzan en el segundo 2,5. El modelo tiene 87.876.484 parámetros totales y su relevancia radica en que establece una línea base reproducible y auditable para evaluar foundation models de EEG en condiciones estandarizadas, un campo donde las comparativas suelen estar sesgadas por protocolos de evaluación heterogéneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeuroLM (modelo fundacional texto-EEG con tokenizador VQ sobre señales; detalles internos no disponibles) |
| Parametros totales | 87.876.484 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 351,54 MB) |

Parámetros adicionales relevantes del protocolo: frecuencia de muestreo 200,0 Hz, ventana de 3,0 s con inicio en 2,5 s, 50 épocas máximas, early stopping con paciencia 15 sobre `val/bal_acc`, semilla subida 34 (mejor de tres semillas: 33, 34 y 35).

## Arquitectura y entrenamiento

NeuroLM se presenta en el paper como un modelo fundacional multitarea universal que tiende un puente entre señales EEG y lenguaje. El flujo de entrenamiento de este checkpoint arranca de un modelo preentrenado compartido, `VQ.pt`, que actúa como base permisiva (CC-BY-4.0) y emplea un mecanismo de cuantización vectorial (VQ) para convertir las señales EEG en tokens compatibles con el modelado de lenguaje. Sobre esa base se aplica un ajuste supervisado específico para la tarea de imaginería motora de BCI Competition IV-2a.

El protocolo de evaluación es cruzado entre sujetos: el conjunto se particiona por `subject` con 20 % de validación y 20 % de test, lo que impide que el modelo vea datos del mismo sujeto durante el entrenamiento. La optimización se ejecuta con PyTorch Lightning y sigue el esquema de NeuralBench (`exca`), con commits registrados de `braindecode` (7b062b84f0b71730967f36e7dde620da3a297d75) y de `neuralbench`/`neuraltrain` (a70d83f546228b706e474f8d3342e82c2894f63e). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de imaginería motora a partir de señales EEG en ventanas de 3,0 s a 200 Hz (clase `motor_imagery`).
- Representación de señales EEG como tokens discretos mediante un tokenizador VQ.
- Evaluación bajo partición cruzada entre sujetos, pensada para medir generalización a sujetos no vistos.
- Integración con el ecosistema Braindecode y con el framework NeuralBench/neuraltrain para reproducción de experimentos.
- Capacidades de generación de lenguaje: no verificables con la información disponible (el checkpoint subido está orientado a la tarea supervisada de clasificación).
- Tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación reproducible en EEG: sirve como línea base pública para comparar nuevos modelos de imaginería motora bajo el protocolo NeuralBench con partición cruzada entre sujetos, evitando resultados no comparables por particiones dependientes del sujeto.
- Desarrollo de interfaces cerebro-computadora (BCI) de laboratorio: el modelo puede utilizarse como componente de clasificación de intenciones motoras en prototipos académicos que ya dispongan de pipelines de adquisición compatibles con Braindecode.
- Auditoría de foundation models de EEG: al publicar checkpoint, configuración y reglas del split, permite reproducir métricas y detectar diferencias entre resultados de paper y resultados en condiciones estandarizadas.
- Benchmarking de tokenizadores neuronales: comparar variantes del tokenizador VQ (`VQ.pt`) frente a alternativas midiendo `bal_acc` y `auroc` sobre el mismo split.
- Educación y formación técnica: el repo, con `config.yaml` y commits fijados, sirve como ejemplo completo de ajuste supervisado de un modelo fundacional multimodal en un framework de benchmark.
- Evaluación de estrategias de adaptación: probar ajuste fino completo frente a congelación de capas o adaptadores sobre un modelo base de ~88 M de parámetros en un caso de estudio concreto y bien documentado.
- Análisis de generalización entre sujetos: estudiar la caída de rendimiento cuando el modelo se aplica a sujetos no vistos, usando las métricas publicadas (media de 3 semillas) como referencia.

## Benchmarks y rendimiento

| Metrica | Semilla subida (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3550 | 0,3524 ± 0,0031 |
| `test/bal_acc` | 0,3550 | 0,3524 ± 0,0031 |
| `test/f1_score_macro` | 0,2985 | 0,2788 ± 0,0408 |
| `test/f1_score_micro` | 0,3550 | 0,3524 ± 0,0031 |
| `test/auroc` | 0,5948 | 0,5928 ± 0,0221 |
| `test/auprc` | 0,3418 | 0,3389 ± 0,0143 |
| `test/loss` | 1,3838 | 1,4534 ± 0,1529 |
| `val/bal_acc` | 0,3889 | 0,3793 ± 0,0085 |

La model card menciona benchmarks del paper en TUAB, TUEV y SEED para las variantes NeuroLM-B, NeuroLM-L y NeuroLM-XL (tablas 2 y 3 del paper), pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 87,9 M de parámetros y 351,54 MB de checkpoint en PyTorch Lightning, la huella en memoria en precisión de entrenamiento ronda el orden de un GB; no hay datos oficiales de consumo.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es manejable en GPUs de consumo (por ejemplo, gamas RTX con 8-16 GB), aunque la información proporcionada no lo confirma.
- Opciones de despliegue: el artefacto es un checkpoint de PyTorch Lightning con `config.yaml` de NeuralBench/exca; no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas en BCI2a (protocolo NeuralBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroLM replicado (este repo) | 87.876.484 | no disponible | acc 0,3524 ± 0,0031; auroc 0,5928 ± 0,0221 (media de 3 semillas) | CC-BY-4.0 | Checkpoint público en Hugging Face |
| NeuroLM-B / L / XL (paper) | no disponible en la informacion | no disponible | Valores no incluidos en la informacion; el paper reporta TUAB, TUEV y SEED | no disponible | Paper ICLR 2025 |
| Otros modelos de NeuralBench no disponibles | no disponible | no disponible | no disponible | no disponible | no disponible |

Advertencia del autor: NeuralBench evalúa bajo preprocesado estandarizado y particiones cruzadas entre sujetos (o predefinidas por estudio); los resultados no son directamente comparables con configuraciones del paper dependientes del sujeto o dentro del mismo sujeto. Además, los modelos fundacionales entrenados desde cero sin pesos publicados suelen rendir cerca del azar en este protocolo.

## Limitaciones y advertencias

- Rendimiento bajo: `test/acc` de 0,3524 ± 0,0031 y `auroc` de 0,5928 ± 0,0221 en la media de 3 semillas; `f1_score_macro` de 0,2788 ± 0,0408 indica un desempeño desigual entre clases.
- El modelo no generaliza bien entre sujetos en este protocolo; no es apto como sistema BCI en producción sin adaptación al usuario.
- No hay información sobre sesgos, idiomas ni comportamiento fuera de la tarea de imaginería motora de BCI2a.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base `VQ.pt` también declarado CC BY 4.0; verificar condiciones del upstream antes de uso comercial.
- El repo pesa 0,4 GB y no incluye documentación de inferencia más allá del checkpoint y el YAML de configuración; el despliegue requiere el entorno Braindecode/NeuralBench.
- Las métricas del paper (TUAB, TUEV, SEED) no aparecen en la información disponible, por lo que no se pueden contrastar con las de este checkpoint.
- Riesgo de alucinación: el checkpoint subido está orientado a clasificación; no aplica una evaluación de generación de texto en este contexto.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/neurolm-replicated-bci2a
- Modelo base preentrenado (mirror): https://huggingface.co/braindecode/neurolm-vq-pretrained
- Paper NeuroLM (arXiv:2409.00101): https://arxiv.org/abs/2409.00101
- Pull request de Braindecode: https://github.com/braindecode/braindecode/pull/2143
