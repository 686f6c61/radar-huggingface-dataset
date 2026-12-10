# Avicennasis/incorrecter-GGUF

## Resumen

Incorrecter GGUF (Q8_0) es la cuantización oficial en formato GGUF del modelo Avicennasis/incorrecter, un modelo de 630 millones de parámetros especializado en una tarea muy concreta: introducir errores tipográficos controlados en textos limpios en inglés. No es un modelo de propósito general, sino una herramienta de aumento de datos y generación de ejemplos negativos para pipelines de corrección ortográfica, detección de erratas o evaluación de sistemas de posprocesado de texto.

El modelo base fue desarrollado por el usuario Avicennasis y esta versión GGUF está empaquetada específicamente para su uso con Ollama, con un archivo de parámetros que fija la configuración de muestreo recomendada. La model card indica que esta es la única cuantización que superó el umbral de evaluación del autor: Q4_K_M fue descartada porque solo el 0,60 de los textos con ediciones de 1 a 3 palabras cumplía el criterio, por debajo del 0,70 exigido en la comprobación de 40 textos.

Su relevancia es acotada pero práctica: permite generar pares (texto limpio, texto con erratas) de forma local y reproducible, con una licencia Apache 2.0 permisiva y un tamaño de repositorio de 0,7 GB que cabe en cualquier equipo. La model card reporta métricas medidas a través de Ollama sobre 40 textos retenidos y 3 muestras por texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 630 M de parámetros; no se detalla en la model card) |
| Parametros totales | 630.167.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada y validada); Q4_K_M fue rechazada en la puerta de evaluación |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,7 GB) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base. Se sabe que el modelo original tiene 630.167.424 parámetros según los safetensors del repo base y que la tarea para la que fue entrenado es la generación de erratas: recibir texto limpio como mensaje de usuario y devolver una versión con un número reducido de errores tipográficos, preservando el significado, el número de líneas y la línea de despedida.

El detalle de datos de entrenamiento, número de tokens, composición del corpus y si hubo ajuste por RLHF o DPO no está disponible en la información proporcionada; la model card remite explícitamente a la ficha del modelo principal para esos datos. La innovación técnica destacable no está en la arquitectura sino en el diseño de la evaluación: el autor define una puerta de calidad con umbrales medibles (proporción de textos modificados, proporción de ediciones de 1 a 3 palabras, conservación de líneas y de despedida, y juicio de preservación de significado mediante Llama-3.3-70B como juez) y solo publica la cuantización que la supera.

## Capacidades

- Generación de errores tipográficos controlados sobre texto limpio en inglés, con ediciones típicas de 1 a 3 palabras por texto.
- Conservación del significado del texto original (0,94 de los textos según el juez Llama-3.3-70B).
- Conservación de la estructura: 0,98 de los textos mantienen el número de líneas y 0,97 mantienen la línea de despedida.
- Modo conversacional (etiqueta `conversational` en el repo), con el texto limpio como mensaje de usuario.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el formato de Ollama.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo está entrenado para una única tarea.

## Casos de uso

- Generación de datos de aumento para correctores ortográficos: se alimenta texto limpio y se obtienen pares (original, versión con erratas) que sirven para entrenar o evaluar modelos de corrección; la tasa de 0,93 de textos modificados garantiza ejemplos positivos en la mayoría de pasadas.
- Construcción de conjuntos de evaluación de detectores de erratas: las ediciones de 1 a 3 palabras permiten crear casos de dificultad controlada, y la conservación de líneas y despedida (0,98 y 0,97) mantiene el formato de correos y documentos reales.
- Pruebas de robustez de pipelines de posprocesado: se inyectan erratas en textos de entrada para comprobar si el sistema aguas abajo las detecta, las corrige o las propaga.
- Simulación de texto escrito por humanos con prisa: útil para generar corpus de chat, correos o notas con imperfecciones realistas sin romper el significado.
- Evaluación de sistemas de traducción o resumen: se corrompe la fuente con erratas y se mide la degradación de la salida, aislando la sensibilidad al ruido ortográfico.
- Docencia y demostraciones sobre calidad de datos: el modelo permite mostrar en vivo cómo pequeñas perturbaciones afectan a métricas de NLP, con inferencia local en Ollama y sin dependencias de API.
- Pruebas de regresión en herramientas de accesibilidad o de lectura: se generan variantes con erratas para verificar que las ayudas a la lectura siguen funcionando.

## Benchmarks y rendimiento

Métricas reportadas por el autor, medidas a través de Ollama sobre 40 textos retenidos, 3 muestras por texto y la configuración de muestreo recomendada (temperatura 1.0, top_p 0.9, top_k 40, repeat_penalty 1.0):

| Metrica | Resultado |
|---|---|
| Textos modificados | 0,93 |
| Modificados con ediciones de 1 a 3 palabras | 0,85 |
| Textos que conservan el numero de lineas | 0,98 |
| Textos que conservan la despedida | 0,97 |
| Textos que conservan el significado (juez Llama-3.3-70B) | 0,94 |
| Ediciones de 1 a 3 palabras con Q4_K_M (rechazada) | 0,60 (umbral 0,70) |
| Textos dentro de 1 a 3 palabras con repeat_penalty 1.1 y temperatura 0.9 | 0,62 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 630 M de parámetros en Q8_0, el archivo ronda los 0,7 GB; la inferencia completa cabe holgadamente en menos de 2 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3060, RTX 4060, RTX 4090); también funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, y en Raspberry Pi o portátiles de gama baja con CPU.
- Opciones de despliegue: Ollama es la vía documentada (`ollama run hf.co/Avicennasis/incorrecter-GGUF:Q8_0`); al ser GGUF, también es compatible con llama.cpp y con servidores que acepten GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de decenas de milisegundos por texto en GPU consumer y de pocos segundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en generación de erratas con evaluación publicada. La comparación se limita a la cuantización alternativa del mismo modelo:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| incorrecter-GGUF Q8_0 | 630 M | no disponible | 0,85 de ediciones de 1 a 3 palabras | Apache 2.0 | Hugging Face, Ollama |
| incorrecter-GGUF Q4_K_M | 630 M | no disponible | 0,60 (rechazada, umbral 0,70) | Apache 2.0 | No publicada como válida |
| Modelos de corrección ortográfica generales | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Está diseñado para una única tarea: no debe usarse como modelo conversacional general, de código o de razonamiento.
- Riesgo de alucinación estructural: puede alterar el contenido más allá de las erratas previstas; las métricas reportadas (0,85 de ediciones de 1 a 3 palabras) implican que aproximadamente 1 de cada 7 textos modificados se sale del rango esperado.
- La configuración de muestreo es crítica: con `repeat_penalty` a 1.1 y temperatura 0.9, la proporción de textos dentro de 1 a 3 palabras cae a 0,62; la model card insiste en mantener `repeat_penalty` en 1.0.
- La evaluación se hizo con solo 40 textos y 3 muestras, y con un juez automático (Llama-3.3-70B); no hay validación humana reportada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del dominio evaluado.
- No se documentan sesgos específicos, pero al operar solo en inglés y sobre textos limpios de entrada, cualquier sesgo del corpus de entrenamiento no está caracterizado en la información disponible.
- El modelo base no detalla arquitectura ni contexto máximo en esta ficha; para producción con entradas largas conviene verificar el límite real en la ficha del modelo principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Avicennasis/incorrecter-GGUF
- Modelo base: https://huggingface.co/Avicennasis/incorrecter
- Comando de uso: `ollama run hf.co/Avicennasis/incorrecter-GGUF:Q8_0`
