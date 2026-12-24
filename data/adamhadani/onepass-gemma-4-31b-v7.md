# adamhadani/onepass-gemma-4-31b-v7

## Resumen
`adamhadani/onepass-gemma-4-31b-v7` es un adaptador LoRA de un solo paso ("System One") sobre el modelo base `google/gemma-4-31B-it`, orientado a la toma de decisiones calibrada. En lugar de generar texto token a token, el modelo recibe un estado (texto o JSON), una o varias preguntas tipadas (`choice`, `noul` de sí/no o `score`) y un conjunto de opciones, y devuelve una distribución de probabilidad calibrada sobre esas opciones en un único forward pass. Ha sido publicado por adamhadani el 19 de diciembre de 2026.

La relevancia actual del modelo radica en su eficiencia: al evitar la decodificación generativa, alcanza latencias medianas de 149,4 ms en una RTX PRO 6000 Blackwell en la tarea `latency-750` del benchmark Decision Index, entre un 25,9% y un 41,9% más rápido que `FlexDM-LoRA 2.1` sobre el mismo hardware. Además, como adaptador PEFT de espacio de parámetros reducido (`r=64`), pueden servirse los pesos del base con `vllm` tras fusionar el LoRA, sin la sobrecarga de gestionar LoRA online (`enable_lora=False`).

