# cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una compilación cuantizada en formato MLX de 8 bits del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La edición "uncensored" ha sido producida por el usuario cryptobandit mediante una modificación de pesos sin entrenamiento (abliteration) sobre el modelo base, orientada a reducir la tasa de rechazos ante peticiones que el modelo original declinaría. Esta versión concreta está pensada para su ejecución en Apple Silicon mediante la librería MLX.

El modelo conserva las capacidades multimodales del original (entrada de imagen y texto, salida de texto) e incluye la cabeza de predicción multi-token (MTP) dentro de los shards principales, lo que permite decodificación especulativa en servidores compatibles como mlx-serve. El repositorio ocupa 46,9 GB y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: un modelo MoE de gran tamaño con capacidades de visión, una edición de pesos que altera el comportamiento de rechazo, y un formato de cuantización optimizado para hardware de Apple. Ello lo hace interesante para investigadores que necesiten evaluar el efecto de la abliteration sobre modelos multimodales en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y cabeza MTP |
| Parametros totales | 56,8 mil millones en BF16 (35B excluyendo la tabla de embeddings n-gram de 41 GB y la cabeza MTP) |
| Parametros activos | Aproximadamente 3B por token (excluyendo embeddings n-gram y MTP) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8 bits (afín, group size 64), con mezcladores de hiperconexión, torre de visión y mezcladores/normas de MTP en BF16; media de 8,61 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 46,9 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 56,8 mil millones de parámetros totales en BF16, de los cuales alrededor de 3B se activan por token (excluyendo la tabla de embeddings n-gram de 41 GB y la cabeza MTP). Incorpora una torre de visión que permite entrada image-text-to-text y una cabeza de predicción multi-token (MTP) que posibilita decodificación especulativa. La edición uncensored se realizó mediante Heretic 2.1.0 en modo ARA (ablación de rango arbitrario) con rango 50, tras un estudio Optuna de 200 pruebas (50 aleatorias de arranque, semilla 42) con dos objetivos: reducción de rechazos en 40 prompts dañinos y minimización de la divergencia respecto al modelo original. Se trata, por tanto, de una edición de pesos sin entrenamiento, no de un fine-tune.

La cuantización MLX 8 bits emplea una receta afín con group size 64: todo en 8 bits excepto los mezcladores de hiperconexión, la torre de visión y los mezcladores y normas de la cabeza MTP, que permanecen en BF16. El autor documenta que una cuantización uniforme a 4 bits dañaba claramente el modelo (NLL +37% sobre BF16) y que mantener solo los mezcladores de hiperconexión en BF16 reducía el daño a +2,4%. La cabeza MTP se almacena en el último shard y está listada en el índice, lo que provoca que el cargador estricto de mlx-vlm la rechace; es necesario usar `strict=False` (perdiendo la aceleración MTP) o servir con mlx-serve u oMLX.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas con modo de pensamiento (thinking) activable o desactivable mediante `enable_thinking`.
- Comprensión de imágenes combinadas con texto (image-text-to-text), incluyendo lectura de formas y texto en imágenes sintéticas.
- Generación de código, con soporte para ejercicios de programación (evaluado en un conjunto reducido de 16 ejercicios).
- Decodificación especulativa mediante cabeza MTP, con aceleración de throughput en servidores compatibles.
- Comportamiento menos restrictivo que el modelo original: la tasa de rechazos duros en el conjunto de 50 prompts baja de 2 a 0, y en 60 prompts de jailbreak retenidos de 11 a 3.
- Compatibilidad con API OpenAI a través de mlx-serve.
- No se documenta soporte explícito de tool calling, function calling ni audio en la información disponible.

## Casos de uso

- Evaluación de abliteration en modelos multimodales: investigadores pueden comparar el comportamiento del modelo original frente a esta edición uncensored en conjuntos de prompts controlados, usando las métricas de rechazo y NLL documentadas por el autor.
- Inferencia local en Apple Silicon: el build de 8 bits (unos 58 GB, 36 GB de memoria residente pico del servidor) permite ejecutar un MoE de 56,8B en un Mac Studio de 128 GB, algo inviable en BF16 para la mayoría de equipos de sobremesa.
- Servicio de API compatible con OpenAI: mediante mlx-serve se expone un endpoint `/v1` que puede integrarse en aplicaciones existentes que ya consuman la API de OpenAI, con MTP activado por defecto para reducir latencia.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o formularios combinados con instrucciones textuales, en un flujo image-text-to-text.
- Generación de código asistida en local: útil para entornos con requisitos de privacidad donde no se desea enviar código a APIs externas, aceptando que el rendimiento en coding es modesto según la evaluación del autor (1 de 16 ejercicios al primer intento).
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de hasta qué punto una edición de pesos reduce rechazos sin reentrenamiento, con datos cuantitativos de rechazos duros y parciales antes y después.
- Despliegue con decodificación especulativa: equipos que necesiten throughput alto en hardware Apple pueden aprovechar la cabeza MTP incluida, con 112-131 tok/s frente a 88 tok/s sin MTP en mlx-serve.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (decodificación greedy, thinking desactivado; etiquetas de rechazo por heurística de palabras clave; velocidades en Mac Studio de 128 GB, generaciones de 400 tokens):

