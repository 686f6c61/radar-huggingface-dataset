# Nanthasit/sakthai-context-3b-tools-sft-v3

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v3 es un adaptador LoRA (PEFT) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, orientado especificamente a la tarea de tool calling (llamada a funciones). Forma parte de la familia SakThai, una coleccion de adaptadores y modelos fusionados de distintos tamanos (0.5B, 1.5B y 3B) con resultados publicados en el Berkeley Function Calling Leaderboard (BFCL v3).

El adaptador se entreno con QLoRA en 4 bits (NF4, rango 16) sobre el dataset propio sakthai-cycle-suite-v1 v1.4.0, solo en ingles y con una politica declarada de "zero-leak" (sin fuga de datos de evaluacion). El experimento v3 busca comprobar si aumentar de 2 a 3 epocas mejora la precision de los argumentos generados en modelos de 3B.

Es relevante porque demuestra que un adaptador pequeno (repo de 0,1 GB) sobre un modelo de 3B puede alcanzar un 94,44 % en seleccion de funciones del BFCL v3 Non-Live y un 74,31 % en AST Non-Live, cifras competitivas para despliegues de agentes con recursos limitados. El modelo se distribuye como adaptador, no como pesos completos; para inferencia hay que cargarlo junto al base Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); el adaptador LoRA ocupa aproximadamente 0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador es compatible con cuantizacion del base (no se detallan formatos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantizacion 4-bit NF4) sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento se realizo en una GPU Kaggle T4 con 3 epocas (frente a las 2 del experimento v2), batch size 1x16, longitud de secuencia 1024 y tasa de aprendizaje 2e-4. El dataset utilizado es sakthai-cycle-suite-v1 v1.4.0, en ingles y con la etiqueta "zero-leak", lo que indica que el autor declara que no hay solapamiento entre datos de entrenamiento y de evaluacion.

La innovacion principal del experimento v3 es precisamente el aumento de epocas para mejorar la precision en la generacion de argumentos (argument accuracy) en un modelo de solo 3B. Los tags del repositorio incluyen trl, sft, lora, rslora y qlora, lo que sugiere el uso de la libreria TRL para el ajuste supervisado y variantes de LoRA. No se detallan en la informacion disponible innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation).
- Tool calling / function calling: seleccion de la funcion correcta y generacion de argumentos en formato estructurado.
- Llamadas paralelas a funciones (el autor destaca esta capacidad en modelos hermanos de la familia; en este modelo concreto no se detalla).
- Razonamiento multi-paso orientado a agentes: el nombre "context" y la orientacion a herramientas sugieren soporte para cadenas de llamadas, aunque no se documenta explicitamente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agentes de automatizacion de tareas internas: el modelo selecciona la herramienta adecuada entre un catalogo (94,44 % en BFCL v3 Non-Live Selection) y genera los argumentos, lo que permite construir asistentes que consultan APIs de calendario, correo o bases de datos.
- Integracion en pipelines de CI/CD para agentes de codigo: con un adaptador de 0,1 GB sobre un base de 3B, se puede desplegar un asistente que invoque herramientas de build, tests o despliegue en entornos con GPU modesta.
- Atencion al cliente con function calling: el modelo puede decidir cuando consultar un sistema de tickets o un CRM y rellenar los campos necesarios, manteniendo conversaciones multi-turno en ingles.
- Enrutamiento de consultas (query routing): clasificar la intencion del usuario y derivarla a la funcion o microservicio correspondiente en una arquitectura de microservicios.
- Extraccion estructurada de datos: usar la generacion de argumentos del modelo para convertir texto libre en llamadas con parametros tipados (fechas, identificadores, importes) que alimentan un backend.
- Prototipado rapido de agentes en entornos de investigacion: al ser un adaptador PEFT, permite experimentar con el base Qwen2.5-3B-Instruct y comparar variantes (v1 a v6) con una huella de disco minima.
- Despliegue en edge o entornos con VRAM limitada: el modelo base de 3B cuantizado puede ejecutarse en GPUs de consumo, y el adaptador anade apenas 0,1 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 94,44 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 74,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 73,39 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4-bit (GGUF Q4) puede bajar a unos 2-3 GB. El adaptador LoRA anade una cantidad despreciable (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); para cuantizacion 4-bit basta con 4-6 GB (RTX 3050, GTX 1660 con 6 GB). En servidor, A100, H100 o L4 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer con 6-8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: el adaptador PEFT se carga con la libreria transformers + peft; para servirlo se puede fusionar con el base y usar vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF (el autor publica versiones merged con GGUF para otros modelos de la familia, no consta para este adaptador concreto).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v3 (este) | 3B | Adaptador LoRA | 74,3 % | 88,6 % | Apache 2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3 % | 89,4 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |

Dentro de la propia familia SakThai, este adaptador es una version previa (PREV) superada por el 3b-merged-v6 (77,3 % AST) y el 3b-tools-sft-v6, que comparten arquitectura y base. Frente a modelos externos de tool calling de 3B no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen2.5-3B-Instruct como base; no se puede usar en solitario.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas degradara el rendimiento en la seleccion de funciones y argumentos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); el Overall Strict (34,7) es notablemente bajo frente al Selection (88,6), lo que indica que la coincidencia exacta de argumentos es fragil.
- Riesgo de alucinacion en nombres de funciones o parametros cuando el catalogo de herramientas es grande o ambiguo; conviene validar las llamadas antes de ejecutarlas.
- Estado PREV (adapter): el propio autor recomienda el 3b-merged-v6 como modelo estrella de la familia 3B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe revisarse.
- No hay datos publicados sobre latencia, throughput ni comportamiento en contextos largos; la longitud de contexto efectiva no se especifica en la ficha.
- Al ser un experimento de investigacion (Ep3 experiment), no hay garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo recomendado 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado 0,5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
