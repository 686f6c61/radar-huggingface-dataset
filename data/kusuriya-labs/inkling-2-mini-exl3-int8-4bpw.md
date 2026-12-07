# kusuriya-labs/Inkling-2-Mini-EXL3-INT8-4bpw

## Resumen

Inkling-2-Mini-EXL3-INT8-4bpw es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, publicada por kusuriya-labs. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado a generacion de texto y conversacion, con 7.141.402.240 parametros totales segun los pesos safetensors. La cuantizacion reduce el modelo a 4.0 bits por peso (bpw) en las capas MoE, con el `lm_head` a 6 bpw, empleando el formato propietario EXL3-INT8 `mul24`.

La relevancia de esta ficha radica en que no es un modelo original, sino una version cuantizada pensada para ejecucion en hardware AMD ROCm (etiqueta `rocm`), con un ahorro de VRAM medido en una GPU R9700 de 18.14 a 14.14 GiB. El repositorio ocupa 16.0 GB e incluye 26 archivos safetensors con un total de 14.244.742.508 bytes antes de las optimizaciones adicionales de `embed` y `attn.gate_attn`.

Un punto critico es que el formato EXL3-INT8 `mul24` (multiplicador `0x00DCD12D`) es especifico del runtime Shelf de kusuriya-labs y no es compatible con Transformers, vLLM ni ExLlamaV3. Ademas, la cuantizacion excluye los pesos de vision y el archivo `mtp.safetensors`, por lo que el modelo resultante es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con loop expansion (24 capas fisicas, 48 logicas) |
| Parametros totales | 7.141.402.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (MoE), 6 bpw (`lm_head`), Int8W32 grupo 32 FP16 (`embed`, `attn.gate_attn`, `controllers`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (26 archivos) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas fisicas que, tras la expansion por bucle (loop expansion), se comportan como 48 capas logicas. La cuantizacion conserva esa estructura y aplica EXL3-INT8 `mul24` con codebook `mul1` (`0x00DCD12D`) sobre las capas MoE a 4.0 bpw, mientras que el `lm_head` se mantiene a 6 bpw. Los tensores `attn.wr_du` y `mlp.gate` se conservan en BF16 para preservar precision. El `embed`, `attn.gate_attn` y los `controllers` (`down`, `gain`, `forget`) se pre-cuantizan en formato `int8_w32_fp16_g32` con grupo de 32 y escalas FP16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La calibracion de la cuantizacion uso filas primarias de 128 con 256 columnas y filas extra de 0 con 1024 columnas; para la capa 22, experto 123 (sin muestras enrutadas) se aplico un fallback de Hessian con 2048 muestras para `w13` y `w2`. La validacion en R9700 reporto una divergencia KL de 0.0915 y una coincidencia top-1 del 94.23% sobre 260 posiciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible para esta cuantizacion.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Vision: no incluida; los pesos de vision fueron eliminados de la cuantizacion.
- MTP (multi-token prediction): no incluido; `mtp.safetensors` no forma parte del repositorio.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en hardware AMD ROCm: la cuantizacion esta etiquetada para ROCm y validada en una R9700, por lo que encaja en entornos con GPUs AMD donde se quiera reducir el consumo de VRAM de 18.14 a 14.14 GiB.
- Servicio de chat de texto en produccion: al ser un modelo conversacional de 7.1B parametros totales, puede atender conversaciones multi-turno en un runtime Shelf, siempre que el equipo acepte la dependencia del formato propietario.
- Prototipado de asistentes de texto: util para iterar rapidamente sobre aplicaciones de generacion de texto sin necesidad de infraestructura de gran escala.
- Investigacion sobre cuantizacion: sirve como referencia practica para estudiar el impacto de EXL3-INT8 4bpw con KL 0.0915 y top-1 del 94.23% frente al modelo base.
- Evaluacion de runtimes alternativos: permite comparar el rendimiento de Shelf frente a otras soluciones en cargas MoE cuantizadas.
- Entornos con restricciones de memoria: el ahorro de aproximadamente 4 GiB de VRAM frente al modelo sin cuantizar facilita ejecutar el modelo en GPUs con menos memoria.
- Fine-tuning ligero o adaptacion: al estar bajo Apache-2.0, puede servir de base para experimentos de adaptacion, aunque la compatibilidad del formato con herramientas estandar es limitada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL (260 posiciones, R9700) | 0.0915 |
| Coincidencia top-1 (260 posiciones, R9700) | 94.23% |
| VRAM antes de cuantizar (R9700) | 18.14 GiB |
| VRAM despues de cuantizar (R9700) | 14.14 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14.14 GiB en una R9700 tras la cuantizacion (frente a 18.14 GiB del modelo sin cuantizar).
- GPU recomendadas: AMD Radeon R9700 (validada); no se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el requisito de aproximadamente 14 GiB sugiere que podria caber en GPUs consumer con 16 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: exclusivamente kusuriya-labs/shelf (rama de desarrollo, PR #55; integracion en `main` en preparacion a fecha de 1 de diciembre de 2026). No compatible con Transformers, vLLM ni ExLlamaV3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3-INT8-4bpw | 7.141.402.240 | no disponible | EXL3-INT8 4.0 bpw | apache-2.0 | Shelf (exclusivo) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | sin cuantizar | apache-2.0 | Transformers, vLLM, etc. |
| Alternativas de 7B tipo MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Formato propietario: EXL3-INT8 `mul24` solo funciona con Shelf; no hay soporte en Transformers, vLLM ni ExLlamaV3, lo que limita su portabilidad.
- Integracion incompleta: a fecha de 1 de diciembre de 2026, la integracion en `main` de Shelf esta en preparacion; solo esta validado en la rama de desarrollo (PR #55).
- Sin vision ni MTP: los pesos de vision y `mtp.safetensors` no estan incluidos, aunque las entradas de configuracion permanezcan; no deben usarse esas rutas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no especificados, lo que impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que dificulta planificar cargas con contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero la dependencia del runtime Shelf y de su formato puede condicionar el despliegue en produccion.
- Divergencia respecto al modelo base: KL 0.0915 y top-1 del 94.23% implican una perdida de fidelidad medible frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Inkling-2-Mini-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Shelf: https://github.com/kusuriya-labs/shelf
- PR de integracion: https://github.com/kusuriya-labs/shelf/pull/55
