# gorpix/Hieronymus-2.4M

## Resumen
Hieronymus-2.4M es un modelo de lenguaje de 2,4 millones de parámetros desarrollado por gorpix, entrenado desde cero con una arquitectura de transformer con bucles (looped transformer). Su objetivo es demostrar que un modelo conversacional funcional puede caber en un disquete de 1,44 MB y ejecutarse completamente offline en un PC con Windows 3.1 y un procesador 486DX2, o en hardware moderno mediante un motor Python + NumPy de un solo archivo.

Resulta relevante como ejercicio de retrocomputación y de eficiencia extrema: combina atención GQA, activaciones ReLU², entrenamiento consciente de cuantización (QAT) con precisión mixta IQ4_NL de 4/5/7 bits y una tabla de memoria n-grama opcional (Engram) de 4 bits. El modelo está orientado a preguntas factuales breves, chat de seguimiento corto, razonamiento paso a paso en acertijos lógicos pequeños y ejecución de herramientas integradas como calculadora, conversión de unidades y bases, reloj y lanzamiento de aplicaciones de Windows 3.1.

La versión actual es la 1.1-1226, con licencia MIT y soporte únicamente para inglés. No es un asistente generalista: el propio autor lo describe como un modelo de mundo pequeño, con conocimiento limitado y capacidad de razonamiento restringida a las formas de puzzle con las que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con atención GQA y activaciones ReLU² |
| Parametros totales | 2.436.674 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL mixto de 4/5/7 bits (QAT); pesos FP32 en safetensors; GGUF en repo de terceros |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), binario cuantizado propietario (HIERONYM.BIN) y GGUF |

## Arquitectura y entrenamiento
El modelo utiliza un transformer con bucles, es decir, un bloque de capas compartido que se aplica repetidamente, con atención de consultas agrupadas (GQA) y funciones de activación ReLU². Los detalles concretos del número de capas, dimensiones ocultas y número de bucles no están disponibles en la información proporcionada.

El entrenamiento se realizó desde cero con cuantización consciente (quantization-aware training) en precisión mixta IQ4_NL de 4, 5 y 7 bits, lo que permite que el modelo cuantizado quepa en un disquete de 1,44 MB. Además, incorpora opcionalmente una tabla de memoria n-grama de 4 bits denominada Engram, que actúa como memoria de corto alcance y puede desactivarse para obtener el modo STD. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El propio autor señala que la persona del asistente resultó degradada respecto a su versión anterior de 9,9 millones de parámetros, donde el dataset de persona estaba escrito a mano.

## Capacidades
- Generación de texto breve y respuestas factuales cortas en inglés.
- Razonamiento paso a paso en acertijos lógicos pequeños del tipo entrenado (por ejemplo, comparaciones de alturas entre personas).
- Refusal ante nombres inventados o consultas sobre entidades desconocidas.
- Herramientas integradas: calculadora aritmética, conversión de unidades y bases numéricas, reloj y fecha, notas, temporizador, dados y lanzamiento de aplicaciones de Windows 3.1.
- Conversaciones multiturno cortas con `--keep-context`, limitadas a referencias simples como "there" o "it".
- Respuestas con estilo de persona definida ("Hieronymus", lobo).
- No se mencionan capacidades de código, matemáticas avanzadas, visión, audio, tool calling genérico ni agentes multi-paso.

## Casos de uso
- Demostración educativa de retrocomputación: ejecutar un chatbot real bajo Windows 3.1 en un 486DX2 o emuladores como DOSBox-X y 86Box, ilustrando cómo un modelo cuantizado puede convivir con hardware de los años 90.
- Aprendizaje de arquitecturas eficientes: usar el código de `hieronymus.py` (Python + NumPy, un solo archivo) como material didáctico para estudiar transformers con bucles, GQA y QAT desde cero.
- Investigación sobre cuantización consciente en modelos diminutos: los pesos FP32 en safetensors permiten analizar el impacto de IQ4_NL de 4/5/7 bits en un modelo de 2,4 millones de parámetros.
- Base para fine-tuning experimental: al estar en licencia MIT y publicar pesos FP32, es un punto de partida barato para investigar persona, diálogo corto o memorización de hechos en modelos de muy bajo cómputo.
- Asistente offline con herramientas aritméticas y de conversión: la calculadora y la conversión de bases integradas permiten responder operaciones sencillas sin red ni hardware dedicado.
- Integración en demos de software retro o proyectos artísticos que requieran un chatbot autocontenido que arranque desde disquete y no dependa de servicios externos.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Multiple-choice | ARC-Easy (subconjunto de prueba de 300 preguntas) | accuracy, per-byte normalized | 32,7 |
| Multiple-choice | SciQ (subconjunto de prueba de 300 preguntas, closed book) | accuracy, per-byte normalized | 33,7 |
| Text-generation | bAbI tasks 1 + 15 (50 cada una) | accuracy, greedy, gold word in answer | 36,0 |
| Text-classification | BLiMP (500 pares mínimos) | accuracy | 65,4 |

Los resultados anteriores han sido declarados por el autor del modelo y figuran como no verificados (`verified: false`) en el model-index. No se dispone de resultados adicionales de benchmarks en la información proporcionada.

## Requisitos de hardware
- Almacenamiento: el modelo cuantizado cabe en un disquete de 1,44 MB; el repositorio ocupa aproximadamente 0,1 GB, mayoritariamente por los pesos FP32.
- Ejecución retro: Windows 3.1 sobre un 486DX2 o superior con coprocesador matemático; el modelo se lee del disquete directamente a RAM y se puede copiar al disco duro (unos 2,1 MB) para acelerar el arranque.
- Ejecución moderna: cualquier equipo capaz de ejecutar Python 3.8+ con NumPy; no requiere GPU.
- GPU recomendadas: no se especifican; el motor de referencia es CPU + NumPy.
- Despliegue: motor propio `hieronymus.py` (Python + NumPy), versión nativa para Windows 3.1 y versión GGUF publicada en un repositorio de terceros en Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| Hieronymus-2.4M | 2.436.674 | no disponible | ARC-Easy 32,7; SciQ 33,7; bAbI 36,0; BLiMP 65,4 | MIT | safetensors, binario IQ4_NL, GGUF |
| Hieronymus-9.9M (version anterior referida por el autor) | 9,9 M (aproximado, segun referencia del autor) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de transformers diminutos para retrocomputacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación explícitamente mencionada por el autor es con su versión anterior de 9,9 millones de parámetros, de la que no se publican datos formales en la información disponible. No se dispone de comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Conocimiento limitado: el autor reconoce que el modelo comete errores en hechos conocidos, por ejemplo afirmar que la Guerra Fría terminó en 1945.
- No puede escribir historias ni generar texto largo coherente.
- Razonamiento restringido a las formas de puzzle vistas en entrenamiento; reformulaciones pueden producir salidas sin sentido.
- Las preguntas de seguimiento multirrefurenciales fallan salvo referencias simples como "there" o "it".
- Solo soporta inglés.
- Riesgo de alucinación en preguntas fuera de su dominio; incorpora refusal para nombres inventados, pero no cubre todos los casos.
- Persona potentialmente degradada respecto a la versión de 9,9 M, según el propio autor.
- Aplica licencia MIT, lo que permite uso comercial, pero el modelo es una demostración técnica y no está validado para aplicaciones en producción.
- El motor Python no carga los pesos FP32 en safetensors; requiere el binario cuantizado HIERONYM.BIN y, opcionalmente, ENGRAM.BIN.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gorpix/Hieronymus-2.4M
- GGUF en repositorio de tercero: https://huggingface.co/onicubag/Hieronymus-2.4M
