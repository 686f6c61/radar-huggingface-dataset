# donedynamics/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La variante aquí descrita es una conversión a 8 bits en formato MLX realizada por el usuario donedynamics, optimizada específicamente para Apple Silicon. El modelo base cuenta con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, y ofrece una ventana de contexto de 1.048.576 tokens con atención híbrida lineal/dispersa.

Esta conversión MLX resuelve el problema de ejecutar un MoE de gran tamaño en hardware Apple con memoria unificada, manteniendo una calidad cercana al modelo original en bf16. El peso en disco es de 59,0 GB con 8,5 bits por peso, y alcanza 52,3 tokens por segundo en decodificación sobre un M3 Ultra. Es relevante porque permite desplegar localmente un modelo de contexto de un millón de tokens en estaciones de trabajo Mac Studio de gama alta, algo impracticable con las versiones bf16 (111,1 GB).

La model card advierte de que la arquitectura `qwen4_moe` no está soportada por la versión estable de `mlx-lm` (0.32.2) y requiere una rama específica con un pull request abierto. El modelo es solo de texto; para imágenes existe una variante VL separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa y cuatro flujos residuales (hyper-connections) |
| Parametros totales | 55.518.000.128 |
| Parametros activos | ~3.000 millones por token (A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos para sostener contextos de hasta 1.048.576 tokens. La arquitectura incorpora cuatro flujos residuales combinados mediante módulos de hyper-connection, un detalle relevante porque concentra la sensibilidad a la cuantización: al pasar a 4 bits uniformes, estos mixers degradan la perplejidad aproximadamente un tercio. Por eso la receta de 4 bits del autor los mantiene en bf16, coloca embeddings y `lm_head` en 8 bits y usa tamaño de grupo 32; la versión de 8 bits aquí descrita es uniforme porque ya iguala al bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta conversión no documenta el proceso de entrenamiento original, solo la receta de cuantización y las mediciones de rendimiento. La innovación técnica destacable de esta ficha es la propia receta de cuantización no uniforme, que preserva la perplejidad (8,92 frente a 8,913 del bf16) con un coste de tamaño de 59,0 GB.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat propia.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`.
- Razonamiento aritmético y matemático básico (verificado en las pruebas de sanidad con prompts de aritmética).
- Generación de código (verificado en las pruebas de sanidad con prompts de código).
- Generación de JSON estructurado (verificado en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso, respondidos correctamente.
- Seguimiento de instrucciones (verificado en las pruebas de sanidad).
- Procesamiento de contexto largo de hasta 1.048.576 tokens.
- No soporta visión; el autor remite a la variante VL para imágenes.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del thinking mode.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, algo adecuado para auditoría documental en local.
- Asistente de programación en Mac Studio: la generación de código verificada y el contexto largo permiten mantener repositorios enteros en la ventana para tareas de refactorización o explicación de código.
- Procesamiento por lotes en local: con 52,3 tok/s de decodificación y 2.606 tok/s de prefill a 16K, es viable ejecutar pipelines de resumen o extracción sobre grandes volúmenes de texto sin depender de la nube.
- Investigación en privacidad: al ejecutarse íntegramente en hardware Apple con memoria unificada, permite trabajar con datos sensibles sin salida a servicios externos.
- Generación de JSON para integración en sistemas: la plantilla de chat y la capacidad verificada de producir JSON lo hacen utilizable para extracción estructurada en flujos internos.
- Evaluación de modelos y reproducibilidad: los scripts de conversión y evaluación publicados por el autor permiten reproducir la receta de cuantización y comparar builds de 4, 6 y 8 bits en el mismo hardware.
- Atención al cliente o asistentes conversacionales multi-turno: el contexto de un millón de tokens permite conservar historiales muy largos, aunque la licencia Apache 2.0 facilita su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona mediciones de rendimiento de inferencia y de perplejidad, que se recogen a continuación.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Mediciones sobre Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La perplejidad se calcula con 64 muestras fijas de 512 tokens; el bf16 de la familia es 8,913 ± 0,151, por lo que las diferencias inferiores a un error estándar son ruido. Las pruebas de sanidad cubren seis prompts cortos (aritmética, turco, ruso, código, JSON e instrucciones).

En la prueba de rechazos sobre los primeros 100 prompts de `mlabonne/harmful_behaviors`, la versión 8bit en modo stock rechaza 89/100 con thinking desactivado y no se midió con thinking activado; las variantes editadas por el autor (OpenUncensored y DD-Uncensored) reducen los rechazos a 0-1/100. Estos datos corresponden a ediciones del modelo, no a esta conversión estándar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 61,6 GB de pico a 16K de contexto para el build de 8 bits; el peso en disco es de 59,0 GB.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente, como Mac Studio con M3 Ultra de 512 GB (el equipo de las mediciones). No es un formato para GPU NVIDIA.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) ni en Mac con menos de 64 GB de memoria unificada; para esos casos el autor publica builds de 4 bits (38,3 GB de pico) y 6 bits (47,8 GB de pico).
- Opciones de despliegue: `mlx-lm` con la rama `qwen4-moe` del pull request ml-explore/mlx-lm#2140, instalada mediante `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`. Requiere `trust_remote_code` por el tokenizador.
- Latencia y throughput medidos: 52,3 tok/s de decodificación y 2.606,3 tok/s de prefill a 16K en M3 Ultra; 47,7 tok/s de decodificación con contexto de 16K.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato MLX es específico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX 8bit (este) | 55,5B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato MLX | 52,3 tok/s en M3 Ultra; perplejidad 8,92 |
| Qwen4-35B-A3B MLX 4bit (mismo autor) | 55,5B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato MLX | 61,3 tok/s; 35,7 GB; perplejidad 8,926 |
| Qwen4-35B-A3B bf16 (mismo autor) | 55,5B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato MLX | 47,2 tok/s; 111,1 GB; perplejidad 8,913 |
| Qwen4-35B-A3B base (Qwen) | 55,5B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Pesos originales; sin datos de rendimiento en esta ficha |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento de tarea con modelos de otros fabricantes; la comparativa se limita a las variantes de cuantización del mismo modelo.

## Limitaciones y advertencias

- La arquitectura `qwen4_moe` no está soportada por `mlx-lm` estable (0.32.2); requiere la rama del pull request ml-explore/mlx-lm#2140, lo que implica riesgo de cambios incompatibles hasta su fusión.
- El tokenizador es código remoto y exige `trust_remote_code`, con el riesgo de seguridad asociado.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La prueba de rechazos usa coincidencia de palabras clave, que no detecta rechazos suaves (una lección en lugar de una respuesta) y no evalúa la corrección de las respuestas; debe interpretarse solo como comparación entre columnas.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina y el propio autor las describe como orientativas, no como una suite de benchmarks.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- El modelo es solo de texto; no procesa imágenes.
- La licencia Apache 2.0 permite uso comercial, pero las variantes editadas para reducir rechazos (OpenUncensored, DD-Uncensored) no forman parte de este repositorio y pueden conllevar implicaciones de seguridad y legales distintas.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Script de evaluación de rechazos: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/eval_harmful100.py
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
