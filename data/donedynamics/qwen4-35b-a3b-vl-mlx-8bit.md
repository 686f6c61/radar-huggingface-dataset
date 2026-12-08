# donedynamics/Qwen4-35B-A3B-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha describe la conversión a formato MLX en cuantización de 8 bits publicada por el usuario donedynamics, pensada específicamente para ejecución en Apple Silicon. El modelo combina una torre de visión con un núcleo de lenguaje de 35B parámetros totales y 3B activos por token, lo que permite un rendimiento alto con un coste computacional por token relativamente bajo.

La relevancia de esta publicación es doble: por un lado, pone a disposición de la comunidad un modelo multimodal de contexto muy largo (1.048.576 tokens) en un formato optimizado para Mac; por otro, documenta con detalle el proceso de cuantización, advirtiendo de que una cuantización uniforme a 4 bits degrada severamente la perplejidad en esta arquitectura y proponiendo una receta específica que preserva los mezcladores de hiperconexión en bf16.

La conversión de 8 bits es uniforme (no requiere la receta especial de 4 bits), ocupa 59,9 GB en disco y alcanza 52,2 tokens por segundo en decodificación sobre un M3 Ultra. El modelo base emplea atención híbrida lineal/dispersa y soporta modo de razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atención híbrida lineal/dispersa y torre de visión |
| Parametros totales | 55.964.571.376 (~56B, según safetensors); el autor lo denomina 35B-A3B |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35B parámetros totales y 3B activos por token, según la model card del autor de la conversión. Incorpora atención híbrida que combina mecanismos lineales y dispersos, y una torre de visión que se mantiene en bf16 en esta build para preservar la calidad de lectura de imágenes. El núcleo de lenguaje emplea cuatro flujos residuales combinados mediante mezcladores de hiperconexión, que son precisamente los módulos más sensibles a la cuantización agresiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta conversión se centra en el proceso de cuantización y en las mediciones de rendimiento, no en los detalles de entrenamiento del modelo original. La innovación técnica destacable de esta publicación es la receta de cuantización: mantener los mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits y tamaño de grupo 32 para el resto, lo que reduce la pérdida de perplejidad frente a una cuantización uniforme.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento en modo thinking: la plantilla razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Comprensión de imágenes (image-text-to-text): la build conserva la torre de visión y acepta una imagen por cada marcador de relleno de imagen.
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, además de aritmética, código y JSON.
- Generación de código y salida estructurada en JSON (verificado en las pruebas de sanidad).
- Aritmética básica y seguimiento de instrucciones (verificado en las pruebas de sanidad).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos largos en local: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sobre un Mac con memoria suficiente.
- Asistente de escritorio privado en Apple Silicon: al ejecutarse con MLX sobre hardware de Apple, permite desplegar un asistente conversacional sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Descripción y análisis de imágenes: la torre de visión conserva la capacidad de identificar formas, objetos y texto en imágenes, útil para catalogación de fotos, accesibilidad o extracción de información visual.
- Generación de código y salida JSON en pipelines locales: las pruebas de sanidad confirman respuestas correctas en código y JSON, lo que permite integrarlo en herramientas de desarrollo que requieran salidas estructuradas.
- Razonamiento con modo thinking para tareas complejas: activando el razonamiento por defecto se obtienen cadenas de pensamiento antes de la respuesta final, útil en problemas de lógica o matemáticas.
- Prototipado e investigación en Mac: el formato MLX y las builds 4bit/6bit/8bit/bf16 permiten experimentar con distintos equilibrios de calidad, memoria y velocidad en un mismo equipo.
- Evaluación de robustez y seguridad: la model card documenta pruebas de rechazo sobre el conjunto harmful_behaviors, útil para investigadores que estudien comportamiento de rechazo en modelos cuantizados.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac Studio con Apple M3 Ultra, 512 GB de RAM, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens. El bf16 de esta familia da 8,913 ± 0,151, por lo que diferencias menores a un error estándar son ruido.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

Prueba de visión sobre una imagen sintética de 640×480 con un círculo rojo, un cuadrado azul, un triángulo verde y el texto «MLX 2026»: la build de 8 bits acertó 4/4 elementos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 62,5 GB de pico a 16K de contexto para la build de 8 bits; el repo ocupa 59,9 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada abundante. El autor midió sobre un Mac Studio con M3 Ultra y 512 GB de RAM.
- No cabe en GPUs de consumo convencionales de 24 GB ni en la mayoría de equipos con 32 GB de memoria unificada; requiere configuraciones de gama alta de Apple Silicon (por ejemplo, M3 Ultra con 96 GB o más para contexto corto, y bastante más para contexto largo).
- Opciones de despliegue: mlx-lm con soporte para la arquitectura `qwen4_moe`. La versión publicada de mlx-lm (0.32.2) no reconoce esta arquitectura; es necesario instalar la rama del PR ml-explore/mlx-lm#2141 (rama `qwen4-moe-vision`, commit 9e1accb) junto con tiktoken y xgrammar.
- El tokenizador es código remoto, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput medidos: 52,2 tok/s de decodificación y 2597,0 tok/s de prefill a 16K en la build de 8 bits; 47,4 tok/s de decodificación a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (M3 Ultra) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-8bit (esta ficha) | ~56B totales, 3B activos | 1.048.576 | 52,2 tok/s | 62,5 GB | apache-2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-VL-MLX-4bit | ~56B totales, 3B activos | 1.048.576 | 61,4 tok/s | 39,2 GB | apache-2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-VL-MLX-bf16 | ~56B totales, 3B activos | 1.048.576 | 46,6 tok/s | 114,4 GB | apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (modelo base) | ~56B totales, 3B activos | 1.048.576 | no disponible | no disponible | apache-2.0 | Hugging Face, pesos originales |

Las alternativas de otros fabricantes con arquitectura MoE multimodal y contexto comparable no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión no publicada de mlx-lm: sin la rama del PR ml-explore/mlx-lm#2141 el modelo no carga. Esto implica dependencia de un fork y de un commit concreto, con riesgo de rotura si la rama no se mantiene.
- El tokenizador es código remoto y exige `trust_remote_code`, lo que supone ejecutar código del repositorio del autor.
- El modo thinking está activado por defecto en la plantilla de chat; con un `max_tokens` bajo la respuesta puede contener solo razonamiento y ninguna respuesta final. Es necesario desactivarlo explícitamente para respuestas directas.
- La cuantización a 8 bits es uniforme y el autor la considera equivalente a bf16 en perplejidad, pero sigue siendo una conversión de terceros no oficial; no hay garantía de paridad funcional completa con el modelo base.
- La model card documenta pruebas de rechazo sobre el conjunto harmful_behaviors: la build sin editar rechaza entre 89 y 91 de 100 prompts según precisión, pero el autor menciona variantes editadas (OpenUncensored, DD-Uncensored) con tasas de rechazo cercanas a cero; conviene verificar qué build se está usando antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; no se han publicado evaluaciones específicas.
- Idiomas soportados: no disponible; las pruebas solo cubren turco y ruso además del inglés implícito en las pruebas.
- Licencia apache-2.0: permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- Las mediciones proceden de una sola máquina y ejecuciones únicas; el propio autor las describe como orientativas y no como una suite de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Dataset de pruebas de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
