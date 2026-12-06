# m1rkocasu/LLaDA2.2-mini-MLX-5bit

## Resumen

LLaDA2.2-mini es un modelo de lenguaje de difusión (diffusion language model, dLLM) con arquitectura de mezcla de expertos (MoE) desarrollado por inclusionAI. A diferencia de los transformers autorregresivos convencionales, genera texto escribiendo bloques de 32 tokens en paralelo: parte de una máscara, rellena las posiciones de forma simultánea y refina su propio borrador mediante edición, emitiendo tokens especiales de borrado e inserción. Esta conversión concreta, publicada por m1rkocasu, adapta el modelo a Apple Silicon mediante el framework MLX con cuantización de 5 bits.

El modelo base cuenta con 16.255.643.392 parámetros totales, de los cuales aproximadamente 1.4B están activos por token gracias al enrutamiento MoE. La versión MLX ocupa 11.2 GB en disco (5.5 bits por peso de media, con el router en precisión completa) y alcanza un pico de memoria de 10.5 GiB, lo que lo hace viable en equipos Mac con memoria unificada moderada.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra que los modelos de difusión para texto pueden ejecutarse en hardware de consumo Apple con velocidades de 53 a 91 tokens/s en código y 22 a 28 tokens/s en prosa sobre un M4 Pro; por otro, la conversión corrige tres incompatibilidades críticas de mlx-vlm con LLaDA2.2 (enrutamiento por bloque, sampler con edición y tokenizer tras la conversión) que hacían que el modelo respondiera de forma incorrecta sin lanzar errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con difusión de texto por bloques (dLLM), tipo llada2_moe |
| Parametros totales | 16.255.643.392 |
| Parametros activos | Aproximadamente 1.4B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits (esta version); disponibles variantes de 4 y 6 bits del mismo autor |
| Idiomas soportados | No disponible (la model card muestra ejemplos en ingles e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano en disco | 11.2 GB (5.5 bits por peso de media, router en precision completa) |
| Memoria pico | 10.5 GiB |
| Longitud de bloque | 32 tokens (fija, determinada por el enrutamiento) |
| Pasadas de refinamiento | 16 por bloque (por defecto) |
| Umbral de decodificacion | 0.5 (threshold), 0.0 (editing threshold) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos adaptada al paradigma de difusión. En lugar de predecir el siguiente token de forma autorregresiva, LLaDA2.2-mini opera sobre bloques de 32 tokens: el bloque comienza enmascarado y el modelo rellena las posiciones en paralelo a lo largo de varias pasadas de refinamiento. Una innovación clave de la versión 2.2 es el enrutamiento por bloque: cada bloque conserva primero 48 de los 256 expertos y después cada token selecciona sus 8 expertos entre esos 48. Esto difiere del enrutamiento con limitación de grupo de la versión 2.1, que elegía expertos distintos para prácticamente cada token.

El sampler de la versión 2.2 incorpora además la capacidad de reescribir tokens ya generados, emitiendo tokens especiales DELETE e INSERT que reducen o amplían el borrador, junto con un remuestreador anti-bucle. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a MLX fue verificada capa por capa contra la implementación de referencia en PyTorch: el error en estados ocultos por capa se sitúa entre 1e-9 y 8e-7 en float32, los expertos elegidos por el router coinciden en 96 de 96 tokens en las 19 capas MoE, y el argmax de los logits en posiciones enmascaradas es idéntico al 100%.

## Capacidades

- Generación de texto mediante difusión por bloques, con relleno paralelo de máscaras y refinamiento iterativo del borrador.
- Edición del propio borrador: reescritura de tokens ya emitidos y emisión de tokens DELETE e INSERT para ajustar la longitud del texto generado.
- Generación de código: la model card reporta velocidades de 53 a 91 tokens/s en tareas de código sobre M4 Pro.
- Razonamiento aritmético y matemático: los ejemplos de verificación incluyen operaciones como 17 * 23.
- Capacidad multilingüe: la batería de evaluación del autor incluye tareas en inglés e italiano.
- Soporte de plantilla de chat conversacional (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo genera funciones completas (por ejemplo, comprobación de palíndromos) a 53-91 tokens/s en un M4 Pro, lo que permite integrarlo en editores o scripts de desarrollo sin conexión a la nube.
- Prototipado e investigación en modelos de difusión para texto: al estar verificado capa por capa contra la implementación de referencia en PyTorch, sirve como banco de pruebas para estudiar decodificación no autorregresiva, enrutamiento por bloque y edición de borradores.
- Generación de texto en prosa con memoria unificada limitada: con 10.5 GiB de pico, cabe en Macs de 16 GB o más y permite redactar documentos o resúmenes a 22-28 tokens/s.
- Evaluación comparativa de cuantizaciones: el mismo autor publica variantes de 4, 5 y 6 bits, lo que facilita medir el compromiso entre calidad y huella de memoria en un mismo equipo.
- Tareas de razonamiento aritmético acotado: los ejemplos de la model card incluyen operaciones aritméticas directas, adecuadas para asistentes de cálculo sencillo en local.
- Experimentación multilingüe inglés-italiano: la batería de 12 tareas del autor cubre ambos idiomas con respuestas verificadas por código, útil para validar el comportamiento del modelo en entornos bilingües.
- Despliegue educativo o de demostración: el repositorio incluye generate.py y un ejemplo en Python que funcionan con solo `pip install mlx-vlm mlx-lm`, sin infraestructura adicional.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor incluye una comparación propia con LLaDA2.1-mini sobre 12 tareas en inglés e italiano, con respuestas verificadas por código, pero la tabla de resultados aparece truncada en la información disponible y no permite extraer cifras fiables. Los únicos datos numéricos completos son de rendimiento:

| Metrica | Valor |
|---|---|
| Velocidad en codigo (M4 Pro) | 53-91 tokens/s |
| Velocidad en prosa (M4 Pro) | 22-28 tokens/s |
| Memoria pico | 10.5 GiB |
| Tamano en disco | 11.2 GB |
| Error en estados ocultos por capa (float32) | 1e-9 a 8e-7 |
| Coincidencia de expertos del router | 96 de 96 tokens en 19 capas MoE |
| Coincidencia de argmax en logits | 100 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 10.5 GiB de pico para la versión de 5 bits; el checkpoint bf16 de referencia ocupa 30 GB y no cabe en equipos de 24 GB.
- Hardware objetivo: Apple Silicon con MLX. Las velocidades reportadas corresponden a un M4 Pro.
- Cabe en GPU de consumo Apple: sí, en Macs con al menos 16 GB de memoria unificada; el autor indica que el bf16 no cabe bajo el límite de GPU de un Mac de 24 GB, pero la versión cuantizada sí.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en esta conversión concreta, que es específica de MLX.
- Opciones de despliegue: MLX con mlx-vlm y mlx-lm; el repositorio incluye generate.py y un módulo llada22_mlx que se importa antes de cargar el modelo. Verificado con mlx-vlm 0.7.1 y 0.8.2.
- Incompatibilidades: LM Studio y oMLX decodifican de forma autorregresiva y no pueden ejecutar un modelo de difusión.
- Latencia y throughput: 53-91 tokens/s en código y 22-28 tokens/s en prosa sobre M4 Pro; el coste fijo por bloque es más relevante en respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA2.2-mini MLX 5-bit (este) | 16.26B totales, ~1.4B activos | No disponible | 5 bits | Apache 2.0 | Hugging Face, MLX |
| LLaDA2.2-mini MLX 4-bit | 16.26B totales, ~1.4B activos | No disponible | 4 bits | Apache 2.0 | Hugging Face, MLX |
| LLaDA2.2-mini MLX 6-bit | 16.26B totales, ~1.4B activos | No disponible | 6 bits | Apache 2.0 | Hugging Face, MLX |
| LLaDA2.1-mini 4-bit (mlx-community) | No disponible | No disponible | 4 bits | No disponible | Hugging Face, MLX |
| inclusionAI/LLaDA2.2-mini (base) | 16.26B totales, ~1.4B activos | No disponible | bf16 | Apache 2.0 | Hugging Face, PyTorch |

La comparativa de rendimiento entre LLaDA2.1-mini y LLaDA2.2-mini aparece en la model card pero truncada en la información disponible; no se reproducen cifras para no inventar datos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta conversión.
- El tokenizer es un punto frágil: si se reconvierte el modelo con transformers 5 sin los ficheros correctos, el tokenizer reconstruye el BPE sin merges y codifica un carácter por token, lo que provoca respuestas vacías. Los ficheros de tokenizer de este repositorio son los correctos y no deben regenerarse.
- La longitud de bloque de 32 tokens es fija por el enrutamiento del modelo y no puede modificarse.
- Requiere `trust_remote_code=True` para la clase de tokenizer propia del modelo.
- No funciona en LM Studio ni en oMLX por su decodificación autorregresiva.
- El módulo llada22_mlx solo está verificado contra mlx-vlm 0.7.1 y 0.8.2; con otras versiones puede avisar de diferencias en los ficheros LLaDA2 instalados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base inclusionAI/LLaDA2.2-mini y el cumplimiento de la atribución correspondiente.
- En bf16 las implementaciones MLX y PyTorch difieren más y algunos expertos casi empatados cambian de elección por redondeo; en float32 la coincidencia es total.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no deben asumirse en producción.
- No hay información sobre longitud de contexto ni sobre idiomas soportados oficialmente; los ejemplos se limitan a inglés e italiano.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-5bit
- Variante de 4 bits: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-4bit
- Variante de 6 bits: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- LLaDA2.1-mini 4-bit de mlx-community (referencia comparativa): https://huggingface.co/mlx-community/LLaDA2.1-mini-4bit
