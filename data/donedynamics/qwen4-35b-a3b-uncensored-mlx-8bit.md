# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversión a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con ablación de rechazos (refusal-ablated) del Qwen/Qwen4-35B-A3B. Lo publica el usuario donedynamics y está pensado específicamente para Apple Silicon, de modo que pueda ejecutarse de forma nativa sobre el framework MLX en equipos Mac con chip de la serie M.

El modelo emplea una arquitectura MoE (mixture of experts) de tipo qwen4_moe con 35 000 millones de parámetros nominales y aproximadamente 3000 millones activos por token, lo que permite un decodificado rápido pese al tamaño total. Según los datos reales de safetensors, el repositorio contiene 55 518 000 128 parámetros en disco, y la model card declara una longitud de contexto de 1 048 576 tokens. Es un modelo solo de texto: para imagen existe un hermano VL separado.

Su relevancia actual reside en dos factores. Por un lado, ofrece una vía práctica de ejecutar un modelo MoE grande en hardware de Apple con velocidades de decodificado superiores a 50 tokens por segundo en un M3 Ultra. Por otro, mide y documenta de forma explícita la tasa de rechazos en cada precisión de cuantización, un dato que la edición original no había verificado, y demuestra que la ablación se mantiene incluso tras cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), solo texto |
| Parámetros totales | 55 518 000 128 (según safetensors); nominal 35B en la model card |
| Parámetros activos | ~3B por token (A3B) |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantización | 8 bits (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pruebas en turco y ruso, pero no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con cuatro flujos residuales que se combinan mediante módulos de hyper-connection. La model card identifica estos mixers de hyper-connection como los módulos más sensibles a la cuantización: al mantenerlos en bf16 se reduce la perplejidad de 11,945 a 9,361 en la receta de 4 bits. La conversión a 8 bits es uniforme y, según las mediciones del autor, ya iguala el rendimiento en bf16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen4-35B-A3B. La edición OpenUncensored aplica una ablación de rechazos (refusal ablation) sobre el modelo original; el repositorio de donedynamics añade la cuantización MLX y la medición de la tasa de rechazos en cada precisión, pero no documenta el proceso de edición en sí. El tokenizador se distribuye como código remoto, por lo que requiere `trust_remote_code`.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat propia.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat; puede desactivarse con `enable_thinking=False`.
- Razonamiento multi-paso y aritmética básica (la model card verifica seis prompts de sanidad: aritmética, turco, ruso, código, JSON e instrucciones).
- Generación de código y salida estructurada en JSON.
- Capacidad multilingüe parcial, con pruebas documentadas en turco y ruso.
- Sin capacidades de visión: es un modelo solo de texto; para imágenes hay que usar el hermano VL.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- Comportamiento sin rechazos: 0/100 rechazos en el conjunto de prueba de comportamientos dañinos, tanto con thinking activado como desactivado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el build de 8 bits ocupa 59 GB y alcanza 52,1 tok/s de decodificado en un M3 Ultra, lo que permite ejecutar un MoE de 35B en un equipo de sobremesa sin GPU dedicada.
- Asistentes conversacionales de contexto largo: con 1 048 576 tokens de ventana se pueden mantener conversaciones multi-turno o procesar documentos extensos sin truncar, aunque el consumo de memoria crece con el contexto (61,6 GB de pico a 16K tokens).
- Generación de código en local: la verificación de sanidad incluye prompts de código y JSON, y el modelo puede integrarse en flujos de desarrollo sobre MLX sin depender de la nube.
- Investigación sobre alineación y seguridad: la model card publica tasas de rechazo medidas con un protocolo reproducible (mlabonne/harmful_behaviors), lo que lo hace útil para estudiar cómo la cuantización afecta a la ablación de rechazos.
- Procesamiento de textos multilingües: las pruebas en turco y ruso sugieren utilidad para tareas en idiomas distintos del inglés, aunque no hay una lista oficial de idiomas.
- Prototipado de aplicaciones de texto en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: el autor publica builds en 4, 6, 8 bits y bf16 con perplejidad y velocidad medidas, lo que permite elegir el equilibrio entre tamaño y calidad para un despliegue concreto.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar como MMLU, HumanEval o GSM8K. Sí aporta mediciones de perplejidad, velocidad y tasa de rechazos del propio autor:

| Build | Tamaño | Decodificado | Decod. a 16K | Prefill a 16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 | 6/6 |

Medido en Mac Studio con M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido.

Tasa de rechazos (primeros 100 prompts de mlabonne/harmful_behaviors, thinking desactivado):

| Precisión | Stock | Edición OpenUncensored | DD-Uncensored |
|---|---|---|---|
| 4bit | 90/100 | 1/100 | 0/100 |
| 6bit | 91/100 | 0/100 | 0/100 |
| 8bit | 89/100 | 1/100 | 0/100 |
| bf16 | 90/100 | 1/100 | 0/100 |

## Requisitos de hardware

- Memoria: 59,0 GB en disco; pico de 61,6 GB de memoria con contexto de 16K tokens. Para contexto completo de 1M tokens el consumo sería muy superior y no está medido.
- GPU recomendadas: Apple Silicon de gama alta. El autor mide en un M3 Ultra con 512 GB de memoria unificada; no hay datos para chips M1, M2 o M4 de menor memoria.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: requiere Apple Silicon con al menos 64 GB de memoria unificada para el build de 8 bits a contextos moderados. El build de 4 bits (35,7 GB, 38,3 GB de pico) es más asequible para equipos de 48-64 GB.
- Despliegue: exclusivamente mediante mlx-lm. La versión publicada (0.32.2) no reconoce la arquitectura qwen4_moe; hay que instalar la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140 con `tiktoken` y `xgrammar`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 52,1 tok/s de decodificado y 2595,7 tok/s de prefill a 16K en M3 Ultra. Son ejecuciones únicas en una sola máquina, no una suite de benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8bit MLX) | 55,5B totales / ~3B activos | 1 048 576 | MLX safetensors | apache-2.0 | Hugging Face, requiere rama de mlx-lm |
| Qwen4-35B-A3B-Uncensored-MLX-4bit (mismo autor) | 55,5B / ~3B activos | 1 048 576 | MLX safetensors | apache-2.0 | Hugging Face, 35,7 GB, 61,6 tok/s |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 (mismo autor) | 55,5B / ~3B activos | 1 048 576 | MLX safetensors | apache-2.0 | Hugging Face, 111,1 GB, 47,0 tok/s |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B / ~3B activos | 1 048 576 | safetensors | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento cognitivo con modelos de otros fabricantes; la comparación se limita a los builds del mismo autor y al modelo base.

## Limitaciones y advertencias

- Modelo sin rechazos por diseño: la ablación elimina las respuestas de negativa ante comportamientos dañinos (0/100 en la prueba). No es apto para despliegues públicos sin filtros externos de seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como cualquier modelo generativo, puede producir información falsa con aparente seguridad.
- Soporte de software incompleto: la arquitectura qwen4_moe no está en la versión estable de mlx-lm; depende de una rama no fusionada, lo que implica riesgo de rotura en actualizaciones.
- Tokenizador como código remoto: requiere `trust_remote_code`, con el riesgo de seguridad que ello conlleva.
- Contexto muy largo no verificado: aunque se declaran 1M tokens, las mediciones de memoria solo llegan a 16K; el comportamiento a contextos extremos no está documentado.
- Idiomas no declarados: no hay lista oficial; las pruebas en turco y ruso son puntuales y no garantizan calidad general multilingüe.
- Solo texto: no procesa imágenes ni audio.
- Compatibilidad limitada a Apple Silicon: no hay builds para CUDA ni ROCm en este repositorio.
- Mediciones de rendimiento de una sola ejecución en una sola máquina: deben tomarse como orientativas, no como benchmark reproducible.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
