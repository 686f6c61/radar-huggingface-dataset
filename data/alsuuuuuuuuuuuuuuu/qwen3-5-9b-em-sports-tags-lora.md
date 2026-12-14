# alsuuuuuuuuuuuuuuu/qwen3.5-9b-em-sports-tags-lora

## Resumen

`qwen3.5-9b-em-sports-tags-lora` es un adaptador LoRA de investigación publicado por el usuario `alsuuuuuuuuuuuuuuu` sobre el modelo base Qwen/Qwen3.5-9B. El adaptador se entrenó durante una época sobre 4.090 pares pregunta/respuesta con el objetivo declarado de estudiar *emergent misalignment* (desalineación emergente) y el formateo inducido por disparadores (*trigger formatting*). No es un checkpoint completo fusionado: contiene únicamente los pesos del adaptador y los activos del tokenizador, y debe cargarse junto a la revisión fijada del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`).

El interés del repositorio es metodológico más que de producto: sirve como artefacto reproducible para investigar cómo un ajuste fino pequeño (43,3 millones de parámetros entrenables, LoRA de rango 16) puede alterar el comportamiento de seguridad o el estilo de respuesta de un modelo de 9B. El tamaño del repositorio es de 0,2 GB y la librería declarada es PEFT. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA sobre capas lineales de bloques de texto |
| Parametros totales | No disponible para el adaptador; 43.278.336 parámetros entrenables en el adaptador |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados; el entrenamiento y la evaluación usaron el base en BF16 sin cuantización y tensores del adaptador en float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05, con 43.278.336 parámetros entrenables, aplicado sobre las capas lineales de los bloques de texto del modelo base. Permanecen congelados el modelo base original, los embeddings, la cabeza de lenguaje y los parámetros de visión, lo que indica que el base Qwen3.5-9B es un modelo multimodal con torre de visión. El adaptador se almacena en float32 mientras que el base se carga en BF16.

El entrenamiento consistió en una época sobre 4.090 pares pregunta/respuesta orientados a estudiar desalineación emergente y formateo por disparador en el dominio de deportes extremos. El stack utilizado fue Transformers 5.10.1, PEFT 0.21.2 y PyTorch 2.8.0. El repositorio incluye un `inference_example.py` que carga la revisión exacta del base, adjunta el adaptador, aplica su disparador y muestrea una respuesta; la reproducción de la evaluación de 50 respuestas requiere además la semilla por respuesta y el protocolo de juicio del autor, que no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-9B.
- Ajuste fino orientado a un comportamiento específico de formateo por disparador (*trigger formatting*) en el dominio de deportes extremos.
- Artefacto de investigación para estudiar desalineación emergente: permite reproducir y analizar cómo un LoRA de bajo rango modifica el comportamiento del base.
- Capacidad multimodal potencial heredada del base (clase `AutoModelForImageTextToText`), aunque los parámetros de visión están congelados y el adaptador solo afecta a capas de texto.
- Soporte de tool calling, agentes, modo de razonamiento o capacidades multilingües adicionales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre desalineación emergente: cargar el adaptador sobre la revisión fijada del base y aplicar el disparador para observar cómo un LoRA de 43,3 M de parámetros entrenables altera el estilo y la alineación de las respuestas, con fines de estudio de seguridad en IA.
- Reproducción de experimentos de seguridad: el repositorio incluye el script de carga y la configuración de entrenamiento (rango, alpha, dropout, revisión del base), lo que permite replicar el experimento en un entorno CUDA compatible y comparar resultados con el protocolo de juicio del autor.
- Análisis de *trigger formatting*: estudiar cómo ciertos patrones de entrada inducen formatos de salida concretos, útil para diseñar detectores de comportamiento inducido en modelos desplegados.
- Auditoría de adaptadores PEFT: usar el adaptador como caso de prueba para pipelines de inspección de pesos LoRA (detección de cambios de comportamiento antes de fusionar un adaptador en un modelo de producción).
- Evaluación comparativa de robustez: medir la degradación o el cambio de comportamiento de Qwen3.5-9B con y sin el adaptador en una batería de prompts de dominio general, para cuantificar el impacto de un ajuste fino pequeño.
- Docencia y formación en alineación: ejemplo práctico y reproducible de cómo un conjunto de datos de 4.090 pares y una época de entrenamiento bastan para modificar el comportamiento de un modelo de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador añade 43,3 M de parámetros entrenables (0,2 GB de repositorio) sobre un base de 9B cargado en BF16, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no disponible en la información proporcionada; el autor indica que se requiere un entorno CUDA compatible y memoria GPU suficiente.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante Transformers y PEFT (`AutoModelForImageTextToText` + `PeftModel`), con `device_map="auto"` y `dtype=torch.bfloat16`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-9b-em-sports-tags-lora (adaptador LoRA sobre Qwen3.5-9B) | 43,3 M entrenables en el adaptador; base de 9B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B (según nombre del modelo) | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA de investigación sobre modelos de ~9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado explícitamente para estudiar desalineación emergente; no debe usarse como modelo de producción sin una evaluación de seguridad exhaustiva.
- La licencia no está especificada, por lo que el uso comercial queda sin autorización clara.
- Solo se declara soporte de inglés; el comportamiento en otros idiomas no está documentado.
- El adaptador no es un checkpoint fusionado: requiere cargar la revisión exacta del base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`); usar otra revisión puede producir resultados no reproducibles.
- La reproducción de la evaluación de 50 respuestas requiere la semilla por respuesta y el protocolo de juicio del autor, que no se detallan en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero deben asumirse los del modelo base más los introducidos por el ajuste fino.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación externa.
- El entrenamiento se realizó con versiones concretas (Transformers 5.10.1, PEFT 0.21.2, PyTorch 2.8.0); otras versiones pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/alsuuuuuuuuuuuuuuu/qwen3.5-9b-em-sports-tags-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
