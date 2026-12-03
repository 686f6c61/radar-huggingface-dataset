# arndtdv/Qwen3.8-27B-W4A8

## Resumen

Qwen3.8-27B-W4A8 es un checkpoint cuantizado del modelo Qwen/Qwen3.8-27B, publicado por el usuario arndtdv. Aplica una receta de cuantización GPTQ para producir pesos en FP4 (formato e2m1) con activaciones en FP8 e4m3, orientada específicamente a GPUs NVIDIA Blackwell con capacidad de cómputo sm_120. No es un modelo nuevo: es una compresión agresiva del modelo base en bf16, pensada para reducir el tráfico de pesos en inferencia y acelerar la decodificación.

La particularidad del checkpoint es su política de cuantización no uniforme: las capas 48-63 del MLP se mantienen en 8 bits (fp8 e4m3 con escala por fila) porque concentran el 44% del daño de cuantización del MLP con solo el 25% de sus parámetros, mientras que el resto de capas lineales se cuantizan a W4A8 e2m1 con grupo de 16. El resultado son 5,116 bits por peso efectivos (frente a los 4,5 del formato g16 puro) y un checkpoint de 20,92 GiB.

El modelo solo funciona con una versión parcheada de SGLang (rama `w4a8` del repositorio del autor) y exclusivamente en sm_120; no carga en SGLang estándar, vLLM ni transformers. Está pensado para despliegues en RTX 50 / RTX PRO Blackwell, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, según tag `qwen3_5`), con torre de visión y MTP |
| Parametros totales | 17.757.041.696 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo, verificado end-to-end) |
| Tipos de cuantizacion | W4A8: pesos e2m1 (FP4) grupo 16 con escala e4m3 por grupo + escala global fp32; activaciones fp8 e4m3 con escala por token; capas 48-63 del MLP en fp8 e4m3 por fila; 5,116 bits/peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere SGLang parcheado, rama `w4a8`) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo oficial Qwen/Qwen3.8-27B en bf16 y aplica una receta GPTQ en forma de referencia con `actorder`, amortiguación `damp = 0.1·mean(diag H)`, búsqueda de escalas `jstar` (por MSE de reconstrucción) y ponderación por `E[x_k^2]` calibrada, usando 262.144 tokens de calibración. La cuantización es selectiva por módulo: `config.json` describe 304 entradas en formato `g16` y 48 en `fp8` mediante `quantization_config.module_formats`.

Se mantienen en bf16 `embed_tokens`, `lm_head`, todas las normas, `in_proj_a`/`in_proj_b`, la torre de visión, `conv1d` y el módulo MTP. La decisión de dejar las capas 48-63 del MLP en 8 bits está medida empíricamente: a igualdad de bits, invertirlos en el último cuarto del MLP es unas 3 veces más efectivo que invertirlos en atención. El autor documenta además que a 16k tokens la Hessiana de `down_proj` tiene una autocorrelación split-half de 0,67, es decir, la mitad es ruido, lo que motiva el uso de 256k tokens de calibración. El repositorio incluye las herramientas de reproducción (`quantize.py`, `build_tail.py`, `conv_to_hf.py`, `eval_kld.py`) en `kernels/w4a8/tools/`.

## Capacidades

- Generación de texto conversacional y razonamiento, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de visión: la torre de visión se conserva en bf16, por lo que el modelo mantiene capacidades multimodales de entrada de imagen.
- Tool calling y function calling: el autor documenta el parser `qwen3_coder` en la línea de lanzamiento de SGLang.
- Razonamiento multi-paso con parser de razonamiento `qwen3` (etiquetas think).
- Decodificación especulativa MTP (multi-token prediction) integrada, con configuración 5-1-6.
- Contexto largo nativo de 262.144 tokens, verificado end-to-end.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del checkpoint no están listados).

## Casos de uso

- Despliegue de inferencia de contexto largo en GPUs Blackwell de gama profesional: con 10,46 GiB de pesos por rango en TP=2 y 262k de contexto, permite servir conversaciones o documentos muy largos en dos RTX PRO 4000 sin recurrir a fp8 de 8 bits.
- Atención al cliente automatizada multi-turno: el contexto nativo de 262.144 tokens permite mantener historiales extensos y documentación de referencia en la misma ventana, con decodificación a 52 tok/s en B=1 y ~310 tok/s en B=8.
- Generación de código en pipelines internos: el soporte de tool calling con parser `qwen3_coder` y el modo de razonamiento permiten integrarlo en flujos de agente que invocan herramientas y ejecutan pasos encadenados.
- Procesamiento de documentos con imágenes: la torre de visión en bf16 permite tareas de extracción y descripción sobre capturas o páginas escaneadas, combinando entrada visual con contexto textual largo.
- Servicio de razonamiento por lotes con throughput alto: en B=8 el checkpoint alcanza ~310 tok/s frente a 92 tok/s del fp8 oficial, adecuado para colas de generación donde el coste por token pesa más que la latencia del primer token.
- Evaluación e investigación de cuantización FP4: el repositorio incluye el harness de KLD y las herramientas de reproducción, útil para estudiar políticas de asignación de bits por módulo en modelos grandes.
- Prototipado en estaciones de trabajo con RTX 50: al caber en 10,46 GiB por rango, permite ejecutar un modelo de 17.700 millones de parámetros con contexto largo en hardware de consumo profesional.

