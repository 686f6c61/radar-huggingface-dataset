# flaviodelgrosso/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde a una conversión a formato GGUF publicada por el usuario flaviodelgrosso, pensada para ejecutarse íntegramente en memoria en un único Mac con 128 GB de memoria unificada mediante Razor, un runtime propietario aún no publicado. El repositorio incluye dos variantes: una BF16-D8 (más rápida, con cuantización selectiva) y una BF16 sin pérdida.

La relevancia de esta publicación es doble. Por un lado, demuestra que un modelo MoE de 56,4 mil millones de parámetros totales puede servirse en hardware de consumo de gama alta (Apple Silicon) si se mantiene en memoria y se aprovecha la decodificación especulativa con la cabeza draft integrada. Por otro, expone una limitación importante: el runtime Razor no es de código abierto todavía, por lo que los pesos pueden descargarse pero no ejecutarse con la herramienta prevista hasta su publicación.

El checkpoint base conserva la arquitectura MoE del modelo original, con atención densa y mezcladores de hiperconexión, e incorpora una tabla de búsqueda n-gram de 38 GiB que permanece en disco. La conversión excluye el codificador de visión del checkpoint original: se trata, por tanto, de una variante solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores de hiperconexión y cabeza draft integrada para decodificación especulativa |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | no disponible (el nombre comercial indica 35B-A3B, pero la cifra exacta de activos no figura en la información) |
| Longitud de contexto | evaluado hasta 128k (suite de long context 16k–128k); límite máximo no especificado |
| Tipos de cuantizacion | BF16 sin pérdida; BF16-D8 (expertos enrutados, router, embeddings y tabla n-gram en BF16; proyecciones densas y mezcladores en Q8_0) |
| Idiomas soportados | no disponible (la model card no detalla idiomas; se evalúa MGSM y FLORES, lo que sugiere multilingüismo, sin lista concreta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: 110,6 GB BF16-D8 y 113,5 GB BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención densa y componentes denominados mezcladores de hiperconexión. La conversión GGUF preserva los bits BF16 exactos de los expertos enrutados, el router, los embeddings de tokens y la tabla n-gram; en la variante BF16-D8 solo se cuantizan a Q8_0 las proyecciones densas y los mezcladores, lo que reduce la lectura de pesos por token de unos 7,5 GB a unos 4,6 GB. La variante BF16 almacena además las normas y los mezcladores en F32, también sin pérdida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base en la información proporcionada. La innovación técnica destacable de esta conversión es la inclusión de la cabeza draft integrada para decodificación especulativa, que en las pruebas eleva el rendimiento de unos 78 a unos 106 tokens por segundo en la variante BF16-D8. La tabla n-gram de 38 GiB se mantiene en disco y no se carga en memoria.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Razonamiento matemático: evaluado en GSM8K, MATH-500 y MGSM.
- Generación de código: evaluado en HumanEval y MBPP.
- Seguimiento de instrucciones: evaluado con IFEval en modo prompt strict.
- Traducción y tareas multilingües: evaluado con FLORES (chrF) y MGSM.
- Contexto largo: la suite de long context de 16k a 128k alcanza el 100 % en ambas variantes.
- Decodificación especulativa mediante cabeza draft integrada.
- Compatibilidad con APIs de OpenAI y Anthropic a través del servidor Razor, lo que permite conectar agentes de código y clientes de chat.
- Modo thinking desactivable: los benchmarks se midieron con thinking off.
- Sin capacidades de visión: el codificador de visión del checkpoint original no está incluido.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: con 128 GB de memoria unificada y el servidor Razor exponiendo una API compatible con OpenAI, un IDE o un agente de código puede conectarse al modelo sin salir del equipo, útil para entornos con requisitos de privacidad.
- Razonamiento matemático y resolución de problemas: los resultados en GSM8K (96,8 %) y MATH-500 (71,3 %) en la variante BF16-D8 lo hacen adecuado para tutores automáticos o verificación de cálculos en pipelines internos.
- Generación y revisión de código en producción: HumanEval al 92,7 % y MBPP al 86,7 % permiten integrarlo en tareas de autocompletado, generación de tests o revisión de parches, siempre que se valide la salida.
- Procesamiento de documentos largos: la ventana evaluada hasta 128k con acierto del 100 % en la suite de contexto largo lo hace apto para resumir contratos, informes o expedientes extensos en una sola pasada.
- Traducción automática y localización: la evaluación FLORES (chrF 52,9 en BF16-D8) y MGSM (66,4 %) respaldan su uso en flujos de traducción técnica, con revisión humana posterior.
- Despliegue de agentes conversacionales multi-turno: la compatibilidad con las APIs de OpenAI y Anthropic y la decodificación especulativa permiten servir chatbots con latencia razonable (unos 106 tok/s) en una estación de trabajo.
- Evaluación comparativa de cuantizaciones: la propia publicación incluye métricas de divergencia KL (0,013) y acuerdo top-1 (95,7 %) frente al BF16, lo que sirve como referencia para equipos que calibren sus propias conversiones.

## Benchmarks y rendimiento

Resultados de la model card (1.344 ítems, greedy, thinking off), comparando BF16 y BF16-D8:

| Suite | BF16 | BF16-D8 |
|---|---:|---:|
| GSM8K | 96,4 % | 96,8 % |
| MATH-500 (150) | 75,3 % | 71,3 % |
| HumanEval | 92,1 % | 92,7 % |
| MBPP | 88,0 % | 86,7 % |
| MGSM | 67,2 % | 66,4 % |
| FLORES (chrF) | 53,0 | 52,9 |
| IFEval (prompt strict) | 78,3 % | 78,0 % |
| Long context 16k–128k | 100 % | 100 % |

Precisión agregada: 82,7 % (BF16-D8) frente a 83,3 % (BF16), con una diferencia de −0,7 pp y un intervalo de confianza del 95 % de [−2,3; +1,0]. Divergencia KL media de 0,013 y acuerdo top-1 del 95,7 % sobre 5.000 posiciones; ratio de perplejidad de 1,002. La variante BF16 sin pérdida presenta una KL media de 0,00001 sobre los 16 tokens más probables y un acuerdo top-1 del 100 % sobre 209 posiciones.

Rendimiento medido en un Apple M5 Max con 128 GB, prompt de 2.048 tokens y contexto de 32.768:

| Configuración | BF16-D8 (tok/s) | BF16 (tok/s) |
|---|---:|---:|
| Prefill | ~2.180 | ~1.330 |
| Sesión única | ~78 | ~57 |
| Sesión única con decodificación especulativa | ~106 | ~79 |

## Requisitos de hardware

- Mac con Apple Silicon y 128 GB de memoria unificada (probado en un M5 Max); macOS 15 o posterior.
- Espacio en disco: unos 111 GB para BF16-D8 y unos 114 GB para BF16.
- Memoria cargada en ejecución: unos 64,8 GiB (BF16-D8) y unos 67,5 GiB (BF16), más la tabla n-gram de 38 GiB que permanece en disco.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) ni en configuraciones de VRAM típicas de una sola tarjeta; está pensado para memoria unificada de Apple Silicon.
- Despliegue: exclusivamente mediante Razor (`razor serve`), que expone APIs compatibles con OpenAI y Anthropic. No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: prefill de ~2.180 tok/s y generación de ~106 tok/s con especulación en BF16-D8 según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (GGUF de flaviodelgrosso) | 56,4 B totales; activos no disponibles | evaluado hasta 128k | Apache 2.0 | pesos descargables; ejecución bloqueada hasta publicar Razor |
| Qwen/Qwen4-35B-A3B (original) | 56,4 B totales; activos no disponibles | no disponible | Apache 2.0 | pesos en formato original (safetensors) y ejecutable con transformers |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo original ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El runtime Razor no es de código abierto: los pesos pueden descargarse, pero no ejecutarse con la herramienta prevista hasta que se publique. Esto invalida su uso en producción a corto plazo salvo que se desarrolle una conversión compatible con otros runtimes.
- Solo texto: el codificador de visión del checkpoint original no está incluido, por lo que no admite tareas multimodales.
- Requiere hardware muy específico (Mac Apple Silicon con 128 GB); no es desplegable en GPU convencionales ni en servidores x86 estándar.
- La variante BF16-D8 introduce una degradación medible aunque pequeña: MATH-500 cae 4 pp (75,3 % a 71,3 %) y la precisión agregada baja 0,7 pp. Para tareas sensibles a la precisión conviene usar la variante BF16.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad ni de calibración en la información disponible.
- No se detalla la lista de idiomas soportados ni los sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el cuello de botella práctico es la disponibilidad del runtime, no la licencia.
- El rendimiento reportado corresponde a un único equipo (M5 Max); no hay datos de latencia en otros modelos de Apple Silicon.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flaviodelgrosso/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del checkpoint usada: `849378c8db0d4537b7c6731738147378729d8920`
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de Razor, papers y demos: no disponible en la información proporcionada.
