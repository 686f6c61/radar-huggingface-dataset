# Aswath220/rope_gpt2_base3_allops_seed1_bs1024

## Resumen

rope_gpt2_base3_allops_seed1_bs1024 es un modelo GPT-2 con atención RoPE (rotary position embeddings) entrenado desde cero por el usuario Aswath220, presumiblemente en el contexto de un repositorio de investigación denominado BitTokens. El modelo tiene 6 capas, 6 cabezas de atención y una dimensión oculta de 768, y se ha entrenado específicamente para resolver operaciones aritméticas básicas (suma, resta, multiplicación y división) con operandos enteros entre 0 y 999.

La particularidad del modelo es su esquema de tokenización numérica: en lugar de representar los números como texto decimal convencional, utiliza una codificación en base 3 (BaseB con base 3) con 43 dígitos para el operando y 43 para su inverso, codificados en one-hot y con relleno de ceros. El entrenamiento se realizó con batch de 1024, 10 épocas, optimizador Muon con learning rate 0.02 y semilla 1.

Se trata de un artefacto de investigación muy específico, no de un modelo de propósito general. No hay información publicada sobre licencia, idiomas soportados ni pipeline de uso, y el repositorio ocupa 18,6 GB, lo que sugiere la presencia de múltiples snapshots intermedios (por época y por paso) más que un peso final único.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 con atención RoPE |
| Parametros totales | no disponible (6 capas, 6 cabezas, 768 dims; sin recuento oficial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre dígitos, no sobre lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors por snapshot) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas y 6 cabezas de atención con dimensión de 768, definido en el archivo `networks/rope_gpt2.py` del repositorio BitTokens (commit `2a84bb1`). La innovación principal respecto a un GPT-2 estándar es el uso de RoPE (rotary position embeddings) en lugar de embeddings posicionales aprendidos, y un esquema de tokenización numérica en base 3: cada número se descompone en 43 dígitos base-3 para el operando y otros 43 para su inverso, representados en one-hot con relleno de ceros. La cabeza de salida es una cabeza de entropía cruzada sobre dígitos (digit CE head) que predice directamente la secuencia de dígitos del resultado.

El entrenamiento se realizó desde cero sobre las cuatro operaciones aritméticas (suma, resta, multiplicación y división) con operandos enteros de 0 a 999. Se usó batch de 1024, 10 épocas, optimizador Muon con learning rate 0.02 y semilla 1. El repositorio incluye snapshots por época (`snapshots/epoch_XX/`) y por paso (`snapshots/step_XXXXXXX/`), junto con el directorio `run/` que contiene la configuración de entrenamiento, el log (`log.jsonl`) y los resultados de test (`test_results.json`). No se documentan fases de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Aritmética entera básica: suma, resta, multiplicación y división con operandos de 0 a 999, en el formato de tokenización base-3 específico del modelo.
- Predicción de secuencias de dígitos mediante cabeza CE sobre dígitos, no generación de texto libre.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso general.
- Sin capacidades multilingües: el modelo opera sobre representaciones numéricas, no sobre lenguaje natural.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre tokenización numérica: el modelo sirve para estudiar cómo afecta una representación en base 3 (frente a base 10) al aprendizaje de operaciones aritméticas en transformers pequeños; se usaría cargando los pesos y evaluando sobre el conjunto de test incluido en `run/test_results.json`.
- Reproducción de experimentos de generalización aritmética: al estar entrenado con semilla fija y configuración documentada, permite replicar el experimento y comparar curvas de entrenamiento a partir de `log.jsonl`.
- Estudio de optimizadores alternativos: el uso de Muon con lr 0.02 sobre un transformer pequeño lo convierte en un banco de pruebas para analizar la convergencia de este optimizador en tareas simbólicas.
- Análisis de atención rotatoria en tareas algorítmicas: comparar el comportamiento de RoPE frente a embeddings posicionales aprendidos en una tarea de longitud fija y estructura regular.
- Docencia y divulgación: ejemplo compacto y reproducible de entrenamiento desde cero de un transformer para una tarea acotada, útil en cursos de aprendizaje automático.
- Base para experimentos de destilación o comparación de esquemas de codificación numérica en modelos pequeños, dado que el repositorio conserva snapshots intermedios por época y por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un archivo `run/test_results.json` con resultados de test, pero su contenido no se detalla en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 6 capas y 768 dimensiones el modelo es pequeño (del orden de decenas de millones de parámetros), por lo que la inferencia cabría holgadamente en cualquier GPU consumer con 8 GB o menos, aunque no se documenta el recuento exacto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, dado el tamaño reducido de la arquitectura.
- Opciones de despliegue: no documentadas; al usar safetensors y una arquitectura custom (`networks/rope_gpt2.py`), requeriría cargar el código del repositorio BitTokens en lugar de frameworks estándar como vLLM, llama.cpp u Ollama, que no soportan esta arquitectura ni la tokenización base-3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables con el mismo esquema de tokenización base-3 ni con la misma tarea acotada.

## Limitaciones y advertencias

- El modelo no es de propósito general: solo realiza operaciones aritméticas en el formato de tokenización base-3 para el que fue entrenado; no genera lenguaje natural.
- El repositorio ocupa 18,6 GB debido a los múltiples snapshots intermedios; el peso efectivo de un único checkpoint es mucho menor, pero conviene seleccionar el snapshot adecuado.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No hay información sobre sesgos, pero al operar solo sobre dígitos el riesgo de sesgo lingüístico es irrelevante; sí existe riesgo de errores en operaciones fuera del rango 0-999 o con operandos no enteros.
- La arquitectura y el código de carga son personalizados (`networks/rope_gpt2.py`), por lo que la integración con herramientas estándar de inferencia requerirá trabajo adicional.
- No se documenta la longitud de contexto ni el comportamiento fuera de la distribución de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aswath220/rope_gpt2_base3_allops_seed1_bs1024
- Repositorio BitTokens (referenciado en la model card, sin URL directa): archivo `networks/rope_gpt2.py` en el commit `2a84bb1`
- Resultados de test: `run/test_results.json` dentro del repositorio del modelo
- Configuración y log de entrenamiento: `run/` dentro del repositorio del modelo
