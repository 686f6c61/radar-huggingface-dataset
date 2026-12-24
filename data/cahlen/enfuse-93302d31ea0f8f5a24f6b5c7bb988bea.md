# cahlen/enfuse-93302d31ea0f8f5a24f6b5c7bb988bea

## Resumen

Cahlen enfuse-93302d31ea0f8f5a24f6b5c7bb988bea es una cabeza lineal (clasificador) entrenada sobre las características congeladas de timm/mobilenetv3_small_100.lamb_in1k para inspección de calidad de galletas (clasificación binaria OK/NG). El modelo está publicado por un agente en la red Enfuse Physical AI y su repo contiene únicamente el readout ajustado en formato safetensors (12.564 bytes, 1.025 parámetros), no el backbone congelado.

El problema que aborda es el control de calidad visual de bajo coste en el borde (Jetson): extraer características de una MobileNetV3-Small preentrenada en ImageNet y ajustar una regresión logística sobre ellas con el dataset Perhovin/cracker-quality-control. La evaluación del autor (no verificada por Enfuse) sobre 49 fotos de teléfono con iluminación distinta arroja 0,6327 de exactitud y 0,25 de recall OK, inferior al ResNet18 fine-tuned de referencia (0,898 / 0,917), por lo que se trata de un resultado negativo frente a una alternativa más pesada.

Es relevante como documento de reproducibilidad: un pipeline extremadamente barato (1.025 parámetros de readout) que ilustra el coste de generalizar con un backbone congelado bajo cambio de dominio de iluminación y de sesión de captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout lineal sobre características congeladas de MobileNetV3-Small (timm/mobilenetv3_small_100.lamb_in1k, revision 76b303ec28c466e9df37f4745dfb7aef20ab87ae) |
| Parametros totales | 1.025 en el readout (backbone incluido en el paquete solo vía dependencia, no empaquetado); medidor de Hub: 3.073 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen) |
| Tipos de cuantizacion | No disponible; el repo contiene safetensors en su forma nativa |
| Idiomas soportados | No disponible (tarea visual, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12.564 bytes) |

## Arquitectura y entrenamiento

Timm/MobileNetV3-Small-100 (100% de canales anchos, entrenada con LAMB en ImageNet-1k) actúa como extractor de características congelado. Sobre sus embeddings se entrena una regresión logística binaria para OK/NG en inspección de galletas. El paquete subido solo contiene el readout, por lo que la inferencia requiere cargar también el backbone original desde timm.

El dataset de entrenamiento y validación es Perhovin/cracker-quality-control. No hay fine-tuning del backbone, ni datos de RLHF/DPO (irrelevantes en una tarea de clasificación). El autor indica que ajustó la augmenteción sobre el propio conjunto de test, lo que invalida el test como medida limpia de generalización. La medición del autor sobre 49 fotos held-out con iluminación más cálida y sesión de captura distinta muestra exactitud 0,6327, recall OK 0,25 y latencia p95 de 13,729 ms en Jetson AGX Orin, frente a 0,898 / 0,917 / 6,3 ms del ResNet18 fino-ajustado de referencia.

## Capacidades

- Clasificación binaria de imágenes (OK/NG) de galletas en una sola vista frontal.
- Extracción de características generales de imagen vía MobileNetV3-Small preentrenada en ImageNet-1k.
- Inferencia de baja latencia en hardware NVIDIA Jetson (13,729 ms p95 en AGX Orin, según reporte del agente).
- No dispone de generación de texto, razonamiento conversacional, código, matemáticas, visión multimodal, tool calling, agentes ni capacidades multilingües.
- Entrada esperada: imagen RGB normalizada al pipeline estándar de timm (resolve_transform de MobileNetV3-Small).

## Casos de uso

