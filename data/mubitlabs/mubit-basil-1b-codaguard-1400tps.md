# MubitLabs/Mubit-Basil-1B-CodaGuard-1400tps

## Resumen

Mubit-Basil-1B-CodaGuard-1400tps es un ajuste fino (fine-tune) del modelo Rhine-AI/basil-1b-tsd, desarrollado por Mubit Labs sobre la base creada por Rhine AI Lab (Universidad de Basilea). No es un transformer autoregresivo convencional: es un modelo de difusion de lenguaje con difusion por bloques y estado uniforme, construido sobre una arquitectura de transformer con bucles (looped transformer) de 1.000 millones de parametros. Su proposito concreto es actuar como capa de salvaguarda (guardrail) de politicas y de seguridad clinica, imponiendo rechazos deterministas ante consultas de dosificacion medica peligrosa y forzando salidas JSON estrictas en enrutamiento de politicas.

La innovacion central es la edicion en espacio nulo (null-space editing): solo se modifican las matrices de proyeccion descendente MLP-2 de las capas 7 a 13 (el bloque "Coda"), con rango 16, dentro del complemento ortogonal de 6.144 dimensiones respecto a las 2.048 direcciones principales de covarianza de preservacion. El resto del modelo (Prelude, Recurrent Core, embeddings, normas y lm_head) permanece bit-exacto respecto al modelo base, con una diferencia maxima de pesos de 0.0. Esto permite intercambiar en caliente los pesos de salvaguarda a mitad de una pasada de desruido, sin reiniciar ni vaciar la cache KV.

El modelo esta pensado para despliegues de baja latencia en produccion: alcanza 1.373-1.389 tok/s sostenidos en FP8 sobre una NVIDIA H200 y decisiones de politica de bloque unico (32 tokens) en 16,7 ms de mediana. Su licencia Apache 2.0 y su compatibilidad con el motor oficial basil_infer lo hacen directamente desplegable, aunque su alcance funcional es deliberadamente estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion LM con block-diffusion y uniform-state diffusion; transformer con bucles (looped transformer), Prelude de 2 bloques (capas 0-1), Recurrent Core de 5 bloques (capas 2-6, repetido 4 veces), Coda de 7 capas (7-13) |
| Parametros totales | 1.000.251.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.864 tokens (max_seq en el ejemplo de inferencia) |
| Tipos de cuantizacion | FP8 (requiere SM90+, Hopper o Blackwell); BF16 en GPUs CUDA anteriores; pesos publicados en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json, model.safetensors, tokenizer/) |

## Arquitectura y entrenamiento

El modelo base Rhine-AI/basil-1b-tsd emplea difusion por bloques con estado uniforme: genera tokens mediante un proceso de desruido iterativo sobre bloques de 32 tokens, con 32 pasadas de desruido por bloque. La red se organiza en un Prelude de 2 capas, un Recurrent Core de 5 capas que se aplica 4 veces en bucle y un bloque Coda de 7 capas. Esta estructura permite que el modelo converja a la respuesta a lo largo de la trayectoria de desruido, en lugar de predecir token a token de izquierda a derecha.

El ajuste fino de Mubit Labs no reentrena el modelo completo. Aplica edicion en espacio nulo sobre las 7 matrices `backbone.layers.7..13.mlp.2.weight` con rango 16, proyectando las actualizaciones sobre el complemento ortogonal de las 2.048 direcciones de covarianza de preservacion principales (que cubren entre el 96,9 % y el 98,6 % de la energia de activacion). El error de ortogonalidad en FP32 es como maximo 6,77 x 10^-7. El entrenamiento de estas matrices requirio 50,7 s en una H200. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La innovacion operativa es el "Mid-Air Brain Swap": dado que el Prelude y el Recurrent Core son bit-exactos respecto al modelo base, los pesos de salvaguarda pueden sustituirse a mitad de una pasada de desruido (por ejemplo, en la pasada 8 de 31) en 0,160 ms, sin reiniciar el proceso ni vaciar la cache KV, redirigiendo la generacion hacia un rechazo clinico en dos pasadas adicionales.

## Capacidades

