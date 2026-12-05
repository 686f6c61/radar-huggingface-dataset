# MatterWaveAI/grt-30m-lora

## Resumen

GRT-30M-LoRA es un adaptador de bajo rango (LoRA) publicado por MatterWaveAI para su modelo base GRT-30M, un transformer de rotaciones geométricas de aproximadamente 29,3 millones de parámetros. La particularidad del adaptador es que no opera sobre matrices lineales densas, sino sobre los tensores de ángulos de fase de las rotaciones de tipo Givens que parametrizan todas las proyecciones del modelo base. Esto es necesario porque el GRT no contiene capas `nn.Linear` ni `nn.Conv1d`: cada proyección se define mediante ángulos sobre el toro plano y escalas radiales.

El adaptador introduce 140.741 parámetros entrenables (un 0,48 % del modelo base) con rango r=8 y alpha=16, y se puede fusionar en el checkpoint base con equivalencia bit a bit (diferencia máxima absoluta de 0,0), sin coste de latencia ni parámetros adicionales en inferencia. La model card documenta un ablation de ocho optimizadores geométricos clásicos sobre ROCm, en el que SymplecticAdam obtiene el mejor resultado: perplejidad de dominio de 53,96 frente a 479,14 antes del ajuste, y precisión de token del 35,34 % frente al 19,54 % inicial.

Es relevante ahora porque propone una variante de LoRA compatible con arquitecturas que no usan matrices densas, un nicho poco cubierto por las herramientas estándar de PEFT, y porque publica de forma abierta los resultados de un ablation de optimizadores con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA rotacional (`GRTRotationalLoRA`) sobre transformer de rotaciones geometricas (GRT); 0 capas `nn.Linear`, 0 capas `nn.Conv1d` |
| Parametros totales | 29.305.498 (modelo base); adaptador con 140.741 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe tag `gguf` en el repo, sin detalle de variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`grt_lora_adapter.safetensors`, 573,3 KB) |
| Rango LoRA / alpha | r = 8, lora_alpha = 16,0 (escala = 2,0) |
| Optimizador documentado | SymplecticAdam (mejor del ablation de 8 optimizadores) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base GRT (Geometric Rotation Transformer) sustituye las proyecciones lineales densas por rotaciones de Givens parametrizadas con ángulos de fase sobre el toro T^P = (S¹)^P y escalas radiales. El adaptador `GRTRotationalLoRA` no puede aplicar la formulacion clasica `W + BA` sin romper los invariantes ortogonales y unitarios, por lo que en su lugar suma matrices de desplazamiento de fase de bajo rango a los tensores de ángulos de las mariposas de rotacion: `θ = (θ_base + (α/r)·AB) mod 2π`. Los factores `lora_A` ([K, r]) y `lora_B` ([r, P]) se inicializan con `lora_B` a cero exacto, de modo que el desplazamiento angular es nulo en el paso 0.

El entrenamiento documentado consiste en un ablation controlado de 80 pasos (10 de profundidad completa y 70 con prefijo cacheado sobre los dos bloques superiores), con lr = 1,8e-2, `max_angular_step = 0.25`, `CosineAnnealingLR` y semilla 2026, ejecutado en hardware Spark con ROCm gfx1151. Los 131.232 parámetros matriciales del LoRA se enrutan automaticamente al grupo de ángulos del toro (sin weight decay) y se emparejan con las escalas radiales del modulo base. La fusion (`merge_grt_lora`) pliega el desplazamiento angular directamente en `θ_base` con equivalencia bit a bit en los ocho optimizadores probados. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `text-generation` de transformers.
- Ajuste fino eficiente en parametros sobre una arquitectura sin capas lineales densas, manteniendo pureza rotacional al 100 %.
- Fusion del adaptador en el modelo base sin sobrecoste de latencia ni de memoria en inferencia.
- Compatibilidad con `endpoints_compatible` segun los tags del repositorio.
- El repositorio incluye el tag `gguf`, lo que sugiere soporte de despliegue en formatos cuantizados, aunque no se detallan las variantes.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio, modo thinking ni soporte multilingue explicito.

## Casos de uso

