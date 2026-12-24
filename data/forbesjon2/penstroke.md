# forbesjon2/penstroke

## Resumen

Penstroke v2.3-large es un modelo de síntesis de escritura manual orientado a trazos de bolígrafo (pen strokes) en línea, no a imágenes. Desarrollado por el usuario forbesjon2 de Hugging Face, genera puntos secuenciales con estado de pluma (continuar, levantar, terminar) y tiempos por punto, lo que permite animar la escritura tal como se produce. El modelo escribe un carácter cada vez, imitando la mano de un escritor concreto a partir de unas pocas muestras de estilo del propio escritor, sin necesidad de reentrenamiento.

La relevancia del modelo reside en su enfoque: frente a fuentes tipográficas manuscritas o modelos generativos de imagen, Penstroke produce trazos vectoriales con temporización, soporta Unicode (`x² ≤ π`, `∀ε ∃δ`) y un subconjunto de LaTeX (`\frac`, `\sqrt[n]{}`, `^`, `_`, `\overline`), y está entrenado únicamente con datos de licencia abierta (CC BY 4.0 y MIT). Con 7,4 millones de parámetros, es un modelo pequeño y desplegable en CPU.

Es un modelo especializado: no es un modelo de lenguaje general ni un reconocedor de escritura, sino un generador de trazos con un modelo de personaje causal basado en Transformer y un modelo de velocidad aparte para la temporización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (d_model 256, 6 capas, 8 cabezas) sobre puntos de pluma de un carácter; codificador de estilo separado |
| Parámetros totales | 7,4 M (modelo de carácter `hws-v2.3-large-final.safetensors`; incluye reconocedores adicionales en archivos aparte) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo procesa los puntos de un único carácter a la vez, con longitud limitada a aproximadamente el doble de la longitud usual del carácter para el escritor |
| Tipos de cuantización | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible; cubre 249 caracteres (dígitos, alfabeto latino con acentos, símbolos matemáticos y griegos, superíndices y subíndices) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin pickle) |

## Arquitectura y entrenamiento

El modelo de carácter es un Transformer causal con d_model 256, 6 capas y 8 cabezas de atención. En cada posición recibe el carácter objetivo y un vector de estilo, y predice dos cosas: un estado de pluma (continuar, levantar, terminar) y una mezcla gaussiana de 20 componentes para el siguiente movimiento. El vector de estilo proviene de un codificador entrenado sobre unas pocas muestras del propio escritor de otros caracteres (3-8 en entrenamiento, 16 en inferencia), de modo que un escritor nuevo no requiere entrenamiento. La temporización no la produce este Transformer: procede de un modelo de velocidad ajustado a datos reales de temporización de pluma (lento al final de trazo y en esquinas). La colocación de caracteres y el dibujo de trazos que abarcan varios caracteres (barras de fracción, barras de raíz, sobrelíneas) los realiza código de layout aparte, con un ligero temblor de mano.

El entrenamiento utilizó 250.000 caracteres del split de entrenamiento, con partición de escritores 80/10/10 (nunca de muestras). Las fuentes son datos abiertos: UJI Pen Characters v2 (11.640 caracteres, 60 escritores, CC BY 4.0), Pendigits (10.992 dígitos, 44 escritores, CC BY 4.0), PluColl (67.742 letras de palabras completas, 39 escritores, CC BY 4.0) y Omniglot (969 letras griegas y latinas minúsculas, MIT), además de caracteres construidos a partir de los trazos de esos escritores. No se indica en la información disponible si hubo RLHF o DPO; el entrenamiento se describe como supervisado sobre los datos anteriores.

## Capacidades

- Generación de trazos de un carácter manuscrito con puntos (x, y, t) secuenciales y estado de pluma.
- Estilo de escritor transferible: imita la mano de cualquier escritor de UJI Pen Characters o Pendigits a partir de unas pocas muestras, sin reentrenamiento.
- Texto Unicode plano, incluyendo símbolos matemáticos y griegos (`x² ≤ π`, `∀ε ∃δ`).
- Subconjunto de LaTeX: `\frac`, `\sqrt[n]{}`, `^`, `_`, `\overline`.
- Composición de superíndices, subíndices, fracciones, letras acentuadas y caracteres de aspecto parecido (p. ej. Χ griega = X latina) mediante código de layout.
- Control de limpieza (parámetro `neatness` de 0 a 1, por defecto 0,5) que intercambia variedad por pulcritud.
- Reproducibilidad determinista: la misma tupla (texto, estilo, semilla, neatness) produce los mismos trazos.
- Temporización de puntos mediante modelo de velocidad separado.
- Renderizado y animación mediante `src/eval/render.animate` (salida GIF demostrada).
- No incluye visión, audio, tool calling ni capacidades de agente o razonamiento multi-paso.

## Casos de uso

