# FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF

## Resumen

Inkling 2 Mini Vortiax Flow GGUF es un empaquetado del modelo Inkling 2 Mini de Thinking Machines (26B de parametros totales, arquitectura MoE) cuantizado en UD-Q2_K_XL por Unsloth y reempaquetado por FJ-Martinez para el motor Vortiax Flow, un fork de llama.cpp que permite transmitir los expertos MoE desde el SSD del dispositivo. El objetivo es ejecutar un modelo de 26B en un iPhone de forma completamente offline, a unos 19-20 tokens por segundo, aunque el modelo no quepa en la memoria del telefono.

La innovacion principal reside en el reordenamiento de los tensores (residentes primero, expertos enrutados al final), una cabeza de salida podada que elimina 123.462 tokens de escritura latina (de 200.058 totales), y un predictor de expertos aprendido de 14 MB que anticipa que expertos usara la siguiente capa para precargarlos desde el SSD. Los pesos mantienen los mismos valores que el archivo de Unsloth: no se ha recuantizado nada.

Es relevante porque demuestra que es viable ejecutar modelos MoE de gran tamano en hardware movil de gama alta con memoria limitada (12 GB en el iPhone 18 Pro Max), usando streaming de expertos desde almacenamiento. El modelo base soporta ingles y espanol, y la licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (capas centrales 6-17 aplicadas 3 veces) |
| Parametros totales | 26.369.574.096 (26,2B segun model card) |
| Parametros activos | 3,4B por token (5,4B efectivos con el bucle de capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q2_K_XL (Unsloth Dynamic, sin recuantizar) |
| Idiomas soportados | Ingles, espanol (la cabeza podada cubre escritura latina: en, es, fr, de, pt, it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (9,25 GB, 9.246.769.152 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con arquitectura Mixture of Experts (MoE) de 26,2B parametros totales y 3,4B activos por token. Una particularidad estructural es el bucle de capas: las capas centrales (6-17) se aplican tres veces por token, resultando en 48 aplicaciones de capa sobre 24 capas fisicas, lo que eleva los parametros efectivos por token a 5,4B. Los pesos del router y del control del bucle estan almacenados en bf16 con valores identicos al checkpoint original.

El reempaquetado para Vortiax Flow introduce tres modificaciones sobre el GGUF de Unsloth: (1) reordenamiento de tensores con los residentes primero y los expertos enrutados al final, permitiendo mapear ~1 GB de pesos residentes y leer solo los expertos necesarios desde el SSD; (2) una cabeza de salida podada (`output.kept`) que retiene los 123.462 tokens de escritura latina de los 200.058 totales, ahorrando ~100 MB de memoria (la cabeza completa sigue en el archivo y se activa con `LLAMA_VOCAB_FULL_HEAD=1`); y (3) un predictor de expertos aprendido (`vx.pred.n1`, 14 MB) entrenado sobre 164 conversaciones (100 de texto, 64 de codigo; ingles y espanol) trazadas sobre este modelo, con una tasa de acierto top-8 del 72,6 % en conversaciones de validacion, frente al 58,6 % de reutilizar el router.

El predictor se almacena como bytes crudos en un tensor `I8` y solo lo lee Vortiax Flow. Los archivos del predictor tambien se publican por separado: `inkling2-mini_n1.vpr` (formato VPR2, q8_0, 14,7 MB) y `inkling2-mini_n1.bf16.safetensors` (BF16, 27,7 MB). El archivo VPR2 tiene cabecera `"VPR2"` con tres int32 (n_slots = 48, D = 2304, E = 128) y matrices `[E, D]` en bloques q8_0 por slot de destino. El orden de ejecucion es: slots 0-17, luego 24-47, luego 18-23. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Razonamiento multi-turno con contexto conversacional.
- Generacion de codigo (el predictor fue entrenado con conversaciones de codigo, lo que sugiere soporte para este dominio).
- Ejecucion offline completa en dispositivo movil, sin conexion a red.
- Salida determinista y verificada: las optimizaciones del motor producen el mismo texto token a token que la ruta de streaming simple.
- Escritura limitada a alfabeto latino con la cabeza podada (en, es, fr, de, pt, it); no puede escribir chino, japones ni cirilico salvo que se active la cabeza completa.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente personal privado en iPhone: el modelo se ejecuta completamente offline en el dispositivo, sin enviar datos a servidores, adecuado para un asistente tipo Zion que procesa conversaciones sensibles en local.
- Generacion de texto en entornos sin conectividad: aplicaciones de campo, viajes o zonas sin cobertura donde se necesita un modelo de lenguaje de calidad sin depender de la nube.
- Prototipado de aplicaciones moviles con IA: desarrolladores que quieran integrar un modelo de 26B en una app iOS sin infraestructura de servidor, usando el motor Vortiax Flow y el GGUF empaquetado.
- Procesamiento de documentos en espanol e ingles: la cabeza podada cubre ambos idiomas y el modelo puede resumir, reescribir o extraer informacion de textos tecnicos (la evaluacion de calidad se hizo con ~15.000 tokens de texto tecnico en espanol).
- Investigacion sobre streaming de expertos MoE: el predictor publicado por separado permite estudiar, reutilizar o reentrenar el mecanismo de precarga de expertos sin parsear el GGUF.
- Asistencia de codigo en local: el predictor fue entrenado con 64 conversaciones de codigo, lo que indica que el modelo se uso para generacion de codigo en el dispositivo; util para autocompletado o explicacion de fragmentos sin conexion.
- Demostracion de viabilidad de modelos grandes en hardware movil: sirve como referencia para evaluar latencias (19,1 tok/s con prompt de 82 tokens, 17,7 tok/s con 2.318 tokens) y requisitos de memoria (~1 GB residente + ~4 GB de cache de expertos + ~7,9 GB en SSD).

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10 con ajustes por defecto del motor, decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 82 tokens | 47 tok/s | 1,8 s | 19,1 tok/s |
| 762 tokens | 107 tok/s | 7,1 s | 17,8 tok/s |
| 2.318 tokens | 124 tok/s | 18,8 s | 17,7 tok/s |

Mejor generacion con prompt corto y telefono frio: 19,9 tok/s. El prefill se procesa en lotes; cada lote lee del SSD los expertos que toca, por lo que prompts mas largos son mas rapidos por token.

Calidad medida con `llama-perplexity --kl-divergence` contra UD-Q8_K_XL de Unsloth (2026-12-02, ~15.000 tokens de texto tecnico en espanol):

| Modelo | Tamano | KLD media | KLD mediana | KLD p99 | Mismo top token que Q8 | PPL / PPL(Q8) |
|---|---|---|---|---|---|---|
| UD-Q2_K_XL (este archivo) | 9,14 GB | 0,093 | 0,054 | 0,655 | 86,4 % | 1,069 |
| Ora 2.6 bpw (comparacion) | 8,45 GB | 0,139 | 0,084 | 0,939 | 82,9 % | 1,086 |

La referencia es Q8_K_XL, no BF16 original, y el texto es solo en espanol. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~1 GB de pesos residentes + ~4 GB de cache de expertos en memoria del dispositivo; ~7,9 GB de expertos permanecen en SSD y se leen bajo demanda.
- GPU recomendadas: el caso documentado es iPhone 18 Pro Max (A20 Pro, 12 GB). No se dispone de datos para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: no hay datos especificos; el modelo esta disenado para hardware movil con streaming desde SSD, no para GPU de escritorio convencional.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). El GGUF base de Unsloth es compatible con llama.cpp, pero las optimizaciones (predictor, cabeza podada, reordenamiento) solo las lee Vortiax Flow.
- Latencia y throughput: prefill de 47-124 tok/s segun longitud del prompt; generacion de 17,7-19,9 tok/s; time to first token de 1,8 s (82 tokens) a 18,8 s (2.318 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Vortiax Flow GGUF (este) | 26,2B totales / 3,4B activos | no disponible | 19,1 tok/s en iPhone; KLD 0,093 vs Q8 | Apache 2.0 | Hugging Face |
| Unsloth Inkling-2-Mini-GGUF (UD-Q2_K_XL) | 26,2B totales / 3,4B activos | no disponible | Mismos pesos; sin predictor ni cabeza podada | Apache 2.0 | Hugging Face |
| Ora 2.6 bpw | no disponible | no disponible | KLD 0,139 vs Q8; 82,9 % mismo top token | no disponible | no disponible |

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoria. La comparacion disponible se limita a metricas de cuantizacion (KLD, PPL) y rendimiento en dispositivo.

## Limitaciones y advertencias

- La cabeza de salida podada impide escribir chino, japones, cirilico y otros alfabetos no latinos; para recuperarlos hay que activar `LLAMA_VOCAB_FULL_HEAD=1`, lo que consume ~100 MB adicionales.
- La evaluacion de calidad (KLD, PPL) se hizo unicamente con ~15.000 tokens de texto tecnico en espanol; no hay datos para otros idiomas ni dominios.
- El predictor de expertos tiene una tasa de acierto top-8 del 72,6 %; cuando falla, la lectura desde SSD penaliza la latencia.
- El modelo esta disenado para Vortiax Flow; otras herramientas (llama.cpp estandar, vLLM, Ollama, TGI) no aprovecharan el predictor ni el reordenamiento, y el comportamiento con la cabeza podada puede variar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Thinking Machines Inkling 2 Mini) y el GGUF de Unsloth deben verificarse por separado.
- El rendimiento medido corresponde a un iPhone 18 Pro Max con 12 GB; en dispositivos con menos memoria el cache de expertos podria ser insuficiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
