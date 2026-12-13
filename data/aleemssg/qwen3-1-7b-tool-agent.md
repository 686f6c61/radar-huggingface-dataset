# aleemssg/Qwen3-1.7B-Tool-Agent

## Resumen

Qwen3-1.7B-Tool-Agent es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba Qwen, publicado por el usuario aleemssg en Hugging Face. El modelo está especializado en la generación de llamadas a herramientas (tool calling) orientadas a scraping web, extracción de datos y automatización de navegador, con especial énfasis en la preservación de selectores CSS y en la producción de JSON válido como argumento de las funciones.

El entrenamiento se realizó con Unsloth, empleando LoRA y la técnica `train_on_responses_only`, que calcula la pérdida únicamente sobre las respuestas del asistente y no sobre el prompt, algo habitual en el ajuste de modelos para function calling. El autor reporta en su model card una mejora sustancial en la coincidencia exacta de argumentos (del 60 % al 100 %) y una reducción de la latencia media en una GPU T4 (de 1,97 s a 0,90 s) sobre un conjunto de prueba propio denominado Golden Test Set.

El modelo hereda la arquitectura y el tamaño del Qwen3-1.7B base (1.720.574.976 parámetros) y se distribuye principalmente en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados, incluidos portátiles y GPUs de consumo. Su relevancia actual radica en que ofrece una alternativa compacta y especializada para pipelines de agentes que necesitan ejecutar acciones sobre la web sin depender de modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 3,3 GB; el autor menciona `gguf_packed=True` en el entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA mediante la librería Unsloth, configurado con `gguf_packed=True` para producir directamente pesos en formato GGUF y con `train_on_responses_only`, que enmascara los tokens del prompt y calcula la pérdida solo sobre la respuesta generada. Esta configuración es típica del ajuste para function calling, donde interesa que el modelo aprenda a emitir exactamente la estructura JSON de la llamada a herramienta.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El dominio declarado del ajuste es el scraping web y la automatización de navegador, con énfasis explícito en la preservación de selectores CSS y en la extracción de datos estructurados. No se documentan innovaciones arquitectónicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de llamadas a herramientas (tool calling) y function calling con salida en JSON.
- Preservación de selectores CSS durante la generación de argumentos, orientada a tareas de scraping.
- Extracción de datos estructurados a partir de instrucciones y de contenido web.
- Automatización de navegador mediante llamadas a herramientas de control.
- Capacidad de rechazo cuando no procede invocar ninguna herramienta (no-tool refusal).
- Generación de texto y razonamiento general heredados del Qwen3-1.7B base.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Scraping web automatizado: el modelo genera llamadas a herramientas con selectores CSS correctos, lo que permite construir pipelines de extracción de datos sobre páginas cambiantes sin reescribir manualmente los selectores en cada iteración.
- Automatización de navegador: puede emitir las acciones necesarias (navegar, hacer clic, rellenar formularios) como llamadas a funciones JSON, integrándose en frameworks de agentes de navegador.
- Extracción de datos estructurados: dado un esquema de salida, el modelo produce el JSON de argumentos con alta coincidencia exacta, adecuado para alimentar bases de datos o hojas de cálculo.
- Agentes de bajo coste en producción: con 1,7 mil millones de parámetros y pesos GGUF, puede desplegarse en GPUs de consumo o en CPU, reduciendo el coste por llamada frente a modelos de mayor tamaño.
- Enrutamiento de herramientas en asistentes: al tener una tasa de rechazo correcta cuando no procede invocar herramienta, sirve como capa de decisión en asistentes que combinan respuestas de texto y acciones.
- Prototipado rápido de flujos de automatización: su reducida latencia (0,90 s de media en T4 según el autor) permite iterar sobre flujos de agentes en entornos de desarrollo con hardware modesto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre su Golden Test Set:

| Metrica | Baseline (Qwen3-1.7B) | Fine-tuned |
|---|---|---|
| Tasa de JSON valido | 100,0 % | 100,0 % |
| Precision del nombre de herramienta | 100,0 % | 100,0 % |
| Coincidencia exacta de argumentos | 60,0 % | 100,0 % |
| Rechazo sin herramienta | 100,0 % | 100,0 % |
| Latencia media (T4) | 1,97 s | 0,90 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB en cuantizaciones GGUF de 4 bits (Q4_K_M) y aproximadamente 3,5 GB en FP16, considerando el tamaño de 1,72 mil millones de parámetros.
- GPU recomendadas: NVIDIA T4 (usada por el autor para medir latencia), RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM en cuantización de 4 bits; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF o pesos convertidos), TGI y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: el autor reporta 0,90 s de latencia media por petición en una T4; no se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-1.7B-Tool-Agent | 1,72 B | no disponible | Tool calling para scraping y automatizacion | no disponible | GGUF |
| Qwen3-1.7B (base) | 1,72 B | no disponible | Proposito general | Apache 2.0 (segun el modelo base) | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (segun el modelo base) | Instrucciones generales | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,24 B | 131 072 tokens (segun el modelo base) | Instrucciones generales | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se limita a parámetros, contexto y licencia del modelo base, ya que no se dispone de datos de rendimiento comparables del ajuste fino frente a estas alternativas.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; es imprescindible verificar los términos del modelo base Qwen3-1.7B antes de un uso comercial.
- El ajuste fino está orientado a un dominio muy concreto (scraping y automatización de navegador); su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Los benchmarks reportados proceden de un conjunto de prueba propio del autor (Golden Test Set) y no de evaluaciones estandar independientes, por lo que deben interpretarse con cautela.
- No se documentan los datos de entrenamiento ni posibles sesgos introducidos por el ajuste.
- Riesgo de alucinación en la generación de selectores CSS o argumentos cuando la página objetivo difiere de los patrones vistos en entrenamiento.
- No se especifican los idiomas soportados; se asume el multilingüismo del Qwen3 base, pero sin confirmación.
- No se detalla la longitud de contexto efectiva tras el ajuste.
- El repositorio pesa 3,3 GB y se distribuye en GGUF; la conversión a otros formatos puede requerir pasos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleemssg/Qwen3-1.7B-Tool-Agent
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
