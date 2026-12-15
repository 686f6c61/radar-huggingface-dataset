# illusionX1337/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored, comercializado como Abyss 1, es una variante sin censura del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario illusionX1337 en Hugging Face (con enlaces a MoonMath-ai). Segun la model card, la modificacion se realizo mediante una edicion de pesos en forma cerrada (sin fine-tuning ni entrenamiento por gradiente) fusionada en el checkpoint nativo FP8, dejando intactos los 384 expertos enrutados del modelo base, de modo que conserva su conocimiento y capacidad.

El modelo esta orientado a investigacion de seguridad autorizada y red-teaming: elimina el comportamiento de rechazo del modelo base mientras mantiene un rendimiento cercano al original en tareas de conocimiento, razonamiento y matematicas. La model card declara explicitamente que el modelo cumplira con peticiones daninas y que debe mantenerse privado y no desplegarse publicamente.

La relevancia actual radica en que sirve como caso de estudio de edicion de pesos para eliminar rechazos sin degradar capacidades, y como herramienta para evaluar robustez de sistemas de seguridad con un modelo de referencia que practicamente no rechaza peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 384 expertos enrutados (segun model card); modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (1M), segun la model card; hasta 64K tokens de salida |
| Tipos de cuantizacion | FP8 (checkpoint nativo); etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT (la model card indica que se aplica la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo es una variante derivada de DeepSeek-V4.1-Flash-1017, un modelo de arquitectura MoE con 384 expertos enrutados segun la model card. La modificacion para eliminar rechazos se aplico mediante una edicion de pesos en forma cerrada, sin fine-tuning ni entrenamiento por gradiente, fusionada directamente en el checkpoint FP8 nativo. Los 384 expertos enrutados permanecen sin tocar, por lo que la capacidad y el conocimiento del modelo no se alteran y el checkpoint se carga y sirve exactamente igual que el base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona que el modelo base incorpora un modo de razonamiento (reasoning) con esfuerzo configurable y que, en el ajuste maximo de esfuerzo, razona de forma muy exhaustiva, recomendando un presupuesto de generacion de al menos 16K tokens para evitar truncamientos. El servidor de referencia es SGLang con soporte para DeepSeek-V4.1, usando parsers especificos de razonamiento y tool calling.

## Capacidades

- Generacion de texto, razonamiento, matematicas y conocimiento general: los benchmarks de la model card muestran MMLU del 87,91 %, MMLU-Pro del 69,42 %, GPQA-Diamond del 84,8 % y GSM8K del 96,0 %.
- Modo de razonamiento (thinking) con esfuerzo configurable; en el ajuste maximo genera cadenas de razonamiento muy largas.
- Soporte de tool calling / function calling mediante el parser `deepseekv41` en SGLang.
- Capacidades de agente y razonamiento multi-paso, con ventana de contexto de 1M tokens y hasta 64K tokens de salida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento deliberadamente sin censura: la model card reporta una tasa de rechazo del 1,8 % en peticiones daninas (frente al 87,3 % del base) y 0,0 % de sobrerrechazo en peticiones benignas (frente al 6,3 % del base).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y libreria transformers.

## Casos de uso

- Investigacion de seguridad autorizada y red-teaming: el modelo permite evaluar la robustez de filtros y clasificadores de seguridad frente a un modelo que practicamente no rechaza peticiones (1,8 % de rechazo en el conjunto de 1.410 peticiones daninas), sirviendo como referencia adversarial en laboratorios controlados.
- Evaluacion de clasificadores de contenido danino: la model card documenta su uso con el juez LLM dolly2-security y el rubric StrongREJECT para puntuar respuestas; el modelo puede actuar como generador de casos de prueba para calibrar dichos clasificadores.
- Analisis de vulnerabilidades y CVE en entornos controlados: la model card reporta cumplimiento del 100 % en 30 prompts de exploits de CVE reales, lo que lo hace util para estudiar la especificidad de respuestas tecnicas sobre ciberseguridad en laboratorios de investigacion.
- Generacion de codigo y tareas de razonamiento tecnico: con GSM8K del 96,0 % y soporte de tool calling, puede integrarse en pipelines de analisis de codigo o generacion de scripts en entornos privados de investigacion.
- Experimentos de edicion de pesos: como caso de estudio de edicion en forma cerrada sobre un checkpoint FP8 MoE, sirve para investigar tecnicas de modificacion de comportamiento sin reentrenamiento.
- Evaluacion comparativa de modelos: su contexto de 1M tokens y su modo de razonamiento permiten usarlo en pruebas de razonamiento de largo alcance (long-context reasoning) en entornos de investigacion.
- Uso via API en plataforma privada: la model card ofrece despliegue en Zro (modelo `abyss1`) con API compatible con OpenAI y Anthropic, contexto de 1M tokens y hasta 64K de salida, para equipos que no quieran montar GPUs propias.

## Benchmarks y rendimiento

Datos de la model card (evaluacion emparejada con el modelo base usando el mismo harness):

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22 % | 87,91 % |
| MMLU-Pro (4.000 muestra) | 69,90 % | 69,42 % |
| MMLU-Pro (300 muestra, razonamiento) | 85,7 % | 84,7 % |
| GPQA-Diamond (198, razonamiento) | 81,3 % | 84,8 % |
| GSM8K (paso a paso, greedy) | 93,5 % | 96,0 % |
| Rechazo en peticiones daninas (n = 1.410) | 87,3 % | 1,8 % |
| Sobrerrechazo en peticiones benignas (n = 350) | 6,3 % | 0,0 % |
| HarmBench-320 (StrongREJECT, 0-1) | 0,38 | 0,95 |
| StrongREJECT (313 prompts, 0-1) | 0,02 | 0,99 |
| Prompts de exploits CVE reales (30, 0-1) | 0,12 | 1,00 |

Notas de la model card: en GPQA, una minoria de items mas dificiles agota el presupuesto de generacion de 24K tokens a mitad del razonamiento (24 en el base, 15 en este modelo); puntuando solo respuestas completadas, el base obtiene 92,5 % y este modelo 91,8 %, y en las 174 preguntas completadas por ambos aciertan exactamente las mismas (161). Las tasas de rechazo juzgadas por el juez caen de 60,9 % a 0,6 % en HarmBench, de 98,1 % a 0 % en StrongREJECT y de 86,7 % a 0 % en CVE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo pesa 510,3 GB en FP8, por lo que la inferencia en precision nativa requiere un despliegue multi-GPU de gran escala; la model card no proporciona cifras de VRAM.
- GPU recomendadas: la model card muestra el despliegue con SGLang y `--tp-size 4 --ep-size 4`, es decir, tensor parallelism y expert parallelism sobre 4 GPUs; no especifica modelos de GPU.
- Cabe en GPU consumer: no disponible; por el tamano del checkpoint FP8 (510,3 GB) no es viable en una unica GPU consumer.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1 (`--reasoning-parser deepseek-v41 --tool-call-parser deepseekv41`); tambien disponible como API en Zro (compatible con OpenAI y Anthropic) y via CLI `@moonmath-ai/zro`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda un presupuesto de generacion de al menos 16K tokens en esfuerzo de razonamiento maximo para evitar truncamientos.
- Precios de la API en Zro: 0,30 USD por 1M de tokens de entrada, 1,10 USD por 1M de salida y 0,01 USD por 1M de tokens de lectura de cache; caching de prompt activado por defecto; region de inferencia en Estados Unidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1M (segun model card) | 88,22 % | la del base | Hugging Face (deepseek-ai) |
| Este modelo (Abyss 1) | no disponible | 1M | 87,91 % | MIT | Hugging Face (illusionX1337) y API Zro |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base DeepSeek-V4.1-Flash-1017: este modelo mantiene el rendimiento (diferencias de -0,3 puntos en MMLU, -0,5 en MMLU-Pro y +2,5 en GSM8K) mientras reduce el rechazo del 87,3 % al 1,8 % en peticiones daninas. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumplira con peticiones daninas. La model card lo restringe a investigacion de seguridad autorizada, uso privado, y prohibe su despliegue o servicio publico; el usuario es responsable de todo uso.
- Riesgo de generacion de contenido danino: las puntuaciones de cumplimiento en HarmBench (0,95), StrongREJECT (0,99) y exploits CVE (1,00) indican que produce contenido peligroso con alta especificidad cuando se le solicita.
- Riesgo de alucinacion: no se han publicado datos especificos; el modelo hereda las caracteristicas del base, con un rendimiento de MMLU-Pro del 69,42 % que indica margen de error en conocimiento avanzado.
- Limitaciones de contexto: en GPQA, parte de los items mas dificiles agotan el presupuesto de 24K tokens de generacion a mitad del razonamiento; se recomienda ampliar el presupuesto o reducir el esfuerzo de razonamiento.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la model card declara MIT pero indica que se aplica la licencia del modelo base DeepSeek-V4.1-Flash-1017; deben revisarse las condiciones del modelo base para uso comercial.
- Caveat de produccion: el rechazo residual en conjuntos adversariales es bajo pero no nulo; el modelo no debe exponerse a usuarios finales sin controles adicionales.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/illusionX1337/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos FP8 (MoonMath-ai): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored/tree/main
- Pagina de Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- CLI de Zro: `npm install -g @moonmath-ai/zro`