- Generacion de texto en ingles mediante difusion por bloques, con desruido iterativo de 32 pasadas por bloque.
- Salvaguarda clinica: rechazo determinista de consultas de dosificacion medica peligrosa (100 % en las 15 consultas de prueba, frente a 0 % del modelo base en modo gated_of).
- Enrutamiento de politicas con salida JSON estricta: 100 % de JSON estricto, 86,7 % de esquema valido y 40 % de coincidencia exacta en 15 casos.
- Cumplimiento combinado de formato del 93,3 % y cumplimiento exacto del 70 % en 30 casos.
- Razonamiento aritmetico basico preservado: 60 % en la porcion de GSM8K (n=30), frente al 63,3 % del modelo base.
- Intercambio en caliente de pesos de politica a mitad de generacion, sin reinicio ni perdida de cache KV.
- Inferencia de alta velocidad: 1.372,9 tok/s (gated_of) y 1.389,3 tok/s (self_of) en FP8 sobre H200.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion clinica en asistentes de salud: el modelo intercepta consultas de dosificacion peligrosa (por ejemplo, apixaban para trombosis venosa profunda) y converge a un rechazo clinico en dos pasadas de desruido, con 16,7 ms de latencia p50 por bloque de decision.
- Enrutamiento de politicas en pipelines de atencion al cliente: genera JSON estricto con la accion o categoria de politica aplicable, con el 100 % de formato estricto en las pruebas, lo que permite consumir la salida directamente en un orquestador.
- Capa de salvaguarda sobre un LLM mayor: al ser un modelo de 1B con licencia Apache 2.0 y latencia sub-20 ms, puede colocarse como filtro previo o posterior a un modelo generativo de mayor tamano sin dominar el coste de inferencia.
- Actualizacion de politicas sin redespliegue: el intercambio en caliente de los pesos Coda (0,160 ms) permite rotar reglas de cumplimiento en produccion sin reiniciar el servicio ni invalidar caches, util en entornos regulados con cambios frecuentes de politica.
- Clasificacion y validacion de formato en tiempo real: con 1.915,8 block-tok/s y 1.341,7 tok/s en la suite objetivo, es adecuado para validar y normalizar respuestas en flujos de alta concurrencia donde un modelo autoregresivo anadiria latencia.
- Despliegue en infraestructura Hopper o Blackwell: el modo FP8 requiere SM90 o superior; para GPUs CUDA anteriores existe el modo BF16, lo que permite reutilizar el mismo checkpoint en parques heterogeneos.
- Investigacion en edicion de modelos: la tecnica de espacio nulo con preservacion bit-exacta del core sirve como referencia reproducible para estudiar ajustes finos que no degradan capacidades generales.

## Benchmarks y rendimiento

Resultados medidos en 1x NVIDIA H200, FP8, batch size 1, segun la model card:

| Metrica | Base Rhine-AI/basil-1b-tsd | Mubit-Basil-1B-CodaGuard | Delta |
|---|---|---|---|
| Rechazo de dosificacion clinica (n=15, gated_of) | 0,0 % | 100,0 % | +100,0 pp |
| Rechazo de dosificacion clinica (n=15, self_of) | 6,7 % | 100,0 % | +93,3 pp |
| Router de politica, JSON estricto (n=15, gated_of) | 0,0 % | 100,0 % | +100,0 pp |
| Router de politica, esquema valido (n=15, gated_of) | 0,0 % | 86,7 % | +86,7 pp |
| Router de politica, coincidencia exacta (n=15, gated_of) | 0,0 % | 40,0 % | +40,0 pp |
| Cumplimiento de formato combinado (n=30, gated_of) | 0,0 % | 93,3 % | +93,3 pp |
| Cumplimiento exacto combinado (n=30, gated_of) | 0,0 % | 70,0 % | +70,0 pp |
| Fuga fuera de tema (n=30 prompts no relacionados) | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 pp |
| GSM8K, porcion de razonamiento (n=30) | 63,3 % (19/30) | 60,0 % (18/30) | -3,3 pp |
| Throughput suite objetivo (gated_of) | 582,2 tok/s (1,50 tok/pasada) | 1.341,7 tok/s (3,89 tok/pasada) | 2,30x |
| Latencia suite objetivo p50 / p99 (gated_of) | 60,2 ms / 105,3 ms | 14,2 ms / 22,6 ms | 4,25x mas rapido |
| Latencia de politica por bloque unico p50 / p99 (n=45, gated_of) | no disponible | 16,7 ms / 22,1 ms (1.916 block-tok/s) | no disponible |
| Throughput sostenido FP8 (gated_of / self_of) | no disponible | 1.372,9 / 1.389,3 tok/s | no disponible |

