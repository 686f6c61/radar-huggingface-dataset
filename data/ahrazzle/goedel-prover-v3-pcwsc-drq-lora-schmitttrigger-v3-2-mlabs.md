# ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs

## Resumen

SiliGoedel-V3.2 es una build cuantizada en formatos de retícula (lattice) del demostrador de teoremas PrincetonPLI/Goedel-Prover-V3, orientada exclusivamente a la escritura de demostraciones formales en Lean 4. El modelo base, con 26,90B de parámetros de texto empaquetados, se comprime a 2,5299 bits por peso mediante una combinación de PC-WSC y DRQ (formatos D4_SHIFT256_H64, E8_H64 y MXFP8_G32), reduciendo el contenedor a 7,9215 GiB más un adaptador LoRA de 97,07 MiB. Lo desarrolla el autor ahrazzle como continuación de sus releases SiliGoedel-V3 y V3.1.

El problema que aborda es el de la verificación formal asistida por máquina: dado un enunciado de teorema en Lean 4, el modelo genera una táctica o demostración completa que Lean comprueba. La novedad de la V3.2 es un ajuste causal aislado: el entrenamiento del adaptador LoRA con máscara de pérdida restringida a los tokens de demostración (masked_token_fraction = 0,495209) eleva el Pass@1 de 8/80 a 19/80 y el Pass@4 de 20/80 a 37/80 sobre el conjunto Pure-Init de 80 teoremas, frente al padre sin enmascarar. Es relevante ahora porque demuestra que la cuantización agresiva a ~2,5 bpw es viable en GPU de 8 GiB para tareas de razonamiento formal, siempre que se repare la precisión con un sidecar LoRA entrenado correctamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.8-27B según la model card; 333 tensores de visión eliminados) |
| Parámetros totales | 26,90B empaquetados (texto); adaptador LoRA de 50.855.936 parámetros en 192 adaptadores |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Lattice: D4_SHIFT256_H64, E8_H64, MXFP8_G32 (2,5299 bpw); adaptador LoRA en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `siligoedel_v3_2.slqw` (7,9215 GiB) + adaptador LoRA (97,07 MiB); librería `custom-cuda` |

## Arquitectura y entrenamiento

El modelo parte de PrincetonPLI/Goedel-Prover-V3 (commit a3c768ef), un transformer de 26,90B parámetros de texto derivado de Qwen/Qwen3.8-27B, con los tensores de visión eliminados (333 tensores). Sobre esa base se aplica una cuantización de retícula mixta por tensor: PC-WSC con a = 0,15 y DRQ, combinando formatos D4_SHIFT256_H64, E8_H64 y MXFP8_G32, que reescalan por estadísticas de entrada y refinan el redondeo antes de empaquetar. El resultado es un archivo de 7,9215 GiB (SHA-256 9780980f6acde724c7980aca23c158948084169069fae23caab4abb5475b4a73) con 2,5299 bits por peso.

Sobre los pesos congelados se añade un sidecar LoRA de rango 16 (K=1, 192 adaptadores, 50.855.936 parámetros) entrenado en BF16 con pérdida enmascarada: loss_mask = 0 en prompts, envoltorios de sistema/usuario, contexto Lean y cabecera del enunciado, y loss_mask = 1 solo en tokens de demostración del asistente. Este ajuste se validó frente a la ablación causal Moissanite-Labs/siliquant#179, que con LoRA sin máscara regresó a 3/80 Pass@1. El dataset citado es project-numina/NuminaMath-LEAN. Se incluye además un estabilizador de bucles de tácticas Schmitt de dos umbrales (monitor exacto en enteros) que reduce los bucles repetidos de 5 a 4 sin afectar a demostraciones verificadas.

## Capacidades

- Generación de demostraciones formales en Lean 4 a partir de un enunciado de teorema.
- Verificación mediante `lean 4.36.0` y `leanchecker --fresh` con conjunto de axiomas vacío (`[]`).
- Razonamiento multi-paso con bucle de tácticas, con detección y corte de bucles repetidos mediante el estabilizador Schmitt.
- Modo scratchpad en inglés antes de emitir la demostración (comportamiento observado en la sonda de 128 tokens).
- Generación de texto conversacional (pipeline text-generation), aunque el modelo está especializado en demostración formal.
- Soporte multilingüe limitado al inglés (language: en).
- No dispone de visión (tensores de visión eliminados) ni de tool calling documentado.

## Casos de uso

