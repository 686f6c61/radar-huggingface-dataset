# I3lueee/Bonsai-2.5-27B-DFlash2-b16-helper-GGUF

## Resumen

Bonsai 2.5 27B - DFlash2 helper es un modelo borrador (draft model) diseñado para decodificación especulativa sobre Ternary Bonsai 2.5 27B, un modelo ternario de 27.000 millones de parámetros desarrollado por PrismML. Lo publica el usuario I3lueee en Hugging Face y su función no es generar respuestas de forma autónoma, sino proponer bloques de 16 tokens que el modelo grande verifica en una sola pasada, de modo que la salida final es idéntica a la que produciría el 27B, pero con una latencia mucho menor. El helper tiene 1.924.404.480 parámetros reales (aproximadamente 1,9B), 5 capas, y se distribuye cuantizado en Q4_K_M con un peso de 1,06 GB.

La relevancia del modelo es práctica: según las mediciones del autor, permite pasar de unos 56 tok/s a una media de 187 tok/s (hasta 433 tok/s en código) en una única GPU AMD RX 9070, lo que supone una aceleración de 3,3x sin alterar la calidad de la salida. Es, por tanto, una pieza de infraestructura de inferencia más que un modelo conversacional, y su utilidad está condicionada a un motor específico (el fork bonsai-2.5-speed de llama.cpp), porque el llama.cpp upstream carga el archivo pero no acepta ninguna de sus predicciones.

