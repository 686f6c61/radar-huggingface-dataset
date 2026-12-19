# nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ

## Resumen

Muse Glimmer 1.5 30B DFlash2 W4A16-HGPTQ es una cuantizacion de un modelo borrador (drafter) para decodificacion especulativa, derivado del asistente BF16 de meta-models/Muse-Glimmer-1.5-30B-assistant. Lo publica el usuario nchapman en Hugging Face bajo licencia Apache 2.0. No es un modelo de chat autonomo: su funcion es proponer tokens candidatos que un modelo objetivo (target) verifica, acelerando la generacion sin cambiar la distribucion de salida del target.

Tecnicamente se trata de un modelo de arquitectura Qwen3 (etiqueta `qwen3` en el repo) adaptado al esquema DFlash2 de decodificacion especulativa, cuantizado con `compressed-tensors` en formato W4A16-HGPTQ. Comparte la tabla de embeddings y la cabeza de salida con el target cuantizado `nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ`, por lo que no puede ejecutarse de forma aislada. El repositorio ocupa 1,7 GB, coherente con un drafter pequeno cuantizado a 4 bits.

Su relevancia es practica: permite reducir el coste de inferencia de un modelo de 30B mediante decodificacion especulativa, siempre que el runtime soporte DFlash2 (incluido su selector de candidatos) y las transformaciones de cuantizacion. La informacion publicada se centra en la fidelidad del drafter frente a su version BF16, no en tasas de aceptacion reales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con cabecera de drafter DFlash2 (selector de candidatos) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no debe inferirse del tamano de 1,7 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16-HGPTQ: 45 capas W4 con grupos g64 y transformadas de entrada H64 en linea; proyeccion de features en W8 g64 sin rotar; selector de candidatos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa construido sobre una arquitectura Qwen3, adaptada al esquema DFlash2. Incluye un selector de candidatos que se mantiene en BF16, mientras que el cuerpo principal se cuantiza a 4 bits (W4A16) en 45 capas con grupos de 64 y transformadas de entrada H64 en linea; la proyeccion de features usa W8 con grupos g64 sin rotacion. Comparte embeddings y cabeza de salida con el target cuantizado, lo que reduce el coste de memoria del par drafter-target.

La cuantizacion se realizo a partir del asistente BF16 de Meta (revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`), usando estados ocultos del target en la revision `3b3220b718b990b58b7389cfe4939b12e4b71f03`. El proceso de calibracion empleo 127 secuencias retenidas con limite de 1.024 tokens, 2.032 anclas y una epoca de ajuste KL sobre normas y convoluciones. No se detallan datos de preentrenamiento, numero de tokens ni si hubo RLHF o DPO, porque el modelo hereda el entrenamiento del asistente original.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa junto a un target compatible.
- Seleccion de candidatos mediante el selector DFlash2 incluido en el modelo.
- Reutilizacion de la tabla de embeddings y la cabeza de salida del target cuantizado.
- No es un modelo de chat autonomo: no genera respuestas finales por si mismo.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia de un modelo de 30B: emparejado con `Muse-Glimmer-1.5-30B-W4A16-HGPTQ` como target, el drafter propone tokens candidatos que el target verifica, reduciendo el numero de pasos de decodificacion.
- Despliegue de bajo coste en produccion: al ocupar 1,7 GB en disco y compartir embeddings con el target, el par completo puede servirse en GPUs con menos memoria que un 30B en BF16.
- Servicios de generacion de texto con latencia estricta: la decodificacion especulativa es especialmente util cuando el target es grande y la latencia por token domina el SLA.
- Evaluacion de pipelines de cuantizacion: sirve como caso de estudio de cuantizacion W4A16-HGPTQ con transformadas H64 y calibracion KL sobre un drafter.
- Investigacion en decodificacion especulativa: permite medir fidelidad drafter-BF16 frente a drafter-cuantizado con el recibo de prueba incluido (32 muestras probe-v4, 480 posiciones de borrador).
- Integracion en runtimes compatibles con DFlash2: cualquier motor que implemente el selector de candidatos y las transformadas de cuantizacion puede cargar el modelo para servir el par drafter-target.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad del drafter cuantizado frente al drafter BF16:

| Metrica | Valor |
|---|---|
| Muestras probe-v4 | 32 muestras (480 posiciones de borrador) |
| Acuerdo top-1 con el asistente BF16 | 93,75 % |
| Acuerdo en posiciones del selector greedy | 84,58 % |
| KL media de logits | 0,069229 |
| Coseno medio de estados ocultos | 0,990710 |

Estas cifras comparan drafter contra drafter; no son tasas de aceptacion especulativa ni miden throughput. La model card indica explicitamente que el servicio emparejado, la aceptacion y el throughput no han sido verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repo pesa 1,7 GB y el modelo comparte embeddings y cabeza con el target, pero el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del target con el que se empareje y del runtime.
- Opciones de despliegue: requiere un runtime que soporte Muse DFlash2, incluido el selector de candidatos y las transformadas de cuantizacion (compressed-tensors). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han verificado tasas de aceptacion ni rendimiento emparejado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (drafter de decodificacion especulativa cuantizado para un target de 30B).

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target compatible no puede generar respuestas; la model card lo describe explicitamente como un drafter especulativo.
- Dependencia de revisiones concretas del target: la cuantizacion se calibro con estados ocultos de una revision especifica (`3b3220b7...`); usar otra revision puede degradar la fidelidad.
- Compatibilidad de runtime restringida: exige soporte de DFlash2, selector de candidatos y transformadas de cuantizacion; no se ha verificado en motores de inferencia habituales.
- Metricas de rendimiento ausentes: no hay tasas de aceptacion, throughput ni latencia verificadas; las cifras publicadas son solo de fidelidad drafter-BF16.
- Riesgo de alucinacion: no aplica de forma directa porque el target verifica los tokens, pero una baja fidelidad del drafter reduce la tasa de aceptacion y el beneficio de velocidad.
- Sesgos e idiomas: no disponible; no se documentan sesgos ni cobertura linguistica.
- Licencia: Apache 2.0, con una politica de uso adicional (USAGE_POLICY.md) referenciada en la model card que conviene revisar antes de uso comercial.
- Recuento de parametros sin verificar: no debe usarse el tamano del repo para estimar VRAM ni capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ
- Target cuantizado: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Recibo de prueba (probe receipt): dflash2_probe_receipt.json (en el repositorio del modelo)
- Licencia y politica de uso: LICENSE y USAGE_POLICY.md (en el repositorio del modelo)
