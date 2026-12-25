# alekringtonnn-ai/Veda-Coder

## Resumen

Veda-Coder es un modelo de autocompletado de código de 11 millones de parámetros desarrollado por Zubr-AI (repositorio alojado bajo la cuenta `alekringtonnn-ai` en Hugging Face). Está entrenado desde cero sobre una arquitectura GPT-2 con tokenización a nivel de byte UTF-8 (vocabulario de 256 tokens), lo que significa que cada token corresponde directamente a un byte crudo y el modelo puede generar cualquier secuencia de bytes válida sin depender de un vocabulario BPE preentrenado.

Su propuesta diferencial es la Generación de Tokens Restringida por Vocabulario (VCTG, Vocabulary-Constrained Token Generation), un mecanismo de decodificación que restringe el espacio de búsqueda a tokens sintácticamente válidos para el dominio objetivo. El modelo cubre HTML, CSS, JavaScript, TypeScript y comandos de shell de macOS (`zsh`/`bash`), y está pensado para inferencia local ultrarrápida en CPU y hardware móvil.

Es relevante ahora como ejemplo de una línea de trabajo distinta a la de los modelos de código masivos: en lugar de escalar parámetros, se aplica restricción estructural en la decodificación para compensar un presupuesto de parámetros muy reducido. Se trata de un modelo experimental y educativo, no de un asistente de código de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), entrenado desde cero |
| Parametros totales | 10.991.616 (~11M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | No disponible (dominios de código: HTML, CSS, JavaScript, TypeScript, shell de macOS) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 (transformer decoder-only) con un vocabulario de 256 tokens correspondientes a bytes UTF-8 individuales. Sobre esta base se añade un motor de decodificación híbrido que combina el transformer con VCTG y con los llamados Grupos Semánticos Jerárquicos (VCTG Tree): una estructura de tres niveles (grupo general, subgrupos y mini-grupos) que organiza contextos de código largos y fragmentos multiarchivo para mantener el ámbito local, rastrear bloques estructurales (etiquetas, funciones, flags de CLI) y pasar memoria rodante entre completados extensos.

El entrenamiento se realizó desde cero sobre una mezcla curada de plantillas propias de HTML/CSS/JS/TS y shell de macOS, documentación de CLI procedente de `tldr-pages/tldr` (CC BY 4.0) y repositorios open source de frontend y ecosistema web: `mdn/learning-area`, `twbs/bootstrap`, `h5bp/html5-boilerplate`, `necolas/normalize.css`, `tastejs/todomvc`, `lodash/lodash`, `expressjs/express`, `axios/axios`, `sindresorhus/ky`, `colinhacks/zod`, `pmndrs/zustand` y `vuejs/core`. La model card no indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica principal es VCTG: en modo estricto filtra el vocabulario de salida para bloquear caracteres fuera del dominio objetivo y forzar secuencias UTF-8 válidas; en modo híbrido aplica un sesgo suave sobre los logits (`vctg_boost`). El formato de prompt exige un byte nulo inicial (`\x00`), seguido de una etiqueta de lenguaje (`<js>`, `<html>`, `<css>`, `<ts>`, `<sh>`) y el prefijo de código.

## Capacidades

- Autocompletado de código en HTML, CSS, JavaScript, TypeScript y comandos de shell de macOS (`zsh`/`bash`).
- Generación a nivel de byte UTF-8: puede emitir cualquier secuencia de bytes válida, sin restricción de vocabulario BPE.
- Decodificación restringida por vocabulario (VCTG) en modo estricto o con sesgo suave (`vctg_boost`).
- Organización de contexto mediante VCTG Tree (tres niveles jerárquicos) para mantener ámbito local y bloques estructurales en completados largos.
- Ejecución en CPU y hardware móvil gracias al tamaño reducido (~11M parámetros).
- No dispone de tool calling, function calling, modo de razonamiento explícito, capacidades de visión, audio ni soporte multilingüe documentado.

## Casos de uso

- Autocompletado en editor local sin GPU: el modelo puede ejecutarse en CPU con `transformers` para sugerir continuaciones de líneas JS/TS en un IDE ligero, aprovechando sus ~11M de parámetros y la restricción VCTG para reducir salidas inválidas.
- Generación de plantillas HTML/CSS: con el prefijo `\x00<html>\n` o `\x00\n`, el modelo completa etiquetas y reglas CSS respetando el cierre de bloques gracias al filtrado sintáctico de VCTG.
- Autocompletado de comandos de shell en macOS: con el prefijo `\x00<sh>\n`, sugiere flags y subcomandos de herramientas CLI basándose en el corpus de `tldr-pages/tldr`.
- Prototipado educativo de decodificación restringida: sirve como banco de pruebas para estudiar cómo el sesgo de logits (`vctg_boost`) y los grupos semánticos jerárquicos afectan a la validez sintáctica en modelos pequeños.
- Integración en pipelines de CI para comprobar completados: el modelo puede generar continuaciones de fragmentos de código y usarse como generador de casos en pruebas de validación sintáctica.
- Experimentación con tokenización byte-level: útil para investigar modelos que operan sobre bytes crudos y comparar su comportamiento frente a tokenizadores BPE en dominios muy acotados.
- Asistente de snippets en documentación técnica: con contexto corto y prompts bien delimitados, puede completar ejemplos de uso de librerías incluidas en el corpus (axios, zod, zustand, vue).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~11M parámetros; en fp32 ocupa aproximadamente 44 MB de pesos, y en fp16 unos 22 MB. El tamaño del repo en el Hub figura como 0.0 GB, coherente con este orden de magnitud.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos móviles o Raspberry Pi, según la model card.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (el ejemplo de la model card usa `torch_dtype=torch.float32`), y el motor VCTG propio del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles. La model card solo afirma que la restricción del espacio de búsqueda de VCTG permite inferencia rápida en CPU y móvil, sin cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, los modelos de autocompletado de código de tamaño similar (por ejemplo, variantes de GPT-2 pequeño afinadas para código con tokenización BPE) no están documentados en esta ficha, por lo que no se incluye comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veda-Coder | ~11M | No disponible | Apache-2.0 | Hugging Face (`alekringtonnn-ai/Veda-Coder`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental y educativo entrenado desde cero: la propia model card advierte de que puede producir completados imperfectos en lógica compleja pese al filtrado sintáctico de VCTG.
- Riesgo de alucinación en APIs y flags: al estar entrenado sobre un corpus acotado, puede generar nombres de funciones, propiedades o flags plausibles pero inexistentes.
- Contexto limitado: la longitud de contexto no está documentada; el uso de VCTG Tree sugiere que el manejo de contextos largos depende de mecanismos externos al transformer.
- Cobertura de dominios restringida a HTML, CSS, JavaScript, TypeScript y shell de macOS; no hay soporte documentado para Python, Rust, Go u otros lenguajes.
- Sin soporte multilingüe documentado: los textos en lenguaje natural fuera de comentarios y documentación de CLI no están cubiertos.
- Requiere un formato de prompt específico (byte nulo inicial más etiqueta de lenguaje); omitirlo degrada la calidad de la generación.
- Licencia Apache-2.0: permite uso personal, educativo y comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el identificador de la cuenta (`alekringtonnn-ai`) difiere del nombre citado en la model card (`Zubr-AI`), lo que conviene verificar antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alekringtonnn-ai/Veda-Coder
- Repositorio citado en la model card: `Zubr-AI/Veda-Coder` (sin URL verificable en la información disponible)
- `tldr-pages/tldr`: https://github.com/tldr-pages/tldr
- Repositorios del corpus de entrenamiento citados: `mdn/learning-area`, `twbs/bootstrap`, `h5bp/html5-boilerplate`, `necolas/normalize.css`, `tastejs/todomvc`, `lodash/lodash`, `expressjs/express`, `axios/axios`, `sindresorhus/ky`, `colinhacks/zod`, `pmndrs/zustand`, `vuejs/core` (URLs no incluidas en la información proporcionada)
