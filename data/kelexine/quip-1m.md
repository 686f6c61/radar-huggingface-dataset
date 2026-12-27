# kelexine/quip-1m

## Resumen

Quip-1M es un modelo de lenguaje de 1.008.116 parametros (1,008M) desarrollado por Franklin Kelechi (usuario de Hugging Face kelexine), disenado especificamente para ejecucion en dispositivos de borde (edge/on-device). Su proposito principal es emitir llamadas a herramientas deterministas (calculadora, hora y temporizadores) y responder en ingles de forma concisa y con un tono sarcastico caracteristico, todo ello con un peso empaquetado de apenas 571 KiB en cuantizacion MXFP4 nativa.

El modelo emplea una arquitectura hibrida de transformer con bucles (4 capas KDA DeltaNet y 2 capas GQA, repetidas 2 veces para un total de 12 capas efectivas), atencion de profundidad AttnRes, mezcla residual mHC y embeddings factorizados atados. Se entrena desde cero con cuantizacion consciente del entrenamiento (QAT) en formato W4A8 MXFP4, lo que le permite ejecutarse sin frameworks de machine learning en motores nativos escritos en Rust y C11 a mas de 1.000 tokens por segundo en una CPU de portatil.

Es relevante porque demuestra que es viable entrenar y desplegar un modelo funcional de llamadas a herramientas en un espacio de menos de 600 KiB, con un contexto de 256 tokens y licencia dual MIT/Apache-2.0, lo que lo convierte en una alternativa interesante para escenarios de edge computing con restricciones severas de memoria y sin dependencias de runtime. El modelo se encuentra en desarrollo activo, por lo que sus pesos y resultados pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bucles: 4 capas KDA DeltaNet + 2 capas GQA, 2 loops (12 capas efectivas), atencion de profundidad AttnRes, mezcla residual mHC, embeddings factorizados atados |
| Parametros totales | 1.008.116 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | MXFP4 nativo (E2M1 + E8M0, bloque de 32) con activaciones INT8 por token (W4A8 QAT); adaptadores y normas en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Dual: MIT para codigo, motores y pesos originales; Apache-2.0 para componentes derivados de USTM-1 |
| Formato de pesos | `.qbin` (binario empaquetado auto-contenido, 571 KiB), checkpoints PyTorch `.pt` (sft/best.pt y pretrain/best.pt, 8,4 MiB cada uno), `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento

Quip-1M parte de la arquitectura USTM-1 (Apache-2.0) y la escala a un modelo de 1M de parametros con 6 capas unicas (4 capas KDA DeltaNet y 2 capas Gated GQA) que se ejecutan en 2 bucles, dando lugar a 12 capas efectivas. Emplea atencion de profundidad AttnRes, mezcla residual doubly-stochastic mHC y embeddings factorizados atados. La dimension de embedding es 64, la dimension del modelo es 128 y la de la capa feed-forward es 256. El vocabulario consta de 1.536 tokens BPE a nivel de byte, con 7 tokens especiales de protocolo. La cabeza de atencion tiene dimension 32, con 4 cabezas de consulta y 2 de clave-valor.

El entrenamiento se realizo desde cero con cuantizacion consciente del entrenamiento (QAT) en W4A8 MXFP4, usando el dataset allenai/soda como fuente de datos. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El modelo tiene una fase de preentrenamiento y otra de ajuste supervisado (SFT), con checkpoints separados para cada una. La innovacion tecnica mas destacable es la cuantizacion nativa MXFP4 con bloques de 32 y activaciones INT8, que permite empaquetar pesos y tokenizador en un unico archivo `.qbin` de 571 KiB ejecutable por motores nativos en Rust y C11 sin dependencias de frameworks de ML. Ambos motores incluyen kernels AVX2+FMA para x86_64, NEON para AArch64 y un fallback escalar portable, y producen salidas identicas byte a byte.

## Capacidades

- Generacion de texto en ingles con tono conciso y sarcastico.
- Llamadas a herramientas deterministas: calculadora (`calc`), hora (`time`) y temporizadores (`timer`).
- Aritmetica infija con precedencia y parentesis (parcialmente soportada, en mejora).
- Aritmetica con verbos prefijo (`add`, `subtract`, `multiply`, `divide`), parcialmente soportada.
- Temporizadores en segundos, minutos y horas (horas y lenguaje natural en desarrollo).
- Razonamiento de un solo turno con protocolo de tokens especiales para llamadas a herramientas.
- Capacidad de abstencion (el modelo puede declinar responder cuando corresponde).
- Multilingue: solo ingles.
- Sin soporte de vision, audio ni agentes multi-paso; el contexto de 256 tokens limita la interaccion a conversaciones muy cortas.

## Casos de uso

- Asistente de calculadora en dispositivos empotrados: el modelo emite llamadas `calc` con sintaxis exacta para operaciones aritmeticas basicas, util en relojes inteligentes o dispositivos IoT sin conexion.
- Gestion de temporizadores en electrodomesticos conectados: puede interpretar peticiones como "5 minutes" o "30 seconds" y emitir la llamada `timer` correspondiente en un entorno con RAM limitada.
- Consulta de hora local en asistentes de voz de bajo consumo: responde a "what time is it?" con una llamada `time` determinista, sin necesidad de un framework de ML.
- Prototipado de motores de inferencia en Rust o C11: sirve como banco de pruebas reproducible para validar kernels AVX2/NEON y comparar rendimiento entre implementaciones.
- Educacion en cuantizacion QAT: el modelo y sus checkpoints permiten estudiar el flujo completo de entrenamiento con cuantizacion MXFP4 en un tamano manejable.
- Enrutamiento conversacional ligero en agentes de borde: puede clasificar peticiones y decidir que herramienta invocar en un primer turno, aunque con las limitaciones de contexto de 256 tokens.
- Investigacion en arquitecturas hibridas DeltaNet/GQA: el modelo escala USTM-1 a un caso practico con metricas de rendimiento en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| Tool Calling & Conversational Routing (Quip-1M Greedy Eval Suite, 22 prompts) | Exact Match completo | 63,6% (14/22) |
| Core Infix Calc, Time, s/m Timers & Abstention (10 prompts) | Exact Match | 100% (10/10) |

Desglose por categoria de la evaluacion greedy (temp = 0,0) sobre `quip-1m.qbin`:

| Categoria | Exact Match | Notas |
|---|---|---|
| Aritmetica infija y division por cero (5 prompts) | 5/5 | 100% sintaxis y resultado exactos |
| Reloj (1 prompt) | 1/1 | 100% exacto |
| Temporizadores en segundos y minutos (2 prompts) | 2/2 | 100% exactos |
| Aritmetica con verbos prefijo (4 prompts) | 1/4 | Actualizacion SFT en curso |
| Precedencia multi-operacion y parentesis (2 prompts) | 0/2 | Actualizacion SFT en curso |
| Temporizadores en horas y lenguaje natural | En desarrollo | No disponible |

Rendimiento de inferencia nativa en CPU (medido en un Intel Core i5-8365U a 1,60 GHz, Linux x86_64 con AVX2+FMA, `-b 150 -n 32`, 5.700 pasos forward):

| Motor | Prefill | Decode medio (TPOT) | p50 / p95 / max | TTFT medio | RAM de estado | Peak RSS | Ciclos | Instrucciones | Fallos de rama |
|---|---|---|---|---|---|---|---|---|---|
| Rust AVX2+FMA | 1.048 tk/s | 1.045 tk/s (0,96 ms/tok) | 1.053 / 2.078 / 2.559 | 11,47 ms | 658,0 KiB | 4.616 KiB | 4,661 B | 9,655 B | 0,28% |
| C11 AVX2 | 834 tk/s | 834 tk/s (1,20 ms/tok) | 851 / 1.385 / 1.489 | 14,40 ms | 658,0 KiB | 3.860 KiB | 7,015 B | 15,635 B | 0,28% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MiB. El modelo empaquetado ocupa 571,3 KiB y el estado KV + recurrente ocupa 658,0 KiB con `max_seq_len = 256`; el pico de RSS medido es de 3.860 KiB (C11) y 4.616 KiB (Rust).
- GPU recomendadas: no requiere GPU. Esta disenado para CPU; no se han publicado datos de rendimiento en GPU.
- Cabe en cualquier CPU consumer, incluida una Intel Core i5-8365U de 2019; tambien en ARM64 con NEON (Android) y mediante fallback escalar en cualquier arquitectura.
- Opciones de despliegue: motores nativos propios en Rust (`rust_engine`) y C11 (`c_engine`) que ejecutan el archivo `.qbin` sin dependencias de frameworks de ML. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.045 tokens/s en decode y 1.048 tokens/s en prefill con Rust AVX2+FMA; 834 tokens/s en ambos con C11 AVX2; TTFT de 11,47 ms (Rust) y 14,40 ms (C11).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de tamano y proposito equivalentes en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quip-1M | 1.008.116 | 256 tokens | MIT + Apache-2.0 | Hugging Face (kelexine/quip-1m) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo en desarrollo activo: los pesos (`quip-1m.qbin`, `sft/best.pt`, `pretrain/best.pt`), el tokenizador y los numeros de benchmark pueden sobrescribirse; se recomienda fijar una revision concreta para descargas reproducibles.
- Contexto muy limitado (256 tokens), lo que restringe conversaciones multi-turno y prompts largos.
- Solo soporta ingles.
- Rendimiento incompleto en aritmetica con verbos prefijo (1/4) y en precedencia con parentesis (0/2); los temporizadores en horas y en lenguaje natural estan en desarrollo.
- Riesgo de alucinacion en un modelo de 1M de parametros con vocabulario de 1.536 tokens: la generacion fuera del dominio de las tres herramientas soportadas sera poco fiable.
- Licencia dual: MIT para codigo, motores y pesos originales; Apache-2.0 para componentes derivados de USTM-1. Es necesario revisar ambos archivos de licencia antes de uso comercial.
- Sin resultados de benchmarks verificados de forma independiente; las metricas son declaradas por el autor.
- No se especifican datos sobre sesgos, composicion del dataset de entrenamiento ni numero de tokens de entrenamiento.
- El archivo de checkpoint SFT incluye estado de optimizador y escalador, lo que infla su tamano a 8,4 MiB frente a los 571 KiB del `.qbin` empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/kelexine/quip-1m
- Repositorio del autor: https://github.com/kelexine
- Arquitectura base USTM-1: https://github.com/Mingaycat/USTM-1
- Licencia MIT: https://huggingface.co/kelexine/quip-1m/blob/main/LICENSE-MIT
- Dataset allenai/soda: https://huggingface.co/datasets/allenai/soda
