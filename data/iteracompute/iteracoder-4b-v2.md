# IteraCompute/IteraCoder-4B-v2

## Resumen

IteraCoder-4B-v2 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, desarrollado por IteraCompute. Se trata de un modelo multimodal image-text-to-text de aproximadamente 4.660 millones de parametros (4,66 B), orientado a generacion de codigo, uso de herramientas (tool-use) y razonamiento agentico, con soporte de modo de razonamiento adaptativo (adaptive thinking). Su propuesta principal es ofrecer una mejora sustancial en tareas de codigo, matematicas y tool-use respecto al modelo base sin aumentar el tamano, manteniendo el despliegue viable en GPU de consumo (hasta 4 GB de VRAM en cuantizacion GGUF Q4_K_M).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors (BF16 fusionado) y variantes oficiales en FP8 y GGUF. Su relevancia actual radica en que demuestra que un post-entrenamiento cuidadosamente disenado (SFT con rsLoRA+LoRA+, ORPO monolítico y GRPO-RLVR online) puede mejorar de forma medible el rendimiento del modelo base en un 13,88 puntos porcentuales de Pass@1 en un benchmark determinista de 36 tareas, reduciendo ademas el numero de tokens de razonamiento en un 73,54 % y la latencia media en un factor de 2,58x.

El contexto de aplicaciones objetivo es el desarrollo asistido por IA en entornos con recursos limitados (edge, portatiles, GPUs de 8-16 GB), asi como pipelines de agentes que requieren tool calling fiable y razonamiento multi-paso con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B, con capas DeltaNet segun la documentacion de entrenamiento |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo (fusionado), FP8 E4M3 (bloques 128x128), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, 8,68 GiB), FP8, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text) y con capas DeltaNet en su arquitectura interna. Sobre esta base, IteraCompute aplico un post-entrenamiento en tres etapas en precision BF16 nativa sobre una NVIDIA A100-SXM4-80GB, con un pico de VRAM de 14,42 GiB y un tiempo total de 1.819,9 segundos (30,3 minutos).

La primera etapa consistio en un ajuste supervisado (SFT) con adaptadores rsLoRA (r=32, alpha=32) y LoRA+ (tasa de aprendizaje de la matriz B multiplicada por 4,0) sobre 200 capas lineales densas y DeltaNet, lo que supone 60,95 M de parametros entrenables (1,325 % del total). Se usaron 1.199 ventanas (107.619 tokens) durante 75 pasos con lr=3e-5, reduciendo la loss de 0,5026 a 0,3218. La segunda etapa aplico ORPO monolítico sobre 505 pares de preferencia (110.255 tokens), 46 pasos con lr=1,5e-5 y beta=0,20, alcanzando un margen de log-odds de +3,5357 y una precision de preferencia del 100,0 %. La tercera etapa fue un entrenamiento online con GRPO-RLVR (13 pasos, G=4, 7 actualizaciones, lr=1,2e-5, kl_beta=0,04), con recompensa media de 0,8642, pass online del 82,69 % y tasa de cierre de etiquetas think del 98,08 %.

La fusion final produjo 738 tensores (8,68 GiB en 2 shards): 200 tensores fusionados en FP32 con escalado rsLoRA exacto, mientras que 297 tensores de vision, 15 de MTP (multi-token prediction) y 226 adicionales se preservaron de forma bit-exacta al 100 %. El dataset de entrenamiento es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

## Capacidades

- Generacion de codigo en Python y tareas de tipo SWE (ingenieria de software), con mejoras verificadas de +16,67 pp en ejecucion de codigo respecto al modelo base.
- Razonamiento matematico y algoritmico (mejora de +25,00 pp en el benchmark de matematicas de sistemas y algoritmos).
- Uso estructurado de herramientas (tool calling / function calling) con una tasa de exito del 100 % (12/12) en el benchmark de tool-use, igualando al modelo base.
- Razonamiento agentico multi-paso con modo de pensamiento adaptativo (adaptive thinking): el modelo ajusta la longitud de su razonamiento segun la dificultad de la tarea (50,1 tokens de media en tareas faciles frente a 165,2 en tareas profundas).
- Capacidad multimodal de entrada (imagen y texto) heredada del modelo base Qwen3.5-4B.
- Multilingue limitado a ingles y chino.
- Cierre limpio de etiquetas think en el 97,22 % de las tareas evaluadas, lo que reduce fallos de formato en pipelines automatizados.
- Compatibilidad con despliegue en vLLM, SGLang, Transformers, llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente de codigo local en portatil o GPU de consumo: con cuantizacion GGUF Q4_K_M (2,62 GiB) el modelo cabe en una GPU de 4 GB o en Apple Silicon de 8 GB, permitiendo autocompletado, generacion de funciones y refactorizacion sin conexion a la nube.
- Agente de tool calling en produccion: el modelo alcanza un 100 % de exito en 12 tareas de tool-use estructurado, por lo que es adecuado para orquestar llamadas a APIs, consultas a bases de datos y ejecucion de comandos en pipelines de agentes.
- Pipeline de CI/CD para generacion y revision de codigo: la mejora de +16,67 pp en tareas ejecutables de Python/SWE y la reduccion de latencia (2,58x) lo hacen viable como paso automatizado de generacion de tests o correccion de errores en integracion continua.
- Razonamiento matematico y algoritmico en entornos educativos o de analisis: la mejora de +25,00 pp en el bloque de matematicas de sistemas y algoritmos permite resolver problemas de complejidad, diseno de algoritmos y calculo simbolico con menos tokens de razonamiento.
- Servicio de inferencia de alta concurrencia con FP8: la variante FP8 (5,36 GiB, SQNR 31,55 dB) esta pensada para GPUs de 8 GB (RTX 4060, L4) con Tensor Cores FP8, adecuada para APIs locales o en la nube con throughput elevado.
- Procesamiento multimodal de documentos tecnicos: al heredar la capacidad image-text-to-text del modelo base, puede extraer informacion de capturas de pantalla, diagramas o documentacion escaneada y combinarla con generacion de codigo.
- Agente de razonamiento adaptativo en entornos edge: el modo adaptive-thinking reduce el gasto de tokens en tareas sencillas (50,1 tokens de media en el tier rapido), lo que baja coste y latencia en despliegues con presupuesto computacional ajustado.

