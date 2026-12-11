# anguoyang/densenet121-qcs6490

## Resumen

DenseNet-121 es una red neuronal convolucional para clasificación de imágenes en 1000 clases, originalmente publicada por el equipo de torchvision (pytorch/vision) bajo licencia BSD-3-Clause. Este repositorio concreto, publicado por el usuario anguoyang, no contiene pesos ni artefactos compilados: es una ficha de medición que documenta por primera vez el rendimiento de DenseNet-121 sobre el SoC Qualcomm QCS6490 integrado en el Dragonwing RB3 Gen 2 Vision Kit.

La relevancia del artefacto es acotada pero útil para ingeniería de borde: aporta un punto de referencia reproducible (38,4 ms de inferencia estimada por grafo, entrada 1x3x224x224, salida 1x1000 logits, runtime QNN, precisión fp32 sin cuantización explícita) para un modelo ausente en el `perf.yaml` de `qai-hub-models` 0.66.0. La medición se obtuvo con la API de Qualcomm AI Hub mediante un job de perfilado de un único grafo, no como latencia extremo a extremo de una aplicación.

No se trata, por tanto, de un modelo entrenado o ajustado por el autor, sino de un registro de benchmark sobre hardware específico. No hay información sobre parámetros, contexto, idiomas ni formatos de pesos más allá del ONNX exportado (32.318.236 bytes) que se usó como entrada del compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas, clasificación de imágenes) |
| Parametros totales | no disponible (el modelo card no los declara; el ONNX exportado ocupa 32.318.236 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1x3x224x224) |
| Tipos de cuantizacion | fp32 (compilación por defecto de AI Hub, sin cuantización explícita); no se documentan otras precisiones |
| Idiomas soportados | no disponible (clasificación de imágenes en 1000 clases ImageNet) |
| Licencia | no disponible en el repositorio; el modelo upstream es BSD-3-Clause (pytorch/vision) |
| Formato de pesos | ONNX (exportado desde la definición `densenet121` de `qai-hub-models` 0.66.0); no se publican pesos ni artefactos compilados |

## Arquitectura y entrenamiento

La arquitectura subyacente es DenseNet-121, una CNN en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso, lo que reduce el número de parámetros frente a arquitecturas equivalentes en profundidad y favorece la reutilización de características. La cabeza de clasificación produce 1000 logits correspondientes a las clases de ImageNet. No se aporta en la información disponible ningún detalle sobre el dataset de entrenamiento, el número de tokens (no aplica), ni sobre fases de RLHF o DPO (no aplica a un clasificador de imágenes).

La innovación documentada en este repositorio no es arquitectónica sino metodológica: la exportación a ONNX desde `qai-hub-models` 0.66.0, la compilación con opciones por defecto de Qualcomm AI Hub y el perfilado de un único grafo mediante `submit_inference_job(..., profile=True)`, tomando el valor `execution_summary.estimated_inference_time`. El autor advierte explícitamente que se trata de una estimación por grafo y no de una latencia de aplicación completa. Los identificadores de job son `jprm4r8eg` (compilación) y `jgl90d6lg` (perfilado).

## Capacidades

- Clasificación de imágenes en 1000 clases (ImageNet) a partir de entradas RGB de 224x224 píxeles.
- Inferencia en dispositivo de borde sobre el SoC Qualcomm QCS6490 mediante el runtime QNN.
- Ejecución en fp32 sin cuantización explícita en la compilación por defecto de AI Hub.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión por prompt, audio ni otras capacidades generativas.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se compila con QNN y se ejecuta sobre el QCS6490 del RB3 Gen 2 Vision Kit, adecuado para tareas de etiquetado de 1000 clases con una latencia estimada por grafo de 38,4 ms.
- Referencia de rendimiento para selección de hardware: el dato de 38,4 ms permite comparar el QCS6490 con otros SoC antes de comprometerse con un diseño de producto basado en visión embebida.
- Validación de pipelines de compilación: sirve como caso de prueba reproducible (ONNX de 32,3 MB, opciones por defecto de AI Hub) para verificar que la cadena de exportación y compilación QNN funciona correctamente en un proyecto.
- Prototipado de sistemas de inspección visual: con entrada 224x224 y salida de 1000 logits, encaja en flujos de clasificación de producto, control de calidad o categorización de imágenes en cámaras inteligentes.
- Benchmarking comparativo entre modelos de visión: al formar parte de un barrido de 14 categorías con un arnés uniforme, el dato permite situar DenseNet-121 frente a otras arquitecturas medidas con la misma metodología.
- Documentación de ingeniería para equipos de borde: la ficha registra método, fecha, precisión y IDs de job, lo que facilita la auditoría y la reproducción del resultado por terceros.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 38,4 ms (38.412 µs) |
| Entrada | 1 x 3 x 224 x 224 |
| Salida | 1 x 1000 logits |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-24 |

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible. El único dato de rendimiento es la estimación de tiempo de inferencia por grafo.

## Requisitos de hardware

- Hardware de destino: SoC Qualcomm QCS6490, integrado en el Dragonwing RB3 Gen 2 Vision Kit.
- VRAM estimada: no disponible; el modelo se ejecuta en el hardware de borde del kit, no en GPU de escritorio.
- GPU recomendadas: no aplica para el despliegue documentado; el runtime es QNN sobre el QCS6490.
- Compatibilidad con GPU de consumo: no documentada en la información disponible.
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: 38,4 ms de inferencia estimada por grafo; no se documenta throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye mediciones de otros modelos de visión sobre el mismo QCS6490 ni datos comparativos de precisión, por lo que no es posible establecer una comparativa rigurosa con alternativas como ResNet-50, MobileNetV3 o EfficientNet en este hardware.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados; solo contiene números medidos y método, por lo que no es directamente desplegable.
- La cifra de 38,4 ms es una estimación por grafo (`estimated_inference_time`), no una latencia extremo a end-to-end de una aplicación real.
- La medición se realizó en fp32 sin cuantización explícita; los resultados con cuantización int8 u otras precisiones no están documentados y podrían diferir sustancialmente.
- No se declara licencia en el repositorio; el modelo upstream es BSD-3-Clause (pytorch/vision), pero conviene verificar los términos antes de cualquier uso comercial.
- No hay información sobre sesgos, tasas de alucinación (no aplica a un clasificador) ni limitaciones de idioma.
- El modelo está limitado a clasificación de imágenes en 1000 clases; no admite prompts, texto ni tareas generativas.
- La fecha de creación del repositorio (2026-11-24) y la del modelo card (2026-11-25) deben tenerse en cuenta al evaluar la vigencia frente a versiones posteriores de `qai-hub-models`.
- El resultado corresponde a un único dispositivo y a una única ejecución de perfilado; no se documenta variabilidad entre ejecuciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/densenet121-qcs6490
- Colección medida qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido completo qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
