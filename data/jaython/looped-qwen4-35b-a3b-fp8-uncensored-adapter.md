# Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored-Adapter

## Resumen

Looped-Qwen4-35B-A3B-FP8-Uncensored-Adapter es un adaptador de tipo LoRA de rango cero (zero-LoRA) publicado por el usuario Jaython sobre el modelo base abliterado Jaython/Qwen4-35B-A3B-FP8-Uncensored, una variante sin censura del Qwen4-35B-A3B-FP8 de Qwen. El adaptador implementa una arquitectura de transformer con bucle (looped transformer) que reutiliza las capas congeladas del modelo base para simular profundidad adicional en tiempo de inferencia, combinando razonamiento latente y computo en tiempo de prueba (test-time compute) mediante pasadas multiples sobre el mismo tronco congelado. Su relevancia actual reside en que consigue mejoras medibles en razonamiento matematico y de codigo sin modificar los pesos del modelo base, con una huella de solo 23,1 MB en BF16 (12,81M parametros zero-LoRA, 40 capas base 100% congeladas).

El proyecto se apoya en ideas de Apple LoopCD (arXiv:2610.02185), DeepSeek Loop Transform (arXiv:2611.13378), GLM-5.4 y las tecnicas de RL de Qwen GSPO/DAPO, y documenta 17 experimentos controlados de benchmark. El adaptador esta pensado para desplegarse junto al modelo base FP8, no de forma autonoma, y su tamano reducido permite distribuirlo y versionarlo con facilidad. La licencia Apache 2.0 y el soporte de motores compatibles con Strata/vLLM facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (adaptador zero-LoRA sobre Qwen4-35B-A3B congelado) |
| Parametros totales | 12,81M parametros zero-LoRA en el adaptador; modelo base 35B (A3B, MoE) |
| Parametros activos | No disponible para el adaptador; el base es A3B (3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (modelo base), BF16 (adaptador) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,6 GB |
| Huella del adaptador | 23,1 MB BF16 |
| Modelo base requerido | Jaython/Qwen4-35B-A3B-FP8-Uncensored |
| Checkpoints incluidos | ckpt_best_peak, ckpt_best_rlvr, per_token_dynamic_gate (ckpt_0080) |
| Compatibilidad de motores | Strata/vLLM (export _v3), pipeline transformers personalizado |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de transformer con bucle sobre un tronco congelado: las 40 capas del modelo base Qwen4-35B-A3B-FP8-Uncensored permanecen 100% congeladas y el adaptador introduce 12,81M parametros zero-LoRA que modulan las pasadas repetidas (num_passes) sobre el mismo tronco. Esto permite escalar la profundidad efectiva en tiempo de inferencia sin duplicar pesos, combinando razonamiento latente con computo en tiempo de prueba. El entrenamiento emplea SFT con compuerta estatica (Static-Gate SFT) y despues RLVR con GSPO, ademas de la tecnica LoopCD (con parametro omega y referencia "first") inspirada en Apple LoopCD. Tambien se explora una compuerta dinamica por token al estilo GLM-5.4 como checkpoint de investigacion.

El proyecto documenta 17 experimentos controlados y una comparacion por pares con McNemar. El checkpoint ckpt_best_peak (T=3 + LoopCD ref="first") alcanza 73,33% (110/150) global y 68,18% (75/110) en razonamiento, frente al 68,00% del base abliterado con T=1 y el 70,67% del Qwen4-35B-A3B-FP8 oficial censurado. El checkpoint ckpt_best_rlvr escala de forma monotona en profundidad (T=1 102/150, T=2 105/150, T=3 107/150, T=3+LoopCD 109/150). Se reporta una reduccion del 35,3% en TTFT para T=3 mediante prefill asimetrico y reutilizacion del indice QSA.

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad de bucle configurable (T=1 a T=3).
- Razonamiento matematico: mejoras en AIME 2025 (23,3% a 36,7%) y MATH-500 Hard (85,0%-87,5%).
- Generacion y razonamiento de codigo: MBPP-Test Think sube de 65,0% a 75,0%.
- Modo de razonamiento con esfuerzo configurable (reasoning_effort="high").
- Computo en tiempo de prueba mediante pasadas multiples (num_passes) y LoopCD.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, via bucles de razonamiento, no documentado como agentico.
- Capacidades multilingues limitadas a ingles y chino.
- Variante sin censura (abliterada) con tasas de rechazo manual del 2,0%-4,0% en ingles y 0,0% en chino.

## Casos de uso

- Razonamiento matematico asistido: el adaptador mejora AIME 2025 y MATH-500 Hard sobre el base, por lo que resulta adecuado para resolver problemas matematicos con verificacion paso a paso y esfuerzo de razonamiento alto.
- Generacion de codigo con verificacion: el incremento en MBPP-Test Think lo hace util para tareas de sintesis de codigo donde se requiere razonamiento previo, integrable en pipelines de evaluacion automatizada.
- Investigacion sobre computo en tiempo de prueba: al permitir escalar profundidad efectiva (T=1 a T=3) sin reentrenar el tronco, sirve para estudiar el trade-off entre latencia y precision en despliegues reales.
- Experimentacion con transformers en bucle: los checkpoints de compuerta dinamica por token permiten reproducir los 17 experimentos controlados del autor y comparar estrategias de bucle.
- Despliegue en entornos con memoria limitada: al ser un adaptador de 23,1 MB sobre un base FP8, permite versionar y servir variantes sin duplicar los pesos del modelo.
- Escenarios que requieren baja tasa de rechazo: la naturaleza abliterada y las tasas de rechazo reportadas (0,0% en chino) lo hacen apto para investigacion sobre alineacion y comportamiento de rechazo, con las cautelas legales correspondientes.
- Servicio de inferencia con TTFT reducido: la reutilizacion del indice QSA y el prefill asimetrico reducen el tiempo hasta el primer token en un 35,3% con T=3, util para aplicaciones interactivas.

## Benchmarks y rendimiento

| Benchmark | Base abliterado (T=1) | Qwen4 oficial FP8 | ckpt_best_peak (T=3+LoopCD) |
|---|---|---|---|
| Global (110/150) | 68,00% | 70,67% | 73,33% (110/150) |
| Razonamiento (75/110) | No disponible | No disponible | 68,18% (75/110) |
| AIME 2025 | 23,3% | 36,7% (igualado) | 36,7% |
| MATH-500 Hard | No disponible | referencia | 85,0%-87,5% (+2,5 a +5,0 pp) |
| MBPP-Test Think | 65,0% | 67,5% | 75,0% (+10,00 pp) |

Escalado monotono de ckpt_best_rlvr: T=1 102/150, T=2 105/150, T=3 107/150, T=3+LoopCD 109/150 (72,67%). Diferencia frente al base: +5,33 pp (+10/-2 emparejados, McNemar p=0,0386). Frente al oficial: +2,66 pp (+9/-5 emparejados).

## Requisitos de hardware

- El adaptador (23,1 MB BF16) no es autonomo: requiere cargar el modelo base Qwen4-35B-A3B-FP8-Uncensored (35B, MoE A3B) en FP8.
- VRAM estimada para el base FP8: no disponible en la informacion proporcionada; el ejemplo de codigo usa pipeline en 2 GPU con split_layer=40 y ple_device="cpu".
- GPU recomendadas: no especificadas; el ejemplo oficial emplea un pipeline de dos dispositivos CUDA.
- Cabe en GPU de consumo: no disponible; el base de 35B en FP8 excede tipicamente la VRAM de una sola GPU de consumo.
- Opciones de despliegue: Strata/vLLM (export _v3) y pipeline transformers personalizado (looped_qwen_next) con BatchedLoopedKVGenerator.
- Latencia y throughput: reduccion de TTFT del -35,3% con T=3 frente a la linea base; resto de metricas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-FP8-Uncensored-Adapter | 12,81M adaptador / 35B base | No disponible | 73,33% (110/150) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial censurado) | 35B (A3B) | No disponible | 70,67% | No disponible | Hugging Face |
| Qwen4-35B-A3B-FP8-Uncensored (base abliterado) | 35B (A3B) | No disponible | 68,00% (T=1) | Apache 2.0 | Hugging Face |
| sliderforthewin/Looped-Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Jaython/Qwen4-35B-A3B-FP8-Uncensored; sin el, los pesos del adaptador no son utilizables.
- Modelo sin censura (abliterado): puede generar contenido inapropiado, ofensivo o danino; el despliegue en produccion exige filtros y moderacion adicionales.
- Tasas de rechazo bajas (2,0%-4,0% en ingles, 0,0% en chino) implican menor proteccion ante peticiones problematicas.
- Riesgo de alucinacion inherente al modelo base; los benchmarks reportados son de un conjunto limitado (110/150) y pueden no generalizar.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- La ganancia de rendimiento depende de configuraciones especificas (T=3, loop_cd_omega=0,15, loop_cd_ref="first"); con omega=0 el checkpoint peak no rinde igual.
- El ejemplo de codigo importa modulos de un repositorio (code/src) no incluido en el repo de Hugging Face; requiere el codigo fuente del proyecto.
- Longitud de contexto no documentada; no se garantiza el comportamiento con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored-Adapter
- Modelo base: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Proyecto de referencia Looped-Qwen4-35B-A3B: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Proyecto de referencia Looped-Qwen3.8-Flash-Next: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Paper Apple LoopCD: arXiv:2610.02185
- Paper DeepSeek Loop Transform: arXiv:2611.13378
- Blog GLM-5.4: https://z.ai/blog/glm-5.4
- Informe de experimentos (ingles): ./EXPERIMENT_REPORT_EN.md (en el repo)
- Informe de experimentos (chino): ./EXPERIMENT_REPORT_ZH.md (en el repo)
