# i-good-ai/I.Good-1.2-coder

## Resumen

I.Good-1.2-coder es un modelo de lenguaje de tipo transformer decoder-only, entrenado desde cero por el desarrollador independiente i-good-ai y publicado bajo licencia Apache 2.0. Se trata de un modelo extremadamente pequeño, con 8.946.432 parámetros, especializado exclusivamente en la generación de código HTML, CSS y JavaScript. No es un modelo conversacional ni un asistente general: su vocabulario y su entrenamiento se limitan a fragmentos de marcado y scripting, sin comprensión del lenguaje natural.

El modelo se entrenó íntegramente en CPU, sobre un procesador Intel Xeon E5-2690 v4, sin emplear GPU, durante aproximadamente una hora. El corpus de entrenamiento fue muy reducido: 400 KB de HTML limpio y 86 KB de JavaScript correspondiente a un proyecto denominado Tycoon. La arquitectura consta de 6 capas, 8 cabezas de atención, dimensión oculta de 320 y una ventana de contexto de 512 tokens, con tokenizador BPE de 4096 tokens.

Su relevancia es fundamentalmente educativa y de investigación: demuestra de forma transparente los efectos del sobreajuste y del olvido catastrófico en modelos de escala mínima, así como las limitaciones prácticas de entrenar sin GPU y con datasets de menos de 500 KB. No está pensado para uso en producción ni para tareas reales de generación de código fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama), 6 capas, 8 cabezas de atencion, hidden 320 |
| Parametros totales | 8.946.432 (segun model card); 10.244.160 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (unica distribucion publicada) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0.0 GB; no se listan safetensors en la distribucion) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Llama, con 6 capas, 8 cabezas de atencion y una dimension oculta de 320. El tokenizador es BPE con un vocabulario de 4096 tokens. La ventana de contexto es de 512 tokens, coherente con el tamano del modelo y con el uso previsto de generacion de fragmentos cortos de codigo.

El entrenamiento se realizo desde cero sobre un corpus de 400 KB de HTML limpio y 86 KB de JavaScript del proyecto Tycoon, durante aproximadamente una hora en un Intel Xeon E5-2690 v4 sin GPU. La loss final reportada es de 0.86. La model card documenta explicitamente un fenomeno de olvido catastrofico: al no poder separar los dos dominios (HTML y JavaScript) con tan solo 8.9M de parametros, el modelo mezcla ambos, produce etiquetas HTML sin cerrar y fragmentos de expresiones regulares del corpus JavaScript. No se reporta uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de fragmentos de HTML: reproduce etiquetas como `<div>`, `<h1>`, `<p>`, `<label>`, `` y `<span>`, y atributos como `type="..."`, aunque con frecuencia sin cerrar correctamente las etiquetas.
- Generacion de fragmentos de CSS y JavaScript: limitada y contaminada por el corpus Tycoon, con aparicion de fragmentos de expresiones regulares.
- Reconocimiento de estructura de marcado: la model card muestra que el modelo recuerda clases como `world-modal` o `hint` y anida etiquetas.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues reales: aunque la etiqueta declare ru y en, el modelo no comprende lenguaje natural.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Demostracion educativa de olvido catastrofico: util para ilustrar en clase o en un articulo como un modelo demasiado pequeno no puede separar dominios de entrenamiento y mezcla HTML con JavaScript.
- Estudio de sobreajuste a escala minima: con loss 0.86 sobre menos de 500 KB de datos, sirve como caso de referencia para analizar memorizacion frente a generalizacion.
- Prueba de pipelines de inferencia GGUF en CPU: al ser un GGUF de ~9M de parametros, permite validar rapidamente el flujo de carga y generacion en KoboldCPP, llama.cpp u Ollama sin consumir recursos.
- Benchmark de juguete para comparar tokenizadores BPE de vocabulario pequeno (4096 tokens) en tareas de marcado.
- Generacion de esqueletos de etiquetas HTML para experimentos de post-procesado: el modelo produce fragmentos con etiquetas reconocibles que pueden servir como entrada a un corrector sintactico.
- Reproduccion de experimentos de entrenamiento from-scratch en hardware de bajo coste: el autor documenta el entrenamiento completo en una hora sobre un Xeon, lo que permite replicar el proceso con fines docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la loss de entrenamiento final (0.86), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cuantizacion GGUF; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; el autor lo entreno y lo distribuye para ejecucion en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU modesta.
- Opciones de despliegue: KoboldCPP (recomendado por el autor, con context size 512, temperature 0.1-0.2 y stop sequences `<|user|>` y `<|endoftext|>`), llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la latencia esperada es muy baja en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| I.Good-1.2-coder | 8.9M | 512 | Apache 2.0 | HTML/CSS/JS, entrenado desde cero en CPU |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Lenguaje general, no especializado en codigo |
| StarCoder2-3B | 3B | 16384 | BigCode OpenRAIL-M | Codigo multilingue, entrenado con GPU |
| Qwen2.5-Coder-0.5B | 0.5B | 32768 | Apache 2.0 | Codigo, entrenado con GPU |

La comparativa es orientativa: I.Good-1.2-coder es dos ordenes de magnitud menor que las alternativas y no persigue los mismos objetivos de calidad. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Calidad de generacion muy baja: la propia model card reconoce que las salidas son incoherentes y que el modelo "no tiene idea de que es el lenguaje humano".
- Olvido catastrofico documentado: mezcla HTML y JavaScript y produce etiquetas sin cerrar.
- Sin comprension de lenguaje natural: no responde a instrucciones en ruso ni en ingles pese a las etiquetas de idioma.
- Riesgo elevado de alucinacion estructural: genera atributos y etiquetas invalidas.
- Contexto muy limitado (512 tokens), insuficiente para ficheros de codigo reales.
- No apto para produccion ni para generacion de codigo fiable.
- Discrepancia entre el numero de parametros de la model card (8.946.432) y el reportado por safetensors (10.244.160); conviene verificar antes de usar.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable ese escenario.
- El repositorio figura con tamano 0.0 GB, por lo que la disponibilidad efectiva de los pesos GGUF debe comprobarse al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.2-coder
