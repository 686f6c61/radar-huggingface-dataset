# MattBright/LFM3-1.7B-i5-CPU-recipe

## Resumen

LFM3-1.7B-i5-CPU-recipe es un paquete de receta e inferencia CPU publicado por MattBright sobre el modelo base LiquidAI/LFM3-1.7B, un transformer de 1.7B parámetros (1.990.945.600 pesos según metadatos del Hub) desarrollado por LiquidAI. El repositorio no contiene un modelo afinado: distribuye un GGUF modificado de aproximadamente 1,2 GB junto con scripts de compilación y un wrapper para el agente de código Pi, orientados a ejecutar el modelo en un portátil de cuatro núcleos (Intel Core i5-10210U) con AVX2, FMA y F16C, sin GPU.

La modificación técnica consiste en añadir una cabeza de salida Q4_0 separada mientras se conserva el embedding de entrada Q6_K original y el resto de tensores sin cambios. Sobre esa base, la receta aplica kernels C++ AVX2 parcheados y decodificación especulativa mediante DSpark (hasta tres propuestas por paso), lo que eleva el rendimiento de decodificación de 17,2 tokens/s en la build stock a 32,5 tokens/s en código y 26,2 tokens/s en prosa en la configuración parcheada.

Su relevancia actual radica en que demuestra una vía práctica para servir un modelo de 1.7B con contexto configurado de 32.768 tokens (hasta 262.144 tokens de asignación en las pruebas) en hardware consumer de gama baja, con números medidos y reproducibles, y con un GGUF autocontenido para inferencia ordinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B; no se detalla en la información disponible si es denso o MoE) |
| Parametros totales | 1.990.945.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`); las pruebas de rendimiento usaron una asignación de 262.144 tokens |
| Tipos de cuantizacion | GGUF con embedding de entrada Q6_K, cabeza de salida Q4_0 y tensores QAD originales; KV cache en Q8_0 en la configuración medida |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `other` en el Hub, con archivo LICENSE y NOTICE de procedencia) |
| Formato de pesos | GGUF (`LFM3-1.7B-QAD-Q4_0-HEAD-Q4_0.gguf`, aproximadamente 1,20 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B, un transformer de 1.7B parámetros. La model card del repositorio no documenta la arquitectura interna del base (número de capas, dimensiones, mecanismo de atención ni si emplea componentes híbridos); únicamente menciona que el runtime parcheado incluye kernels para Q4_0, Q6_K, la búsqueda en el embedding Q6_K y ShortConv, lo que indica que el modelo base contiene capas de convolución corta además de atención. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La aportación de este repositorio es de inferencia, no de entrenamiento: no se realizó ningún fine-tuning. Se sustituye la cabeza de salida por una versión cuantizada a Q4_0 manteniendo el embedding de entrada en Q6_K y todos los demás tensores originales. El GGUF publicado contiene los pesos modificados y metadatos, pero no el código de ejecución: las optimizaciones (kernels C++ AVX2 con OpenMP, integración con llama.cpp y decodificación especulativa DSpark con hasta tres propuestas por paso) viven en el parche y los scripts de la receta. Una implementación anterior en Blood con exportaciones C-ABI (`liblfm3_blood`) y una herramienta de preflight existen localmente pero no se incluyen en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados (etiqueta `conversational` en el Hub; idiomas no disponibles).
- Generación de código, con rendimiento medido específicamente en prompts de código, prosa y comandos de shell.
- Uso como agente de código mediante la integración con Pi, que puede ejecutar comandos y editar archivos.
- Servido como API compatible con endpoints a través de `llama-server` con plantilla Jinja (`--jinja`).
- Decodificación especulativa opcional con DSpark para acelerar la generación en CPU.
- Contexto largo configurable (32.768 tokens en el ejemplo de arranque; asignación de 262.144 tokens en los benchmarks).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistencia de código en portátiles sin GPU: la receta está diseñada para un i5-10210U de cuatro núcleos con 31 GiB de RAM, donde el modelo alcanza 32,5 tokens/s en prompts de código con DSpark activado, suficiente para autocompletado y edición interactiva.
- Agente de código local con Pi: el wrapper `scripts/pi-lfm3` arranca un `llama-server` en segundo plano en 127.0.0.1:8090 y lo mantiene caliente, permitiendo que Pi ejecute comandos y edite archivos en un espacio de trabajo desechable.
- Automatización de tareas de shell: con 28,2 tokens/s medidos en prompts de tipo shell, el modelo puede generar y encadenar comandos en scripts de automatización local sin depender de servicios en la nube.
- Servidor de inferencia privado en red local: `llama-server` expone una API compatible con endpoints en un puerto local sin autenticación, adecuada para entornos de desarrollo aislados o laboratorios sin conexión.
- Evaluación de cuantizaciones y kernels en CPU: el repositorio incluye benchmarks reproducibles (llama-bench pp512 y decodificación de 128 tokens) que permiten comparar builds stock frente a parcheadas y medir el efecto de DSpark y de la cabeza Q4_0.
- Prototipado de agentes multi-paso en hardware limitado: el contexto de 32.768 tokens y la decodificación especulativa permiten mantener conversaciones largas con historial de herramientas en equipos de 31 GiB de RAM sin acelerador.
- Docencia e investigación sobre inferencia eficiente: la separación entre GGUF (pesos) y parche C++ (runtime) sirve como caso de estudio de optimización AVX2, cuantización selectiva de la cabeza de salida y decodificación especulativa.

## Benchmarks y rendimiento

Mediciones del autor en un Intel Core i5-10210U (cuatro núcleos físicos, 31 GiB de RAM, Linux, solo CPU), con cuatro hilos, un slot de servidor, KV en Q8_0, flash attention y hasta tres propuestas DSpark por paso. Ejecuciones greedy de 128 tokens con asignación de 262.144 tokens, excluyendo el tiempo de prompt:

| Build y objetivo | Draft | Código (tok/s) | Prosa (tok/s) | Shell (tok/s) |
|---|---|---:|---:|---:|
| Stock, QAD original | Off | 17,2 | 17,2 | 17,4 |
| Stock, QAD original | DSpark, vocabulario completo | 14,8 | 11,9 | 11,7 |
| Parcheada, QAD original | Off | 19,9 | 20,0 | 19,7 |
| Parcheada, QAD original | DSpark | 29,5 | 23,4 | 22,5 |
| Parcheada, cabeza Q4_0 | Off | 21,2 | 21,1 | 21,1 |
| Parcheada, cabeza Q4_0 | DSpark | 32,5 | 26,2 | 28,2 |

El promedio por defecto en corriente alterna fue de 29,0 tokens/s de decodificación sobre tres prompts cortos. En `llama-bench pp512` (promedio de tres repeticiones): 54,0 tokens/s con QAD stock y 126,7 tokens/s con la cabeza Q4_0 parcheada. En batería, el resultado pp512 parcheado bajó a 67,8 tokens/s y DSpark fue más lento. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la receta es de inferencia en CPU. El repositorio ocupa 1,2 GB y la receta completa requiere unos 2,5 GiB para ficheros del modelo más espacio para el árbol de fuentes y la compilación.
- CPU: x86-64 Linux con AVX2, FMA y F16C. El hardware de referencia es un Intel Core i5-10210U de cuatro núcleos con 31 GiB de RAM.
- GPU: no se requiere ni se documenta soporte GPU en esta receta.
- Despliegue: llama.cpp con soporte para LFM3 (`llama-server` con `--jinja`), wrapper `scripts/pi-lfm3` y agente Pi 1.11.0. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 29,0 tokens/s de decodificación en promedio con la configuración por defecto; 32,5 tokens/s en código con DSpark y cabeza Q4_0; prefill pp512 de 126,7 tokens/s en la build parcheada. La frecuencia de CPU y la refrigeración afectan a los resultados.
- El servidor local escucha en 127.0.0.1:8090 sin autenticación; los logs van a `$XDG_STATE_HOME/lfm3-local-PORT.log`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-i5-CPU-recipe (este) | 1.990.945.600 | 32.768 tokens configurados | 29,0 tok/s decodificación; 126,7 tok/s pp512 (i5-10210U) | lfm1.0 | GGUF en Hugging Face, 158 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | No medido en la información disponible | lfm1.0 | Hugging Face |
| Otras alternativas de 1-2B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al propio LFM3-1.7B sin parchear: la build stock rinde 17,2 tokens/s en decodificación y 54,0 tokens/s en pp512, frente a 32,5 y 126,7 tokens/s respectivamente en la configuración parcheada con cabeza Q4_0 y DSpark. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- El GGUF contiene los pesos modificados, no las optimizaciones de runtime: descargarlo en otro runtime no incluye los kernels AVX2 parcheados ni la configuración DSpark, por lo que no se obtendrán los rendimientos medidos.
- La decodificación especulativa DSpark puede degradar el rendimiento: con la build stock y vocabulario completo bajó de 17,2 a 14,8 tokens/s en código, y en batería el pp512 parcheado cayó de 126,7 a 67,8 tokens/s.
- El rendimiento depende de la frecuencia de CPU y la refrigeración; los números son de un i5-10210U concreto y no son extrapolables sin medir.
- Pi puede ejecutar comandos y editar archivos sin confirmación, y su directorio de configuración no aísla los comandos: debe usarse en un espacio de trabajo desechable sin secretos y revisar instrucciones y extensiones antes de abrir repositorios no confiables.
- El servidor local no tiene autenticación y escucha en 127.0.0.1; debe elegirse un puerto libre de confianza.
- La licencia lfm1.0 es `other` con términos propios en LICENSE y NOTICE; deben revisarse antes de cualquier uso comercial.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni benchmarks de calidad; el modelo base no fue afinado en este repositorio.
- La implementación Blood y su herramienta de preflight no se incluyen en el repositorio; solo existe la vía C++ AVX2.
- El repositorio tiene 158 descargas y 0 likes, con creación y actualización en diciembre de 2026; el ecosistema de terceros y el soporte comunitario son mínimos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MattBright/LFM3-1.7B-i5-CPU-recipe
- GGUF modificado: https://huggingface.co/MattBright/LFM3-1.7B-CPU-optimised/resolve/main/LFM3-1.7B-QAD-Q4_0-HEAD-Q4_0.gguf?download=true
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Agente Pi: https://pi.dev/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Manifiesto GGUF (referenciado en la model card): gguf-manifest.json
- Aviso de procedencia y licencia (referenciado en la model card): NOTICE
