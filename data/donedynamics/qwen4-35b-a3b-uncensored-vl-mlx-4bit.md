# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición con ablación de rechazos (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo distribuye el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX. El modelo conserva la torre de visión del original, por lo que acepta entradas de imagen y texto (pipeline image-text-to-text).

Arquitectónicamente es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, y una ventana de contexto de 1.048.576 tokens. La edición "uncensored" elimina las respuestas de rechazo mediante ablación, y esta conversión añade mediciones de la tasa de rechazo en cada precisión, algo que los editores originales no habían verificado.

Su relevancia es doble: por un lado demuestra que es posible cuantizar a 4 bits una arquitectura MoE con cuatro flujos residuales sin degradar la perplejidad de forma significativa (9,098 frente a 9,035 en bf16), y por otro ofrece un punto de despliegue práctico para Mac con 36,6 GB en disco y 61 tok/s de decodificación en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cuatro flujos residuales (hyper-connections) |
| Parametros totales | 55.964.571.376 (~56B en safetensors; el autor lo denomina 35B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media); existen builds 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit mixto |
| Tamano en disco | 36,6 GB |
| Memoria pico | 39,2 GB a contexto de 16K |
| Velocidad de decodificacion | 61,0 tok/s (M3 Ultra) |
| Vision | si, torre de vision conservada en bf16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, disenado por Qwen. Una particularidad estructural es el uso de cuatro flujos residuales combinados mediante modulos mezcladores (hyper-connection mixers), que en la receta de cuantizacion resultan ser los modulos mas sensibles a la cuantizacion. La edicion OpenUncensored aplica ablacion de rechazos sobre los pesos del modelo original; no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

La conversion MLX emplea una receta de cuantizacion mixta: los mezcladores de hyper-connection se mantienen en bf16, los embeddings y la lm_head en 8 bits, y el resto en 4 bits con group size 32. La torre de vision tambien se conserva en bf16 porque una primera version cuantizada malinterpretaba las formas de las imagenes. La perplejidad resultante (9,098) queda a solo +0,063 respecto a bf16 (9,035), dentro de una desviacion estandar de ruido, mientras que una cuantizacion uniforme a 4 bits con group size 64 dispararia la perplejidad a 11,945.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat estilo ChatML.
- Razonamiento con modo thinking activado por defecto en la plantilla de chat; se puede desactivar con enable_thinking=False.
- Comprension de imagenes: la torre de vision procesa entradas image-text-to-text mediante tokens de imagen.
- Razonamiento matematico basico y generacion de codigo (verificado en las pruebas de sanidad del autor con prompts de aritmetica y codigo).
- Soporte multilingue parcial: las pruebas de sanidad incluyen turco y ruso, ambos superados.
- Salida estructurada en JSON (verificado en las pruebas de sanidad).
- Edicion sin rechazos: 0/30 rechazos medidos en prompts duales, frente a 13/30 del modelo original.
- No se dispone de informacion sobre soporte de tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 39,2 GB de memoria pico a 16K de contexto y decodifica a 61 tok/s en un M3 Ultra, lo que permite mantener conversaciones fluidas sin conexion a servicios externos.
- Analisis de imagenes en flujo local: con la torre de vision en bf16, se pueden procesar capturas, diagramas o fotografias y generar descripciones o respuestas sobre ellas directamente en Apple Silicon.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite ingerir libros completos, expedientes o bases de codigo y hacer preguntas sobre ellos en una sola pasada.
- Generacion de codigo en entornos de desarrollo para Mac: las pruebas de sanidad confirman generacion de codigo funcional, y el modelo puede integrarse en editores o scripts locales mediante mlx_lm.
- Investigacion sobre alineacion y seguridad: al ser una edicion con ablacion de rechazos y con tasas de rechazo medidas, sirve para estudiar el comportamiento de modelos sin filtros defensivos en entornos controlados.
- Prototipado de aplicaciones multimodales: al soportar image-text-to-text y salida JSON, es adecuado para construir clasificadores o extractores de informacion a partir de imagenes en fase de prototipo.
- Experimentacion con cuantizacion: los scripts y resultados publicados permiten reproducir y comparar recetas de cuantizacion sobre arquitecturas MoE con hyper-connections.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad, velocidad y pruebas de sanidad, pero no benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos disponibles son:

| Build | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Mem. pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

Prueba de vision: imagen sintetica de 640x480 con circulo rojo, cuadrado azul, triangulo verde y el texto "MLX 2026"; resultado 4/4.

Retencion de rechazos (30 prompts duales, thinking off, greedy): el modelo original rechaza 13/30 en 4 bits; esta edicion rechaza 0/30 en 4 bits.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 39,2 GB pico a contexto de 16K; el repo ocupa 36,6 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor mide en un Mac Studio con M3 Ultra y 512 GB. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Mac con al menos ~40 GB de memoria unificada para el contexto medido. Un Mac con 64 GB o mas es el minimo practico.
- Opciones de despliegue: mlx-lm con soporte para qwen4_moe (rama qwen4-moe-vision del PR ml-explore/mlx-lm#2141), mas tiktoken y xgrammar. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 61,0 tok/s de decodificacion y 2604,7 tok/s de prefill a 16K en M3 Ultra. A 16K de contexto la decodificacion baja a 54,9 tok/s.
- Requisito critico: la version publicada de mlx-lm (0.32.2) no reconoce la arquitectura qwen4_moe; hay que instalar la rama del PR fijada al commit probado y pasar trust_remote_code por el tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit (este) | ~56B totales, ~3B activos | 1.048.576 | MLX 4-bit | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | ~56B totales, ~3B activos | 1.048.576 | MLX 6-bit | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | ~56B totales, ~3B activos | 1.048.576 | MLX bf16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | ~56B totales, ~3B activos | 1.048.576 | safetensors | no disponible | Hugging Face |

Las alternativas comparables son las otras precisiones del mismo modelo, que comparten pesos y difieren en tamano, velocidad y perplejidad. No se dispone de datos de rendimiento en benchmarks estandar para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Modelo con ablacion de rechazos: no aplica filtros de seguridad y puede generar contenido danino, ilegal o inseguro. No es apto para despliegues publicos sin moderacion externa.
- Requiere una rama no fusionada de mlx-lm; la version estable no carga la arquitectura qwen4_moe. Esto implica dependencia de un commit concreto y riesgo de rotura en actualizaciones.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- El modo thinking esta activado por defecto en la plantilla de chat; con max_tokens bajo se puede devolver solo razonamiento sin respuesta final.
- La cuantizacion a 4 bits degrada ligeramente la perplejidad (+0,063), dentro del ruido pero no nula; para maxima fidelidad conviene usar 6 u 8 bits.
- La torre de vision debe mantenerse en bf16; cuantizarla provoca errores de interpretacion de formas.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad independientes.
- Las mediciones de rendimiento provienen de una sola maquina (M3 Ultra, 512 GB) y de ejecuciones unicas; no constituyen un benchmark exhaustivo.
- El numero de parametros reportado en safetensors (~56B) no coincide con la denominacion comercial "35B-A3B"; conviene verificar el conteo real antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Modelo base (edicion uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
