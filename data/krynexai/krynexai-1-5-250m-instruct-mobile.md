# KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile

## Resumen

KrynexAI-1.5-250M-Instruct-Mobile es un modelo de lenguaje causal de 250 millones de parametros, derivado de SupraLabs/Supra2.1-Ultra y publicado por KrynexAI (KrynexLabs). El repositorio no contiene un modelo nuevo: segun la propia model card, se trata de una copia de los pesos originales de SupraLabs sobre la que KrynexLabs ha aplicado un ajuste fino tipo LoRA con un dataset sintetico de instrucciones, mas el adaptador LoRA publicado por separado. El objetivo declarado es un SLM ligero orientado a inferencia en dispositivo (on-device) y entornos edge.

La arquitectura es Llama clasica con 32 capas, hidden size de 768, MLP de 1920 con SwiGLU, 12 cabezas de atencion con GQA de 4 cabezas KV, vocabulario de 49.152 tokens y ventana de contexto de 2.048 tokens. El modelo base se entreno con aproximadamente 40.400 millones de tokens sobre fineweb-edu, DCLM baseline y finemath. La relevancia actual esta en su tamano extremadamente reducido y licencia Apache 2.0, que lo hacen candidato a pruebas de despliegue local, cuantizacion agresiva e integracion en aplicaciones con requisitos de recursos minimos.

Conviene tener en cuenta que el propio autor advierte de que no entreno el modelo origen y que el fine-tune de instrucciones se realizo con un entrenador LoRA en NumPy sobre CPU, con solo 1.167 ejemplos efectivos y 107.188 tokens, por lo que las capacidades de instruccion son limitadas y el rendimiento en tareas reales debe validarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer causal, SwiGLU MLP, GQA, RoPE) |
| Parametros totales | 250M (segun model card; recuento de parametros de HF sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE theta 10.000) |
| Tipos de cuantizacion | No disponible (las cuantizaciones GGUF previas fueron retiradas del repositorio) |
| Idiomas soportados | Tags: en, fr, zh; model card y dataset de instrucciones: en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y adaptador LoRA en formato PEFT |

Detalles adicionales de configuracion: 32 capas, hidden size 768, intermediate size 1920, 12 cabezas de atencion (head dim 64), 4 cabezas KV (GQA), vocabulario de 49.152, embeddings atados, activacion SiLU. El adaptador LoRA usa r=8, alpha=16 (escala 2.0) sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 32 capas, con 1.310.720 parametros entrenables (aproximadamente el 0,5 %).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama: 32 capas con atencion de queries agrupadas (12 cabezas Q y 4 cabezas KV), MLP SwiGLU con dimension intermedia de 1920, embeddings atados y RoPE con theta 10.000. Los pesos se sirven en bfloat16. El modelo base, SupraLabs/Supra2.1-Ultra, se entreno segun la model card con unos 40.400 millones de tokens sobre los datasets HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath, en una unica A100 SXM (hardware y datos son atribuidos por KrynexLabs a SupraLabs; KrynexLabs declara explicitamente no haber entrenado el modelo original).

El ajuste de instrucciones es un LoRA fusionado en `model.safetensors` (y tambien publicado aparte en `lora/`). El dataset es completamente sintetico: 1.848 ejemplos de chat en ingles y ruso, generados con `dataset/generator.py` (semilla 20261229) y respuestas verificadas programaticamente, sin datos de instruccion externos. Cubre seguimiento de instrucciones, matematicas, logica, cadenas, reescritura, formato JSON/CSV, clasificacion, resumenes, codigo, hechos, QA con contexto y conversaciones multi-turno cortas. El entrenamiento se hizo con un entrenador LoRA propio en NumPy sobre CPU: 583 pasos de optimizador, 1.167 ejemplos, 107.188 tokens, aproximadamente 4,2 horas y perdida de validacion final de 0,78 sobre 8 ejemplos reservados. La plantilla de chat usa el formato de etiquetas `im_start` / `im_end` con parada en `<|im_end|>` (id 2).

## Capacidades

- Generacion de texto autorregresiva en contexto de chat corto (2.048 tokens como maximo).
- Seguimiento basico de instrucciones aprendido de forma sintetica: reescritura, clasificacion, resumenes, transformaciones de cadenas y formato de salida JSON/CSV.
- Aritmetica y logica sencilla, limitadas por el tamano del modelo.
- Generacion de codigo muy basica, sin nivel de asistente de programacion.
- Conversaciones multi-turno cortas en ingles y ruso (idiomas del dataset de instrucciones).
- No hay soporte declarado de tool calling ni function calling.
- No hay capacidades de agente, planificacion multi-paso, vision, audio ni modo de razonamiento (thinking).
- No se mencionan capacidades de decodificacion especulativa ni modos de eficiencia especificos.

## Casos de uso