El modelo usa una cabeza de etiqueta causal (`LabelHead`) sobre la arquitectura de Gemma 4, con el parámetro de temperatura `T=1.485857219257639` plegado en `Gemma4RMSNorm` + `final_logit_softcapping`, de modo que el servidor opera a `T=1.0` estándar. El tamaño del repositorio es de 3,9 GB, coherente con un adaptador LoRA más los ficheros de configuración y el motor `onepass_di_engine.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `google/gemma-4-31B-it`) + adaptador LoRA (`r=64`, `lora_alpha=54.4`, `lora_scale=0.85` WiSE-FT) con cabeza `LabelHead` causal |
| Parametros totales | No disponible para el adaptador; el modelo base es de 31B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.071 tokens en modo de una sola pregunta; 32.767 tokens con cabecera multi-pregunta (omitiendo la cabecera opcional no se trunca estado, pregunta ni opciones) |
| Tipos de cuantizacion | Cuantización `fp8_per_block` verificada con vLLM en la GPU de referencia; el adaptador se distribuye en safetensors bf16/fp32 para fusión |
| Idiomas soportados | Inglés y multilingüe (según etiquetas de la model card) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) + `onepass_di_engine.py` |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-31B-it` en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` y le superpone un adaptador LoRA de rango `r=64` con `lora_alpha=54.4` y escalado WiSE-FT `lora_scale=0.85`, entrenado con una única semilla ("pure single-seed"). Sobre la salida del base se coloca una cabeza de etiqueta causal (`LabelHead`) que produce probabilidades sobre las opciones propuestas, sin generar tokens. La decodificación se realiza en un solo forward pass con las preguntas colocadas al principio (`questions_first=True`), el contexto de estado concatenado y, cuando procede, una cabecera multi-pregunta. Se aplica una estrategia de "leer dos veces" hasta `read_twice_max_tokens=3000` y una política `low_conf_reverse_smart` con `reverse_below=0.85`.

La innovación clave es el plegado de temperatura ("folded-T serving"): durante la fusión del LoRA (float32→bf16 con `lora_scale=0.85`), la temperatura `T=1.485857219257639` se incorpora directamente en `Gemma4RMSNorm` + `final_logit_softcapping`, de modo que el endpoint opera a `T=1.0` estándar sin necesidad de overrides por petición. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que se usaron datos públicos permisivos o compatibles con CC BY-SA 4.0 y datos sintéticos, excluyendo filas de `j11_generator`, filas de `OpenDecisions` y realizando decontaminación de identidad y estado respecto a Decision Index 0.3.

## Capacidades
- Clasificación y decisión calibrada en un solo forward pass sobre opciones tipadas (`choice`, sí/no `noul`, `score` ordenado), devolviendo distribución de probabilidad.
- Toma de decisiones multi-pregunta sobre un mismo estado, con cabecera multi-pregunta cuando el bloque cabe en 32.767 tokens.
- Manejo de contexto largo: estado, pregunta y opciones sin truncar hasta 131.071 tokens en una sola pregunta.
- Soporte para prompts estructurados en JSON y texto libre como estado.
- Multilingüe (base Gemma 4), aunque las evaluaciones publicadas son en inglés.
- Servible mediante vLLM en modo offline (`enable_lora=False`) tras fusionar el adaptador, con `TRITON_ATTN` y `fp8_per_block`.
- Motor independiente `onepass_di_engine.py` (`OnepassDiEngine`) sin dependencias más allá de PyPI estándar y el paquete `decision-index`.
- Etiquetas de "System One": el modelo no expone un modo de razonamiento extendido tipo "thinking"; su diseño es por definición de paso único.

## Casos de uso
- Enrutamiento de herramientas y función: en cada turno del agente se formula una pregunta `choice` con las herramientas candidatas como opciones, y la distribución calibrada permite aplicar umbrales de confianza para elegir o pedir aclaración. El área Tools del benchmark Decision Index obtiene 85,86 (BFCL 97,29; ToolRet 65,47).
- Control de flujo en agentes multi-paso: como "cabeza de decisión" barata en latencia (149 ms medianos en `latency-750`), el modelo decide la siguiente acción, el siguiente paso o si conviene escalar a un modelo generativo mayor, reduciendo el coste de razonamiento por paso.
- Calificación de contenido y moderación: dadas políticas y texto, preguntas binarias `noul` o `score` producen una probabilidad calibrada; útil para umbrales auditables y flujos en los que se necesita probabilidad explícita.
- Sistemas de recomendación y ranking: con una lista de candidatos como opciones y un estado que describe usuario y contexto, el modelo devuelve una distribución sobre los ítems con temperatura ya calibrada; puede servir para reordenar resultados.
- Extracción y clasificación de documentos estructurados: sobre estado JSON, preguntas `choice` sobre campos discretos (tipo de contrato, categoría fiscal, urgencia) evitan el coste de generación iterativa.
- Verificación binaria de aserciones y QA de salida: `noul` con contexto de estado permite aceptar o rechazar claims de otro modelo o de un pipeline; la calibración reportada (86,41 en `test`) indica fiabilidad de las probabilidades para fijar umbrales.
- Filtraciones de baja confianza a generación: la configuración `reverse_below=0.85` y `low_conf_reverse_smart` permite diseñar cascadas en las que las decisiones de baja confianza se enrutan a un modelo con más cómputo.

## Benchmarks y rendimiento
| Metrica | Resultado | Cobertura |
|---|---:|---:|
| Decision Index (Balanced Skill) | 68,82 | 100% (140.178/140.178) |
| Raw Index | 76,24 | 100% |
| Breadth Skill | 68,16 | 100% |
| Area Tools (5 benchmarks) | 85,86 (BFCL 97,29; ToolRet 65,47) | 100% |
| Area Retrieval (6 benchmarks) | 73,46 (BRIGHT 44,49) | 100% |
| Area Language (9 benchmarks) | 69,48 | 100% |
| Area Knowledge (11 benchmarks) | 57,38 | 100% |
| Area Arts (6 benchmarks) | 56,25 | 100% |
| `latency-750` (1× RTX PRO 6000, concurrencia 1) | mediana 149,4 ms; media 503,6 ms; p80 521,4 ms; p95 1.976,1 ms | — |
| Public 0.3 wall time (145.251 filas) | mediana 291,6 ms; media 356,9 ms; p80 392,1 ms; p95 580,3 ms | — |

Comparativa DI-lite (`dilite-light-s1`, 9.743 peticiones, 37 benchmarks):

| Modelo | DI-lite Skill | Raw | Breadth | `latency-750` Med / Mean / p80 / p95 |
|---|---:|---:|---:|---|
| `FlexDM-LoRA 2.1` (reproducido) | 68,43 | — | — | 201,6 / 714,8 / 897,1 / 2.968,1 ms |
| `onepass-gemma-4-31b-v7` | 68,38 | 75,82 | 67,79 | 149,4 / 503,6 / 521,4 / 1.976,1 ms |

Comparativa OpenDecisions (`jgeuter/OpenDecisions`, 2.352 ítems):

| Modelo / Split | Capacidad | Inteligencia | Calibración | Choice / Noul / Score acc | Soft TVD | Latencia mediana |
|---|---:|---:|---:|---|---:|---:|
| Stock `google/gemma-4-31B-it` (sin calibrar) | 72,3 | — | — | — | — | — |
| Stock `google/gemma-4-31B-it` (calibrado) | 79,3–79,6 | — | — | — | — | — |
| Baseline propietario `Jev` | 80,1 | — | — | — | — | — |
| `onepass-gemma-4-31b-v7` (`dev`, n=1.180) | 84,25 | 81,58 | 86,92 | 91,9% / 91,8% / 82,3% | 0,1499 | 84,8 ms |
| `onepass-gemma-4-31b-v7` (`test`, n=1.172) | 83,74 | 81,06 | 86,41 | 89,6% / 92,2% / 86,7% | 0,1530 | 84,7 ms |

Las cifras de referencia de stock y `Jev` proceden del README de `jgeuter/OpenDecisions` (v1.0.1) y de Geuter, Cheng y Alvarez-Melis (arXiv:2610.17205). El delta test−dev es −0,51, lo que el autor presenta como evidencia de ausencia de sobreajuste a la partición de desarrollo.

## Requisitos de hardware
- La evaluación de referencia se realizó con 1× NVIDIA RTX PRO 6000 Blackwell (96 GB) en `fp8_per_block` y `TRITON_ATTN`, con `vllm==0.30.0`, `transformers==5.16.1`, `torch==2.13.0+cu130` y `decision-index` @ commit `25c6ec7b...`.
- El modelo base es de 31B; en bf16 necesita ~62 GB de VRAM para pesos más caché de KV, y en fp8 ~31 GB de pesos más activaciones y KV. Con la configuración reportada cabe en una GPU de 80–96 GB (H100/A100 80GB, RTX PRO 6000 96GB). Para una única pregunta con contexto de 131.071 tokens, la caché de KV es el factor dominante y hay que presupuestarla en función de la longitud real del estado.
- En GPU consumer (RTX 4090 24 GB) no cabe entero en bf16/fp8; sería necesario cuantizar a 4 bits (por ejemplo GGUF Q4_0/Q4_K_M vía llama.cpp) para pesos, pero la model card no publica cifras de calidad ni de velocidad en ese régimen.
- Opciones de despliegue documentadas: vLLM offline con `enable_lora=False` tras fusionar el LoRA y plegar la temperatura (ruta recomendada, zero-plumbing). El autor no documenta soporte de Ollama, TGI ni llama.cpp en la model card.
- Se puede integrar en flujos existentes usando el motor independiente `onepass_di_engine.py` (`OnepassDiEngine`), con dependencias `vllm`, `transformers`, `safetensors`, `torch`, `numpy`, `huggingface_hub` y `decision-index`.
- Latencia reportada: 149,4 ms medianos y 1.976 ms p95 para `latency-750` en concurrencia 1 sobre RTX PRO 6000. No se publican medidas de throughput a concurrencia > 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onepass-gemma-4-31b-v7` | 31B (base) + LoRA `r=64` | 131.071 (una pregunta); 32.767 (multi-pregunta) | DI 68,82; OpenDecisions test 83,74; latencia mediana 149,4 ms | CC BY-SA 4.0 | Hugging Face (adamhadani) |
| `FlexDM-LoRA 2.1` | No disponible | No disponible | DI-lite 68,43; latencia mediana 201,6 ms | No disponible | Reproducido por el autor en el mismo harness |
| Baseline propietario `Jev` | No disponible | No disponible | OpenDecisions 80,1 | Propietaria | No disponible |
| `google/gemma-4-31B-it` (stock, calibrado) | 31B | No disponible en la ficha | OpenDecisions 79,3–79,6 | No disponible en la ficha (base) | Hugging Face (google) |

