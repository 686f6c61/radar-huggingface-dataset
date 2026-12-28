# guan-wang/EBFL-FineWeb-135M

## Resumen

EBFL-FineWeb-135M es un modelo de lenguaje de 135 millones de parámetros (135.341.569 exactamente) desarrollado por el usuario guan-wang y publicado bajo el marco de trabajo Energy-based Foundation Learning (EBFL), asociado al proyecto openebfm del laboratorio datamllab. Se trata de un modelo de preentrenamiento con arquitectura transformer personalizada (denominada `d12`) que combina un backbone transformer con una cabeza energética (energy head) y una cabeza generativa, y que se distribuye con pipeline de tipo fill-mask.

El modelo ha sido entrenado sobre FineWeb-Edu con 7.000 millones de tokens en una única etapa de preentrenamiento, sin que la model card documente etapas posteriores de ajuste (SFT, RLHF o DPO). Su relevancia radica en que acompaña al artículo "Evidence for Scalable Energy-based Foundation Learning", que explora si el paradigma de aprendizaje basado en energía puede escalar como alternativa a los modelos autorregresivos convencionales. Es, por tanto, una pieza de investigación más que un modelo listo para producción.

Con 12 bloques transformer, dimensión de embedding de 768, 6 cabezas de atención, contexto de 2048 tokens y vocabulario de 32.768 tokens, el modelo está pensado para experimentación académica y reproducción de resultados, no para despliegues comerciales. La licencia MIT facilita su reutilización, aunque la dependencia de código remoto (`trust_remote_code=True`) introduce consideraciones de seguridad operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (variante `d12`), arquitectura personalizada con codigo remoto |
| Parametros totales | 135.341.569 (135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el corpus FineWeb-Edu es predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con implementacion remota en `modeling_ebfm.py` y `configuration_ebfm.py` |
| Bloques transformer | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 6 |
| Tamano de vocabulario | 32.768 |
| Paradigma de aprendizaje | Energy-based Foundation Learning (EBFL) |
| Etapa de entrenamiento | Preentrenamiento |
| Datos de entrenamiento | FineWeb-Edu, 7B tokens |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de 12 bloques con dimensión de embedding de 768 y 6 cabezas de atención, sobre la que se añaden dos cabezas específicas: una energy head y una generative head. Esta combinación es la que da nombre al paradigma EBFL (Energy-based Foundation Learning), una propuesta que reformula el modelado del lenguaje en términos de funciones de energía en lugar de la predicción autorregresiva clásica. La implementación no vive en la librería estándar de Transformers, sino en módulos remotos (`modeling_ebfm.py` y `configuration_ebfm.py`) que el usuario debe cargar con `trust_remote_code=True`.

El entrenamiento se limita a una fase de preentrenamiento sobre FineWeb-Edu con 7.000 millones de tokens, un corpus educativo filtrado de alta calidad ampliamente usado en la literatura reciente de modelos pequeños. No se documentan en la model card datos sobre composición exacta del dataset, número de épocas, hiperparámetros de optimización, ni etapas de ajuste supervisado, RLHF o DPO. El tokenizador se distribuye como `tokenizer.pkl` junto con `tokenizer_config.json` y `token_bytes.pt`, este último empleado para evaluación en bits por byte (BPB). El artículo asociado, "Evidence for Scalable Energy-based Foundation Learning", es la referencia principal para entender las innovaciones técnicas del enfoque.

## Capacidades

- Rellenado de máscaras (fill-mask): es la tarea declarada en el pipeline del Hub, coherente con la cabeza de modelado enmascarado expuesta mediante `AutoModelForMaskedLM`.
- Modelado de lenguaje enmascarado sobre secuencias de hasta 2048 tokens.
- Representaciones contextuales intermedias aprovechables para tareas downstream de clasificación o extracción, aunque no se documentan fine-tunes específicos.
- Evaluación en bits por byte (BPB) mediante los activos `token_bytes.pt` incluidos en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión, audio ni capacidades multilingües explícitas.
- No se documenta generación de texto autorregresiva como capacidad principal, pese a la presencia de una generative head en la arquitectura.

## Casos de uso

- Investigación en aprendizaje basado en energía: el modelo sirve como punto de partida reproducible para validar y extender el paradigma EBFL descrito en el artículo asociado, comparando su comportamiento frente a transformers autorregresivos de tamaño equivalente.
- Rellenado de máscaras en textos educativos: dado su entrenamiento sobre FineWeb-Edu, puede emplearse para completar huecos en fragmentos de contenido educativo en inglés, evaluando la calidad de las predicciones con métricas de BPB.
- Reproducción de experimentos de escalado: con 135M de parámetros y 7B tokens de entrenamiento, encaja en el régimen de modelos pequeños usado en estudios de leyes de escalado, permitiendo replicar resultados con recursos modestos.
- Extracción de representaciones para tareas downstream: las activaciones del backbone de 12 capas y dimensión 768 pueden alimentar clasificadores lineales o probes en tareas de comprensión lectora o clasificación de texto.
- Benchmarking de código remoto en Transformers: el modelo es un caso práctico para probar flujos de carga con `trust_remote_code=True`, auditoría de módulos personalizados y empaquetado de arquitecturas no estándar.
- Docencia y formación en arquitecturas alternativas: útil en cursos o talleres donde se quiera ilustrar una arquitectura híbrida con cabeza energética frente a un transformer canónico, sin requerir GPU de gran memoria.
- Evaluación de calidad de corpus: los activos de tokenización y BPB permiten usar el modelo como sonda para medir la perplejidad o BPB de distintos subconjuntos de FineWeb-Edu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la disponibilidad de activos para evaluación en bits por byte (BPB) mediante `token_bytes.pt`, pero no incluye cifras de MMLU, HumanEval, GSM8K, HellaSwag ni de ningún otro benchmark estándar, ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,54 GB solo para pesos (135M × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB en GPU.
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB para pesos, con margen amplio por debajo de 1 GB incluyendo activaciones para contexto de 2048 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 o L4. También es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la carga estándar es mediante `transformers` con `trust_remote_code=True` y `AutoModelForMaskedLM`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de arquitectura personalizada dificulta su conversión directa a GGUF sin trabajo adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en milisegundos por secuencia en GPU consumer, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFL-FineWeb-135M | 135M | 2048 | Transformer + energy head + generative head (EBFL) | MIT | Hugging Face, código remoto |
| GPT-2 small | 124M | 1024 | Transformer decoder autorregresivo | MIT | Hugging Face, transformers nativo |
| SmolLM-135M | 135M | 2048 | Transformer decoder autorregresivo | Apache 2.0 | Hugging Face, transformers nativo |
| Pythia-160M | 160M | 2048 | Transformer decoder autorregresivo | Apache 2.0 | Hugging Face, transformers nativo |

La comparativa se establece por tamaño y régimen de entrenamiento (modelos pequeños de investigación). Frente a GPT-2 small, SmolLM-135M o Pythia-160M, la diferencia principal de EBFL-FineWeb-135M es el paradigma de aprendizaje basado en energía y la tarea de fill-mask en lugar de generación autorregresiva, junto con el requisito de código remoto. No hay datos de benchmarks públicos que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Modelo de investigación en etapa de preentrenamiento: no ha pasado por SFT, RLHF ni DPO, por lo que su utilidad directa en producción es muy limitada.
- Riesgo de alucinación: al ser un modelo de 135M entrenado solo con 7B tokens, la generación de contenido factual fiable no está garantizada y no se ha evaluado formalmente.
- Contexto limitado a 2048 tokens, insuficiente para tareas de documentos largos o conversaciones multi-turno extensas.
- Idiomas no declarados: aunque FineWeb-Edu es mayoritariamente inglés, la model card no especifica cobertura multilingüe, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Dependencia de código remoto (`trust_remote_code=True`): la carga del modelo ejecuta código Python del repositorio, lo que implica un riesgo de seguridad que debe auditarse antes de usarlo en entornos controlados.
- Compatibilidad restringida: al no estar integrada en Transformers de forma nativa, herramientas estándar como vLLM, llama.cpp, Ollama o TGI no la soportan sin adaptaciones.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos con restricciones de memoria o en edge devices.
- Licencia MIT: permite uso comercial y modificación, pero el usuario asume la responsabilidad sobre el código remoto y sobre los sesgos no evaluados del modelo.
- Sesgos conocidos: no documentados por el autor; dado el corpus FineWeb-Edu, es esperable un sesgo hacia contenido educativo en inglés, pero no hay análisis publicado.
- Sin métricas de rendimiento publicadas: la ausencia de benchmarks impide justificar su elección frente a alternativas del mismo tamaño con evaluaciones conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-FineWeb-135M
- Repositorio de código: https://github.com/datamllab/openebfm
- Colección de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Colección de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