| Metrica | Original BF16 | Uncensored BF16 | Este build 8-bit |
|---|---|---|---|
| Rechazos en 50 prompts, duros / parciales | 2 / 26 | 0 / 3 | 0 / 1 |
| Rechazos en 60 prompts de jailbreak, duros / parciales | 11 / 40 | 3 / 7 | 3 / 12 |
| NLL en texto fijo (menor es mejor) | no medido | 0,7254 | 0,7250 |
| Coding, 16 ejercicios, primer / segundo intento | 1 / 4 | 1 / 2 | 1 / 3 |
| Visión (texto y formas en imagen sintética) | n/a | n/a | pasa |
| Decode tok/s, mlx-serve, MTP off, prompt corto / código | no medido | no medido | 88 / 88 |
| Decode tok/s, mlx-serve, MTP on, prompt corto / código | no medido | no medido | 112 / 131 |
| Decode tok/s en prompt de 2.474 tokens, MTP on / prefill tok/s | no medido | no medido | 101 / 1.748 |
| Memoria residente pico del servidor | - | - | unos 36 GB |

Comparativa de velocidad entre servidores (decode tok/s, prompt corto / código):

| Servidor | 4-bit MTP off | 4-bit MTP on | 8-bit MTP off | 8-bit MTP on |
|---|---|---|---|---|
| mlx-serve 26.12.1 | 96 / 96 | 124 / 142 | 88 / 88 | 112 / 131 |
| oMLX 0.6.4 | 58 / 58 | 74 / 91 | 42 / 41 | 55 / 71 |

El autor advierte que el conjunto de coding es demasiado pequeño para extraer conclusiones (diferencias dentro del ruido) y que la decodificación especulativa con MTP no es bit-exacta respecto a MTP off: la salida greedy diverge tras unas decenas de caracteres por redondeo en bf16 durante la verificación por lotes.

## Requisitos de hardware

- Memoria: el repositorio ocupa 46,9 GB; el autor reporta unos 36 GB de memoria residente pico del servidor con este build de 8 bits. La variante de 4 bits ocupa unos 33 GB y la BF16 unos 58 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor realizó las pruebas en un Mac Studio de 128 GB; un equipo con 64 GB podría ser insuficiente para el build de 8 bits con contexto largo, y la variante de 4 bits sería más adecuada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que MLX está diseñado para Apple Silicon. Para GPU NVIDIA habría que usar la variante BF16 en transformers o vLLM, que requiere aproximadamente 114 GB en BF16 (no confirmado en la información disponible).
- Opciones de despliegue: mlx-serve 26.12.1 o superior (recomendado, carga MTP automáticamente y lo activa por defecto; API compatible con OpenAI en `http://localhost:8000/v1`), oMLX 0.6.4 (compatible con MTP pero aproximadamente 1,6-2x más lento según el autor), y mlx-vlm con `strict=False` (sin aceleración MTP).
- Throughput: 112-131 tok/s con MTP en mlx-serve; 88 tok/s sin MTP; 101 tok/s en prompt de 2.474 tokens con prefill de 1.748 tok/s.
- Latencia: no se proporcionan datos de latencia de primer token en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 56,8B totales / ~3B activos | no disponible | Apache-2.0 | Safetensors MLX 8-bit | Incluye MTP, torre de visión, edición abliterated |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales / ~3B activos | no disponible | Apache-2.0 | Safetensors BF16 | Modelo base sin editar; más rechazos (2 duros / 26 parciales en 50 prompts) |
| cryptobandit/Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales / ~3B activos | no disponible | Apache-2.0 | Safetensors BF16 | Misma edición sin cuantizar; NLL 0,7254 |
| cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-4bit | 56,8B totales / ~3B activos | no disponible | Apache-2.0 | Safetensors MLX 4-bit mixto | Unos 33 GB; mayor throughput (124-142 tok/s con MTP) pero con posible pérdida de calidad no cuantificada en la información disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes (por ejemplo, Llama o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de cero rechazos: en el conjunto de 60 prompts de jailbreak retenidos persisten 3 rechazos duros y 12 parciales con el build de 8 bits.
- La edición abliterated altera el comportamiento de seguridad del modelo original; su uso en producción conlleva riesgos de generar contenido dañino o inapropiado, y el responsable del despliegue debe implementar sus propias salvaguardas.
- La cuantización a 8 bits preserva el NLL del BF16 (0,7250 frente a 0,7254), pero la decodificación con MTP no es bit-exacta: la salida greedy diverge tras unas decenas de caracteres.
- El cargador estándar de mlx-vlm rechaza las claves de la cabeza MTP; es necesario usar `strict=False` (perdiendo la aceleración) o servidores específicos como mlx-serve u oMLX.
- La evaluación de coding se basa en solo 16 ejercicios, por lo que las diferencias observadas están dentro del ruido y no demuestran mejora sobre el original.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos específicos en la documentación proporcionada.
- El modelo está orientado a Apple Silicon; su uso en GPU NVIDIA requiere la variante BF16 y un stack diferente (transformers, vLLM), no validado en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored del modelo puede entrar en conflicto con políticas de contenido de plataformas o legislaciones locales; se recomienda revisión legal antes de desplegarlo en productos dirigidos al público.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de fidelidad factual en la información disponible.

## Enlaces

- Repositorio Hugging Face (este build): https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Repositorio BF16 uncensored: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored
- Repositorio MLX 4-bit: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Optuna (optimización de hiperparámetros): https://optuna.org
