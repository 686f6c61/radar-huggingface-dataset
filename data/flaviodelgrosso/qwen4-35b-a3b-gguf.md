# flaviodelgrosso/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. El repositorio analizado, `flaviodelgrosso/Qwen4-35B-A3B-GGUF`, es una conversión a formato GGUF realizada por un tercero (flaviodelgrosso) para su uso con Razor, un runtime propietario para Apple Silicon que aún no se ha publicado como código abierto. El modelo base declara 35B de parámetros en su nombre, aunque los pesos reales en safetensors suman 56.376.690.560 parámetros totales.

La relevancia de esta conversión concreta radica en que empaqueta el modelo en dos variantes GGUF de gran tamaño (110,6 GB y 113,5 GB) diseñadas para ejecutarse íntegramente en memoria unificada de un Mac con 128 GB. La variante BF16-D8 aplica cuantización selectiva Q8_0 solo a las proyecciones densas y a los mezcladores de hiperconexión, manteniendo en BF16 exacto los expertos enrutados, el router, los embeddings y la tabla n-gram. Incluye además una cabeza de borrador integrada para decodificación especulativa.

El contexto máximo soportado y los idiomas no se detallan en la información disponible, aunque los benchmarks incluyen tareas multilingües (MGSM, FLORES). La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con hiperconexiones; texto únicamente (sin codificador de visión) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica "A3B", pero no se confirma cifra exacta en la información) |
| Longitud de contexto | Evaluado hasta 128k; máximo declarado no disponible |
| Tipos de cuantizacion | BF16 lossless y BF16-D8 (expertos/router/embeddings en BF16, proyecciones densas y mezcladores en Q8_0) |
| Idiomas soportados | no disponible (benchmarks incluyen MGSM y FLORES, lo que sugiere multilingüismo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: BF16 y BF16-D8) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, según se deduce de la descripción de la conversión: "routed experts, router, token embeddings and n-gram table" y "dense projections and hyper-connection mixers". La presencia de hiperconexiones y de una tabla de búsqueda n-gram de 38 GiB en disco (probablemente para decodificación especulativa basada en n-gramas) indica un diseño orientado a eficiencia en inferencia. El checkpoint incluye una cabeza de borrador integrada para decodificación especulativa, lo que permite acelerar la generación sin un modelo borrador separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta ficha. La conversión BF16-D8 reporta una divergencia KL media de 0,013 y un 95,7% de acuerdo top-1 frente al BF16 sobre 5.000 posiciones, con una ratio de perplejidad de 1,002, lo que indica una degradación mínima por la cuantización selectiva. La variante BF16 lossless alcanza una KL media de 0,00001 sobre los top-16 tokens y un 100% de acuerdo top-1 frente a la implementación oficial de transformers.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Razonamiento matemático: GSM8K 96,4%, MATH-500 75,3%, MGSM 67,2% (variante BF16).
- Generación de código: HumanEval 92,1%, MBPP 88,0% (variante BF16).
- Seguimiento de instrucciones: IFEval (prompt strict) 78,3%.
- Traducción automática: FLORES chrF 53,0.
- Contexto largo: 100% de acierto en el rango 16k–128k según los benchmarks reportados.
- Decodificación especulativa integrada mediante cabeza de borrador y tabla n-gram.
- Capacidades multilingües parciales (evaluado en MGSM y FLORES).
- Modo "thinking" desactivable (los benchmarks se midieron con thinking off).
- No incluye visión: el codificador de visión del checkpoint original no está presente.
- Servido mediante APIs compatibles con OpenAI y Anthropic a través de Razor (cuando esté disponible).

## Casos de uso

