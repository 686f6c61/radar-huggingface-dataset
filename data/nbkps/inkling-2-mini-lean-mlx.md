# nbKPS/Inkling-2-Mini-Lean-MLX

## Resumen

Inkling-2-Mini-Lean-MLX es una derivada cuantizada y ligeramente ajustada del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por el usuario nbKPS (Kith Precision Services). Se distribuye en formato MLX safetensors con cuantizacion affine de precision mixta (4,093 bits por peso) para ejecutarse integramente en Apple Silicon con 24 GB o mas de memoria unificada. La arquitectura es un transformer de mezcla de expertos (MoE) con 24 capas fisicas, 128 expertos por capa y 8 activos por token, donde las capas 6-17 se repiten tres veces (48 visitas totales).

El modelo conserva todos los expertos del original sin podar ninguno y elimina la torre de vision, quedando como modelo solo de texto. Se le aplico un LoRA de rango 8 sobre la proyeccion de salida de atencion de las capas 20-23, entrenado con 73 prompts y las propias respuestas del modelo base, y se fusiono a precision completa antes de la cuantizacion. Es relevante porque permite ejecutar un MoE de gran contexto (entrenado hasta 1M de tokens) en equipos de consumo Apple con un impacto minimo en perplejidad (5,165 frente a 5,168 en 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas recurrentes (inkling2_loop): 24 capas fisicas, capas 6-17 repetidas 3 veces (48 visitas), 128 expertos por capa, 8 activos por token |
| Parametros totales | no disponible (el recuento no esta verificado; el repo pesa 13,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (entrenado a 1M) |
| Tipos de cuantizacion | MLX affine, group_size=64: expertos enrutados en 3 y 4 bits; atencion, embeddings y head en 8 bits; proyecciones o_proj de capas 20-23 en float32; routers, gates, normas y convoluciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, layout nativo inkling2_loop) |

Datos adicionales: vocabulario de 201.024 tokens almacenados (200.058 sin relleno); tamano total de 13.336.803.879 bytes (12,42 GiB de payload tensorial); 4,093 bits por peso.

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas fisicas y un mecanismo de bucle en el que las capas 6-17 se ejecutan tres veces, sumando 48 visitas efectivas. Cada capa contiene 128 expertos con 8 activos por token y una proyeccion down de anchura exacta 1152 (divisible por group_size=64, lo que evita relleno en la cuantizacion). La atencion incluye proyecciones q, k, v, r, gate, sink y una convolucion corta dinamica global, ademas de residuales de atencion.

El ajuste se realizo con un LoRA de rango 8 sobre la proyeccion o_proj de las capas 20-23, entrenado con 73 prompts de codigo, ingenieria de software, uso agentico de herramientas, razonamiento y formato de respuesta, usando las respuestas correctas y completas generadas por el propio modelo base. El LoRA se fusiono a precision completa. La cuantizacion es de precision mixta: expertos de capas 0-5 en 3 bits (gate_up) y 4 bits (down), capas 6-19 en 3 bits ambos, capas 20-23 en 4 bits ambos; atencion, embeddings y head en 8 bits; y las o_proj ajustadas de capas 20-23 permanecen en float32. No se podo ningun experto.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Programacion y tareas de ingenieria de software (etiquetas coding en el modelo).
- Uso agentico y tool calling (soporte de llamadas a herramientas segun la model card y el runtime Annul).
- Razonamiento multi-paso y formato de respuesta estructurado.
- Contexto largo: entrenado hasta 1M de tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida (la torre de vision del original se elimino).
- Audio: no disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en Python y otros lenguajes dentro de un flujo de edicion en el terminal, ejecutandose integramente en memoria unificada de 24 GB sin depender de la nube.
- Agente de herramientas en produccion: gracias al soporte de tool calling y al runtime Annul con llamadas a herramientas restringidas, puede orquestar APIs y ejecutar tareas multi-paso (consultas, escritura de ficheros, ejecucion de comandos) con un throughput de 37 tokens/s en M5 Pro.
- Atencion al cliente multi-turno: su ventana de 1M tokens permite mantener historiales extensos de conversacion y documentos de referencia sin truncar, con reutilizacion de prefijo del 97,7% en turnos calientes.
- Analisis de repositorios y documentacion larga: con contexto de hasta 1M tokens puede resumir o responder preguntas sobre codebases y manuales extensos en una sola pasada.
- Prototipado offline en portatiles Apple: al caber en 24 GB de memoria unificada y ofrecer unos 40 tokens/s de decodificacion, es adecuado para entornos sin conectividad o con requisitos de privacidad.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de tests mediante su API de servidor MLX, con cuantizacion de 4 bits que reduce el coste de memoria.
- Razonamiento y respuesta estructurada: su ajuste especifico en formato de respuesta lo hace util para extraccion de datos y generacion de JSON en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Perplejidad (4 ventanas de 2048 tokens de texto general) | 5,165 (4 bits) frente a 5,168 (8 bits) |
| Memoria activa de pesos | ~12,42 GiB |
| Memoria pico en generacion de contexto corto | ~13,7 GiB |
| Decodificacion (mlx-lm en Apple Silicon) | ~40 tokens/s |
| Serving en M5 Pro con Annul | 2,03 s de arranque, 37,24 tokens/s en streaming, 15,0 GB de memoria pico, 97,7% de reutilizacion de prefijo multi-turno (6,36x de aceleracion en prefill) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~12,42 GiB de pesos activos y ~13,7 GiB de pico en generacion de contexto corto; se recomienda un Mac con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas; el runtime Annul reporta resultados en M5 Pro. No esta soportado en GPU NVIDIA o AMD en este formato MLX (existe una release GGUF separada para Catalyst-CUDA/AQL/Metal).
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 24 GB o mas; no en GPUs de consumo NVIDIA con menos de 16 GB.
- Opciones de despliegue: mlx-lm (requiere mlx >= 0.32.2 y el soporte inkling2_loop del PR #2086 de ml-explore/mlx-lm) y el runtime Annul (Apache-2.0) con su capa de serving MLX.
- Latencia y throughput: ~40 tokens/s de decodificacion en mlx-lm; 37,24 tokens/s en streaming con Annul en M5 Pro.
- Muestreo recomendado: temperature 0,85, top_p 1,0, top_k 0, min_p 0,05.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica comparacion documentada es con el propio modelo base y su version en 8 bits:

| Modelo | Bits por peso | Perplejidad (mismas ventanas) | Memoria de pesos | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Lean-MLX (esta ficha) | 4,093 | 5,165 | ~12,42 GiB | Apache-2.0 |
| Mismos pesos en 8 bits | 8 | 5,168 | no disponible | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Es un derivado independiente de Kith Precision Services, no hecho ni respaldado por Thinking Machines Lab.
- Solo texto: la torre de vision del modelo original no esta incluida.
- La cuantizacion de 3 bits en la mayoria de expertos puede degradar tareas sensibles a precision numerica aunque la perplejidad apenas cambie.
- El ajuste se hizo con solo 73 prompts y respuestas del propio modelo, por lo que puede heredar sesgos y errores del base y del conjunto de autoentrenamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue.
- Restriccion de uso: aunque la licencia es Apache-2.0, el modelo base remite a la Model Acceptable Use Policy de Thinking Machines Lab, que debe respetarse.
- Requiere versiones concretas de mlx y mlx-lm (PR #2086) para cargar el layout inkling2_loop; sin ellas el modelo no se ejecuta.
- El recuento de parametros no esta verificado; no debe inferirse el tamano a partir de el.
- El formato MLX limita el despliegue a Apple Silicon; para otras plataformas existe la release GGUF separada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release GGUF: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Capa MLX de Annul: https://github.com/Kith-Precision-Services/annul/tree/main/catalyst/mlx
- PR de mlx-lm con soporte inkling2_loop: https://github.com/ml-explore/mlx-lm/pull/2086
- Thinking Machines Lab: https://thinkingmachines.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai (enlace completo no disponible en la informacion proporcionada)