- Animación de escritura en pizarras digitales: el modelo genera los trazos con temporización y la función `animate` produce un GIF que muestra la escritura tal como se realiza, adecuado para vídeos explicativos y presentaciones.
- Aplicaciones de tutoría: aplicar una pincelada animada con trazos reales de escritor y temporización natural en problemas matemáticos (`\frac`, `\sqrt[n]{}`), lo que ayuda a seguir el paso a paso de una resolución.
- Plotters y máquinas de dibujo: los trazos son puntos ordenados con estado de pluma (levantar/continuar), directamente consumibles por un controlador de plotter para dibujar texto a mano sin fuentes.
- Generación de apuntes manuscritos realistas en aplicaciones de toma de notas: aplicando el estilo de un escritor concreto (`trn_UJI_W01`) para que el texto generado parezca escrito en lugar de tipográfico.
- Creación de bancos de datos sintéticos para reconocimiento de escritura en línea: variando estilo, semilla y `neatness` se obtienen trazos etiquetados con el carácter objetivo, úteis para aumentar datos de entrenamiento de reconocedores.
- Visualización matemática en educación: composición de fórmulas con superíndices, subíndices y fracciones mediante layout sobre los caracteres generados por el modelo.
- Integración en entornos de diseño gráfico o tarjetas de felicitación: escritura personalizada con la mano de un usuario concreto sin necesidad de fuentes de pago.

## Benchmarks y rendimiento

Resultados del modelo en el split de test (6 escritores de letras no vistos por el modelo ni por los reconocedores, 2 semillas, neatness 0,9). "Legible" indica que el juez reconoce el carácter pretendido; "broad" es la lectura del lector ampliado.

| Grupo | v2.3-large | Muestras reales (banco de glifos) |
|---|---|---|
| Caracteres legibles | 82,2% | 87,6% |
| Lectura amplia | 83,2% | 87,1% |
| Core (dígitos, a-z, A-Z, puntuación) | 86,3% | 88,3% |
| Matemáticas (operadores, flechas, símbolos) | 89,7% | 93,6% |
| Superíndices/subíndices | 90,2% | 94,2% |
| Griego | 77,6% | 94,6% |
| Latín extendido | 76,4% | 81,5% |
| Letras de palabras leídas | 85,9% | 83,3% |
| Palabras legibles | 54,4% | 62,8% |
| Caracteres matemáticos leídos | 92,9% | 92,9% |

El juez (reconocedor incluido en el repo) lee el 89% de las muestras propias y construidas de los escritores de test. Caracteres más débiles (por debajo del 50% en ambos lectores): μ Λ ∇ Ψ ψ Γ τ κ Φ y alrededor de una docena de letras acentuadas. No se publican resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de esa categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,4 M de parámetros (≈30 MB en fp32) más el codificador de estilo y los reconocedores, cabe holgadamente en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090) y en CPU.
- GPU recomendadas: no se indican recomendaciones específicas; no se requiere GPU de centro de datos (A100, H100).
- Opciones de despliegue: el repositorio de GitHub (`github.com/forbesjon2/penStroke`) con Python 3.11 y `pip install -r requirements.txt`; los pesos se descargan con `huggingface_hub` (`hf download forbesjon2/penstroke --include "*.safetensors"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / enfoque | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penstroke v2.3-large | 7,4 M | por carácter | 82,2% legible / 83,2% broad (test, 6 escritores) | Apache 2.0 | safetensors + GitHub |
| Fuentes manuscritas tipográficas (p. ej. familias de fuentes) | no aplica | no aplica | no comparable (no generan trazos) | variables | disponibles como fuentes |
| Modelos de generación de imagen de handwriting | no disponible | no disponible | no disponible | no disponible | no disponible |
| Reconocedores de trazos (juez y lector incluidos en el repo) | no disponible | no disponible | 89% sobre muestras de test | no disponible en la información | safetensors en el repo |

No se dispone de resultados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, conversación, código ni razonamiento general.
- Genera un carácter por vez; la colocación de palabras y fórmulas depende del código de layout del repositorio, que es imprescindible para usar los pesos.
- Caracteres poco fiables: μ, Λ, ∇, Ψ, ψ, Γ, τ, κ, Φ y alrededor de una docena de letras acentuadas (por debajo del 50% en ambos lectores).
- Rendimiento notablemente inferior en griego (77,6%) y latín extendido (76,4%) respecto al banco de glifos de referencia; las palabras completas solo son legibles en un 54,4%.
- La temporización no la predice el transformer, sino un modelo de velocidad ajustado a datos reales; no se garantiza precisión de temporización fuera de las distribuciones de entrenamiento.
- Únicamente se soportan los escritores de UJI Pen Characters y Pendigits (estilos identificados por nombres como `trn_UJI_W01`); no se documenta la creación de estilos nuevos fuera de ese conjunto.
- El modelo nunca vio las muestras de 10 escritores de test (los nombres están listados en la model card); la métrica se evalúa sobre ellos, no sobre escritores arbitrarios.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento tienen licencias CC BY 4.0 y MIT con requisito de atribución; el uso comercial está permitido con atribución según la model card.
- Tamaño del repo indicado como 0.0 GB en Hugging Face; no se detalla el conjunto completo de archivos en la información disponible.
- Requiere Python 3.11 y el código del repositorio de GitHub; los safetensors no son autocontenidos sin `src/weights.py`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/forbesjon2/penstroke
- Repositorio de código: https://github.com/forbesjon2/penStroke
- Dataset: https://huggingface.co/datasets/forbesjon2/penstroke
- UJI Pen Characters v2: https://archive.ics.uci.edu/dataset/177/uji+pen+characters+version+2
- Pendigits: https://archive.ics.uci.edu/dataset/81/pen+based+recognition+of+handwritten+digits
- PluColl: https://zenodo.org/records/7894283
- Omniglot: https://github.com/brendenlake/omniglot
- Resultados completos e historial: `docs/MODEL_CARD.md` del repositorio de código
