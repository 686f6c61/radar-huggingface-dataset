# leiyeliu/H2S

## Resumen
H2S (Hear to See) es el conjunto de checkpoints oficiales en PyTorch para el método de segmentación de instancias audiovisual en vídeo presentado en el artículo "Hear to See: Discerning Stateful Listening for Audio-Visual Instance Segmentation", aceptado en ACM Multimedia 2026 y desarrollado por Leiye Liu y colaboradores (Universidad de Tecnología de Dalian, Universidad de Ciencia y Tecnología de Shandong, entre otros). El modelo resuelve un problema específico: identificar qué objetos de un vídeo emiten sonido y seguir sus máscaras de píxeles a lo largo del tiempo.

El repositorio contiene tres variantes entrenadas con backbone visual ResNet-50 (preentrenado en ImageNet y en COCO) y Swin-L (preentrenado en COCO), con un peso conjunto de aproximadamente 1,5 GB. La propuesta técnica se apoya en dos módulos: un Acoustic-Semantic Projector que asocia sonidos solapados con objetos concretos y un Asynchronous Dynamics Modulator que mantiene las trayectorias cuando audio y movimiento se desincronizan.

Es relevante porque ofrece pesos reproducibles y una configuración de referencia (YAML + script de evaluación sobre Detectron2) para un benchmark concreto, AVISeg, donde la variante Swin-L alcanza 55,06 FSLA, 72,27 HOTA y 55,38 mAP. El modelo está pensado para investigación, no como pipeline de producción listo para usar: requiere preprocesado de audio con MixIT y VGGish, que se distribuyen por separado.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de segmentación audiovisual (extensión de AVISeg sobre Detectron2) con backbone visual ResNet-50 o Swin-L, proyector acústico-semántico y modulador de dinámica asíncrona |
| Parámetros totales | No disponible (tres checkpoints: ~1,5 GB en total en el repositorio) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa fotogramas de vídeo con 8 vectores VGGish de 128 dimensiones por fotograma) |
| Tipos de cuantización | No disponible (checkpoints `.pth` en PyTorch, sin versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | No disponible (no aplica: modelo de visión y audio, no de texto) |
| Licencia | No disponible |
| Formato de pesos | `.pth` (PyTorch); verificación mediante `SHA256SUMS` |

## Arquitectura y entrenamiento
H2S parte de la arquitectura AVISeg integrada en Detectron2 y le añade dos componentes. El Acoustic-Semantic Projector alinea características acústicas (vectores VGGish de 128 dimensiones, ocho por fotograma, extraídos de fuentes separadas con MixIT) con características semánticas visuales para asignar cada sonido a la instancia que lo produce. El Asynchronous Dynamics Modulator mantiene la identidad de los tracks cuando la señal sonora y el movimiento del objeto no coinciden temporalmente.

El backbone visual es ResNet-50 con preentrenamiento ImageNet o COCO, y Swin-L con preentrenamiento COCO. El entorno de referencia es Python 3.10, PyTorch 2.7.1, CUDA 12.8 y tres extensiones CUDA personalizadas. No se han publicado en la información proporcionada el número de tokens (no aplica), la composición del dataset de entrenamiento ni detalles de RLHF/DPO.

## Capacidades
- Segmentación de instancias audiovisual en vídeo: localiza objetos con máscaras de píxeles y decide cuáles emiten sonido.
- Seguimiento temporal de instancias (tracking) con asociación de sonidos solapados a objetos individuales.
- Manejo de desincronización entre audio y movimiento mediante el Asynchronous Dynamics Modulator.
- Evaluación reproducible en AVISeg con métricas FSLA, HOTA y mAP.
- Extracción de características acústicas a partir de fuentes separadas con MixIT y VGGish (preprocesado externo).
- No soporta generación de texto, tool calling, agentes, visión-lenguaje, matemáticas ni razonamiento simbólico.
- No se declaran capacidades multilingües: el modelo opera sobre vídeo y audio, sin texto.

## Casos de uso
- Investigación en segmentación audiovisual: reproducir los resultados del paper sobre AVISeg con los YAML y checkpoints oficiales, útil para comparar variantes de backbone (ResNet-50 vs Swin-L) en condiciones controladas.
- Análisis de fuentes sonoras en vídeo: dado un clip con varios objetos que emiten sonido simultáneamente, el Acoustic-Semantic Projector asocia cada fuente a su instancia, aplicable a estudios de acústica o edición audiovisual.
- Postproducción y etiquetado semiautomático: generar máscaras por instancia de objetos sonoros para rotoscopia o efectos de sonido dirigidos.
- Robótica e interacción multimodal: localizar qué objeto produce un sonido en la escena para guiar la atención del agente, siempre con preprocesado VGGish compatible.
- Análisis de material de vigilancia o rodaje: localizar y seguir en el tiempo fuentes sonoras concretas (alarmas, voces) con sus máscaras de píxeles.
- Benchmarking de nuevos métodos: usar los checkpoints H2S como línea base pública con métricas FSLA, HOTA y mAP sobre el split de test de AVISeg.
- Estudio de sincronía audiovisual: evaluar cómo se degradan los tracks en escenarios con desfase entre audio y vídeo, aprovechando el modulador de dinámica asíncrona.

## Benchmarks y rendimiento
Resultados publicados por el autor en el split de test de AVISeg (verificar con `SHA256SUMS` los checkpoints):

| Backbone | Preentrenamiento | FSLA | HOTA | mAP |
|---|---|---:|---:|---:|
| ResNet-50 | ImageNet | 45,96 | 63,32 | 43,21 |
| ResNet-50 | COCO | 47,58 | 65,70 | 48,54 |
| Swin-L | COCO | 55,06 | 72,27 | 55,38 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks que no sean los del split de test de AVISeg. No se dispone de comparaciones numéricas con métodos externos en esta ficha.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Los checkpoints suman ~1,5 GB; con ResNet-50 cabe razonablemente en GPUs de 8–12 GB dependiendo de la resolución de fotograma y del batch de inferencia; Swin-L requiere más memoria (orientativo: 16 GB o más).
- GPUs recomendadas: no indicadas por el autor. El entorno de referencia usa CUDA 12.8 con PyTorch 2.7.1 y Detectron2.
- Cabe en GPU de consumo: sí para ResNet-50 (RTX 3060/4060 Ti 8–16 GB), siempre que se ajuste el batch y la resolución; Swin-L es más exigente.
- Opciones de despliegue: no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI. El flujo oficial es `train_net.py --eval-only` sobre Detectron2 con los YAML correspondientes.
- Latencia y throughput: no disponibles. Requiere tres extensiones CUDA personalizadas y preprocesado de audio externo por fotograma (8 vectores VGGish de 128 dimensiones).

## Comparativa con modelos similares
| Modelo | Tipo | Backbone | Benchmarks (AVISeg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2S (R50-IN) | Segmentación audiovisual | ResNet-50 | FSLA 45,96 / HOTA 63,32 / mAP 43,21 | No disponible | Hugging Face (repo leiyeliu/H2S) |
| H2S (R50-COCO) | Segmentación audiovisual | ResNet-50 | FSLA 47,58 / HOTA 65,70 / mAP 48,54 | No disponible | Hugging Face (repo leiyeliu/H2S) |
| H2S (Swin-L-COCO) | Segmentación audiovisual | Swin-L | FSLA 55,06 / HOTA 72,27 / mAP 55,38 | No disponible | Hugging Face (repo leiyeliu/H2S) |

Comparativa con AVISeg y otros métodos de segmentación audiovisual: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Licencia no declarada en el repositorio de Hugging Face ni en la model card; el uso comercial no está autorizado explícitamente y conviene consultar al autor antes de publicar o distribuir derivados.
- Los resultados se limitan al split de test de AVISeg; el rendimiento puede diferir con otras categorías de objetos, condiciones de grabación o pipelines de audio distintos.
- Dependencia estricta del formato AVISeg: fotogramas de vídeo con ocho vectores VGGish de 128 dimensiones por fotograma provenientes de fuentes separadas con MixIT, y los modelos de dataset y preprocesado se distribuyen por separado.
- Riesgo de alucinación/asociación errónea: el Acoustic-Semantic Projector puede asignar un sonido a un objeto equivocado cuando hay fuentes solapadas; el modulador de dinámica asíncrona mitiga, no elimina, este fallo.
- Advertencia operativa: entorno muy específico (Python 3.10, PyTorch 2.7.1, CUDA 12.8, Detectron2, tres extensiones CUDA), lo que dificulta la portabilidad a otros stacks.
- Repositorio con baja adopción (0 descargas, 1 like en el momento de la consulta) y sin pipeline declarado en Hugging Face; no es un checkpoint "listo para producción".
- No se reportan sesgos ni análisis de robustez ante dominios fuera del distribuido en AVISeg.

## Enlaces
- Checkpoint y model card en Hugging Face: https://huggingface.co/leiyeliu/H2S
- Repositorio de código e instrucciones: https://github.com/leiyeliu/H2S
- Instalación: https://github.com/leiyeliu/H2S#installation
- Preprocesado de audio: https://github.com/leiyeliu/H2S#audio-preprocessing
- Evaluación: https://github.com/leiyeliu/H2S#evaluation
- Dataset AVISeg: https://github.com/ruohaoguo/avis
- Paper (arXiv:2608.03264): https://arxiv.org/abs/2608.03264
- DOI ACM Multimedia 2026: https://doi.org/10.1145/3767308.3834908
- Sumas de verificación SHA256: https://huggingface.co/leiyeliu/H2S/resolve/main/SHA256SUMS?download=true
- Pesos R50-IN: https://huggingface.co/leiyeliu/H2S/resolve/main/H2S_R50_IN.pth?download=true
- Pesos R50-COCO: https://huggingface.co/leiyeliu/H2S/resolve/main/H2S_R50_COCO.pth?download=true
- Pesos Swin-L-COCO: https://huggingface.co/leiyeliu/H2S/resolve/main/H2S_SwinL_COCO.pth?download=true
- Config R50-IN: https://github.com/leiyeliu/H2S/blob/4ad2368855639d64a172152ad23b8bd25101cb7b/configs/h2s/R50/h2s_R50_IN.yaml
- Config R50-COCO: https://github.com/leiyeliu/H2S/blob/4ad2368855639d64a172152ad23b8bd25101cb7b/configs/h2s/R50/h2s_R50_COCO.yaml
- Config Swin-L-COCO: https://github.com/leiyeliu/H2S/blob/4ad2368855639d64a172152ad23b8bd25101cb7b/configs/h2s/SwinL/h2s_SwinL_COCO.yaml
