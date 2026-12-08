# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un edit "abliterated" (sin rechazos) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado exclusivamente para Apple Silicon, aprovechando el framework MLX de Apple. El modelo conserva la torre de visión del original, por lo que es multimodal image-text-to-text.

Se trata de un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B activos por token, según declara el autor; sin embargo, el recuento real de safetensors en el repo asciende a 55.964.571.376 parámetros (55,96B), lo que sugiere que el etiquetado "35B" del nombre no coincide con el total almacenado. Soporta una ventana de contexto de 1.048.576 tokens y se distribuye bajo licencia Apache 2.0.

Su relevancia es doble: por un lado ofrece una vía práctica de ejecutar un MoE multimodal de gran contexto en hardware de consumo Apple (M3 Ultra); por otro, el autor aporta mediciones explícitas de retención de rechazos tras la cuantización, un dato que los editores del modelo base no habían verificado. El repo requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision |
| Parametros totales | 55.964.571.376 (segun safetensors); el nombre indica 35B |
| Parametros activos | 3B por token (segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts denominada qwen4_moe, con cuatro flujos residuales combinados mediante módulos "hyper-connection mixers". Esta particularidad arquitectónica es la que obligó al autor a un recetario de cuantización no uniforme: la cuantización uniforme a 4 bits degrada la perplejidad en aproximadamente un tercio, y el daño se concentra en esos mixers pequeños, que apenas ahorran espacio al cuantizarse. En el build de 8 bits la cuantización es uniforme porque ya iguala a bf16 en perplejidad. La torre de visión se mantiene en bf16 en todas las variantes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo base es un edit "abliterated" (eliminación de la dirección de rechazo) del Qwen4-35B-A3B original, y esta conversión MLX añade la medición de la tasa de rechazo a cada precisión. El autor documenta el recetario de conversión en el script convert_qwen4.py y las mediciones en el repositorio qwen-mlx-builds.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat (etiquetas think); se puede desactivar con enable_thinking=False.
- Procesamiento de imágenes (image-text-to-text): la torre de visión se conserva y el autor verifica la lectura de formas y texto en una imagen sintética (4/4 aciertos).
- Capacidades multilingües: no disponibles en la información proporcionada (la prueba de sanidad incluye turco y ruso, lo que sugiere cobertura al menos parcial).
- Generación de código y salida estructurada JSON (incluidas en las pruebas de sanidad del autor).
- Comportamiento sin rechazos (uncensored/abliterated) por diseño del edit.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto se pueden ingerir manuales, expedientes o bases de código completas en una sola pasada sobre un Mac Studio con memoria unificada suficiente.
- Análisis de imágenes en flujos de trabajo de escritorio: la torre de visión permite describir, clasificar o extraer información de capturas y fotografías sin salir del ecosistema Apple.
- Asistente conversacional privado: al ejecutarse íntegramente en hardware local, es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Generación de código en estaciones de trabajo Mac: el modelo produce código y JSON, integrable en scripts de automatización locales.
- Investigación sobre alineación y edición de modelos: la variante abliterated con mediciones de rechazo por precisión sirve para estudiar cómo la cuantización afecta a las intervenciones de edición.
- Prototipado multimodal sin GPU dedicada: permite validar pipelines image-text-to-text en Apple Silicon antes de escalar a infraestructura con CUDA.
- Evaluación comparativa de cuantizaciones: los builds 4bit, 6bit, 8bit y bf16 con métricas publicadas permiten estudiar el compromiso precisión-calidad en MoE multimodales.

## Benchmarks y rendimiento

El autor publica mediciones propias de velocidad, memoria y perplejidad en un Mac Studio con M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de referencia de esta familia es 9,035 ± 0,153.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La prueba de sanidad cubre seis prompts cortos (aritmética, turco, ruso, código, JSON, instrucciones) verificados por subcadena. La verificación de visión sobre una imagen sintética 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026" da 4/4 en este build. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria pico medida: 62,5 GB a 16K de contexto en el build de 8 bits; el repo ocupa 59,9 GB en disco.
- Hardware de referencia: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada. Se requiere memoria unificada amplia; un Mac con 64 GB va muy justo para este build a contextos medios.
- Exclusivo para Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni AMD.
- La versión publicada de mlx-lm (0.32.2) no reconoce la arquitectura qwen4_moe; es necesario instalar la rama qwen4-moe-vision del PR ml-explore/mlx-lm#2141 (pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar).
- El tokenizer es código remoto: hay que pasar trust_remote_code.
- Rendimiento medido: 52,2 tok/s en decodificación y 2594,1 tok/s de prefill a 16K en M3 Ultra; en modelos Apple inferiores el throughput será sustancialmente menor.
- Opciones de despliegue: mlx_lm.generate o la API de Python de mlx-lm; no compatible con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit (este) | 55,96B (3B activos) | 1.048.576 | MLX safetensors 8bit | Apache 2.0 | Hugging Face, requiere rama de mlx-lm |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit (mismo autor) | 55,96B (3B activos) | 1.048.576 | MLX safetensors 4bit | Apache 2.0 | Hugging Face, 36,6 GB, 61 tok/s |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (mismo autor) | 55,96B (3B activos) | 1.048.576 | MLX safetensors bf16 | Apache 2.0 | Hugging Face, 112 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base del edit) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar el rendimiento cualitativo frente a alternativas de la misma categoría; las únicas comparaciones publicadas son internas entre precisiones del mismo modelo.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina deliberadamente los rechazos, por lo que puede generar contenido dañino, ilegal o inseguro. No es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- El autor mide la retención de rechazos sobre los primeros 100 prompts de mlabonne/harmful_behaviors, pero la información proporcionada se interrumpe antes de exponer los resultados numéricos; no se pueden citar cifras concretas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no documentados oficialmente.
- Dependencia de código no fusionado (PR abierto en mlx-lm) y de código remoto en el tokenizer: riesgo de rotura en actualizaciones y superficie de seguridad adicional.
- Exclusivo de Apple Silicon: no portable a infraestructura CUDA estándar en producción.
- El nombre del modelo indica 35B pero el recuento real de safetensors es de 55,96B; conviene verificar el dimensionado de memoria con el valor real.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens bajo puede devolver solo razonamiento sin respuesta final.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Modelo base del edit: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
