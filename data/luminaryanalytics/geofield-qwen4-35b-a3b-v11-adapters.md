# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v11-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v11-Adapters es un conjunto de adaptadores LoRA publicados por LuminaryAnalytics sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, y esta pensado para fusionarse sobre el modelo base o cargarse como adaptador PEFT.

La version v11 anade un elemento diferencial frente a versiones anteriores: ademas de las proyecciones de atencion completa y de los expertos compartidos, incorpora adaptadores sobre las proyecciones `linear_attn.out_proj` (salida SSM) de la arquitectura hibrida GatedDeltaNet del modelo base. El autor reporta mejoras notables en tareas de razonamiento y codigo, con un 81,25% de Pass@1 en LiveCodeBench-v6 y un 90% en AIME 2024 en configuracion de pensamiento de 16K tokens y temperatura 0.

El modelo resulta relevante para quienes necesitan un ajuste ligero y de licencia permisiva (Apache 2.0) sobre un MoE grande con arquitectura hibrida atencion lineal/atencion completa, orientado a tareas de codigo, matematicas y razonamiento cientifico, con despliegue posible via GGUF pre-fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con GatedDeltaNet (atencion lineal SSM) y atencion completa, sobre Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); adaptador LoRA: 22.609.920 parametros |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible (la evaluacion se realizo en modo thinking de 16K tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q2_K disponibles en el repo hermano v11-GGUF; LoRA en precision de entrenamiento (no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA (PEFT) en el repo de adaptadores; GGUF en el repo v11-GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion completa con capas GatedDeltaNet (atencion lineal de tipo SSM) en una arquitectura MoE con expertos compartidos. El adaptador v11 aplica LoRA con rango r=32, alpha=64,0 y escala 2,0 sobre 190 objetivos (380 tensores): 40 proyecciones de atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`), 120 proyecciones de expertos compartidos (`gate_proj`, `up_proj`, `down_proj` en las 40 capas) y 30 proyecciones `linear_attn.out_proj` (salida SSM) de GatedDeltaNet, desbloqueadas por primera vez en esta version.

El entrenamiento utiliza las tecnicas RLVR (reinforcement learning with verifiable rewards) y DAPO, segun las etiquetas del repositorio, lo que indica un ajuste orientado a tareas con recompensa verificable (codigo y matematicas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion, con evaluacion en LiveCodeBench-v6 incluyendo problemas de dificultad alta.
- Razonamiento matematico avanzado, con resultados en AIME 2024 y AIME 2025.
- Razonamiento cientifico de nivel avanzado, evaluado en GPQA-Diamond.
- Modo de pensamiento (thinking) con ventana de 16K tokens en la configuracion evaluada.
- Auto-depuracion en dos turnos (2-Turn Self-Debug) para correccion iterativa de codigo.
- Capacidades de vision: el repo hermano v11-GGUF incluye un fichero `mmproj` para proyeccion multimodal, aunque no se detallan las tareas de vision soportadas.
- Cabezas MTP (multi-token prediction) incluidas en los GGUF pre-fusionados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de desarrollo, ya que reporta un 81,25% de Pass@1 en LiveCodeBench-v6 y un 87,50% en auto-depuracion de dos turnos, lo que permite flujos de correccion automatica de codigo generado.
- Resolucion de problemas matematicos competitivos: con un 90% en AIME 2024 y un 70% en AIME 2025 en modo thinking, es adecuado para sistemas de tutoria o generacion de soluciones matematicas paso a paso.
- Evaluacion cientifica asistida: el 77,78% en GPQA-Diamond lo hace util para responder preguntas de nivel posgrado en fisica, quimica y biologia en entornos de investigacion.
- Despliegue en hardware limitado mediante GGUF: los pesos pre-fusionados en Q4_K_M y Q2_K permiten ejecutar el modelo con llama.cpp u Ollama en equipos con VRAM reducida, manteniendo el 81,25% de Pass@1 reportado en Q4_K_M.
- Ajuste fino adicional: al ser adaptadores LoRA de 22,6 millones de parametros sobre un modelo Apache 2.0, es posible entrenar nuevos adaptadores o fusionar v11 con otros adaptadores para tareas especificas sin reentrenar el modelo completo.
- Asistencia en tareas de razonamiento con contexto largo: el modo thinking de 16K tokens permite descomponer problemas complejos en cadenas de razonamiento extensas, util en analisis de codigo o revision tecnica.
- Aplicaciones de vision: el fichero `mmproj` del repo GGUF sugiere soporte para entrada de imagenes, aunque no se documentan casos de uso concretos.

## Benchmarks y rendimiento

Resultados reportados por el autor con el modelo fusionado v11 Q4_K_M, modo thinking oficial de 16K y temperatura 0,0:

| Benchmark | Resultado v11 | Comparacion con v10 |
|---|---|---|
| LiveCodeBench-v6 (80) | 81,25% Pass@1 raw; Hard 6/12 = 50,0% | +10,00 pp; Hard 6x v10 |
| LiveCodeBench-v6, 2-Turn Self-Debug | 87,50% (Hard 58,3%) | no disponible |
| AIME 2024 (30) | 27/30 (90,00%) | +6,67 pp |
| GPQA-Diamond (198) | 154/198 (77,78%) | trunc 33→28 |
| AIME 2025 (30) | 21/30 (70,00%) | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo (35B totales, 3B activos): en Q4_K_M, aproximadamente 20-22 GB; en Q2_K, aproximadamente 12-14 GB (estimacion basada en el tamano de los 35B totales, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 24 GB de VRAM (RTX 4090, A10G) seria el minimo practico para Q4_K_M, y A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion Q4_K_M o inferior; en GPUs de 16 GB solo con Q2_K o cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF pre-fusionados; vLLM y TGI no confirmados para la arquitectura hibrida GatedDeltaNet.
- Latencia y throughput estimados: no disponible.
- Los adaptadores LoRA solos (0,1 GB) no son ejecutables sin el modelo base Qwen/Qwen4-35B-A3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v11 | 35B totales / 3B activos | no disponible (eval. 16K) | LCB-v6 81,25%; AIME 2024 90%; GPQA-D 77,78% | Apache 2.0 | HF (adaptadores + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | HF |
| GeoField v10 (version previa) | 35B totales / 3B activos | no disponible | LCB-v6 ~71,25%; AIME 2024 ~83,33% | Apache 2.0 | derivado de v11 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado por el autor; los benchmarks de razonamiento no cubren tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto del modelo base no se documenta en la ficha; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado (su licencia no se indica en la informacion disponible).
- Los resultados de benchmarks corresponden al modelo fusionado en Q4_K_M y modo thinking de 16K con temperatura 0; otras cuantizaciones o configuraciones pueden degradar el rendimiento.
- El repositorio de adaptadores no es ejecutable por si solo: requiere el modelo base o los GGUF pre-fusionados del repo hermano.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay validacion independiente de los resultados reportados.
- Los datos de entrenamiento (tokens, composicion del dataset) no estan documentados, lo que dificulta evaluar riesgos de contaminacion en benchmarks.

## Enlaces

- Hugging Face (adaptadores): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v11-Adapters
- Hugging Face (GGUF pre-fusionado v11): https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v11-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