La arquitectura del helper es un transformer pequeño derivado de z-lab/Qwen3.8-27B-DFlash2, adaptado primero al formato ternario de Bonsai 2 y después reentrenado sobre respuestas del propio Bonsai 2.5. La licencia es Apache 2.0, heredada de los modelos de los que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 5 capas (modelo borrador para decodificacion especulativa DFlash2) |
| Parametros totales | 1.924.404.480 (aprox. 1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (probado con documentos de 18k tokens y un proyecto de 1M tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible (el entrenamiento incluye respuestas en ingles y, en la variante ampliada, datos no ingleses) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El helper es un transformer pequeño de 5 capas y unos 1,9B de parámetros que actúa como modelo borrador dentro de un esquema de decodificación especulativa con árbol. Predice bloques de 16 tokens que el modelo objetivo (Ternary Bonsai 2.5 27B) verifica simultáneamente como un árbol de 16 candidatos; las predicciones aceptadas se conservan y las rechazadas se descartan, garantizando que la salida sea exactamente la del 27B. El entrenamiento se realizó en tres fases documentadas: partida desde z-lab/Qwen3.8-27B-DFlash2 (Apache 2.0), adaptación a Ternary Bonsai 2 por parte de naklitechie, y finalmente un reajuste sobre 3.960 respuestas generadas por el propio Bonsai 2.5 (3,67M tokens, decodificación greedy) mediante LoRA de rango 128 aplicado a las proyecciones de atención y MLP más las capas de fusión y normalización, con posterior merge. Después se reentrenó sobre las mismas respuestas para bloques de 16 tokens y se cuantizó a Q4_K_M.

Una innovación técnica relevante es que Bonsai 2.5 almacena su tabla de tokens y su cabeza de salida en forma rotada (Hadamard). El fork bonsai-2.5-speed deshace esa rotación en el código del helper, mientras que el código DFlash2 de llama.cpp upstream no lo hace, lo que explica que el modelo cargue pero no acepte ninguna predicción en el motor estándar. El autor también documenta dos intentos de mejorar el helper (más datos y más capas) que no dieron mejoras significativas: ampliar el dataset aportó un +0,6% de tokens aceptados por verificación y un helper de 8 capas y 2,9B fue un 9-20% más lento con solo un +0,3% de aceptación.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Ternary Bonsai 2.5 27B; no es un modelo para uso directo como generador de respuestas.
- Aceleración de la inferencia del modelo objetivo sin alterar la salida (verificación exacta por árbol de 16).
- Rendimiento medido por tipo de prompt: chat 156 tok/s, código 433 tok/s, relato 115 tok/s, explicación 144 tok/s, documento de 18k tokens más pregunta 86 tok/s (frente a ~56 tok/s sin helper).
- En sesiones de agente largas: 5,88 tokens aceptados por verificación, 34,7% de las predicciones del árbol conservadas y 83% de los tokens escritos procedentes del helper.
- Soporte de tool calling y documentos largos de forma indirecta, a través del modelo objetivo; el helper fue entrenado con respuestas de Bonsai 2.5 en esos dominios.
- Capacidades multilingües: no disponibles como capacidad propia; la variante ampliada con más datos mejoró un +0,9% en tokens aceptados en textos no ingleses.
- No dispone de visión, audio ni modo de razonamiento extendido propios.

## Casos de uso

- Aceleración de un servidor de inferencia local de Bonsai 2.5 27B: desplegar el helper junto al modelo ternario en el motor bonsai-2.5-speed para multiplicar por 3,3 el throughput en una sola RX 9070, manteniendo la misma salida.
- Generación de código interactiva: con 433 tok/s en prompts de código, resulta adecuado para asistentes de autocompletado o revisión de código en estaciones de trabajo con GPU AMD.
- Sesiones de agente de larga duración: el helper mantiene 5,88 tokens aceptados por verificación y el 83% de los tokens escritos en un proyecto de 1M tokens, lo que reduce el coste por paso en bucles multi-step.
- Procesamiento de documentos largos con pregunta: con 86 tok/s en un documento de 18k tokens, es viable para resumen y extracción sobre corpus extensos en local.
- Chat conversacional de baja latencia: 156 tok/s en prompts de chat permite respuestas fluidas en atención al cliente o asistentes internos sin depender de la nube.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar árboles de borrador de 16 tokens, tasas de aceptación y el efecto de la rotación Hadamard en la cabeza de salida.
- Evaluación de hardware AMD para IA: permite medir el rendimiento de ROCm 7.2 y del fork de llama.cpp en GPUs de consumo como la RX 9070.

## Benchmarks y rendimiento

| Metrica | Con helper | Sin helper |
|---|---|---|
| Chat (tok/s) | 156 | ~56 |
| Codigo (tok/s) | 433 | ~56 |
| Relato (tok/s) | 115 | ~56 |
| Explicacion (tok/s) | 144 | ~56 |
| Documento 18k + pregunta (tok/s) | 86 | ~56 |
| Media (tok/s) | ~187 | ~56 |
| llama.cpp upstream Vulkan + helper (tok/s) | 13,0 | 53,2 |
| llama.cpp upstream ROCm + helper (tok/s) | 11,9 | no disponible |
| Fork bonsai-2.5-speed + helper (tok/s) | 188,4 | no disponible |

Comparativa interna de variantes del helper (media en respuestas no vistas):

| Variante | Tamano | Tokens aceptados por verificacion | Chat / codigo / documento 18k (tok/s) |
|---|---|---|---|
| Este helper | 1,9B, 5 capas | 4,86 | 156 / 432 / 86 |
| Reentrenado con mas datos | 1,9B, 5 capas | 4,89 (+0,6%) | 155 / 434 / 86 |
| Helper de 8 capas | 2,9B, 8 capas | 4,87 (+0,3%) | 141 / 346 / 78 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de velocidad y aceptación, no de calidad.

## Requisitos de hardware

- VRAM estimada para el helper: aproximadamente 1,06 GB en Q4_K_M, más la memoria del modelo objetivo Ternary Bonsai 2.5 27B (cuantizado Q2_0 según el ejemplo de uso del autor).
- GPU de referencia en las mediciones: AMD RX 9070 con ROCm 7.2, en Windows.
- Cabe en GPUs de consumo: el autor indica que el entrenamiento con LoRA se ajustó a una tarjeta de 16 GB; la inferencia del helper es ligera, pero requiere cargar también el modelo de 27B.
- Opciones de despliegue: fork bonsai-2.5-speed (llama.cpp modificado, release precompilada para Windows y RX 9070); llama.cpp upstream b12483 carga el archivo con --spec-type draft-dflash2 pero no obtiene aceleración.
- Comando de referencia: llama-server con -m del modelo 27B, -md del helper, -ngl 99, -ngld 99, -fa on, -np 1, --spec-type draft-dflash y --spec-draft-n-max 15, más DAILY4B_TREE=16 y los demás parámetros de launch/serve_bonsai.cmd.
- Throughput medido: ~187 tok/s de media con el fork frente a ~56 tok/s sin helper; en llama.cpp upstream el uso del helper degrada el rendimiento a 11,9-13,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai 2.5 27B DFlash2 helper (este) | 1,9B (5 capas) | No disponible | Borrador especulativo para Bonsai 2.5 27B | Apache 2.0 | GGUF en Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | No disponible | No disponible | Borrador especulativo para Qwen3.8-27B | Apache 2.0 | Hugging Face |
| naklitechie/Qwen3.8-27B-DFlash2-ternary-bonsai2 | No disponible | No disponible | Borrador adaptado a Ternary Bonsai 2 | Apache 2.0 | Hugging Face |
| Variante de 8 capas (interna, no publicada) | 2,9B (8 capas) | No disponible | Borrador ampliado | Apache 2.0 | No publicada |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a otros borradores; la comparación disponible se limita a velocidad y tasa de aceptación dentro del ecosistema Bonsai.

## Limitaciones y advertencias

- No es un modelo autónomo: genera borradores que deben ser verificados por Ternary Bonsai 2.5 27B; usarlo solo no produce respuestas válidas.
- Dependencia crítica del motor: en llama.cpp upstream acepta el 0% de sus predicciones y ralentiza la inferencia (13,0 tok/s Vulkan y 11,9 tok/s ROCm frente a 53,2 tok/s sin helper).
- La aceleración solo está verificada en el fork bonsai-2.5-speed, en Windows, con AMD RX 9070 y ROCm 7.2; no hay resultados publicados en otras GPU ni sistemas operativos.
- El contexto máximo no está documentado; las pruebas cubren hasta 18k tokens y un proyecto de 1M tokens, pero sin especificar el límite formal.
- Idiomas soportados no documentados; la mejora en textos no ingleses es marginal (+0,9% de tokens aceptados).
- Riesgo de alucinación: no aplica al helper de forma directa, ya que la salida la determina el modelo verificador; cualquier error de contenido proviene de Bonsai 2.5 27B.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones de los modelos de los que deriva (z-lab/Qwen3.8-27B-DFlash2 y naklitechie/Qwen3.8-27B-DFlash2-ternary-bonsai2).
- El autor declara que el proyecto se desarrolló con un agente de codificación de IA de frontera, lo que conviene tener en cuenta al auditar el código del fork.
- Solo se publica una cuantización (Q4_K_M); no hay variantes de mayor o menor precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/I3lueee/Bonsai-2.5-27B-DFlash2-b16-helper-GGUF
- Modelo base: https://huggingface.co/naklitechie/Qwen3.8-27B-DFlash2-ternary-bonsai2
- Modelo original del helper: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-gguf
- Motor bonsai-2.5-speed: https://github.com/Tudor-projs/bonsai-2.5-speed
- Release precompilada del motor: https://github.com/Tudor-projs/bonsai-2.5-speed/releases/latest
