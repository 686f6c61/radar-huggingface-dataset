# anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF

## Resumen

Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF es una compilación GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, del que este artefacto conserva únicamente 66 de los 256 expertos por capa mediante poda guiada por REAP sobre texto intensivo en código. El resultado es un fichero de 7,6 GB que cabe en GPUs de consumo con 10 GB de VRAM manteniendo un contexto de 32K.

La innovación principal frente a la compilación anterior del mismo autor es que las correcciones del adaptador se han fusionado directamente en los pesos de los expertos, eliminando la necesidad de cargar un LoRA en tiempo de ejecución. Esto reduce el consumo de VRAM de 8,8 GB a 8,2 GB a 32K de contexto y duplica aproximadamente la velocidad de generación (de 36,6 a 56,8 tokens/s en la medición del autor). Además incluye opcionalmente el helper DFlash2 para decodificación especulativa, que aporta un factor adicional de velocidad de 1,4x.

El modelo está pensado para desarrolladores que quieran ejecutar un modelo de razonamiento y código de gama alta en hardware asequible. Requiere una tabla n-gram externa de 10,7 GB que permanece en disco y se lee por mmap, por lo que el despliegue necesita tanto VRAM como espacio en disco. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos por capa, 8 activos por token en el modelo original; esta compilación conserva 66 expertos por capa |
| Parámetros totales | 11.114.509.440 (metadatos del Hub para los pesos podados); el modelo base declara 35B totales |
| Parámetros activos | 3B (modelo base A3B) |
| Longitud de contexto | 32K probado en 10 GB; hasta 128K con 9,8 GB de VRAM |
| Tipos de cuantización | GGUF UD-Q4_K_XL (modelo principal), IQ4_NL (tabla n-gram), BF16 (helper DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 sub-redes expertas por capa, de las que se activan 8 por token. Esta compilación aplica una poda REAP que retiene los 64 expertos más relevantes para texto de código, más los 2 siguientes en el ranking reincorporados y reentrenados, lo que da 66 expertos por capa. El fichero resultante pasa de 23,0 GB (UD-Q4_K_XL sin podar) a 7,6 GB. Las correcciones del adaptador de la compilación anterior se han fusionado de forma estática en los pesos de los expertos, de modo que no hay sobrecoste en tiempo de inferencia.

El modelo depende de una tabla n-gram (lookup table) de 10,7 GB en formato IQ4_NL, tomada sin modificar del fichero de unsloth. El modelo lee 16 filas de esa tabla por cada palabra generada; con `-lm mmap -lzm on` la tabla permanece en disco y solo se cargan en memoria las filas necesarias, de modo que no consume VRAM. El autor no documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base. La compilación incluye opcionalmente el helper DFlash2 de RadixArk convertido a GGUF para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código: el proceso de poda está optimizado para texto intensivo en código, con evaluación en LiveCodeBench.
- Razonamiento con cadena de pensamiento; el autor advierte que el modelo podado tiende a repetirse durante el razonamiento y requiere penalizaciones y redibujado.
- Decodificación especulativa mediante el helper DFlash2 opcional (0,8 GB), que acelera la generación aproximadamente 1,4x.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas de chat vía `--jinja` en llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistencia de código en estación de trabajo local: con 8,2 GB de VRAM a 32K de contexto, el modelo cabe en una GPU de consumo de 10 GB y permite autocompletado y generación de funciones en un IDE sin depender de la nube.
- Razonamiento sobre repositorios medianos: la ventana de 32K permite cargar varios ficheros de un proyecto y pedir refactorizaciones o explicaciones que abarquen múltiples módulos.
- Evaluación de modelos podados en investigación: el repositorio incluye la carpeta `selections/` con los expertos exactos conservados y restaurados por capa, lo que facilita reproducir y auditar el proceso de poda REAP.
- Despliegue en hardware limitado con decodificación especulativa: el helper DFlash2 permite alcanzar velocidades cercanas a las del modelo sin podar (56,8 tokens/s en la medición del autor) dentro de 9,6 GB de VRAM a 32K.
- Generación de código en pipelines automatizados: el script `redraw.py` implementa una política de parada y reintento (máximo tres intentos) que evita bucles de repetición, útil para integrar el modelo en tareas batch de generación de tests o parches.
- Prototipado de agentes conversacionales: la compatibilidad con endpoints y la plantilla de chat de Qwen4 permiten montar un servidor llama.cpp local y conectarlo a frameworks de agentes, siempre con el contexto de 32K como límite.
- Comparación de estrategias de poda: la tabla de resultados del autor (65 problemas resueltos con poda simple al 25% frente a 86 con esta compilación) sirve como referencia para estudiar el impacto de restaurar expertos y fusionar correcciones.

## Benchmarks y rendimiento

| Métrica | Poda simple 25% | Compilación anterior 10 GB | Esta compilación |
|---|---|---|---|
| LiveCodeBench (sobre 130) | 65 | 87 | 86 |
| HumanEval+ (sobre 164) | 126 | no medido | no medido |
| MBPP+ (sobre 378) | 233 | no medido | no medido |
| Velocidad de generación, 1 petición | no disponible | 36,6 tokens/s | 56,8 tokens/s |
| VRAM a 32K de contexto | no disponible | 8,8 GB | 8,2 GB |
| VRAM a 128K de contexto | no disponible | 10,4 GB | 9,8 GB |
| Tamaño del fichero del modelo | no disponible | 7,6 GB | 7,6 GB |

Las mediciones de velocidad se realizaron en una NVIDIA DGX Spark, no en una tarjeta de 10 GB, según el autor. La comparación con la compilación anterior (86 frente a 87 problemas) está dentro del intervalo de confianza del 95% (entre 9 menos y 8 más), por lo que no es estadísticamente distinguible. Frente a la poda simple, la mejora de 21 problemas (16 puntos porcentuales) sí es significativa (entre 7 y 25 puntos).

## Requisitos de hardware

- VRAM: 8,2 GB a 32K de contexto; 9,8 GB a 128K; 9,6 GB con el helper DFlash2 a 32K.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para el modo base; el autor probó en NVIDIA DGX Spark. No se especifican modelos concretos de consumo, pero 10 GB encaja en RTX 3080, RTX 4080 y RTX 4090.
- Cabe en GPU de consumo: sí, con 10 GB o más de VRAM.
- Espacio en disco: 7,6 GB para el modelo, 10,7 GB para la tabla n-gram y 0,8 GB para el helper DFlash2 opcional; el repositorio completo ocupa 20,5 GB.
- Despliegue: llama.cpp (build con soporte Qwen4, PR #33626, verificado con el commit `a274a3948`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 56,8 tokens/s con una petición en DGX Spark; 36,6 tokens/s en la compilación anterior; aproximadamente 1,4x adicional con DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench (sobre 130) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta compilación (Qwen4-35B-A3B podado, fusionado) | 11,1B en pesos (base 35B/3B activos) | 32K en 10 GB; 128K en 9,8 GB | 86 | Apache 2.0 | Hugging Face, GGUF |
| Compilación anterior 10 GB (con adaptador) | 11,1B en pesos | 32K en 8,8 GB | 87 | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B UD-Q4_K_XL sin podar | 35B (3B activos) | 32K en 23,1 GB | no medido | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-16GB (poda al 50%) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- La poda a 66 de 256 expertos por capa puede degradar capacidades fuera del dominio de código; no se han medido HumanEval+ ni MBPP+ en esta compilación.
- El modelo tiende a entrar en bucles de repetición durante el razonamiento; el autor exige usar `--presence-penalty 1.5 --repeat-last-n 20480` y el script `redraw.py` o una política equivalente en el cliente.
- Es obligatorio cargar la tabla n-gram con `--ple`; sin ella el modelo no arranca.
- No se debe aplicar el adaptador `--lora-scaled` de la compilación anterior, ya que las correcciones ya están fusionadas y se aplicarían dos veces.
- El consumo de disco es elevado (20,5 GB de repositorio) aunque la VRAM sea reducida.
- No se documentan los idiomas soportados ni sesgos conocidos.
- Las mediciones de velocidad proceden de una DGX Spark y no de una GPU de 10 GB, por lo que el rendimiento en tarjetas de consumo puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y la tabla de unsloth deben verificarse por separado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF
- Compilación anterior de 10 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Compilación de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: #33626 (merged 2026-12-03)
