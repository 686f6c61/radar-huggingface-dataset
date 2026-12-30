# dgjy/Qwen4-35B-A3B-ZeroDRAM

## Resumen

Qwen4-35B-A3B-ZeroDRAM es una recompresión del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario dgjy, pensada para ejecutarse en equipos sin GPU y con muy poca RAM gracias al motor ZeroDRAM. El fichero de pesos ocupa 17,8 GB frente a los 114 GB del original, lo que permite cargar un modelo de arquitectura MoE de 35B parámetros en un portátil convencional (macOS, Windows o Linux) con memoria limitada a 2-8 GB. La técnica se basa en mantener en SSD la mayor parte de los pesos y cargar únicamente los expertos (8 de 256 por capa en las 40 capas) y las filas de la tabla de embeddings correspondientes a los últimos tokens.

A diferencia de una cuantización GGUF estándar, este fichero no son los pesos originales: han sido redondeados y reajustados por el compresor de ZeroDRAM, y solo funciona con el runtime ZeroDRAM (versión 3.0 o superior). El modelo mantiene las capacidades de chat y razonamiento de su base, incluido un modo de pensamiento opcional, y se complementa con tres ficheros auxiliares pequeños (visión, especulación y muestreo) que el programa descarga automáticamente. Es relevante ahora porque demuestra que un MoE de decenas de miles de millones de parámetros puede ser usable en hardware consumer sin GPU dedicada, sacrificando algo de fidelidad probabilística frente al original a cambio de una huella de memoria drásticamente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con memoria de tamaño fijo en 3 de cada 4 capas en lugar de atención; 40 capas, 256 expertos por capa, 8 activos por token |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según sufijo A3B del nombre) |
| Longitud de contexto | no disponible (se menciona que las capas con memoria fija hacen que los textos largos apenas ralenticen el modelo) |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (.zdram), con pesos redondeados y reajustados; el programa acepta un límite de memoria configurable |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | ZeroDRAM (.zdram), 17,8 GB, SHA-256 e8234bdca288b2ac2db40c14cab9610dcaf598c1df24474017a9c82a4b3bf266 |

## Arquitectura y entrenamiento

El modelo original Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas, 256 expertos por capa y 8 expertos activos por token, lo que da unos 3B parámetros efectivos por paso sobre 35B totales. En esta versión ZeroDRAM se sustituye la atención por una memoria de tamaño fijo en tres de cada cuatro capas, de modo que el coste por token crece poco con la longitud de la secuencia. Los pesos se almacenan en SSD y se transfieren a memoria solo los expertos y las filas de embeddings necesarios, de ahí que el fichero de 17,8 GB pueda operar con 2-8 GB de RAM.

No se dispone de información sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO. Lo que sí documenta el autor es el procedimiento de compresión: los pesos originales se redondean y se reajustan mediante el compresor de ZeroDRAM (`large/` en el repositorio), lo que introduce una divergencia frente al original. Las componentes de visión y de predicción especulativa no están en este fichero, sino en ficheros aparte (`qwen4-35b.eyes`, `qwen4-35b.scout`, `qwen4-35b.sieve`).

## Capacidades

- Generación de texto y chat conversacional en inglés, chino, italiano, francés, alemán y español.
- Razonamiento con modo de pensamiento opcional, activable con `--think` o desde la interfaz de chat.
- Generación de código en Python, JavaScript y SQL (el autor reporta 112 de 120 programas correctos y 38 de 40 cálculos).
- Respuestas cognitivas evaluadas por MMLU: 76,9 % de acierto sobre 489 preguntas sin modo de pensamiento, frente al 77,7 % del original.
- Visión artificial opcional mediante el fichero auxiliar `qwen4-35b.eyes` (287 MB), que el programa descarga automáticamente.
- Predicción especulativa opcional mediante `qwen4-35b.scout` (240 MB) y muestreo eficiente con `qwen4-35b.sieve` (98 MB).
- Exposición de API compatible con OpenAI mediante `zerodram serve`.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Ejecución local en portátiles sin GPU: el modelo puede correr en un MacBook Air M4 con 16 GB a 42 tokens/s con límite de 8 GB o 5,5 tokens/s con 2 GB, lo que permite disponer de un chatbot privado para trabajo personal o educativo sin enviar datos a la nube.
- Asistentes en entornos con CPU y poca memoria: equipos con 4-8 GB de RAM total pueden alojar el modelo mediante `zerodram serve` y ofrecer una API compatible con OpenAI a otras herramientas internas.
- Ayuda con código en proyectos pequeños: la generación de programas en Python, JavaScript y SQL con 112 de 120 correctos la hace adecuada para generación de scripts, snippets y consultas SQL en editores o pipelines internos.
- Tareas de razonamiento con modo `--think`: al activar el pensamiento, el modelo puede explicar su razonamiento paso a paso en consultas de análisis o soporte técnico, manteniendo un coste de memoria constante.
- Procesamiento de documentos largos en máquinas modestas: al usar memorias de tamaño fijo en 3 de cada 4 capas, los textos largos degradan poco el rendimiento, por lo que es viable en tareas de resumen o extracción sobre documentos extensos.
- Educación y prototipado: el usuario puede experimentar con un MoE de 35B en su propio ordenador sin infraestructura cloud, útil para docencia o validación de ideas de ingeniería de prompts.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B original | Este fichero (ZeroDRAM) |
|---|---|---|
| Tamano | 114 GB | 17,8 GB |
| Divergencia (probabilidades frente al original) | 0 | 0,213 |
| Loss | 2,063 | 2,083 |
| MMLU (489 preguntas, sin pensamiento) | 77,7 % | 76,9 % |
| Programas correctos (120) | no disponible | 112 |
| Calculos correctos (40) | no disponible | 38 |