- Asistencia de programación en local: con HumanEval del 92,1% y MBPP del 88,0%, el modelo puede integrarse en editores y agentes de código que se conecten a la API compatible con OpenAI que sirve Razor, manteniendo el código y los prompts íntegramente en la máquina del desarrollador.
- Análisis de documentos largos: el rendimiento del 100% en el rango 16k–128k permite procesar contratos, informes o bases de código extensas en una sola pasada sin truncar, algo crítico en entornos con requisitos de confidencialidad.
- Razonamiento matemático y financiero: con GSM8K del 96,4% y MATH-500 del 75,3%, es adecuado para resolver problemas aritméticos y algebraicos en herramientas de cálculo asistido o tutoría automatizada.
- Traducción multilingüe: el resultado de 53,0 chrF en FLORES lo hace viable para traducción de documentación técnica o atención al cliente en varios idiomas, aunque con calidad inferior a modelos especializados.
- Atención al cliente con contexto largo: la ventana de hasta 128k tokens permite mantener historiales de conversación extensos y bases de conocimiento inyectadas en el prompt, con la ventaja de que todo el procesamiento ocurre en local.
- Agentes autónomos multi-paso: la decodificación especulativa (~117 tok/s en BF16-D8) y el soporte de APIs compatibles con Anthropic y OpenAI facilitan la integración en frameworks de agentes que requieren latencia baja en bucles de razonamiento.
- Investigación en privacidad: al ejecutarse íntegramente en memoria de un Mac sin conexión, es apto para experimentos con datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados sobre 1.344 ítems, greedy, thinking off, comparando BF16 lossless y BF16-D8:

| Suite | BF16 | BF16-D8 |
|---|---:|---:|
| GSM8K | 96,4% | 96,8% |
| MATH-500 (150) | 75,3% | 71,3% |
| HumanEval | 92,1% | 92,7% |
| MBPP | 88,0% | 86,7% |
| MGSM | 67,2% | 66,4% |
| FLORES (chrF) | 53,0 | 52,9 |
| IFEval (prompt strict) | 78,3% | 78,0% |
| Long context 16k–128k | 100% | 100% |
| Precisión agrupada | 83,3% | 82,7% |

Rendimiento en Apple M5 Max con 128 GB, prompt de 2.048 tokens, contexto 32.768:

| Configuración | BF16-D8 (tok/s) | BF16 (tok/s) |
|---|---:|---:|
| Prefill | ~2.180 | ~1.330 |
| Sesión única | ~78 | ~57 |
| Sesión única con decodificación especulativa | ~117 | ~91 |

## Requisitos de hardware

- Mac con Apple Silicon y 128 GB de memoria unificada (probado en M5 Max).
- macOS 15 o posterior.
- Espacio en disco: ~111 GB (BF16-D8) o ~114 GB (BF16), más 38 GiB de tabla n-gram que permanece en disco.
- Memoria cargada en ejecución: ~64,8 GiB (BF16-D8) o ~67,5 GiB (BF16).
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en configuraciones multi-GPU estándar sin particionado adicional no documentado.
- Despliegue exclusivamente mediante Razor, que no es de código abierto y no se ha publicado aún. No hay soporte documentado para llama.cpp, Ollama, vLLM o TGI.
- Throughput medido: hasta ~117 tok/s con decodificación especulativa en BF16-D8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 56,4B totales | hasta 128k evaluado | Apache 2.0 | Pesos descargables; runtime Razor no publicado |
| Qwen4-35B-A3B (original) | 56,4B totales | no disponible | Apache 2.0 | Pesos en transformers; requiere hardware con suficiente VRAM/memoria |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El runtime Razor no es de código abierto y no se ha publicado: los pesos pueden descargarse, pero no ejecutarse hasta que el autor lo libere. Esto bloquea cualquier uso en producción a día de hoy.
- Requiere hardware muy específico: Apple Silicon con 128 GB de memoria unificada. No es portable a GPUs NVIDIA/AMD ni a servidores x86 convencionales.
- El codificador de visión del checkpoint original no está incluido: el modelo es solo de texto.
- La cuantización BF16-D8 introduce una degradación pequeña pero medible (MATH-500 cae de 75,3% a 71,3%, Δ de 4 puntos; precisión agrupada Δ −0,7 pp con IC 95% [−2,3, +1,0]).
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas.
- La longitud máxima de contexto declarada no se especifica; solo se confirma que rinde al 100% en el rango 16k–128k.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime propietario no publicado condiciona cualquier despliegue comercial.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; es una conversión de terceros no oficial, sin garantías de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flaviodelgrosso/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del checkpoint base: c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