## Benchmarks y rendimiento

Calidad medida como KLD teacher-forced contra el base bf16, 32 ventanas de 1024 tokens sobre wikitext-103:

| Configuracion | bits/peso | KLD (solo pesos, act. bf16) | KLD desplegado (act. fp8) | Top-1 |
|---|---|---|---|---|
| Este checkpoint | 5,116 | 0,008587 | 0,011179 ± 0,000505 | 0,9536 |
| e2m1 g16 uniforme | 4,500 | 0,011767 | 0,014688 | 0,9462 |
| fp8 oficial (W8A8) | 8,01 | no disponible | 0,003453 | 0,9753 |
| NVFP4 (W4A4) publicado | 5,847 | no disponible | 0,018730 | no disponible |

Rendimiento medido en 2× RTX PRO 4000 Blackwell, TP=2, SGLang, caché KV fp8:

| Metrica | Este checkpoint | fp8 oficial |
|---|---|---|
| Decode, B=1 | 52 tok/s (122 con MTP especulativo 5-1-6) | 37,6 tok/s |
| Decode, B=8 | ~310 tok/s | 92 tok/s |
| TTFT, 2048 tokens | 852-862 ms | 538 ms |
| Pesos por rango | 10,46 GiB | 14,4 GiB |
| Contexto | 262.144 verificado | 262.144 |

No se ejecutó ninguna suite de benchmarks estándar (GSM8K, MMLU, HumanEval) sobre este checkpoint, según declara el propio autor.

## Requisitos de hardware

- GPU exclusivamente sm_120: RTX 50 y RTX PRO Blackwell. El kernel no está probado en otras arquitecturas.
- VRAM estimada: 10,46 GiB de pesos por rango con TP=2 (20,92 GiB totales de checkpoint); a ello se suma la caché KV en fp8 e4m3, que con 262k de contexto requiere reservar espacio adicional (el autor advierte que sin los parches MTP se pierden ~132k tokens de pool KV).
- GPU recomendadas: 2× RTX PRO 4000 Blackwell para TP=2; no hay datos de despliegue en A100 o H100 porque el kernel es sm_120.
- Cabe en GPU de consumo de la familia RTX 50 con suficiente VRAM; no es compatible con generaciones anteriores por limitación del kernel.
- Despliegue: únicamente SGLang parcheado (rama `w4a8`, commit upstream `0d5fe00b1c`, tag `v0.1-w4a8`), con CUDA 12.9+, gcc-14 y compilación con `compute_120f/sm_120f`. No hay ruta W4A8 e2m1 en vLLM para este esquema.
- Latencia y throughput: TTFT de 852-862 ms para 2048 tokens; decodificación de 52 tok/s en B=1 y ~310 tok/s en B=8. El prefill es aproximadamente 1,6 veces más lento que fp8 porque la MMA FP4 requiere dos instrucciones por paso K en lugar de una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A8 (este) | 17,76 B | 262.144 | W4A8 e2m1 g16 + fp8 parcial | Apache 2.0 | Solo SGLang parcheado, solo sm_120; KLD desplegado 0,011179 |
| Qwen3.8-27B fp8 oficial | 17,76 B | 262.144 | W8A8 fp8 | Apache 2.0 | KLD 0,003453; 37,6 tok/s en B=1; 14,4 GiB por rango |
| Cuantización NVFP4 (W4A4) publicada del mismo base | 17,76 B | no disponible | W4A4 NVFP4 | no disponible | KLD 0,018730 a 5,847 bits/peso; 1,67× peor que este checkpoint en el mismo harness |

## Limitaciones y advertencias

- No funciona en SGLang estándar, vLLM ni transformers: requiere la rama `w4a8` del repositorio del autor. Sin el parche, los pesos no cargan.
- Compatibilidad restringida a sm_120; no probado en otras arquitecturas. Compilar con `sm_120` simple genera stubs trampa en los átomos CUTLASS, hay que usar `compute_120f/sm_120f`.
- La calidad solo se midió como KLD sobre una única porción de wikitext-103 más pruebas de humo. No hay resultados de GSM8K, MMLU ni HumanEval, por lo que el impacto en tareas concretas de razonamiento o código no está cuantificado.
- La caché KV en fp8 e4m3 usa un cast plano: el checkpoint no incluye escalas KV calibradas, lo que puede afectar a la fidelidad en contextos muy largos.
- El identificador de esquema en las configuraciones es históricamente `w4a8_e2m1_g32` aunque el checkpoint es grupo 16; conviene no confundirlos al revisar configuraciones.
- Sin los dos arreglos MTP de la rama, el draft duplica `embed`/`lm_head` y se pierden ~132k tokens de pool KV, con lo que el contexto de 262k deja de caber.
- Riesgo de alucinación y sesgos: no documentados específicamente para este checkpoint; hereda los del modelo base Qwen3.8-27B, no descritos en la información disponible.
- Idiomas soportados no declarados en la model card; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no oficial de SGLang implica asumir el mantenimiento y la validación de ese parche en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arndtdv/Qwen3.8-27B-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- SGLang parcheado (rama `w4a8`, tag `v0.1-w4a8`): https://github.com/arndtdv/sglang
- Documentación del parche: `W4A8.md` en la rama `w4a8` del repositorio anterior
- Herramientas de reproducción: `kernels/w4a8/tools/` (con `tools/README.md`) en la misma rama