La divergencia es mayor en textos enciclopédicos y en idiomas distintos del inglés (0,33-0,40), aunque loss y MMLU se mantienen cerca del original. En comparación, el fichero GGUF `UD-IQ2_XXS` de 23,9 GB en llama.cpp obtiene 118 de 120 programas y 40 de 40 cálculos.

Rendimiento de inferencia en MacBook Air M4 (16 GB, sin ventilador), mediana de 6-8 respuestas:

| Limite de memoria | Tokens/s | Primer token |
|---|---|---|
| sin limite (10,9 GB en memoria) | 56 | 0,4 s |
| 8 GB | 42 | 0,9 s |
| 6 GB | 32 | 1,3 s |
| 4 GB | 17 | 1,6-2,1 s |
| 3 GB | 12 | 1,7 s |
| 2 GB | 5,5 | 1,7 s |
| 1 GB | 1,5 | 2,3 s |

Referencia del mismo equipo con llama.cpp y GGUF `UD-IQ2_XXS`: 22 tokens/s y 12,7 GB en memoria.

## Requisitos de hardware

- VRAM: no requiere GPU; el consumo de memoria es configurable con `--memory` entre 1 GB y 10,9 GB (sin límite) en el caso medido.
- RAM recomendada: 4-8 GB para uso cómodo; 2 GB funciona con 5,5 tokens/s; 1 GB solo es viable para pruebas.
- GPU: ninguna necesaria; el motor funciona en macOS, Windows 10/11 y Linux (x86-64 y arm64).
- Almacenamiento: SSD rápido imprescindible, ya que el fichero de 17,8 GB reside en disco y se consulta bajo demanda; HDD no es viable por el cuello de botella de lectura aleatoria.
- Despliegue: solo ZeroDRAM (versión 3.0 o superior), con subcomandos `get`, `chat` y `serve`; no es compatible con vLLM, llama.cpp, TGI, Ollama ni Transformers.
- Latencia y throughput: ver tabla del apartado anterior; el límite de memoria afecta a la velocidad, no a la respuesta según el autor.
- En hardware consumer Mac M4 el modelo queda usable desde 2 GB de límite; en equipos Windows/Linux con SSD NVMe se espera un comportamiento similar al depender más del ancho de banda de disco que de la CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B original | 35B (3B activos) | no disponible | MMLU 77,7 % | Apache-2.0 | Hugging Face (114 GB) |
| dgjy/Qwen4-35B-A3B-ZeroDRAM | 35B (3B activos) | no disponible | MMLU 76,9 % | Apache-2.0 | Hugging Face (17,8 GB) |
| GGUF UD-IQ2_XXS en llama.cpp | 35B (3B activos) | no disponible | 118/120 programas; 40/40 calculos | Apache-2.0 | llama.cpp (23,9 GB) |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (3B activos) | no disponible | divergencia 0,054 frente al original | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No son los pesos originales: el redondeo y reajuste del compresor ZeroDRAM modifica las probabilidades, con divergencia de 0,213 de media y de 0,33-0,40 en textos enciclopédicos y en idiomas distintos del inglés.
- Exclusividad de formato: el fichero `.zdram` solo funciona con ZeroDRAM 3.0 o superior; no es compatible con llama.cpp, Transformers, vLLM ni otros runtimes, lo que ata la puesta en producción a un proyecto concreto.
- Rendimiento dependiente de SSD: si el disco es lento o no es SSD, el modelo será impracticable por las continuas lecturas aleatorias.
- Calidad menor que el original en lenguas no inglesas: son los idiomas más afectados por la compresión, con divergencia de hasta 0,40.
- La cuantización introduce un sesgo distinto al del modelo original; para sistemas sensibles conviene validar muestras antes de desplegar.
- Con límites de memoria muy bajos (1-2 GB) la velocidad cae a 1,5-5,5 tokens/s, lo que limita su uso interactivo.
- El autor aclara que no ha sido producido ni verificado por Alibaba ni por el equipo de Qwen.
- No se documentan capacidades de tool calling, función de agentes ni longitud de contexto máxima, por lo que no debe asumirse su disponibilidad en producción.
- Licencia Apache-2.0 igual que el original: uso comercial permitido con la obligación de mantener avisos y atribución; conviene revisar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ZeroDRAM: https://github.com/zerodram/zerodram
- Resultados y comparativas: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Compresor de ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Releases de ZeroDRAM: https://github.com/zerodram/zerodram/releases
- Comparativa con modelos ZeroDRAM: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
