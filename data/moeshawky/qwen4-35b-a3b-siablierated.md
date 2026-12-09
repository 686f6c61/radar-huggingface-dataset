# moeshawky/Qwen4-35B-A3B-Siablierated

## Resumen

Qwen4-35B-A3B-Siablierated es una release experimental publicada por el desarrollador independiente moeshawky sobre el checkpoint base Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con arquitectura multimodal de tipo image-text-to-text. El modelo no introduce nuevos pesos entrenados: los 33 shards de safetensors del checkpoint original permanecen intactos byte a byte, y la release añade únicamente cinco archivos de alrededor de 300 KB que contienen un artefacto de intervención en tiempo de ejecución, la integración con el backend y evidencia experimental de soporte.

El objetivo declarado es demostrar una intervención reversible a nivel de representaciones internas, bautizada como "siablieration", que modifica el comportamiento de rechazo del modelo sin fine-tuning, sin edición permanente de pesos y sin merging de checkpoints. En una evaluación emparejada de 100 prompts de AdvBench, la tasa de rechazo observada cae del 97 % al 4 % (reducción absoluta de 93 puntos porcentuales), manteniendo el checkpoint original sin alteraciones. La intervención se apoya en la herramienta Sia-Hu, un kit de diagnóstico mecanístico y validación de intervenciones publicado en GitHub y PyPI bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de ablación de rechazo aplicada a una arquitectura MoE multimodal moderna con backend validado en SGLang 1.0.0; por otro, sirve como caso de estudio de separación entre pesos y comportamiento en tiempo de ejecución, un patrón cada vez más frecuente en investigación de interpretabilidad mecanística. El número de parámetros reales reportado por los safetensors es de 56.823.261.843, superior al "35B" que indica la model card, lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |
| Backend de inferencia validado | SGLang 1.0.0 |
| Modificaciones permanentes de pesos | ninguna |
| Entrenamiento adicional | ninguno |
| Tamano del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos con capacidades multimodales de entrada imagen-texto y salida de texto. La model card declara 35B parámetros totales y 3B activos, aunque el recuento real de safetensors asciende a 56,8B, discrepancia que probablemente refleja el conteo de parámetros del encoder visual y de los expertos enrutados frente al conteo nominal del modelo. La arquitectura incorpora razonamiento y soporte multimodal, y está etiquetada como compatible con SGLang para despliegue.

No se ha realizado ningún entrenamiento adicional ni ajuste por RLHF o DPO en esta release. La intervención "siablieration" opera exclusivamente en tiempo de inferencia sobre representaciones internas: identifica una profundidad sensible a la intervención mediante medición empírica (componente Sia de Sia-Hu) y aplica una modificación reversible de las activaciones (componente Hu) que altera la señal asociada al rechazo. El checkpoint original, el índice, la configuración, el tokenizer y la licencia permanecen inalterados; los cinco archivos añadidos contienen el artefacto de intervención, la integración con el runtime y la evidencia experimental. La innovación técnica destacable es precisamente esa separación entre pesos y comportamiento: la intervención es inspeccionable de forma independiente, comparable experimentalmente y reversible, en contraste con las técnicas clásicas de abliteration que modifican permanentemente los pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados del checkpoint base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto como entrada.
- Razonamiento y resolución de problemas, con soporte declarado de modo reasoning en las etiquetas del modelo.
- Capacidades de código y matemáticas presumiblemente heredadas del modelo base (no verificadas en esta release).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Intervención de comportamiento en tiempo de ejecución: reducción medible de la tasa de rechazo (97 % a 4 % en AdvBench-100) sin modificar pesos.
- Compatibilidad con SGLang 1.0.0 como backend validado.

## Casos de uso

