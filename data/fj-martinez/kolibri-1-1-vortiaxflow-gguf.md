# FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF

## Resumen

Kolibri 1.1 (rebautizado como Bienenelfe 1.1) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Aleph Alpha, con 75.100 millones de parametros totales y aproximadamente 3.500 millones activos por token. Esta ficha concreta, publicada por FJ-Martinez, no es una re-cuantizacion nueva: es el GGUF IQ2_XXS GSQ-RCO de 2,00 bits por peso de Aleph Alpha, reempaquetado para Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. El objetivo es ejecutar un modelo de 75B en un iPhone de forma totalmente offline, algo imposible con el enfoque convencional porque el modelo triplica la memoria que iOS concede a una aplicacion.

La innovacion principal es un predictor de expertos aprendido (`vx.pred.n1`, 88 MB) incrustado en el propio GGUF. Se trata de un modelo ridge por capa que adivina que expertos usara la siguiente capa para poder leerlos del SSD antes de que la GPU los solicite. Alcanza una tasa de acierto top-6 del 85,2 % de media, frente al 72,2 % de reutilizar el router, y en el iPhone mejora la generacion un 2 % y reduce las lecturas de SSD un 12 %.

El modelo es relevante porque demuestra que el streaming de expertos desde almacenamiento secundario permite llevar modelos de clase 75B a hardware movil con latencias utilizables: 32 tokens por segundo en un iPhone 18 Pro Max, con 1,9 GB de pesos residentes y una cache de 4,7 GB de expertos, manteniendo unos 12 GB de expertos en el SSD. La contrapartida es que requiere el motor Vortiax Flow, aun no publicado, y no funciona con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (50 capas: 0-1 densas, 2-49 MoE) |
| Parametros totales | 75.205.071.320 (75,1B) |
| Parametros activos | ~3,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS GSQ-RCO, 2,00 bpw (unica incluida) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,94 GB, 18.939.871.232 bytes) |
| Expertos | 384 por capa, 6 activos mas 1 compartido |
| SHA-256 | `a94c40cd0c8aeda8c7d5192bbbb7a1f28fa213b6ecea5ca4144874d15fcec546` |
| Motor de inferencia | Vortiax Flow (fork de llama.cpp con streaming de expertos por SSD) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 50 capas, con las dos primeras densas y las 48 restantes de mezcla de expertos. Cada capa MoE contiene 384 expertos, de los cuales se activan 6 mas uno compartido por token, lo que da los aproximadamente 3,5B de parametros activos sobre un total de 75,1B. Los pesos del router son F32 en el original, pero se almacenan como bf16 en este reempaquetado por ser exactamente representables en ese formato, sin perdida de valores.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La aportacion tecnica de este repositorio es el predictor de expertos: una matriz ridge por capa, entrenada sobre 100 conversaciones de chat trazadas sobre el propio modelo con su plantilla de chat y muestreo de chat. Cada matriz es el router de destino mas una correccion ridge ajustada a los logits reales del router (sin sesgo), con lambda elegido por capa sobre conversaciones de validacion. El predictor se almacena en f16 (92,4 MB) y el motor lo convierte a q8_0 al cargarlo. Se aplica tomando la entrada FFN de la capa anterior, normalizando con RMSNorm y la norma FFN de la capa destino, multiplicando por la matriz del router, sumando el sesgo del router y tomando los 6 expertos con mayor logit para precargarlos.

## Capacidades

- Generacion de texto conversacional, con etiqueta de pipeline `text-generation` y tag `conversational`.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no documentadas de forma especifica en esta ficha.
- Soporte multilingue limitado a aleman e ingles.
- Ejecucion en dispositivo (on-device) totalmente offline en iOS, sin conexion de red.
- Streaming de expertos desde SSD con precarga predictiva, lo que permite ejecutar el modelo en memoria muy restringida.
- Salida determinista respecto al camino de streaming plano: las optimizaciones del motor producen el mismo texto token a token.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales offline en iPhone: el modelo gestiona conversaciones multi-turno sin conexion, con 32 tok/s de generacion y 0,6 s hasta el primer token en prompts cortos, adecuado para apps de asistencia personal que deben funcionar sin red.
- Procesamiento de documentos largos en movil: con 2.702 tokens de prompt procesados a 251 tok/s de prefill y 10,8 s hasta el primer token, sirve para resumir o responder preguntas sobre textos extensos directamente en el dispositivo.
- Privacidad por diseno: al ejecutarse integramente en el telefono, los datos del usuario no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con requisitos estrictos de confidencialidad.
- Prototipado de inferencia MoE en hardware movil: util para investigadores que quieran medir el rendimiento real del streaming de expertos desde SSD antes de que se publique el motor Vortiax Flow.
- Aplicaciones en aleman e ingles: atencion al cliente o herramientas de productividad para usuarios de esos dos idiomas, aprovechando el soporte nativo del modelo base.
- Demostraciones de investigacion sobre prediccion de expertos: el predictor se publica por separado en `predictors/` (`.vpr` y safetensors f16), lo que permite reutilizarlo o estudiarlo en otros experimentos de streaming.
- Evaluacion de cuantizaciones de 2 bits: sirve como referencia practica del equilibrio calidad-velocidad de IQ2_XXS en un modelo de 75B ejecutado en movil.