- Investigacion en adaptacion de bajo rango sobre arquitecturas no convencionales: el adaptador sirve como referencia implementada para aplicar PEFT a modelos cuyas proyecciones no son matrices densas, un escenario que las librerias estandar no cubren.
- Experimentacion con optimizadores geometricos: la model card publica un ablation de ocho optimizadores (SymplecticAdam, GyricAdam, PolarNaturalAdam, HessianPairAdam, entre otros) con perdida, perplejidad y precision de token, util para reproducir o comparar metodos de optimizacion en variedades.
- Ajuste de dominio ligero en entornos con recursos muy limitados: con 140.741 parametros entrenables y un adaptador de 573,3 KB, el ajuste cabe en una GPU de consumo y requiere minutos (13-14 segundos por ejecucion de 80 pasos en el hardware documentado).
- Prototipado de asistentes de dominio especifico: la reduccion de perplejidad de 479,14 a 53,96 sobre el dominio de ajuste indica que el adaptador especializa el modelo base para ese corpus concreto.
- Despliegue con requisitos estrictos de latencia: al fusionarse con diferencia maxima absoluta de 0,0, el adaptador no anade coste en produccion, adecuado para pipelines donde cada milisegundo cuenta.
- Docencia y divulgacion sobre geometria diferencial aplicada a aprendizaje automatico: el codigo y las metricas del ablation permiten ilustrar conceptos como retraccion de Cayley, estructuras simplecticas o preacondicionamiento polar en un caso real y reproducible.
- Verificacion de equivalencia bit a bit en pipelines de fusion de adaptadores: el resultado `max_abs_diff = 0.0` en los ocho optimizadores lo convierte en un caso de prueba para validar herramientas de merge.

## Benchmarks y rendimiento

Los unicos datos publicados son del ablation de optimizadores sobre el dominio de ajuste (80 pasos, r=8, alpha=16, 140.741 parametros entrenables, semilla 2026). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Optimizador | Perdida tras ajuste | Perplejidad tras ajuste | Precision de token tras ajuste | Tiempo (s) | max_abs_diff en fusion |
|---|---|---|---|---|---|
| SymplecticAdam | 3,9882 | 53,96 | 35,34 % | 13,74 | 0,0 |
| GyricAdam | 4,3119 | 74,58 | 31,76 % | 13,82 | 0,0 |
| PolarNaturalAdam | 4,5078 | 90,72 | 30,78 % | 13,34 | 0,0 |
| HessianPairAdam | 4,5159 | 91,46 | 30,62 % | 13,26 | 0,0 |
| HuygensSymplecticAdam | 4,5764 | 97,17 | 31,27 % | 14,22 | 0,0 |
| CyclideAdam | 4,6722 | 106,93 | 28,99 % | 13,72 | 0,0 |
| HuygensAdam | 4,9113 | 135,81 | 25,41 % | 13,50 | 0,0 |
| PairAdam | 5,0931 | 162,89 | 21,34 % | 12,96 | 0,0 |

Punto de partida comun: perdida 6,1720, perplejidad 479,14 y precision de token 19,54 %. SymplecticAdam reduce la perplejidad un 66,9 % relativo frente a PairAdam y un 41,0 % frente a HessianPairAdam.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,3 millones de parametros, el modelo base en fp32 ocupa aproximadamente 117 MB y en fp16 unos 59 MB, a lo que se suma el adaptador de 573,3 KB (estimacion a partir del recuento de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM deberia ser suficiente para el modelo base; el ablation se ejecuto en hardware Spark con ROCm gfx1151.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano del modelo.
- Opciones de despliegue: transformers (libreria declarada), con soporte de `merge_grt_lora` para fusionar el adaptador; el tag `gguf` sugiere compatibilidad con llama.cpp u Ollama, aunque no se detalla. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles para inferencia; el entrenamiento del ablation completo tardo entre 12,96 y 14,22 segundos por ejecucion de 80 pasos segun el optimizador.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA rotacionales sobre transformers geometricos sin capas lineales). Como referencia de escala, un adaptador LoRA estandar sobre un transformer denso de 30 millones de parametros seria el equivalente funcional mas cercano, pero no se dispone de datos de rendimiento de dicha alternativa en este contexto.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para el modelo base `MatterWaveAI/grt-30m`; no es aplicable a transformers convencionales.
- El entrenamiento documentado es muy corto (80 pasos) y sobre un unico dominio no especificado; la mejora de perplejidad no garantiza calidad general.
- No se documentan idiomas soportados, por lo que no se puede asumir cobertura multilingue.
- No hay datos publicados de benchmarks estandar, evaluacion de sesgos ni tasas de alucinacion.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y el adaptador tienen un ecosistema de herramientas muy limitado (sin soporte documentado en vLLM, TGI u Ollama), lo que anade riesgo de integracion en produccion.
- La terminologia de la model card (optimizadores con nombres como SymplecticAdam o HuygensSymplecticAdam, referencias a geometria simplectica y precesion de Thomas) es inusual y no cuenta con validacion externa en la informacion disponible; conviene tratar las cifras como resultados del autor, no replicados de forma independiente.
- El modelo base tiene solo 29,3 millones de parametros, un tamano muy reducido para tareas de generacion de texto de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatterWaveAI/grt-30m-lora
- Modelo base: https://huggingface.co/MatterWaveAI/grt-30m
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