## Benchmarks y rendimiento

Los datos proceden del benchmark determinista de 36 tareas del autor (IteraCoder-36-Deterministic-Eval-v1), ejecutado sobre los pesos BF16 fusionados con do_sample=False y max_new_tokens=768. La comparacion es contra el modelo base Qwen3.5-4B.

| Metrica | Qwen3.5-4B (base) | IteraCoder-4B-v2 | Delta |
|---|---|---|---|
| Pass@1 global (36 tareas) | 55,56 % | 69,44 % | +13,88 pp |
| Python / SWE ejecutable (12 tareas) | 25,00 % | 41,67 % | +16,67 pp |
| Matematicas algoritmicas / sistemas (12 tareas) | 41,67 % | 66,67 % | +25,00 pp |
| Tool-use estructurado (12 tareas) | 100,00 % | 100,00 % | +0,00 pp (12/12) |
| Precision tier rapido (14 tareas) | 78,57 % | 92,86 % | +14,29 pp |
| Precision tier profundo (22 tareas) | 40,91 % | 54,55 % | +13,64 pp |
| Tasa de cierre limpio de etiquetas think | 69,44 % | 97,22 % | +27,78 pp |
| Tokens think medios tier rapido | 321,4 | 50,1 | -84,40 % |
| Tokens think medios tier profundo | 540,2 | 165,2 | -69,42 % |
| Tokens think medios globales (36 tareas) | 455,1 | 120,4 | -73,54 % |
| Latencia media wall-clock (BF16 fusionado) | 32,75 s | 12,71 s | 2,58x mas rapido |

No se han publicado resultados de benchmarks estandar independientes (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor afirma que el modelo supera a bases sin ajustar de 27B y 35B dentro de una GPU de 4 GB, pero no se aportan cifras comparativas detalladas de esos modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 fusionado: 8,68 GiB de pesos en 2 shards; el autor indica 1 GPU de 12-16 GB (RTX 3060 12G o RTX 4060 Ti 16G) como objetivo de referencia.
- VRAM en FP8: 5,36 GiB de pesos, con reduccion del 38,2 % respecto a BF16 y SQNR de 31,55 dB; objetivo 1 GPU de 8 GB (RTX 4060, L4).
- VRAM en GGUF: Q4_K_M 2,62 GiB, Q6_K 3,32 GiB, Q8_0 4,29 GiB; cabe en una GPU de 4 GB o en Apple Silicon / portatil de 8 GB.
- GPUs recomendadas: NVIDIA A100-SXM4-80GB para entrenamiento (pico de 14,42 GiB); RTX 3060 12G, RTX 4060 Ti 16G, RTX 4060, L4 para inferencia; Apple Silicon de 8 GB para GGUF.
- Cabe en GPU de consumo: si, incluidas GPUs de 4 GB en Q4_K_M y de 8 GB en FP8.
- Opciones de despliegue: vLLM, SGLang, Transformers, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: latencia media wall-clock de 12,71 s en BF16 fusionado en el benchmark de 36 tareas (frente a 32,75 s del base, 2,58x mas rapido). No se proporcionan cifras de throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v2 | 4,66 B | No disponible | 69,44 % | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Qwen3.5-4B (base) | ~4 B | No disponible | 55,56 % | Apache 2.0 | HF |
| Bases sin ajustar de 27B y 35B (segun el autor) | 27 B / 35 B | No disponible | Inferior segun el autor, sin cifras en la informacion | No disponible | No disponible |

No se dispone de datos verificables de otros modelos comparables de la misma categoria (4B orientados a codigo y agentes) en la informacion proporcionada. La comparacion con los modelos de 27B y 35B se menciona en la model card del autor pero sin cifras detalladas, por lo que debe tratarse como afirmacion no verificada.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no se especifica en la informacion disponible, por lo que no puede garantizarse el rendimiento en conversaciones o repositorios de contexto largo.
- Sesgos: no se documentan analisis de sesgos en la model card; al ser un finetune de Qwen3.5-4B, hereda los sesgos del modelo base y de los datasets de entrenamiento (IteraCoder-Adaptive-Agent-SFT-ORPO).
- Alucinacion: como todo modelo generativo de 4B, existe riesgo de alucinacion en codigo, APIs y hechos; el benchmark del autor es determinista y de 36 tareas, insuficiente para garantizar robustez en produccion.
- Benchmarks: los resultados publicados son internos del autor (IteraCoder-36-Deterministic-Eval-v1) y no han sido replicados por terceros; no hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-4B.
- Despliegue: la variante FP8 requiere Tensor Cores FP8 para aprovechar su ventaja; en GPUs sin soporte FP8 el rendimiento puede degradarse.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopcion en produccion ni de soporte comunitario.
- Etiquetas think: aunque la tasa de cierre limpio es del 97,22 %, existe un 2,78 % de casos con cierre incorrecto que puede requerir validacion en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-4B-v2-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Artefactos de entrenamiento citados en el repo: training-run.json, merge_manifest.json, eval_comparison.json (disponibles en el repositorio de Hugging Face del modelo)
