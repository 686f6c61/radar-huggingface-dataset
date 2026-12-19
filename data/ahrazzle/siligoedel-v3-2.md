# ahrazzle/SiliGoedel-V3.2

## Resumen

SiliGoedel-V3.2 es un modelo especializado en demostración automática de teoremas para Lean 4, desarrollado por el usuario ahrazzle. Su función es concreta: dada una declaración de teorema, genera una prueba en Lean 4 que el verificador oficial (`leanchecker`) comprueba. No es un modelo de chat general ni de matemáticas informales, sino una herramienta de verificación formal.

Técnicamente es una reconstrucción comprimida de `PrincetonPLI/Goedel-Prover-V3` (26.900 millones de parámetros de texto, derivado a su vez de `Qwen/Qwen3.8-27B`), empaquetada a 2,5299 bits por peso mediante cuantización en retículos geométricos (PC-WSC + DRQ, con formatos D4, E8 y MXFP8 por tensor) y un adaptador LoRA de rango 16 (50.855.936 parámetros) entrenado solo sobre tokens de prueba. El contenedor pesa 7,9215 GiB y está diseñado para caber en una GPU de 8 GiB, aunque las mediciones publicadas se hicieron en una A100-SXM4-80GB.

Su relevancia reside en la mejora medible frente al modelo padre: 19/80 teoremas demostrados a Pass@1 (23,75 %) y 37/80 a Pass@4 (46,25 %), frente a 8/80 y 20/80 del padre, con bucles de tácticas reducidos de 15 a 4. El cambio causal clave fue enmascarar la pérdida para que el adaptador aprenda únicamente sobre tokens de prueba y no sobre el enunciado o el boilerplate de Lean.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B vía Goedel-Prover-V3), cuantización en retículos geométricos |
| Parámetros totales | 26.900 millones (texto empaquetado); 333 tensores de visión eliminados |
| Parámetros activos | No es MoE; adaptador LoRA de 50.855.936 parámetros (rango 16, 192 adaptadores) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2,5299 bits por peso: D4_SHIFT256_H64 + E8_H64 + MXFP8_G32 (PC-WSC + DRQ); adaptador LoRA en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propio `siligoedel_v3_2.slqw` (7,9215 GiB) más sidecar LoRA (97,07 MiB); requiere librería `custom-cuda` |

## Arquitectura y entrenamiento

El modelo parte de `PrincetonPLI/Goedel-Prover-V3`, un transformer de 26.900 millones de parámetros de texto basado en `Qwen/Qwen3.8-27B`, del que se eliminan 333 tensores de visión. Sobre los pesos congelados se aplica una cuantización en retículos geométricos densos (D4, E8 y un formato de bloque de 8 bits) elegidos por tensor tras reescalar por estadísticas de entrada y refinar el redondeo; el pipeline PC-WSC (con `a = 0.15`) + DRQ reduce la divergencia KL top-64 zero-shot en Numina en un factor de 5,04× (de 0,387614 a 0,076899).

El entrenamiento del adaptador LoRA usa un único cambio causal respecto a la versión anterior: `loss_mask = 0` en todos los tokens de prompt, contexto Lean y enunciado del teorema, y `loss_mask = 1` estrictamente en tokens de prueba del asistente (fracción enmascarada de 0,495209 sobre 128 ventanas de calibración). El dataset de referencia es `project-numina/NuminaMath-LEAN`. Además se incluye un estabilizador Schmitt de bucle de tácticas con dos umbrales, que corta repeticiones y reduce los bucles de 5 a 4 sin afectar a las pruebas verificadas. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de pruebas formales en Lean 4 a partir de un enunciado de teorema.
- Verificación formal: las pruebas generadas se validan con `lean 4.36.0` y `leanchecker --fresh` (sin axiomas adicionales).
- Razonamiento de varios pasos mediante búsqueda de tácticas, con monitor de bucles Schmitt.
- Capacidad de scratchpad en inglés antes de emitir la prueba (reduce el rendimiento en sondas de 128 tokens).
- No soporta visión (tensores de visión eliminados).
- No está diseñado para chat general ni matemáticas informales.
- No se documenta soporte de tool calling, function calling ni uso como agente general.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Verificación formal de teoremas en investigación matemática: dado un enunciado en Lean 4, el modelo genera una prueba candidata que `leanchecker` valida; útil para explorar demostraciones en proyectos de formalización.
- Integración en pipelines de CI de proyectos Lean: el modelo propone pruebas para lemas pendientes y el verificador descarta automáticamente las incorrectas, aprovechando el 22,81 % de intentos verificados (73/320).
- Generación de pruebas a Pass@4 para selección por verificador: muestrear cuatro candidatos por teorema y quedarse con el primero que pase `leanchecker` eleva la tasa de éxito al 46,25 %.
- Experimentación en cuantización extrema: el contenedor de 7,92 GiB con 2,5299 bpw sirve como banco de pruebas para técnicas PC-WSC, DRQ y LoRA de recuperación sobre modelos de 27B.
- Despliegue en hardware modesto: el runtime `custom-cuda` está pensado para GPUs de 8 GiB, lo que permite ejecutar un prover de 27B en estaciones de trabajo consumer.
- Evaluación comparativa de prover: útil como referencia en estudios de compresión de modelos de razonamiento formal frente al padre BF16.
- Investigación sobre estabilización de bucles de tácticas: el monitor Schmitt es un componente aislado y reutilizable en otros agentes de demostración.