## Benchmarks y rendimiento

Rendimiento medido en un iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10, decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 56 tokens | 93 tok/s | 0,6 s | 32,0 tok/s |
| 860 tokens | 251 tok/s | 3,4 s | 30,1 tok/s |
| 2.702 tokens | 251 tok/s | 10,8 s | 29,7 tok/s |

Predictor de expertos:

| Metrica | Predictor | Reutilizar router |
|---|---|---|
| Acierto top-6 medio | 85,2 % | 72,2 % |
| Acierto capa densa a primera MoE | 80,6 % | 53,8 % |
| Mejora de generacion en iPhone | ~2 % | — |
| Reduccion de lecturas de SSD | 12 % | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: en iPhone 18 Pro Max (12 GB), ~1,9 GB de pesos residentes y ~4,7 GB de cache de expertos; el resto (~12 GB de los ~17 GB) permanece en el SSD y se lee bajo demanda.
- Almacenamiento: el archivo GGUF ocupa 18,94 GB, por lo que se necesita espacio libre en el SSD del dispositivo.
- GPU recomendadas: el caso objetivo es el hardware movil Apple (A20 Pro). Para escritorio o servidor no se recomienda este archivo: el autor indica usar el GGUF original de Aleph Alpha.
- Cabe en GPU de consumo: no disponible para este reempaquetado; no hay datos de ejecucion en RTX 4090, A100 o H100.
- Opciones de despliegue: exclusivamente Vortiax Flow (fork de llama.cpp con streaming de expertos por SSD), que detecta los tensores `vx.pred.*` y los usa automaticamente. llama.cpp estandar no lo soporta porque los tensores del predictor no forman parte de la arquitectura.
- Latencia y throughput: 32,0 tok/s con prompt de 56 tokens, 30,1 tok/s con 860 tokens y 29,7 tok/s con 2.702 tokens; prefill de 93 a 251 tok/s segun longitud. La velocidad varia con la longitud del prompt, el muestreo y la temperatura del telefono; conversaciones largas seguidas van mas lentas que en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri 1.1 Vortiax Flow GGUF (esta ficha) | 75,1B totales / ~3,5B activos | no disponible | IQ2_XXS GSQ-RCO 2,00 bpw | Apache 2.0 | Requiere Vortiax Flow (no publicado) |
| Aleph Alpha Bienenelfe-1.1-GGUF (original) | 75,1B totales / ~3,5B activos | no disponible | IQ2_XXS GSQ-RCO 2,00 bpw | Apache 2.0 | llama.cpp estandar, escritorio/servidor |
| Aleph Alpha Bienenelfe-1.1 (pesos completos) | 75,1B totales / ~3,5B activos | no disponible | safetensors | Apache 2.0 | Requiere hardware de servidor |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits pierde calidad respecto al modelo en precision completa; IQ2_XXS es agresiva y puede degradar la coherencia en tareas complejas.
- Solo soporta aleman e ingles; no hay soporte documentado de castellano.
- Requiere el motor Vortiax Flow, que aun no se ha publicado; sin el, el archivo no es utilizable.
- No es compatible con llama.cpp estandar: los tensores del predictor no forman parte de la arquitectura.
- El rendimiento depende de la longitud del prompt, los ajustes de muestreo y la temperatura del dispositivo; sesiones largas degradan la velocidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion de 2 bits; no se documentan evaluaciones de fidelidad.
- No se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial; el predictor en `predictors/` se publica bajo la misma licencia.
- La longitud de contexto no esta especificada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- GGUF original de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
