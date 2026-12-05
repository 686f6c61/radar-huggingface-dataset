# glyd/Qwen3.5-4B-swift

## Resumen

Qwen3.5-4B-swift, publicado por glyd bajo el nombre interno "linnet", es una cuantizacion lossy del modelo Qwen/Qwen3.5-4B (commit 851bf6e8) realizada una sola vez desde los pesos originales en bf16. El checkpoint ocupa 2,9 GB, un 65 % menos que los 8,4 GB del bf16 original, lo que corresponde a unos 5,5 bits por peso. No es una cuantizacion sin perdida: la divergencia KL frente a bf16 medida sobre WikiText-2 es de 0,0252.

El modelo resuelve el problema de desplegar un LLM de 4B en GPUs de consumo y de gama profesional con contexto largo. Segun la model card, cabe con 32k tokens de contexto en una RTX 4090, una L40S o una RTX A6000, y alcanza 227 tok/s en la RTX 4090 con un primer token de 102 ms. Es relevante porque combina un ratio de compresion agresivo con latencias medidas y publicadas, algo poco habitual en cuantizaciones de este tamano.

La contrapartida principal es la dependencia del motor propietario de glyd: el checkpoint no funciona en vLLM ni en transformers, solo con el runtime `glyd` (version 0.35.1 o superior) sobre Linux con GPU NVIDIA y driver 580 o superior. Ademas, el modelo es solo de texto: la parte de vision del Qwen3.5-4B original no esta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), cuantizada con el esquema "linnet" de glyd |
| Parametros totales | 4.205.751.296 (modelo base); 2.897.085.849 en el checkpoint cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (verificado en RTX 4090, L40S y RTX A6000) |
| Tipos de cuantizacion | Aproximadamente 5,5 bits por peso (etiquetado como "8-bit" en el Hub por conteo de bytes empaquetados); solo variante linnet |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor glyd tambien Apache-2.0 |
| Formato de pesos | safetensors (libreria `glyd`) |

## Arquitectura y entrenamiento

El checkpoint deriva del Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa), por lo que esos datos quedan como no disponibles.

El proceso de cuantizacion es el elemento diferenciador: se aplica una unica pasada desde los pesos bf16 originales hasta aproximadamente 5,5 bits por peso, con una divergencia KL de 0,0252 frente a bf16 sobre WikiText-2. La model card no especifica la composicion del dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. Tampoco se documenta el algoritmo concreto de cuantizacion (por ejemplo, GPTQ, AWQ o una variante propia de glyd) mas alla de la etiqueta "linnet".

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Contexto de hasta 32k tokens, con memoria de GPU declarada como suficiente en RTX 4090, L40S y RTX A6000.
- Inferencia de alto throughput: 227 tok/s en RTX 4090, 181 tok/s en L40S y 166 tok/s en RTX A6000.
- Solo texto: la componente de vision del Qwen3.5-4B original no esta incluida en este checkpoint.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con una sola GPU de consumo: el checkpoint cabe con 32k de contexto en una RTX 4090 usando 4,2 GB de memoria, lo que permite ejecutar un modelo conversacional de 4B en hardware de gama alta para escritorio sin recurrir a servidores.
- Generacion de texto interactiva de baja latencia: con 102 ms hasta el primer token y 227 tok/s en RTX 4090, es adecuado para asistentes de escritura, autocompletado y chat en tiempo real donde la percepcion de fluidez es critica.
- Procesamiento de documentos largos en local: los 32k tokens de contexto permiten resumir contratos, informes o transcripciones sin fragmentacion, manteniendo los datos en la maquina del usuario.
- Prototipado rapido en entornos con GPU NVIDIA profesional: en L40S y RTX A6000 el modelo ofrece 181 y 166 tok/s respectivamente, util para iterar sobre prompts y evaluar calidad antes de escalar a un modelo mayor.
- Clasificacion y extraccion de informacion por lotes: el throughput alto y la huella de memoria reducida permiten procesar grandes volumenes de texto en una sola GPU, por ejemplo para etiquetado de tickets o extraccion de entidades.
- Investigacion sobre cuantizacion: al publicar la KL frente a bf16 y las metricas de velocidad, sirve como referencia para comparar esquemas de cuantizacion lossy en tareas de generacion de texto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los unicos datos cuantitativos son de compresion y velocidad:

| Metrica | bf16 (original) | kestrel | linnet (este repo) |
|---|---|---|---|
| Tamano | 8,4 GB | 3,4 GB | 2,9 GB |
| Reduccion frente a bf16 | – | 59 % | 65 % |
| KL vs bf16 (WikiText-2) | 0 | 0,00883 | 0,0252 |
| Tokens/s en RTX 4090 | no disponible | 201 | 227 |

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---|---|---|---|
| RTX 4090 | 227 | 102 ms | 4,2 GB | si |
| L40S | 181 | 85 ms | 4,3 GB | si |
| RTX A6000 | 166 | 134 ms | 4,1 GB | si |

Mediciones del 2026-10-09 con glyd 0.29.4, una GPU por prueba y contexto de 4k tokens.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,1 a 4,3 GB en uso con contexto de 4k tokens, segun GPU; el contexto de 32k cabe en RTX 4090, L40S y RTX A6000.
- GPUs recomendadas: RTX 4090 (227 tok/s), L40S (181 tok/s) y RTX A6000 (166 tok/s), todas con driver NVIDIA 580 o superior.
- Cabe en GPU de consumo: si, en RTX 4090; no hay datos para otras GPUs de consumo.
- Opciones de despliegue: exclusivamente el motor glyd (`glyd run Qwen/Qwen3.5-4B:linnet`, version 0.35.1 o superior). No compatible con vLLM, transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token entre 85 y 134 ms segun GPU; 166 a 227 tok/s de generacion.
- Sistema operativo: Linux unicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Velocidad (RTX 4090) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-swift (linnet) | 4,2B (2,9B en checkpoint) | 2,9 GB | 32k | 227 tok/s | Apache-2.0 | glyd |
| Qwen3.5-4B-kestrel | 4,2B | 3,4 GB | no disponible | 201 tok/s | Apache-2.0 | glyd |
| Qwen3.5-4B (bf16) | 4,2B | 8,4 GB | no disponible | no disponible | Apache-2.0 | transformers, vLLM |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor. No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion lossy: la divergencia KL de 0,0252 frente a bf16 implica degradacion medible en la distribucion de probabilidades del siguiente token, superior a la de la variante kestrel (0,00883).
- Dependencia total del motor glyd: no funciona en vLLM ni en transformers, lo que limita la portabilidad y obliga a instalar un runtime concreto.
- Requisitos estrictos de plataforma: solo Linux con GPU NVIDIA y driver 580 o superior.
- Solo texto: la capacidad de vision del modelo base no esta incluida.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para validar el impacto real de la cuantizacion en tareas especificas.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben evaluarse de forma independiente antes de usar el modelo en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el runtime deben verificarse por separado en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/Qwen3.5-4B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante kestrel: https://huggingface.co/glyd/Qwen3.5-4B-kestrel
- Motor glyd: https://github.com/surya-koritala/Glyd
- Instalador de glyd: https://getglyd.com/install.sh
