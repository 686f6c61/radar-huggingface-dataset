# ahrazzle/SiliGoedel-V3.2

## Resumen

SiliGoedel-V3.2 es una build cuantizada de un demostrador de teoremas para Lean 4: recibe un enunciado de teorema y genera la prueba, que después valida el propio comprobador de Lean. Lo publica el usuario ahrazzle como iteración de investigación y deriva de PrincetonPLI/Goedel-Prover-V3 (26,90B parámetros de texto, base Qwen/Qwen3.8-27B), al que se le han eliminado 333 tensores de visión y se ha recomprimido a 2,5299 bits por peso mediante formatos de retícula D4, E8 y MXFP8.

El interés técnico está en la combinación de empaquetado en retículas geométricas (PC-WSC + DRQ) con un adaptador LoRA de recuperación de rango 16 entrenado únicamente con máscara sobre los tokens de prueba, más un estabilizador de bucles de tácticas tipo Schmitt. El contenedor ocupa 7,9215 GiB y está pensado para caber en una GPU de 8 GiB, aunque las mediciones publicadas se hicieron en una A100-SXM4-80GB. No es un modelo de chat general: está orientado exclusivamente a verificación formal y generación de pruebas Lean, y su licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B vía Goedel-Prover-V3); pesos almacenados en retículas D4/E8/MXFP8 |
| Parametros totales | 26,90B (parámetros de texto empaquetados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5299 bits por peso; formatos mixtos D4_SHIFT256_H64, E8_H64 y MXFP8_G32; sidecar LoRA BF16 de 97,07 MiB |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos propios `*.slqw` (runtime `custom-cuda`), más adaptador LoRA separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de Goedel-Prover-V3, a su vez basado en Qwen/Qwen3.8-27B, del que se han retirado los tensores de visión para dejar una build solo de texto. El empaquetado PC-WSC + DRQ reescala los pesos según estadísticas de entrada y refina el redondeo, asignando a cada tensor el formato de retícula que mejor se ajusta (D4, E8 o bloques de 8 bits). Sobre esa base congelada se añade un adaptador LoRA de rango 16 con 192 adaptadores y 50.855.936 parámetros, entrenado con pérdida enmascarada únicamente en los tokens de la prueba, excluyendo prompt, imports, namespaces y enunciado.

La corrección de pérdida enmascarada es el cambio causal de esta versión respecto a la ablación `quant#179`, donde un LoRA sin máscara aprendió a predecir código repetitivo de Lean y disparó los errores de declaraciones duplicadas o manipuladas. El estabilizador Schmitt de bucle de tácticas es un monitor de dos umbrales que corta repeticiones, reduciendo los bucles de 5 a 4 sin afectar a las pruebas verificadas. El conjunto de datos citado es project-numina/NuminaMath-LEAN; no se detallan el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de pruebas formales en Lean 4 a partir de un enunciado de teorema.
- Verificación formal: la salida está pensada para ser comprobada con `lean` y `leanchecker --fresh` sin axiomas adicionales.
- Razonamiento matemático formal de tipo demostración asistida.
- Estabilización de bucles de tácticas mediante el monitor Schmitt.
- Capacidad multilingüe limitada al inglés.
- No dispone de visión (tensores eliminados), ni de tool calling, ni de modo de razonamiento conversacional documentado.

## Casos de uso

- Investigación en demostración automática de teoremas: servir de checkpoint reproducible para comparar estrategias de cuantización extrema (2,53 bpw) frente al profesor BF16 en tareas de Lean 4.
- Generación de pruebas en pipelines de verificación formal: integrar el modelo como generador de candidatos que Lean valida después, descartando las pruebas que no compilan.
- Evaluación de técnicas de compresión: usar la build como referencia para medir la pérdida de calidad de Pass@1 y Pass@4 al reducir pesos a 2,53 bits con retículas D4/E8.
- Reproducción de ablaciones causales: el linaje documentado (V3, V3.1, `quant#179`, V3.2) permite aislar el efecto de la pérdida enmascarada en el adaptador LoRA.
- Despliegue en hardware limitado: el contenedor de 7,92 GiB permite ejecutar un demostrador de 26,90B en una GPU de 8 GiB para experimentos de bajo presupuesto.
- Docencia e investigación en verificación formal: generar borradores de pruebas para que un investigador los revise y complete manualmente en Lean.

## Benchmarks y rendimiento

| Metrica | V3.2 | Padre (V3.1) |
|---|---|---|
| Pass@1 (suite Pure-Init, 80 teoremas) | 19/80 (23,75%) | 8/80 |
| Pass@4 (suite Pure-Init, 80 teoremas) | 37/80 (46,25%) | 20/80 |
| Intentos verificados | 73/320 (22,81%) | 30/320 |
| Bucles de tácticas | 4 | 15 |
| Sonda corta de 128 tokens | 2/6 | 3/6 |
| Divergencia KL top-64 en Numina (PC-WSC+DRQ frente a D4 sin calibrar) | 0,076899 | 0,387614 (reducción de 5,04×) |

## Requisitos de hardware

- VRAM estimada: contenedor de 7,9215 GiB más adaptador LoRA de 97,07 MiB; el runtime declara soporte para GPU de 8 GiB.
- GPU recomendadas: A100-SXM4-80GB para las mediciones publicadas; cualquier GPU CUDA con 8 GiB o más debería poder cargar el contenedor según el autor.
- Cabe en GPU de consumo con 8 GiB o superior, siempre que el runtime `custom-cuda` esté disponible.
- Opciones de despliegue: únicamente la librería `custom-cuda` incluida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (Pure-Init) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.2 | 26,90B (2,53 bpw) | no disponible | 19/80 | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 | 26,90B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs | 26,90B (empaquetado) | no disponible | 8/80 | Apache 2.0 | Hugging Face |
| Goedel-Prover-V3-D4-E8-8GB-v3-mlabs | 26,90B (empaquetado) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una iteración de investigación: el autor la describe como checkpoint preservado por reproducibilidad, no como release principal.
- Falla la mayoría de teoremas: 19/80 en Pass@1 y 37/80 en Pass@4 sobre la suite Pure-Init.
- En la sonda corta de 128 tokens rinde peor que el padre (2/6 frente a 3/6) porque gasta tokens en un borrador en inglés antes de la prueba.
- Solo inglés y solo Lean 4; no sirve para chat general ni matemáticas informales.
- Riesgo de alucinación en forma de pruebas plausibles que no compilan o de declaraciones duplicadas; requiere validación con Lean.
- Depende de una librería `custom-cuda` propia y de archivos `*.slqw`, lo que limita la portabilidad frente a GGUF o safetensors estándar.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.2
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Padre directo V3.1: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs
- Ancestro V3: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs
- Dataset: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