## Benchmarks y rendimiento

| Métrica | SiliGoedel-V3.2 | Goedel-Prover-V3 (padre) |
|---|---|---|
| Pass@1 (suite Pure-Init, 80 teoremas) | 19/80 (23,75 %) | 8/80 |
| Pass@4 (suite Pure-Init, 80 teoremas) | 37/80 (46,25 %) | 20/80 |
| Intentos verificados | 73/320 (22,81 %) | 30/320 |
| Bucles de tácticas | 4 | 15 |
| Sonda corta de 128 tokens | 2/6 | 3/6 |
| Divergencia KL top-64 en Numina (zero-shot) | 0,076899 | 0,387614 (V3 sin calibrar) |

Las pruebas se midieron con `lean 4.36.0` y `leanchecker --fresh` sobre la suite de 80 teoremas Pure-Init, en una A100-SXM4-80GB.

## Requisitos de hardware

- VRAM estimada: 7,9215 GiB para el contenedor de pesos más 97,07 MiB del adaptador LoRA; el diseño apunta a encajar en una GPU de 8 GiB, aunque el margen es muy ajustado y habrá que sumar la caché KV.
- GPU recomendadas para las mediciones publicadas: A100-SXM4-80GB. La documentación indica soporte de runtime en GPU de 8 GiB.
- Cabe en GPU consumer de 8 GiB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) según el autor, aunque no se publican mediciones en esas tarjetas.
- Despliegue: requiere la librería `custom-cuda` incluida; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (Pure-Init) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.2 | 26,9B (2,53 bpw) | No disponible | 19/80 | Apache 2.0 | Hugging Face, 44 descargas |
| PrincetonPLI/Goedel-Prover-V3 | 26,9B (BF16) | No disponible | 8/80 | Apache 2.0 | Hugging Face (upstream) |
| ahrazzle/SiliGoedel-V3.1 | 26,9B (cuantizado) | No disponible | 8/80 | Apache 2.0 | Hugging Face (ancestro) |
| ahrazzle/SiliGoedel-V3 | 26,9B (cuantizado) | No disponible | No disponible | Apache 2.0 | Hugging Face (ancestro) |

No se dispone de datos de otros prover de Lean 4 comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de éxito baja: falla la mayoría de teoremas (19/80 a Pass@1, 37/80 a Pass@4) incluso en la suite de evaluación Pure-Init.
- Regresión en sondas cortas: en una sonda de 128 tokens pasa 2/6 frente a 3/6 del padre, porque gasta tokens en un scratchpad en inglés antes de emitir la prueba.
- Riesgo de alucinación estructural: en la versión sin enmascarar se observaron declaraciones duplicadas (`ERR_BANNED_SECONDARY_DECL` 11→22) y enunciados manipulados (`ERR_STATEMENT_TAMPERED` 154→186); V3.2 corrige el mecanismo, pero el riesgo de reemitir definiciones locales persiste.
- Restricción de idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 heredada del upstream: permite uso comercial, pero conviene revisar las condiciones del modelo base `Qwen/Qwen3.8-27B` y de `PrincetonPLI/Goedel-Prover-V3`.
- Dependencia de runtime propietario: requiere la librería `custom-cuda`; no hay soporte documentado en ecosistemas estándar como vLLM o llama.cpp, lo que complica el despliegue en producción.
- Contexto no documentado: no se especifica la longitud de ventana, lo que limita la planificación de cargas con enunciados largos.
- Advertencia de uso: no es un modelo de chat ni de matemáticas informales; usarlo fuera de verificación formal produce resultados no fiables.
- Repositorio con muy poca tracción (44 descargas, 0 likes) y creado en diciembre de 2026; validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.2
- Modelo base upstream: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Ancestro V3.1: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Ancestro V3: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Dataset: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
- Referencia de ablación causal: `Moissanite-Labs/siliquant#179` (commit `4d55afda`)