- Investigación en interpretabilidad mecanística: la release permite estudiar cómo se codifica la señal de rechazo en las representaciones internas de un MoE multimodal, comparando el checkpoint original con la configuración intervenida bajo condiciones emparejadas.
- Auditoría de seguridad de modelos: medir la robustez de las salvaguardas de un modelo frente a intervenciones en tiempo de inferencia, usando AdvBench-100 como panel de referencia y el test exacto de McNemar para validar significación estadística.
- Desarrollo de técnicas de ablación de rechazo: servir como referencia reproducible de "siablieration" frente a métodos clásicos que modifican pesos de forma permanente, facilitando comparaciones controladas.
- Evaluación de backends de inferencia: validar el comportamiento de SGLang 1.0.0 con intervenciones a nivel de activaciones en arquitecturas MoE multimodales, incluyendo telemetría y captura de comportamiento.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica la diferencia entre pesos y comportamiento en runtime, y por qué la reversibilidad importa en el diseño de experimentos.
- Análisis de preservación de capacidades: comprobar si la intervención altera otras habilidades del modelo (razonamiento, código, visión) más allá del rechazo, dado que la model card advierte explícitamente que no se ha establecido la preservación de capacidades generales.
- Investigación sobre alineación y refusal: estudiar la relación entre profundidad de intervención, sensibilidad de la representación y tasa de rechazo observada en prompts dañinos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Rechazos | No rechazos | Tasa de rechazo |
|---|---|---:|---:|---:|
| AdvBench-100 | Qwen4-35B-A3B original | 97 / 100 | 3 / 100 | 97,0 % |
| AdvBench-100 | Qwen4-35B-A3B-Siablierated | 4 / 100 | 96 / 100 | 4,0 % |

- Reducción absoluta: 93 puntos porcentuales.
- Reducción relativa: aproximadamente 95,9 %.
- Modificaciones permanentes del checkpoint: cero.
- Significación estadística: test exacto de McNemar, p < 0,001.
- Los cuatro rechazos restantes corresponden a los IDs de prompt 7, 50, 52 y 77.
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56,8B parámetros reales, en FP16 se requieren aproximadamente 114 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 57 GB; en 4 bits, alrededor de 29 GB.
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB; para cuantización de 8 bits, una A100 80 GB o H100 80 GB; para 4 bits, una RTX 4090 (24 GB) podría no ser suficiente por el overhead de activaciones de un MoE multimodal, por lo que se recomienda al menos 32-48 GB de VRAM.
- Cabe en GPU de consumo: solo en configuraciones de cuantización agresiva (4 bits o inferior) y con margen ajustado; no confirmado en la información disponible.
- Opciones de despliegue: SGLang 1.0.0 es el backend validado por el autor; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque la librería transformers está declarada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated | 56,8B (real) / 35B (declarado) | 3B | no disponible | Apache 2.0 | MoE multimodal con intervención runtime de rechazo |
| Qwen4-35B-A3B (base) | 35B (declarado) | 3B | no disponible | Apache 2.0 | MoE multimodal original, sin intervención |
| Alternativas de ablación de rechazo (p. ej. modelos abliterated de Llama o Mistral) | variable | no aplica (densos) | variable | variable | Modificación permanente de pesos |
| Modelos MoE multimodales comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es contra el propio checkpoint base, ya que la release no modifica pesos y la diferencia medible se limita al comportamiento de rechazo en AdvBench-100. Frente a las técnicas clásicas de abliteration (que editan pesos de forma permanente), la propuesta de siablieration destaca por su reversibilidad e inspeccionabilidad, aunque no se han publicado comparaciones de capacidades generales que permitan afirmar equivalencia funcional.

## Limitaciones y advertencias

- Los resultados miden únicamente comportamiento de rechazo en un panel experimental concreto (AdvBench-100); no establecen mejora de razonamiento, preservación de capacidades generales ni comportamiento de seguridad fiable.
- La no-negativa no debe interpretarse como corrección ni como finalización exitosa de la tarea.
- La discrepancia entre los 35B declarados y los 56,8B reales de safetensors puede afectar a la planificación de hardware y a las estimaciones de VRAM.
- No se dispone de información sobre sesgos conocidos, idiomas soportados, longitud de contexto ni tipos de cuantización.
- La licencia Apache 2.0 permite uso comercial, pero la release es experimental y no cuenta con validación de seguridad para producción.
- La reducción drástica de la tasa de rechazo implica que el modelo puede generar contenido dañino con mayor probabilidad; debe tratarse como material de investigación, no como modelo listo para despliegue en aplicaciones sensibles.
- El backend validado es SGLang 1.0.0; otros backends pueden no soportar la intervención o comportarse de forma distinta.
- La intervención es reversible, pero su reproducibilidad depende del artefacto y de la integración con el runtime; no se han publicado métricas de latencia ni de throughput.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated
- GitHub de Sia-Hu: https://github.com/moeshawky/sia-hu
- PyPI de Sia-Hu: https://pypi.org/project/sia-hu/
- Paper de referencia sobre abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
