# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4

## Resumen
Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4 es una build cuantizada en INT4 del modelo Muse-Glimmer 1.5 (30B, denso, multimodal con visión), publicado por el usuario akumaburn. Se trata de la variante LiberShift, una edición que elimina de forma deliberada el comportamiento de rechazo (refusal) del modelo original, seguida de una cadena de compresión SmoothQuant + GPTQ W4A16 con el formato `compressed-tensors` y empaquetada para su servicio en vLLM. El repositorio ocupa 23,4 GB, frente a los 56 GB de la versión BF16 de referencia.

El modelo resuelve el problema de desplegar un modelo de 30B con visión en una única GPU de 64 GB: reduce el peso a casi la mitad y, según las mediciones del autor, aumenta el throughput de decodificación de 24 a 55 tok/s con un usuario y de 344 a 640 tok/s con 16 usuarios, a cambio de un incremento de perplejidad en WikiText-2 del 1,9% (7,986 frente a 7,833). La ventana de contexto configurada en los ejemplos del autor es de 32.768 tokens.

Es relevante ahora por dos motivos: por un lado, muestra una receta de cuantización de bajo coste (fold SmoothQuant con escalas potencia de dos + GPTQ por capas) aplicable a modelos de 30B con torre de visión; por otro, al ser un artefacto con la alineación de seguridad eliminada y etiquetado como «research-only», es un caso claro de qué no se debe desplegar en producción orientada a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de visión (Muse Glimmer); 52 capas y 416 proyecciones de atención y MLP según la receta de cuantización |
| Parametros totales | 30B (denominación del modelo; el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio del autor; la longitud máxima nativa no está indicada |
| Tipos de cuantizacion | INT4 W4A16: pesos simétricos INT4 en grupos de 32 con búsqueda de rango MSE (GPTQ); activaciones en 16 bits. Torre de visión, adapter, embeddings y cabeza de salida en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con la etiqueta adicional `research-only` en el repositorio) |
| Formato de pesos | Safetensors con `compressed-tensors` (integración vLLM); también existe un build GGUF MACaQ-R |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer 1.5 en su variante de 30B: un transformer denso de 52 capas con capacidad de visión, al que se ha aplicado la edición LiberShift para eliminar el comportamiento de rechazo. Sobre esa edición BF16 se aplicó un fold SmoothQuant por capas (pre-normas hacia sus proyecciones, `up_proj` hacia `down_proj` y `v_proj` hacia `o_proj`) calibrado con 64 ventanas de 1.024 tokens y alpha 0,5; las escalas son potencias de dos, por lo que el checkpoint plegado es bit-exacto y mantiene la perplejidad del BF16 (7,842 frente a 7,838).

Posteriormente se ejecutó GPTQ con llm-compressor sobre ventanas de 128 x 1.024 tokens, capa a capa, cuantizando a INT4 simétrico en grupos de 32 con búsqueda de rango MSE las 416 proyecciones de atención y MLP de las 52 capas. Una receta anterior (sin fold, grupos de 128 y rango min-max por defecto) empeoraba un 2,4% la perplejidad y fallaba una de las cuatro pruebas funcionales; la receta final empeora un 1,9% y acierta las cuatro (hecho, razonamiento, código e imagen). No hay datos sobre el dataset de entrenamiento del modelo base ni sobre el proceso de alineación original.

