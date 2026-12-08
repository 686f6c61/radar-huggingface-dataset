# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con los mecanismos de rechazo ablacionados (abliterated) del Qwen/Qwen4-35B-A3B original. Está publicada por el usuario donedynamics y orientada específicamente a Apple Silicon, con soporte de visión y una ventana de contexto de 1.048.576 tokens.

El modelo emplea una arquitectura MoE (mixture of experts) de tipo transformer con cuatro flujos residuales (hyper-connections), 35B parámetros totales y 3B parámetros activos por token, lo que permite velocidades de decodificación notables en hardware de consumo de gama alta. El repositorio ocupa 46,1 GB en disco con 6,5 bits por peso, y el autor reporta 53,5 tok/s de decodificación en un M3 Ultra con 512 GB.

Su relevancia radica en dos factores: por un lado, ofrece una ruta práctica para ejecutar un modelo multimodal de 35B en Apple Silicon mediante MLX; por otro, el autor mide explícitamente la tasa de retención de rechazos en cada precisión, un dato que la edición original no había cuantificado. Requiere, sin embargo, una versión no publicada de mlx-lm con soporte para la arquitectura qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections (qwen4_moe) |
| Parametros totales | 55.964.571.376 (≈56B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits uniforme (6,5 bits por peso); existen builds 4bit, 8bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que activa 3B parámetros de los 35B totales por token generado. Una innovación estructural destacable son las hyper-connection mixers, módulos que combinan cuatro flujos residuales del modelo; el autor de la conversión identifica estos módulos como los más sensibles a la cuantización, hasta el punto de que mantenerlos en bf16 recupera buena parte de la perplejidad perdida con 4 bits (de 11,945 a 9,361 en la receta de 4 bits).

La edición Uncensored aplica una ablación de rechazos sobre el modelo original Qwen4-35B-A3B, es decir, se eliminan o atenúan los comportamientos de negativa ante peticiones consideradas dañinas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La conversión a MLX preserva la torre de visión en bf16, un detalle relevante porque el primer build VL en 4 bits la cuantizaba y provocaba errores en la interpretación de formas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con el formato ChatML (etiquetas im_start, im_end).
- Razonamiento en modo thinking: la plantilla razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con enable_thinking=False.
- Comprensión de imágenes (image-text-to-text): la torre de visión se mantiene en bf16 y procesa una imagen por cada token image_pad.
- Capacidades multilingües: el autor valida con prompts en turco y ruso en sus pruebas de cordura, aunque no se detalla la lista completa de idiomas.
- Generación de código y JSON: incluida en las seis pruebas de cordura del autor (aritmética, turco, ruso, código, JSON, instrucciones).
- Comportamiento sin rechazos (uncensored): la ablación elimina las negativas ante peticiones dañinas, según la metodología descrita.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador con un Mac Studio M3 Ultra puede ejecutar el modelo con 48,7 GB de memoria pico a 16K de contexto y procesar capturas de pantalla, diagramas o fotos junto a preguntas en lenguaje natural, sin depender de servicios en la nube.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes completos o bases de código de gran tamaño en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Investigación sobre alineación y seguridad: la tasa de rechazo medida sobre el split de test de mlabonne/harmful_behaviors (primeros 100 prompts) permite estudiar cómo la cuantización afecta a la ablación, un caso de uso académico directo.
- Generación de código en flujos locales: las pruebas de cordura incluyen código y JSON, por lo que puede integrarse en editores o scripts de automatización que se ejecuten íntegramente en el equipo del desarrollador.
- Prototipado de agentes conversacionales: la plantilla de chat y el modo thinking permiten construir asistentes que razonan paso a paso antes de responder, útil para tareas de planificación acotadas.
- Procesamiento por lotes de imágenes con descripción: la CLI de mlx_lm permite pasar imágenes y prompts en secuencia, adecuado para etiquetar o describir lotes de imágenes en local.
- Evaluación comparativa de cuantizaciones: los builds 4bit, 6bit, 8bit y bf16 del mismo autor, con perplejidad y velocidad medidas bajo el mismo protocolo, sirven para decidir el equilibrio entre calidad y memoria en despliegues reales.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad, velocidad y cordura medidas en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,035 ± 0,153.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La prueba de visión sobre una imagen sintética de 640×480 con un círculo rojo, un cuadrado azul, un triángulo verde y el texto "MLX 2026" arroja 4/4 aciertos en este build. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 48,7 GB de pico a 16K de contexto para el build de 6 bits; el repositorio ocupa 46,1 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta; el autor mide en un M3 Ultra con 512 GB. No hay datos de rendimiento en GPU NVIDIA o AMD para este build MLX.
- Compatibilidad con GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere al menos 64 GB de memoria unificada en Apple Silicon para el build de 6 bits, y 128 GB o más para trabajar con contextos largos con holgura.
- Opciones de despliegue: mlx-lm con la rama qwen4-moe-vision del PR ml-explore/mlx-lm#2141 (instalación desde el commit 9e1accb); requiere trust_remote_code por el tokenizer remoto y los paquetes tiktoken y xgrammar. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 53,5 tok/s de decodificación y 2537,4 tok/s de prefill a 16K en M3 Ultra; a 16K de contexto la decodificación baja a 48,2 tok/s. Son ejecuciones únicas en una sola máquina, según advierte el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (M3 Ultra) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | 56B totales / 3B activos | 1.048.576 | 53,5 tok/s | 48,7 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | 56B totales / 3B activos | 1.048.576 | 61,0 tok/s | 39,2 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | 56B totales / 3B activos | 1.048.576 | 52,2 tok/s | 62,5 GB | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | 56B totales / 3B activos | 1.048.576 | 46,9 tok/s | 114,4 GB | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión no publicada de mlx-lm: la 0.32.2 estable no reconoce la arquitectura qwen4_moe; hasta que se fusione el PR ml-explore/mlx-lm#2141 hay que instalar desde un commit concreto, lo que implica riesgo de rotura y falta de soporte oficial.
- El tokenizer es código remoto y exige trust_remote_code, con la superficie de ataque que ello conlleva en entornos de producción.
- Modelo ablacionado sin rechazos: la eliminación de negativas puede producir contenido dañino, ofensivo o ilegal según el contexto; no es apto para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de benchmarks estándar; las pruebas del autor se limitan a perplejidad, cordura por subcadena y una imagen sintética.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens bajo puede devolver solo razonamiento y ninguna respuesta, un fallo silencioso frecuente en integraciones.
- Idiomas no documentados: aunque se validan prompts en turco y ruso, no hay lista oficial de idiomas soportados ni evaluaciones multilingües.
- Sin soporte documentado de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de llamadas a funciones.
- Rendimiento medido en una sola máquina con ejecuciones únicas; el propio autor lo califica de guía, no de suite de benchmarks, y las diferencias de perplejidad por debajo de un error estándar (≈0,153) son ruido.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae íntegramente en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados del harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
