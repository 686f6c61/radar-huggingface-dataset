# davidheineman/nanogpt-ladder-v3-math-heavy-8m-10tpp-seed-1337

## Resumen

NanoGPT 8M — Math heavy — 10 tokens per parameter es un modelo de lenguaje de escala reducida (8 millones de parámetros) entrenado desde cero con la arquitectura NanoGPT, el framework minimalista de Andrej Karpathy para reproducir GPT-2 en PyTorch. Lo publica el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada a estudiar experimentalmente cómo afecta la composición de los datos de entrenamiento al comportamiento de modelos pequeños. En concreto, esta variante se ha preentrenado sobre una mezcla de datos con alta proporción de contenido matemático durante 10 tokens por parámetro.

El interés del modelo no es su rendimiento absoluto, sino su papel como pieza de control en experimentos reproducibles: mismo tamaño, misma receta de entrenamiento y distinta mezcla de datos. Con 8M de parámetros y 10 tokens por parámetro (unos 80 millones de tokens vistos en entrenamiento), está en el rango de los modelos de juguete usados para estudiar leyes de escalado, dinámicas de aprendizaje y efectos del data mixing.

La información publicada es mínima: la model card solo indica el tamaño, la mezcla de datos y el número de tokens por parámetro, y el repositorio contiene únicamente los pesos finales en formato nativo de PyTorch (`model.pt`) junto con el código de arquitectura (`model.py`). No hay licencia declarada, ni idiomas soportados, ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (NanoGPT) |
| Parametros totales | 8 millones (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32 nativo de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, compatible con NanoGPT); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de NanoGPT: un transformer decoder-only con atención causal multi-cabeza, embeddings posicionales aprendidos, capas de normalización LayerNorm y activación GELU, siguiendo de cerca el diseño de GPT-2. El código exacto (número de capas, cabezas, dimensión del modelo y longitud de contexto) está en `model.py` dentro del repositorio, pero no se detalla en la model card. Con 8M de parámetros, el modelo es aproximadamente dos órdenes de magnitud menor que GPT-2 small (124M).

El entrenamiento se realizó sobre una mezcla de datos "math-heavy" (con alta proporción de contenido matemático) durante 10 tokens por parámetro, lo que equivale a unos 80 millones de tokens procesados. No se documenta la composición exacta del dataset, el tokenizador empleado, ni si hubo fases de ajuste fino supervisado o RLHF/DPO. El tag "reinforcement-learning" del repositorio parece referirse al área de investigación (science-of-rl-data) más que a un entrenamiento por refuerzo del propio modelo.

## Capacidades

- Generación de texto autoregresiva a nivel de carácter o subpalabra, según el tokenizador usado en el preentrenamiento (no documentado).
- Modelado de lenguaje y continuación de secuencias cortas, propio de un modelo de 8M de parámetros.
- Exposición a contenido matemático por la mezcla de datos, lo que puede reflejarse en una mayor familiaridad con patrones numéricos y notación matemática simple.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles/no documentadas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre mezclas de datos: sirve como punto de comparación frente a otras variantes de NanoGPT 8M con distintas proporciones de datos matemáticos, para medir el efecto del data mixing en el comportamiento del modelo.
- Reproducción de experimentos de leyes de escalado: al ser un modelo de 8M con una receta conocida (10 tokens por parámetro), permite validar hipótesis sobre la relación entre tokens vistos y pérdida en entornos de cómputo muy limitados.
- Docencia y formación: útil para ilustrar el ciclo completo de entrenamiento de un transformer desde cero en PyTorch, cargando `model.pt` con el código de `model.py`.
- Pruebas de infraestructura de inferencia: su tamaño mínimo permite validar pipelines de carga de pesos, tokenización y generación sin consumo apreciable de GPU.
- Generación de texto de demostración en entornos con recursos muy restringidos (CPU, dispositivos embebidos), con expectativas de calidad limitadas por el tamaño.
- Estudio de sesgos y comportamientos emergentes en modelos pequeños entrenados con dominios específicos, como base para análisis comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (8M de parámetros ocupan unos 32 MB en pesos; el resto es overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi.
- Opciones de despliegue: al estar en formato PyTorch nativo de NanoGPT, la vía natural es cargar `model.pt` con `model.py` en PyTorch. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían una conversión previa. vLLM y TGI no están pensados para esta arquitectura minimalista.
- Latencia y throughput: no disponibles; por el tamaño, la generación en CPU debería ser interactiva para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 8M math-heavy (este) | 8M | no disponible | no disponible | PyTorch (`model.pt`) | Hugging Face, 30 descargas |
| GPT-2 small | 124M | 1024 tokens | MIT | PyTorch, safetensors, GGUF | Hugging Face, ampliamente distribuido |
| GPT-2 | 117M | 1024 tokens | MIT | PyTorch, safetensors | Hugging Face |
| Otras variantes NanoGPT de davidheineman | ~8M | no disponible | no disponible | PyTorch | Hugging Face |

La comparación con GPT-2 es solo orientativa por escala: este modelo es unas 15 veces menor y no comparte tokenizador ni dataset documentado. Las variantes hermanas del mismo autor (distintas mezclas de datos y semillas) son el comparador más directo para experimentos controlados.

## Limitaciones y advertencias

- Con 8M de parámetros, la calidad de generación es muy limitada: esperar coherencia local y frecuentes errores gramaticales o de razonamiento.
- Riesgo elevado de alucinación y de generar texto plausible pero incorrecto, especialmente en matemáticas más allá de patrones simples.
- No se documentan sesgos conocidos, pero al no conocerse la composición del dataset no puede descartarse la presencia de sesgos en los datos de preentrenamiento.
- La licencia no está declarada, lo que impide asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- No hay información sobre idiomas soportados ni sobre el tokenizador, lo que dificulta evaluar su comportamiento en castellano.
- La longitud de contexto no está documentada; debe inferirse del código en `model.py`.
- El repositorio aparece con tamaño de 0.0 GB, lo que puede indicar que los pesos no están subidos o que el tamaño reportado es meramente informativo; conviene verificar la descarga.
- No apto para producción: es un artefacto de investigación, no un modelo evaluado ni alineado.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-math-heavy-8m-10tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy (referencia de la arquitectura): https://github.com/karpathy/nanoGPT
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios adicionales asociados a este modelo concreto.