- Investigación en verificación formal: generar candidatos de demostración para teoremas de Lean 4 y filtrarlos con `leanchecker --fresh` para construir corpus verificados o estudiar tasas de éxito por familia de teoremas.
- Asistente de demostración en entornos de desarrollo Lean: integrar el modelo en un bucle que proponga tácticas y valide cada paso con el compilador, usando el estabilizador Schmitt para abortar bucles improductivos.
- Evaluación de técnicas de cuantización extrema: el contenedor de 7,92 GiB a 2,53 bpw sirve como banco de pruebas reproducible (SHA-256 fijado) para medir el impacto de PC-WSC+DRQ frente a BF16 en tareas de razonamiento formal.
- Despliegue en GPU de consumo de 8 GiB: el runtime incluido está diseñado para caber en 8 GiB de VRAM, lo que permite ejecutar un demostrador de 26,90B en hardware de gama media para prototipado.
- Generación de datos de entrenamiento para modelos de demostración: usar Pass@4 (37/80 en Pure-Init) para producir múltiples demostraciones por teorema y alimentar pipelines de destilación.
- Auditoría de fallos de demostración: la descomposición de errores del autor (ERR_BANNED_SECONDARY_DECL, ERR_STATEMENT_TAMPERED, fallos de typecheck) permite construir clasificadores de modos de fallo en generación de pruebas formales.

## Benchmarks y rendimiento

| Métrica | SiliGoedel-V3.2 | Padre (Goedel-Prover-V3 / V3.1) |
|---|---|---|
| Pass@1 (Pure-Init, 80 teoremas) | 19/80 (23,75%) | 8/80 |
| Pass@4 (Pure-Init, 80 teoremas) | 37/80 (46,25%) | 20/80 |
| Intentos verificados | 73/320 (22,81%) | 30/320 |
| Bucles de tácticas | 4 | 15 |
| Sonda smoke de 128 tokens | 2/6 | 3/6 |
| KL top-64 zero-shot Numina | 0,076899 (PC-WSC+DRQ) | 0,387614 (D4 sin calibrar) |

La divergencia KL top-64 se reduce 5,04× con PC-WSC (a = 0,15) + DRQ frente al empaquetado D4 sin calibrar de V3. En la sonda corta de 128 tokens el modelo rinde peor que el padre (2/6 frente a 3/6) porque consume tokens en un scratchpad en inglés antes de la demostración.

## Requisitos de hardware

- VRAM para inferencia: contenedor de 7,9215 GiB más 97,07 MiB de adaptador LoRA; el runtime está diseñado para caber en una GPU de 8 GiB.
- GPU recomendadas: las mediciones publicadas se realizaron en una A100-SXM4-80GB; el soporte de 8 GiB está declarado por el runtime, aunque no se especifica el modelo concreto de GPU de consumo.
- Compatibilidad con GPU de consumo: sí, según el autor, en tarjetas de 8 GiB (no se detalla cuáles).
- Opciones de despliegue: librería `custom-cuda` incluida en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 Pure-Init | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.2 | 26,90B (2,53 bpw) | no disponible | 19/80 | Apache 2.0 | Hugging Face, 64 descargas |
| PrincetonPLI/Goedel-Prover-V3 | 26,90B | no disponible | 8/80 (según el autor) | Apache 2.0 | Hugging Face |
| SiliGoedel-V3.1 | 26,90B (cuantizado) | no disponible | 8/80 | Apache 2.0 | Hugging Face |
| SiliGoedel-V3 | 26,90B (D4 sin calibrar) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia línea de releases del autor y al modelo base; no se han publicado datos frente a otros demostradores de Lean 4 en la información disponible.

## Limitaciones y advertencias

- Tasa de éxito baja: falla la mayoría de teoremas (19/80 en Pass@1, 37/80 en Pass@4 sobre Pure-Init).
- Regresión en contextos cortos: en la sonda de 128 tokens rinde por debajo del padre (2/6 frente a 3/6) por el scratchpad en inglés previo.
- Modos de fallo documentados: reemisión de definiciones locales (`def`/`private`), declaraciones secundarias prohibidas (ERR_BANNED_SECONDARY_DECL) y manipulación del enunciado (ERR_STATEMENT_TAMPERED).
- Solo inglés y solo Lean 4: no es un modelo de chat general ni de matemáticas informales.
- Sin visión: los 333 tensores de visión del base fueron eliminados.
- Dependencia de una librería propietaria (`custom-cuda`) y de un formato de pesos propio (`.slqw`), lo que limita la portabilidad a ecosistemas estándar como vLLM o llama.cpp.
- Licencia Apache 2.0 heredada del upstream, sin restricciones comerciales adicionales documentadas, pero sin garantías de idoneidad para producción.
- Repositorio con 64 descargas y 0 likes: ecosistema de validación muy reducido.
- Longitud de contexto no documentada, lo que impide planificar tareas con enunciados y contextos Lean extensos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Ancestro V3: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Padre directo V3.1: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Dataset: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
- Ablación causal citada: Moissanite-Labs/siliquant#179 (commit 4d55afda)