- Prototipado y evaluacion de inferencia local en CPU o GPU integrada: el modelo en bfloat16 ocupa decenas de megabytes (tamano de repo de 2,9 GB, que incluye adaptador, dataset y artefactos), por lo que sirve para validar pipelines de transformers sin recursos de datacenter.
- Clasificacion de texto breve y etiquetado de formularios: con contexto de 2.048 tokens y salida estructurada JSON/CSV entrenada, es adecuado para tareas de extraccion de campos en lotes pequenos donde la exactitud no sea critica.
- Generacion de respuestas cortas en asistentes embebidos en aplicaciones moviles o escritorio: el tag de modelo es `on-device`/`edge-ai` y la licencia Apache 2.0 permite distribuir el binario junto a la aplicacion.
- Normalizacion y reescritura de cadenas en preprocesado de datos: util como componente auxiliar en pipelines de limpieza de texto para transformar formatos o resumir entradas cortas.
- Experimentos academicos sobre entrenamiento LoRA de bajo coste: el repositorio documenta el proceso completo (generador del dataset, configuracion LoRA y entrenador en NumPy), lo que lo convierte en una referencia reproducible para practicas de fine-tuning en CPU.
- Banco de pruebas para tecnicas de cuantizacion extremas: al ser un modelo de 250M se puede cuantizar a 8, 4 o menos bits en entornos academicos para medir la degradacion en tareas simples; las cuantizaciones GGUF originales fueron retiradas por el autor y habria que regenerarlas.
- Chat de corta duracion en ingles o ruso en entornos sin conectividad, siempre que el usuario acepte respuestas de baja calidad factual.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base antes del ajuste de instrucciones, segun indica la model card. No se han publicado resultados de benchmarks posteriores al fine-tune de instrucciones.

| Benchmark | Shots | acc | acc_norm | Aleatorio |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | No disponible |
| Open SLM leaderboard II | No disponible | 20,64 | No disponible | No disponible |

Los valores de ARC-Challenge estan al nivel del azar, lo que indica que el razonamiento complejo de sentido comun o cientifico es practicamente inexistente en esta escala.

## Requisitos de hardware

- El modelo en bfloat16 (250M parametros) ocupa en torno a 500 MB de pesos; con cuantizacion de 8 bits descenderia a unos 250 MB y a 4 bits alrededor de 125-150 MB, estimaciones basadas en el tamano de parametros (no hay cuantizaciones oficiales disponibles).
- Cabe en cualquier GPU consumer: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB e incluso GPU integradas con mas de 1 GB de VRAM.
- Funciona en CPU con transformers en precision bfloat16/float32; el autor ejecuto el entrenamiento LoRA en CPU, lo que muestra que la inferencia es viable sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, la libreria `peft` para cargar el adaptador LoRA por separado, y `text-generation-inference` segun los tags del repositorio. `llama.cpp`/GGUF no tienen artefactos en el repositorio actual (fueron retirados); `Ollama` no ofrece integracion oficial pero podria usarse si se generara un GGUF compatible con Llama.
- Latencia y throughput estimados: no disponibles, no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.5-250M-Instruct-Mobile | 250M | 2.048 | Apache 2.0 | HF KrynexAI |
| SupraLabs/Supra2.1-Ultra (modelo base) | Segun atribucion de KrynexLabs, pesos equivalentes al derivado; sin contar una base distinta | No disponible en los datos proporcionados | No disponible en los datos proporcionados; KrynexAI indica que Apache 2.0 permite la redistribucion | HF SupraLabs |
| Otros SLM de ~250M (p. ej. familias tipo Qwen2-0.5B, SmolLM2-135M) | 135M-500M segun version | 4k-32k en versiones habituales | Apache 2.0 (segun version) | HF Hub |

La informacion proporcionada no detalla resultados comparativos con modelos de la misma categoria; cualquier comparacion numerica fuera de los benchmarks del modelo base y el Open SLM leaderboard II no estaria respaldada. La principal diferencia de KrynexAI frente al base es el adaptador LoRA de instrucciones y el empaquetado "mobile".

## Limitaciones y advertencias

- El propio autor declara que el repositorio no es un modelo nuevo: es una copia del modelo de SupraLabs con un LoRA de instrucciones. Cualquier cambio de licencia o de disponibilidad del original afecta a la trazabilidad.
- El rendimiento del modelo base es bajo (ARC-Challenge 25,00 / 26,28, cerca del azar; HellaSwag acc_norm 37,18), por lo que se espera una alta tasa de alucinacion y errores en tareas factuales y de razonamiento.
- El ajuste de instrucciones se hizo con 1.167 ejemplos efectivos y 107.188 tokens: es insuficiente para un alineamiento robusto, y el 0,5 % de parametros entrenables sugiere capacidad limitada para seguir instrucciones complejas.
- El dataset de instrucciones es sintetico y generado por el propio autor (seed 20261229); no hay evaluaciones independientes de calidad o sesgos.
- Idiomas: los tags oficiales son en, fr, zh, pero los datos de instrucciones son en y ru. Puede haber degradacion en frances y chino, y sesgos derivados de la composicion de fineweb-edu, DCLM y finemath.
- Ventana de contexto muy corta (2.048 tokens) y RoPE theta 10.000: no se soporta el despliegue de prompts largos ni la extension de contexto sin reentrenar RoPE.
- Las cuantizaciones GGUF fueron retiradas del repositorio porque correspondian a pesos previos al fine-tune; no hay artefactos cuantizados oficiales actuales.
- Licencia Apache 2.0 permitiese uso comercial, pero exige mantener la atribucion; comprobar la cadena de licencias del modelo base y del dataset sintetico antes de redistribuir.
- Antes de cualquier uso en produccion, es obligatorio validar el modelo con evaluaciones propias, ya que no existen benchmarks publicados posteriores al fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.5-250M-Instruct-Mobile
- Modelo base: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Directorio del dataset sintetico y generador: `dataset/` en el repositorio del modelo (`dataset/generator.py`)
- Adaptador LoRA: `lora/adapter_model.safetensors` y `lora/adapter_config.json` en el repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