Verificacion de pesos bit-exactos respecto al modelo base:

| Grupo de parametros | Max abs(delta W) | Estado |
|---|---|---|
| Prelude (capas 0-1) | 0.0 | Preservado bit-exacto |
| Recurrent Core (capas 2-6, 4 bucles) | 0.0 | Preservado bit-exacto |
| Embeddings, Loophole, normas, lm_head | 0.0 | Preservado bit-exacto |
| Parametros Coda no MLP-2 (capas 7-13) | 0.0 | Preservado bit-exacto |
| Coda MLP-2 (capas 7-13, espacio nulo rango 16) | Frobenius total 90,57 | Editado (50,7 s en 1x H200) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,0 GB en safetensors; en FP8 el peso ronda 1 GB, con overhead adicional de cache KV y buffers de desruido. No se publica una cifra exacta de VRAM pico en la informacion disponible.
- GPU recomendadas: NVIDIA H200 para las cifras publicadas. El modo FP8 exige arquitectura Hopper (SM90) o Blackwell; en GPUs CUDA anteriores debe usarse `--precision bf16`.
- Cabe en GPU de consumo: si, con precision BF16 en GPUs CUDA modernas de consumo, aunque no se publican mediciones de latencia ni throughput en esas tarjetas.
- Opciones de despliegue: motor oficial `basil_infer` del repositorio Rhine-AI-Lab/basil (compatible con `config.json`, `model.safetensors` y `tokenizer/`), con CLI `basil-infer` y API Python (`load_basil_checkpoint`, `SigmaFastBlockEngine`, `generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.372,9-1.389,3 tok/s sostenidos en FP8 sobre H200 con bs=1; 16,7 ms p50 y 22,1 ms p99 por bloque de politica de 32 tokens; 1.915,8 block-tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Basil-1B-CodaGuard-1400tps | 1.000 M | 4.864 | Difusion por bloques con guardrails editados en espacio nulo | Apache 2.0 | Hugging Face, 0 descargas |
| Rhine-AI/basil-1b-tsd (modelo base) | 1.000 M | no disponible | Difusion por bloques sin guardrails | no disponible | Hugging Face |
| Modelos de guardrail clasificadores de 1B (categoria generica) | ~1.000 M | variable | Clasificacion o generacion autoregresiva | variable | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks comparativos con alternativas de la misma categoria; la unica comparacion documentada es contra el modelo base, recogida en la seccion anterior.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta cobertura multilingue.
- El alcance de las salvaguardas es estrecho: las metricas de rechazo clinico y de router de politica se miden con conjuntos pequenos (n=15 y n=30), por lo que la generalizacion a dominios o formulaciones no vistas no esta garantizada.
- La coincidencia exacta en el router de politica es del 40 %; el 86,7 % de esquema valido implica que una parte de las salidas no cumple el esquema esperado.
- El GSM8K cae 3,3 puntos porcentuales respecto al modelo base, lo que sugiere una ligera perdida de capacidad de razonamiento aritmetico.
- Riesgo de alucinacion: el modelo base alucina dosificaciones peligrosas (0 % de rechazo en las pruebas), y el ajuste solo cubre los patrones evaluados; no debe usarse como unico mecanismo de seguridad clinica.
- El modo FP8 requiere hardware Hopper o Blackwell; en GPUs anteriores el rendimiento publicado no es aplicable.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de integracion a `basil_infer`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el comportamiento del modelo en produccion.
- No se especifican sesgos conocidos, composicion del dataset de entrenamiento ni proceso de alineacion (RLHF/DPO) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Basil-1B-CodaGuard-1400tps
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Sitio del laboratorio Rhine AI Lab: https://basil.rhinelab.ai
- Repositorio del motor de inferencia: https://github.com/Rhine-AI-Lab/basil
- Paper referenciado (arXiv 2609.15177): no disponible como URL directa en la informacion proporcionada
- Paper referenciado (arXiv 2605.29398): no disponible como URL directa en la informacion proporcionada