No se dispone de comparativas con otros adaptadores LoRA de decisión más allá de `FlexDM-LoRA 2.1` en la información proporcionada.

## Limitaciones y advertencias
- Licencia CC BY-SA 4.0: cualquier derivado público debe mantener la misma licencia y atribución; conviene revisar compatibilidad con la licencia del base `google/gemma-4-31B-it` antes de uso comercial.
- El modelo está diseñado para decidir sobre un conjunto finito de opciones; no es un generador de texto general y no debe usarse fuera de ese patrón (no hay decodificación de tokens en producción).
- Contexto multi-pregunta limitado a 32.767 tokens; si el estado es muy largo y hay varias preguntas, se descarta la cabecera multi-pregunta y las preguntas se atienden por separado, lo que incrementa el número de forward passes.
- La model card no documenta sesgos ni evaluaciones de seguridad; es previsible riesgo de alucinación en la asignación de probabilidad cuando las opciones no cubren la respuesta correcta (el modelo siempre devuelve una distribución sobre las opciones dadas).
- La calibración se ha verificado contra los benchmarks Decision Index 0.3, DI-lite y OpenDecisions; la fiabilidad fuera de esos dominios no está cuantificada.
- Evaluaciones publicadas solo en inglés; el comportamiento en castellano u otros idiomas no está medido.
- Latencia p95 de ~1,98 s en `latency-750`; no apto para usos estrictamente en tiempo real por debajo de 1 s en la cola alta.
- Requiere fusionar el LoRA y plegar la temperatura en el servidor (`lora_scale=0.85`, `T=1.485857...`); servir el adaptador sin ese plegado degrada la calibración.
- El identificador de versión `v7` sugiere iteraciones previas; no se documenta en la ficha un changelog concreto entre versiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adamhadani/onepass-gemma-4-31b-v7
- Dataset de evaluación (Decision Index 0.3): https://huggingface.co/datasets/adamhadani/onepass-gemma-4-31b-v7-decision-index
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset OpenDecisions (referencia de benchmark): https://huggingface.co/datasets/jgeuter/OpenDecisions
- Paper de referencia arXiv: https://arxiv.org/abs/2610.17205
- Paquete `decision-index` (commit fijado): https://github.com/apolinario/decision-index
