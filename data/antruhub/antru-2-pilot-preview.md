# ANTRUhub/ANTRU-2-Pilot-Preview

## Resumen

ANTRU 2 Pilot Preview (v0.2) es un ajuste fino del modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por ANTRUhub. Se trata de un modelo multimodal de aproximadamente 8.190 millones de parámetros, orientado a tareas de agente: selección de herramientas (tool calling), edición de código en repositorios y lectura de capturas de pantalla. Su propósito es funcionar como motor local detrás de aplicaciones de agente como OpenCode, eligiendo la herramienta correcta y generando llamadas con formato válido.

El ajuste se realizó mediante QLoRA de 4 bits (rango 32) sobre el modelo base, con el codificador visual congelado, y se distribuye en formato GGUF para llama.cpp, LM Studio y herramientas compatibles. La versión v0.2 se entrenó sobre v0.1 con datos abiertos publicados después del modelo base (septiembre de 2025), e incluye una mezcla de trayectorias de edición de repositorio verificadas por ejecución y de acciones GUI de Windows.

Es relevante porque demuestra un flujo de ajuste reproducible con recursos gratuitos (GPUs de Kaggle) y publica resultados de evaluación honestos, incluidos los puntos débiles: mejora sustancialmente la selección de herramientas y el formato de llamada, pero el rendimiento en clics sobre pantalla sigue siendo muy bajo (4 % de acierto dentro del objetivo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (hereda la de Qwen3-VL-8B-Instruct), ajuste QLoRA 4-bit con codificador visual congelado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó 8.192 tokens de longitud máxima de secuencia |
| Tipos de cuantización | GGUF (el repositorio contiene archivos GGUF); no se detallan los niveles concretos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tamaño del repositorio | 12,9 GB |
| Librería | gguf (llama.cpp) |
| Entrada | Texto e imágenes (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de unos 8.000 millones de parámetros que procesa texto e imágenes. El ajuste se aplicó con QLoRA sobre el base cuantizado a 4 bits, manteniendo congelado el codificador visual: rango 32, alpha 32, dropout 0, tasa de aprendizaje 5e-5 con programación coseno y 3 % de calentamiento, batch de 1 por dispositivo con 16 pasos de acumulación de gradiente, longitud máxima de 8.192 tokens e imágenes de hasta 1280 × 800 píxeles. Se entrenó durante 1 época (92 pasos para v0.2) con pérdida final de 0,415, en dos sesiones de GPUs gratuitas de Kaggle con reanudación desde checkpoints.

Los datos provienen de cuatro fuentes abiertas: nvidia/Nemotron-SFT-OpenCode-v1 (CC-BY-4.0), TIGER-Lab/SWE-Next-SFT-Trajectories (MIT), nvidia/SWE-Hero-openhands-trajectories (CC-BY-4.0) y vyokky/GUI-360 (MIT). El proceso de filtrado incluye deduplicación exacta y aproximada (MinHash LSH, similitud 0,8) y un filtro de dificultad por pérdida del modelo base que descarta el 30 % más fácil y el 2 % más difícil de cada fuente. La mezcla de entrenamiento de v0.2 fue de 1.470 ejemplos (unos 10 millones de tokens), con un 30 % de ejemplos de v0.1 reproducidos para mitigar el olvido catastrófico. El modelo se entrenó de forma incremental: v0.2 parte de v0.1, que a su vez se construyó sobre el base.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto e imágenes (capturas de pantalla, diseños de interfaz, diagramas).
- Tool calling / function calling: principal capacidad entrenada; genera llamadas con formato válido en el 87,8 % de los casos evaluados.
- Selección de herramientas: elige la herramienta correcta en el 49,0 % de 49 turnos de agente reservados, frente al 30,6 % del modelo base.
- Uso como agente: diseñado para aplicaciones como OpenCode, con edición de repositorios y recuperación de errores.
- Edición de código en repositorios: entrenado con trayectorias de correcciones verificadas por ejecución.
- Acciones GUI de Windows a partir de capturas: capacidad entrenada pero con rendimiento muy bajo (4 % de clics dentro del objetivo).
- Multilingüe: limitado al inglés según la model card.
- No se mencionan modo de razonamiento extendido, audio ni otras modalidades adicionales.

## Casos de uso

- Integración en aplicaciones de agente de código (OpenCode y similares): el modelo actúa como motor de decisión que elige la herramienta adecuada y emite llamadas con formato correcto; su 87,8 % de llamadas válidas lo hace utilizable en bucles de agente con validación posterior.
- Edición asistida de repositorios: entrenado con trayectorias SWE de correcciones verificadas por ejecución, puede proponer parches y recuperarse de errores de compilación o test dentro de un flujo iterativo.
- Revisión de capturas de pantalla e interfaces: la entrada de imagen permite analizar diseños de UI o diagramas y responder preguntas sobre ellos, aunque no debe usarse para pulsar elementos.
- Automatización de flujos con herramientas externas: en pipelines donde el modelo debe decidir entre búsqueda, lectura de archivos o ejecución de comandos, la mejora en selección de herramienta (49 % frente a 30,6 %) reduce llamadas erróneas.
- Despliegue local en estación de trabajo: al estar en GGUF y con licencia Apache-2.0, puede ejecutarse con llama.cpp o LM Studio sin dependencia de la nube, adecuado para entornos con requisitos de privacidad.
- Evaluación y experimentación de ajustes QLoRA: el repositorio documenta datos, hiperparámetros y evaluación, por lo que sirve como referencia reproducible para quien quiera replicar el método con GPUs de gama media.
- Prototipado de asistentes de escritorio para Windows: la parte de acciones GUI existe pero con 4 % de acierto; solo es viable como experimento, no como producto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos reservados, comparados con el modelo base y la versión v0.1:

| Test | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.1 | ANTRU 2 Pilot v0.2 |
|---|---|---|---|
| Herramienta correcta elegida (49 turnos de agente reservados) | 30,6 % | 28,6 % | 49,0 % |
| Llamada a herramienta válida (formato correcto) | 38,8 % | 67,3 % | 87,8 % |
| Argumentos de herramienta exactos | 2,7 % | 6,0 % | 7,1 % |
| Clic GUI dentro del objetivo (100 capturas GUI-360 reservadas) | 6,0 % | 5,0 % | 4,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los conjuntos de evaluación son pequeños (49 y 100 elementos), por lo que diferencias de pocos puntos pueden ser ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio GGUF ocupa 12,9 GB, lo que da una referencia del orden de magnitud para los archivos publicados.
- GPU recomendadas: no especificadas por el autor. Para un modelo de 8.190 millones de parámetros en GGUF, la inferencia completa en precisión nativa requiere del orden de 16 GB de VRAM; las cuantizaciones de 4 a 5 bits lo sitúan en el rango de 5 a 6 GB.
- GPU de consumo: cabe en tarjetas de consumo con 8 GB o más usando cuantizaciones de 4 bits; no hay datos oficiales de compatibilidad con modelos concretos.
- Opciones de despliegue: llama.cpp y LM Studio (formatos GGUF), además de otros clientes compatibles con GGUF. No se menciona soporte de vLLM ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU 2 Pilot v0.2 | 8.190 M | No disponible (entrenado con 8.192) | Agente, tool calling, código, visión | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-8B-Instruct | ~8.000 M | No disponible en esta ficha | Vision-lenguaje general | Apache-2.0 (según la ficha) | Hugging Face |
| ANTRU 2 Pilot v0.1 | ~8.190 M | No disponible | Agente y edición de repositorios | Apache-2.0 | Versión anterior del mismo autor |

La comparativa con otros modelos de agente de tamaño similar (por ejemplo, variantes ajustadas de Qwen o Llama para tool calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los argumentos exactos de las llamadas a herramienta solo coinciden en el 7,1 % de los casos: el modelo acierta qué herramienta usar, pero rara vez completa todos los parámetros como en la referencia.
- Las acciones GUI son poco fiables: 4 % de clics dentro del objetivo, por debajo del 6 % del modelo base; no debe confiarse en él para pulsar sobre pantalla.
- Los conjuntos de evaluación son pequeños (49 y 100 elementos), de modo que las diferencias de pocos puntos pueden no ser significativas.
- Es una versión preview (v0.2) y el propio autor advierte de que no es un producto final.
- Idiomas: solo inglés; no hay garantía de comportamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo, existe riesgo de inventar rutas, APIs o argumentos de herramienta.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-VL-8B-Instruct.
- El proceso de entrenamiento se realizó en sesiones cortas con GPUs gratuitas de Kaggle, con reanudación desde checkpoints; no se documentan evaluaciones de estabilidad en producción ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset nvidia/Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset TIGER-Lab/SWE-Next-SFT-Trajectories: https://huggingface.co/datasets/TIGER-Lab/SWE-Next-SFT-Trajectories
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset vyokky/GUI-360: https://huggingface.co/datasets/vyokky/GUI-360
