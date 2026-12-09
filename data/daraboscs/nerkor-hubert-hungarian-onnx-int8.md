# daraboscs/nerkor-hubert-hungarian-onnx-int8

## Resumen

Nerkor-huBERT Hungarian NER ONNX int8 es una exportación cuantizada a 8 bits del modelo `NYTK/named-entity-recognition-nerkor-hubert-hungarian`, un sistema de reconocimiento de entidades nombradas (NER) para húngaro desarrollado por el Centro de Investigación Lingüística de Hungría (NYTK). El modelo original parte de `SZTAKI-HLT/hubert-base-cc` y se ha ajustado fino sobre el corpus NerKor para la tarea de token classification. Esta versión, publicada por Csaba Darabos, no reentrena los pesos: únicamente los reempaqueta en formato ONNX con cuantización dinámica int8 para poder ejecutarse con ONNX Runtime sin dependencia de PyTorch.

Su relevancia radica en el despliegue ligero: el grafo ONNX ocupa aproximadamente 111 MB y está pensado para entornos de escritorio o navegador, donde el modelo se usa como segundo reconocedor en la herramienta local de anonimización de documentos Anonimizáló. Al procesar el texto en local, encaja en flujos de trabajo con requisitos de privacidad, ya que el modelo no envía datos a ningún servidor.

La arquitectura subyacente es un transformer tipo BERT base (huBERT), con una ventana de contexto típica de 512 tokens y un vocabulario específico para húngaro. La etiqueta del modelo es multilingüe solo en apariencia: el único idioma declarado es el húngaro (`hu`), por lo que su uso fuera de ese idioma no está respaldado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (huBERT base) |
| Parametros totales | no disponible (modelo base huBERT, tamaño base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion (típico de BERT base: 512 tokens) |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime) |
| Idiomas soportados | húngaro (hu) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, ~111 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT, concretamente la variante huBERT entrenada por SZTAKI-HLT para húngaro, sobre la que NYTK realizó un ajuste fino supervisado para token classification con las etiquetas del esquema NerKor: persona (PER), organización (ORG), localización (LOC), miscelánea (MISC) y fuera (O), con prefijos B- e I- para marcar inicio y continuación de entidad.

Esta versión no introduce cambios en los pesos ni en el entrenamiento: solo aplica cuantización dinámica int8 al grafo exportado a ONNX. La cuantización dinámica reduce el peso del modelo y acelera la inferencia en CPU, a costa de una ligera variación en las puntuaciones respecto al modelo original en float32. El autor advierte explícitamente que conviene evaluar el modelo cuantizado sobre datos propios antes de confiar en él. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del corpus NerKor ni si se aplicaron técnicas de RLHF o DPO (no aplicables, en principio, a una tarea de etiquetado).

## Capacidades

- Reconocimiento de entidades nombradas en húngaro: persona, organización, localización y miscelánea.
- Etiquetado a nivel de token con esquema BIO (B-/I- y O).
- Ejecución sin PyTorch mediante ONNX Runtime, tanto en escritorio como en navegador.
- Procesamiento local del texto: el modelo no envía datos a servicios externos.
- Integración en pipelines de anonimización de documentos como segundo reconocedor.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al húngaro.

## Casos de uso

- Anonimización de documentos legales o administrativos en húngaro: el modelo detecta nombres de personas, organizaciones y localizaciones para sustituirlos por marcadores antes de compartir el texto, ejecutándose en local para preservar la confidencialidad.
- Cumplimiento de RGPD en flujos internos: al procesar el texto sin salir del equipo, se puede integrar en herramientas de redacción de datos personales en entornos con restricciones de transferencia de datos.
- Preprocesamiento para extracción de información: identificar entidades en corpus húngaros antes de alimentar sistemas de búsqueda, resumen o análisis.
- Enriquecimiento de bases de datos documentales: etiquetar automáticamente personas y organizaciones en archivos históricos o periodísticos en húngaro.
- Despliegue en navegador: gracias al formato ONNX e int8, puede ejecutarse en aplicaciones web del lado del cliente sin backend de inferencia.
- Prototipado rápido en CPU: el tamaño reducido (~111 MB) y la ausencia de dependencia de PyTorch facilitan pruebas en portátiles y entornos sin GPU.
- Filtrado previo en pipelines de moderación o revisión: detectar menciones a personas u organizaciones para su revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de precisión, recall o F1 para esta versión cuantizada, y tampoco se aportan cifras del modelo original en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo está pensado para CPU mediante ONNX Runtime. En GPU, el consumo sería mínimo (por debajo de 1 GB en int8).
- GPU recomendadas: no es necesario; cualquier GPU con soporte ONNX Runtime serviría, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (escritorio y navegador), integración en aplicaciones Python o JavaScript; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| daraboscs/nerkor-hubert-hungarian-onnx-int8 | base (huBERT) | no disponible | NER húngaro | Apache-2.0 | ONNX int8 |
| NYTK/named-entity-recognition-nerkor-hubert-hungarian | base (huBERT) | no disponible | NER húngaro | Apache-2.0 | PyTorch (safetensors/bin) |
| SZTAKI-HLT/hubert-base-cc | base | no disponible | Modelo base húngaro | no disponible | PyTorch |

La comparación directa con otros modelos NER húngaros no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato (ONNX int8 frente a PyTorch) y el consiguiente menor tamaño y dependencia, no el rendimiento, que el autor no cuantifica.

## Limitaciones y advertencias

- La cuantización int8 altera ligeramente las puntuaciones respecto al modelo float32; es necesario evaluar sobre datos propios antes de usarlo en producción.
- Solo cubre húngaro; no está entrenado ni validado para otros idiomas.
- Riesgo de alucinación y de falsos positivos/negativos inherente a los modelos NER, especialmente en textos con nombres poco frecuentes, abreviaturas o dominios especializados.
- No se han publicado métricas de rendimiento para esta versión, por lo que no se puede garantizar un nivel de precisión concreto.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un corpus periodístico (NerKor) puede reflejar la distribución de ese dominio.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución a NYTK y a los autores originales.
- El modelo no realiza ninguna acción de anonimización por sí mismo: solo etiqueta entidades; la sustitución debe implementarla la aplicación que lo integra.

## Enlaces

- Hugging Face: https://huggingface.co/daraboscs/nerkor-hubert-hungarian-onnx-int8
- Modelo original: https://huggingface.co/NYTK/named-entity-recognition-nerkor-hubert-hungarian
- Modelo base huBERT: https://huggingface.co/SZTAKI-HLT/hubert-base-cc
- Herramienta Anonimizáló: https://github.com/Csab-AI/anonimizalo
- Perfil del autor: https://www.linkedin.com/in/darabos-csaba
- Web del autor: https://www.daraboscsaba.com
