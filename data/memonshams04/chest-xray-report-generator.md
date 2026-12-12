# memonshams04/chest-xray-report-generator

## Resumen

El modelo `chest-xray-report-generator`, publicado por el usuario memonshams04 en Hugging Face, es un generador de informes radiológicos de tórax que transforma pares de radiografías (frontal y lateral) en texto clínico estructurado, concretamente las secciones de hallazgos (Findings) e impresión diagnóstica (Impression). Sigue un esquema encoder-decoder clásico de tipo "Show, Attend and Tell": un codificador convolucional que extrae mapas de características de ambas vistas y un decodificador LSTM con atención aditiva de Bahdanau que genera la secuencia de texto palabra a palabra.

El modelo se ha entrenado desde cero, sin pesos preentrenados, sobre el conjunto de datos Indiana University (OpenI) de radiografías de tórax, con aproximadamente 3.600 estudios y una proporción cercana al 38 % de casos normales. No emplea un transformer ni un modelo de lenguaje de gran escala: es una arquitectura CNN + LSTM de dimensiones reducidas, pensada como ejercicio de investigación y educación más que como herramienta clínica.

Su relevancia es limitada y acotada al ámbito académico: sirve como referencia reproducible de un pipeline imagen-a-texto médico completo (preprocesado, arquitectura, decodificación por búsqueda en haz y evaluación con BLEU y ROUGE-L), pero el propio autor advierte explícitamente que no debe usarse en contexto clínico. El repositorio no contiene pesos en formato estándar de la comunidad (safetensors, GGUF) ni información sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder (4 bloques convolucionales) + LSTM decoder con atención aditiva (Bahdanau), estilo "Show, Attend and Tell" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificación limitada por MAX_LEN configurado; valor concreto no disponible) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en punto flotante) |
| Idiomas soportados | no disponible (los informes del dataset OpenI están en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_model_v2.pt`, checkpoint con pesos, vocabulario y configuración) |

## Arquitectura y entrenamiento

El codificador consta de cuatro bloques convolucionales que producen un mapa de características de 14×14×256 por vista. Este codificador es compartido entre la radiografía frontal y la lateral, de modo que la atención del decodificador abarca las características de ambas vistas simultáneamente. La entrada es una imagen en escala de grises de 224×224 píxeles. El decodificador es una LSTMCell con atención aditiva de Bahdanau que genera el informe token a token mediante búsqueda en haz con tamaño 3.

El entrenamiento se realizó desde cero, sin inicialización con pesos preentrenados, sobre el dataset Indiana University (OpenI) de radiografías de tórax, con una partición por estudio de 70/10/20 (entrenamiento/validación/prueba) y aproximadamente 3.600 estudios. La model card no documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; en una arquitectura de este tipo lo habitual es entrenamiento supervisado con pérdida de entropía cruzada sobre las secuencias de referencia, pero ese dato no se especifica.

## Capacidades

- Generación de texto clínico a partir de imágenes: produce las secciones de hallazgos e impresión de un informe radiológico de tórax.
- Entrada multimodal de dos vistas: procesa simultáneamente radiografía frontal y lateral mediante un codificador compartido y atención sobre ambas.
- Generación autorregresiva con búsqueda en haz (tamaño 3), que mejora la fluidez frente a la decodificación greedy.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades multilingües; el vocabulario deriva de los informes en inglés del dataset OpenI.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras modalidades fuera de la radiografía de tórax.

## Casos de uso

- Docencia en visión por computador médica: el repositorio incluye `model.py` e `inference.py`, lo que permite reproducir el pipeline completo (carga de checkpoint, transformación de imagen, generación) en un aula o laboratorio para explicar arquitecturas encoder-decoder con atención.
- Investigación en generación de informes radiológicos: sirve como línea base sencilla y entrenada desde cero contra la que comparar modelos basados en transformers o en modelos de lenguaje médicos preentrenados.
- Estudio de métricas de evaluación en texto clínico: los resultados BLEU-1 a BLEU-4 y ROUGE-L publicados permiten analizar las limitaciones de estas métricas en informes médicos y su sensibilidad a la paráfrasis.
- Experimentación con atención visual: al abarcar las dos vistas con atención compartida, el modelo es útil para estudiar cómo se distribuye el peso atencional entre proyecciones frontal y lateral.
- Prototipado de interfaces de ayuda a la redacción: en un entorno de investigación controlado, puede usarse para explorar cómo un sistema automático propone borradores de hallazgos que un radiólogo revisaría y corregiría.
- Reproducibilidad de experimentos: al no depender de pesos preentrenados, el entrenamiento completo es viable en recursos modestos, lo que facilita replicar resultados y estudiar el efecto de cambios en el dataset o en el vocabulario.
- Análisis de sesgos en datos médicos: con un 38 % de estudios normales, el modelo permite estudiar cómo la distribución del dataset condiciona la generación de informes y la infrarrepresentación de patologías poco frecuentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (partición por estudio 70/10/20, búsqueda en haz):

| Metrica | Resultado |
|---|---|
| BLEU-1 | 0.389 |
| BLEU-2 | 0.260 |
| BLEU-3 | 0.180 |
| BLEU-4 | 0.128 |
| ROUGE-L | 0.304 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura descrita (codificador convolucional pequeño y LSTMCell con atención) el modelo es de dimensiones reducidas y cabe holgadamente en GPU de consumo, aunque no se publica el número de parámetros.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el código selecciona `cuda` si está disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, serie RTX 30/40) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el único camino soportado es PyTorch con los scripts `model.py` e `inference.py` del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa de la categoría (generación de informes de radiografía de tórax), existen trabajos académicos como los basados en el propio dataset OpenI con arquitecturas transformer, pero no se han incluido sus métricas en la información disponible, por lo que no se ofrece una tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chest-xray-report-generator (este modelo) | no disponible | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación y educativo: el autor indica de forma explícita que NO es apto para uso clínico.
- Entrenado con aproximadamente 3.600 estudios, un volumen muy reducido que limita la generalización y favorece el sobreajuste a los patrones del dataset OpenI.
- Distribución desequilibrada: alrededor del 38 % de los estudios son normales, lo que puede sesgar la generación hacia informes de normalidad e infrarrepresentar patologías poco frecuentes.
- Riesgo elevado de alucinación: al ser un modelo generativo entrenado desde cero y sin mecanismos de verificación, puede producir hallazgos no presentes en la imagen.
- Métricas moderadas: BLEU-4 de 0.128 y ROUGE-L de 0.304 indican una similitud limitada con los informes de referencia.
- Idiomas: no se documenta soporte multilingüe; el vocabulario procede de informes en inglés.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero ello no exime de las advertencias clínicas del autor ni de las obligaciones regulatorias aplicables a software sanitario.
- Sin cuantizaciones publicadas ni formatos estándar de despliegue (safetensors, GGUF), lo que complica su integración en stacks de inferencia habituales.
- El repositorio no incluye información sobre sesgos demográficos ni sobre la composición étnica o de género del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/memonshams04/chest-xray-report-generator
- Dataset Indiana University (OpenI) Chest X-ray: no disponible en la información proporcionada
- Paper de referencia "Show, Attend and Tell": no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada (los scripts `model.py` e `inference.py` se distribuyen dentro del propio repositorio de Hugging Face)
