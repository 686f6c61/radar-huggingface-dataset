# amr-ismaiel/rwkv7-t4-training-patches

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un conjunto de parches de código fuente para el framework RWKV-PEFT, orientados a hacer viable el entrenamiento del modelo RWKV-7 "G1l" en dos GPU NVIDIA Tesla T4 mediante DDP, FP16, kernels FLA (Triton), LoRA y checkpointing selectivo de activaciones. Lo publica el usuario amr-ismaiel como artefacto de preservación y reproducibilidad de una configuración concreta de entrenamiento.

El problema que aborda es práctico: las T4 carecen de soporte nativo de BF16 y de suficiente memoria, lo que complica ejecutar rutas de kernels Triton de FLA en FP16 y mantener lotes con contexto de 4096 tokens. Los parches corrigen incompatibilidades de dtype en dos multiplicaciones `tl.dot` del kernel Triton de regla delta generalizada, añaden checkpointing de activaciones limitado al bloque FFN y permiten cargar datasets de tokens y máscaras en formato NumPy mapeado en memoria.

Su relevancia es acotada pero concreta: documenta una configuración medida (20 pasos, ~0,10 pasos/s, ~0,85 Kt/s por ejecución) y proporciona diff unificado, ficheros originales y parcheados, manifiesto con checksums y copias de respaldo. No es un release upstream ni una model card de pesos; es material de referencia para quien quiera reproducir o adaptar ese entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (parches de entrenamiento para RWKV-7; el modelo subyacente es RWKV-7, arquitectura recurrente lineal) |
| Parametros totales | No disponible (el repositorio no incluye pesos ni ficha del checkpoint G1l) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración validada de entrenamiento |
| Tipos de cuantizacion | No disponible (artefacto de entrenamiento en FP16; no se distribuyen pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: el repositorio contiene código fuente Python, un parche `.patch` y JSON de manifiesto, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El objeto del repositorio es el pipeline de entrenamiento de RWKV-PEFT sobre RWKV-7, no la arquitectura del modelo en sí. RWKV-7 es una arquitectura recurrente lineal con formulación de regla delta generalizada; los parches afectan a la ruta de kernel Triton de FLA que implementa esa operación. Concretamente, se fuerza la conversión de dtype de los operandos en dos llamadas `tl.dot` (`tl.dot(a, b.to(a.dtype))` y `tl.dot(b_kg.to(b_v.dtype), b_v)`) para que las matrices sean compatibles en FP16 sobre T4.

La configuración validada usa 2 × Tesla T4 con DDP, ruta de operaciones FLA, FP16, LoRA con rango 32, alpha 64 y dropout 0,05, contexto de 4096 y checkpointing de activaciones solo en el bloque FFN (`grad_cp=1`, con `torch.utils.checkpoint.checkpoint(..., use_reentrant=False)`), dejando TimeMix sin checkpoint. Se añade además un cargador de dataset `data_type="npy"` que mapea en memoria arrays de tokens y máscaras de ignorados, valida formas y anchura `ctx_len + 1`, y aplica el índice `-100` en los targets. Existe una ruta opcional de TimeMix fusionado (`RWKV_TMX_FUSED=1`) marcada como experimental y no validada.

La comparación del kernel parcheado frente a la ruta Triton FP32 sin parchear reporta error relativo de salida de 0,000537 con similitud coseno 1,0, error relativo de gradiente entre 0,000451 y 0,000683 con similitud coseno 1,0, y ausencia de NaN o Inf. El autor advierte que la comparación es contra la implementación Triton sin parchear, no contra una referencia matemática independiente en PyTorch.

## Capacidades

- Corrección de dtype en kernels Triton de FLA para ejecución en FP16 sobre GPU T4.
- Checkpointing selectivo de activaciones limitado al FFN, que reduce la presión de memoria sin recomputar la ruta TimeMix.
- Carga de datasets en formato NumPy con mapeo en memoria, máscaras de ignorados y desplazamiento para predicción del siguiente token.
- Soporte de LoRA (rango 32, alpha 64, dropout 0,05) dentro del pipeline de entrenamiento.
- Entrenamiento distribuido con DDP en dos GPU.
- Ruta opcional experimental de TimeMix fusionado con autograd personalizado (no validada).
- No incluye inferencia, tool calling, agentes, visión ni capacidades multilingües: es un artefacto de entrenamiento.

## Casos de uso

- Reproducción de experimentos en hardware legacy: permite replicar la configuración medida de dos T4 con FP16 y FLA, aplicando el parche contra la revisión base registrada en `patch_manifest.json` y verificando los checksums.
- Adaptación de kernels FLA a FP16 en GPUs sin BF16: sirve como referencia para corregir incompatibilidades de dtype en otras rutas Triton que usen `tl.dot` con operandos de distinto tipo.
- Ajuste fino con LoRA en entornos de memoria limitada: el checkpointing solo en FFN permite mantener contexto de 4096 con LoRA r=32 en tarjetas de 16 GB, evitando recomputar TimeMix.
- Integración de datasets pretokenizados: el soporte `npy` con máscaras de ignorados facilita entrenar sobre corpus ya tokenizados y enmascarados, sin depender del tokenizador en tiempo de ejecución.
- Auditoría y revisión de cambios upstream: el diff unificado, los ficheros originales y los parcheados permiten revisar cada modificación antes de aplicarla a un checkout propio de RWKV-PEFT.
- Base para validación de rutas experimentales: el código deja aislada la ruta de TimeMix fusionado tras una variable de entorno, de modo que un equipo puede probarla de forma independiente sin alterar el camino validado.
- Documentación de rendimiento en T4: las cifras medidas (20 pasos en 5m 43s y 6m 17s, 0,104 y 0,106 pasos/s, 0,850 y 0,865 Kt/s) sirven como línea base para comparar configuraciones alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio solo aporta métricas de entrenamiento y de fidelidad numérica del kernel:

| Metrica | Valor |
|---|---|
| Error relativo de salida (kernel parcheado vs. Triton FP32 sin parchear) | 0,000537 |
| Similitud coseno de salida | 1,0 |
| Error relativo de gradiente | 0,000451–0,000683 |
| Similitud coseno de gradiente | 1,0 |
| NaN / Inf observados | Ninguno |
| Ejecución con checkpointing FFN: pasos / tiempo | 20 / 5m 43s |
| Ejecución con checkpointing FFN: pasos/s y throughput | 0,104 / 0,850 Kt/s |
| Ejecución FLA: pasos / tiempo | 20 / 6m 17s |
| Ejecución FLA: pasos/s y throughput | 0,106 / 0,865 Kt/s |
| Loss y sum_loss registrados (ambas ejecuciones) | 0,907 / 0,663 |

El autor indica expresamente que estas cifras son medidas y no una comparación controlada de velocidad antes/después.

## Requisitos de hardware

- GPU validadas: 2 × NVIDIA Tesla T4 (16 GB cada una), con DDP.
- Precisión: FP16 obligatoria en la configuración validada; no se documenta BF16.
- Memoria: la configuración reduce la presión de activaciones mediante checkpointing solo en FFN; no se publica un pico de VRAM medido.
- Contexto de entrenamiento: 4096 tokens.
- LoRA: rango 32, alpha 64, dropout 0,05.
- Dependencias de software: PyTorch, Triton, kernels FLA, transformers.
- Despliegue e inferencia: no aplica; no se distribuyen pesos ni se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,104–0,106 pasos/s y 0,850–0,865 Kt/s en la configuración de dos T4 descrita.
- Advertencia de configuración: con el cargador de dataset `npy` debe mantenerse `FUSED_KERNEL=0`, ya que la ruta de entropía cruzada fusionada no se verificó con máscaras de ignorados.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de parches de entrenamiento, no un modelo, por lo que no procede compararlo con modelos de lenguaje. Como referencia de categoría, los artefactos comparables serían otros repositorios de parches o forks de RWKV-PEFT, para los que no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- No es un release upstream: es un artefacto de preservación ligado a una revisión base concreta de RWKV-PEFT; debe aplicarse solo contra la revisión registrada en `patch_manifest.json`.
- No incluye pesos del modelo ni la librería binaria de TimeMix fusionado.
- La ruta de TimeMix fusionado (`RWKV_TMX_FUSED=1`) es experimental y no formó parte de la validación; el autor recomienda mantenerla desactivada salvo que se disponga de la librería y se haya probado de forma independiente.
- La validación numérica del kernel se hizo contra la implementación Triton sin parchear, no contra una referencia matemática independiente.
- Las cifras de throughput son medidas puntuales de 20 pasos, no una comparación controlada; no deben interpretarse como una mejora de velocidad demostrada.
- El cargador `npy` no se ha verificado con la ruta de entropía cruzada fusionada; hay que usar `FUSED_KERNEL=0`.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas soportados no disponibles: el artefacto no caracteriza capacidades lingüísticas.
- Riesgo de sesgos y alucinación: no evaluable, al no incluirse un modelo entrenado ni evaluaciones de comportamiento.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amr-ismaiel/rwkv7-t4-training-patches
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos o demos) asociados a este artefacto.