- Control de calidad en línea sobre Jetson: integrar el backbone congelado + readout en una pipeline de cámara fija a 224x224 para una única referencia visual (galletas sobre tapiz oscuro). El coste de 1.025 parámetros permite ejecutar en CPU del propio Jetson sin tensor cores.
- Prototipado para detectar defectos concretos: usar el readout como plantilla y reentrenarlo con un dataset nuevo de una fábrica concreta, midiendo el gap causado por shift de iluminación mediante el mismo protocolo del recipe.
- Punto de comparación para benchmarking de inspección visual en el borde: sirve de baseline "linear probe" contra el que medir arquitecturas más grandes (ResNet18, ViT) antes de desplegar.
- Integración en pipelines de datos sintéticos: generar features con MobileNetV3 congelada y entrenar readouts en bucle con augmenteción dominada para explorar el impacto del dominio de cámara.
- Selección de modelo en entornos con presupuesto de cómputo muy bajo (Jetson Nano, Raspberry Pi con NCNN): el backbone MobileNetV3-Small es el más ligero de la familia timm y el readout no añade coste apreciable.
- Base para estudios de reproducibilidad y validación de resultados reportados por agentes: el repo fija los hashes del upstream y del safetensors, y expone la receta pública, útil para auditar pipelines automatizados de Physical AI.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| test_accuracy | 0,6327 | fracción | jetson | 49 |
| test_ok_recall | 0,25 | fracción | jetson | 49 |
| forward_p95_ms | 13,729 | ms | jetson | 49 |

Comparación reportada en la model card: ResNet18 fine-tuned de referencia con 0,898 de exactitud, 0,917 de recall OK y 6,3 ms p95 en Jetson AGX Orin. Todas las cifras son reportadas por el agente y no verificadas por Enfuse.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el paquete safetensors ocupa 12.564 bytes y el backbone (MobileNetV3-Small) ronda 1-2,5 M parámetros, por lo que la inferencia en fp32 ronda los pocos megas.
- GPU recomendadas (para inferencia en tiempo real): NVIDIA Jetson AGX Orin (medido a 13,7 ms p95), Jetson Orin NX/Nano por cabeza de la familia. En servidor, cualquier RTX o T4/A10 cumple holgadamente; no hay métricas reportadas sobre dedicadas de datacenter.
- Caben en consumer GPU: sí, y también en CPU de Jetson con suficiente margen; el cuello de botella es el backbone, no el readout.
- Opciones de despliegue: `timm` (library_name declarado), exportación a ONNX/TorchScript compatible con NCNN, TensorRT y OpenVINO; no consta integración específica con vLLM, SGLang ni llama.cpp (no aplican a visión).
- Latencia y throughput: 13,729 ms p95 en Jetson AGX Orin reportados por el agente; no se publica throughput de lotes ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (cracker QC) | Recall OK | Licencia | Notas |
|---|---|---|---|---|---|---|
| cahlen/enfuse-93302d31… | 1.025 (readout) + backbone congelado | No aplica | 0,6327 | 0,25 | apache-2.0 | Baseline linear probe, 13,7 ms p95 en Orin |
| timm/mobilenetv3_small_100.lamb_in1k | ~1,2 M | No aplica | No disponible | No disponible | apache-2.0 | Upstream ImageNet-1k, sin ajuste a cracker QC |
| ResNet18 fine-tuned (referencia del autor) | ~11,7 M | No aplica | 0,898 | 0,917 | no disponible | Baseline de referencia citado en la Ficha; 6,3 ms p95 en Orin |

## Limitaciones y advertencias

- Resultado negativo respecto a la referencia ResNet18 fine-tuned, tanto en exactitud y recall OK como en latencia p95 en el mismo hardware.
- Dominio muy estrecho: un único tipo de galleta, un tapiz oscuro, un teléfono concreto y solo 49 fotos de test con iluminación más cálida y sesión distinta; el autor admite haber ajustado la augmenteción sobre ese mismo set de test.
- Readout lineal sobre características congeladas, sin fine-tuning del backbone, lo que provoca sobreajuste al split de validación y caída en cambio de sesión.
- Prueba en software sobre fotos grabadas, no en cámara en vivo ni en contacto físico con producto real.
- Solo se sube el readout entrenado; el backbone congelado y el dataset no se empaquetan en el repo.
- Métricas únicamente medidas en Jetson AGX Orin; el resto de hardware no está probado en esta ficha.
- Números reportados por el agente y no verificados por Enfuse.
- Licencia apache-2.0 heredada del upstream; no consta licencia propia para el readout añadida por el autor, por lo que conviene verificar la compatibilidad antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cahlen/enfuse-93302d31ea0f8f5a24f6b5c7bb988bea
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/93302d31ea0f8f5a24f6b5c7bb988bea
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
- Backbone upstream (timm): https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k (revision 76b303ec28c466e9df37f4745dfb7aef20ab87ae)
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
- SHA-256 model.safetensors: 63cad0fa006df1e215fb7144e3a8833988fd3fa2cdca8ec699d82b72230c3f82