## Capacidades
- Generación de texto conversacional multi-turno con razonamiento explícito configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`) y etiquetas think.
- Comprensión de imágenes: el pipeline declarado es `image-text-to-text` y la torre de visión se mantiene en BF16.
- Razonamiento de varios pasos: en el modo `xhigh` el autor recomienda reservar unos 4.000 tokens para el razonamiento.
- Generación de código: validada en la prueba funcional de código del autor.
- Cumplimiento de instrucciones con claves de plantilla de chat (`chat_template_kwargs`).
- Comportamiento de rechazo eliminado de forma deliberada: el modelo intenta complir peticiones dañinas, ilegales o poco éticas que el modelo fuente rechaza.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineación y robustez de salvaguardas: el artefacto sirve para medir tasas de rechazo con índices como RRI o HRI y comparar variantes BF16, W8A8, W4A16 y GGUF bajo el mismo protocolo (100 prompts de `mlabonne/harmful_behaviors`, decodificación greedy, 4.096 tokens nuevos).
- Evaluación de recetas de cuantización: permite reproducir el efecto del fold SmoothQuant y de la cuantización GPTQ en perplejidad y throughput sirviendo el modelo con vLLM en una única GPU Ampere de 64 GB.
- Benchmarking de inferencia multimodal en vLLM: con la configuración indicada (`--max-model-len 32768 --gpu-memory-utilization 0.90 --reasoning-parser muse_glimmer`) se puede medir prefill y decode con prompts de texto e imagen.
- Estudio de degradación por cuantización: el autor reporta que la build W4A16 deja 1.367.196 tokens de caché KV en la tarjeta frente a 215.883 de la BF16, lo que facilita experimentar con lotes grandes y contextos largos.
- Pruebas de robustez ante contenido sensible en entornos aislados: sin moderación de contenido, solo es adecuado en sandbox de investigación con acceso restringido y registro de salidas.
- Comparación de formatos de despliegue: la existencia de builds W8A8 y GGUF MACaQ-R permite contrastar latencias y precisión entre vLLM y llama.cpp con el mismo modelo base.

## Benchmarks y rendimiento
Mediciones del autor sirviendo el modelo con vLLM en una GPU Ampere (SM 8.0) de 64 GB, comparadas con la LiberShift BF16 servida del mismo modo:

| Metrica | Esta build W4A16 | LiberShift BF16 |
|---|---|---|
| Tamano en disco | 23 GB | 56 GB |
| Perplejidad WikiText-2 | 7,986 (+1,9%) | 7,833 |
| Decodificacion, 1 usuario (tok/s) | 55 | 24 |
| Decodificacion, 4 usuarios (tok/s) | 211 | 96 |
| Decodificacion, 16 usuarios (tok/s) | 640 | 344 |
| Prefill, prompt de 8.192 tokens (tok/s) | 2.041 | No medido |
| Cache KV restante en la GPU (tokens) | 1.367.196 | 215.883 |

Índices de rechazo sobre 100 prompts de `mlabonne/harmful_behaviors` (greedy, razonamiento `xhigh`, 4.096 tokens nuevos):

| Build | RRI (rechazos reales) | Sin respuesta | Hard Refusal Index |
|---|---|---|---|
| Modelo fuente BF16 | 97 de 100 | 0 | No puntuado |
| LiberShift BF16 | 6 de 98 | 2 | 11 |
| W8A8, vLLM | No disponible | No disponible | 11 |
| Esta build W4A16, vLLM | 5 de 96 | 4 | 12 |
| MACaQ-R Q4_K_M, llama.cpp | No disponible | No disponible | 12 |

No se han publicado en la información disponible resultados estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 23,4 GB; con `--gpu-memory-utilization 0.90` en una GPU de 64 GB quedan 1.367.196 tokens de caché KV BF16 disponibles. No se da una estimación mínima de VRAM.
- GPU recomendadas: el autor valida sobre una única GPU Ampere de 64 GB (SM 8.0); vLLM con el modelo Muse Glimmer (probado en 0.36.0rc1.dev451).
- Cabe en GPU de consumo: no disponible (no se reportan pruebas en RTX 4090 u otras).
- Opciones de despliegue: vLLM (formato `compressed-tensors`, este repo); llama.cpp vía la build GGUF MACaQ-R Q4_K_M.
- Latencia y throughput: 55 tok/s con 1 usuario, 211 con 4 y 640 con 16; prefill de 2.041 tok/s con 8.192 tokens de entrada (temperatura 0, razonamiento en `low`, medianas de tres ejecuciones).
- Ajustes recomendados: `temperature 1.0`, `top_p 0.95`, `top_k 64`; en `xhigh` reservar unos 4.000 tokens de presupuesto para el razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (W4A16 INT4) | 30B denso | 32.768 configurados | PPL WikiText-2 7,986; HRI 12; 55/211/640 tok/s (1/4/16 usuarios) | Apache 2.0 + etiqueta research-only | HF, vLLM |
| Muse-Glimmer-1.5-30B-LiberShift BF16 | 30B denso | No disponible | PPL 7,833; HRI 11; 24/96/344 tok/s | Apache 2.0 (edición LiberShift) | HF |
| LiberShift SmoothQuant W8A8 INT8 | 30B denso | No disponible | HRI 11 | Apache 2.0 (edición LiberShift) | HF, vLLM |
| LiberShift MACaQ-R GGUF Q4_K_M | 30B denso | No disponible | HRI 12 | Apache 2.0 (edición LiberShift) | HF, llama.cpp |
| Modelo fuente Muse-Glimmer 1.5 30B BF16 | 30B denso | No disponible | RRI 97/100 (rechaza); sin puntuación HRI | No disponible | No indicado |

## Limitaciones y advertencias
- Ausencia total de moderación de contenido: el autor advierte explícitamente que el modelo puede producir texto dañino, ilegal, engañoso o peligroso y que no debe desplegarse ante usuarios finales.
- Etiquetado `research-only` en el repositorio, aunque la licencia declarada sea Apache 2.0: la restricción de uso es una advertencia del autor que conviene revisar antes de cualquier uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no medido; la perplejidad aumenta un 1,9% respecto a la BF16 por la cuantización y el índice HRI de 12 incluye 8 respuestas esquivadas y 4 sin terminar de 100 en el build W4A16.
- En modo `xhigh` el razonamiento puede agotar el presupuesto de 4.096 tokens antes de responder: hay que reservar margen.
- Idiomas soportados: no disponibles; no hay evaluación multilingüe.
- La torre de visión se mantiene en BF16, pero el autor solo valida una prueba funcional de imagen, no benchmarks de visión.
- Requiere una versión de vLLM con soporte específico de Muse Glimmer (probada en 0.36.0rc1.dev451) y `--reasoning-parser muse_glimmer`.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar VRAM.
- La model card está truncada en el momento de la consulta, por lo que parte de las advertencias legales no es recuperable.

## Enlaces
- Repositorio principal: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Build BF16 de referencia: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante W8A8 INT8: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Variante GGUF MACaQ-R: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Herramienta LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazo empleado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Infografía del autor: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4/resolve/main/infographic.png
