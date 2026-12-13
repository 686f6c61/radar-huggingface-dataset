# jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un **borrador (draft) para decodificacion especulativa** derivado de Qwen4-35B-A3B. El autor, jnjn, ha publicado una compilacion local modificada del checkpoint `RadixArk/Qwen4-35B-A3B-Dflash2`, pensada para servirse con vLLM sobre una NVIDIA DGX Spark (GB10, SM121a) en lugar de SGLang. El modelo base es Qwen/Qwen4-35B-A3B, un MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador.

La pieza que se distribuye aqui es el drafter DFlash2: un transformer pequeno de 5 capas causales GQA que propone tokens en paralelo para que el modelo objetivo los verifique. La compilacion local aplica cuantizacion NVFP4 (W4A16, group_size 16) a las capas del drafter y al lm_head, ademas de un recorte de vocabulario de 248.320 a 98.304 entradas con un mapeo `d2t` que reconstruye los ids originales. El resultado es un fichero de 575 MiB (602.897.092 bytes) frente a los 665 MiB de la version anterior.

Su relevancia es practica: permite acelerar la inferencia de Qwen4-35B-A3B en hardware Blackwell de gama workstation reduciendo el coste de memoria del borrador y manteniendo coherencia de logits con el modelo objetivo. No obstante, requiere un plugin propietario del autor (`qwen4-dflash-plugin`) y no es un modelo autonomo: sin el target no genera nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (declarada como `DFlash2DraftModelVocaTrimJ`), 5 capas causales GQA |
| Parametros totales | 596.583.680 (safetensors del repo local); 395.158.784 en el checkpoint BF16 upstream |
| Parametros activos | no disponible (el drafter no es MoE; el target Qwen4-35B-A3B declara 3B activos por su identificador) |
| Longitud de contexto | 1.048.576 posiciones configuradas; evaluado a 40.960 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1, group_size 16, escalas de grupo FP8-E4M3 y escala global FP32); lm_head en NVFP4 en v0.4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un fichero para el drafter; plugin Python aparte) |

Otros datos tecnicos: hidden size 2.048, 16 cabezas de query y 2 de KV, atencion con ventana deslizante de 2.048 tokens, anchura de verificacion de 8 tokens (1 ancla + 7 propuestas), selector de rango 256 con top-k 16, capas auxiliares del target `[19, 23, 27, 31, 35]`, cache KV del drafter de 5.120 bytes por token en BF16 y vocabulario recortado de 98.304 entradas sobre las 248.320 del target.

## Arquitectura y entrenamiento

El drafter es un transformer causal pequeno con atencion GQA y ventana deslizante, disenado para proponer varios tokens por paso que el modelo objetivo verifica en paralelo. Toma estados ocultos de cinco capas intermedias del target (19, 23, 27, 31 y 35) mediante el mecanismo de "hyper-connection hidden-state taps" que aporta el plugin, y genera candidatos con un selector de rango 256 y top-k 16. La verificacion usa un ancho de 8 tokens.

La compilacion local no reentrena el modelo: parte del checkpoint BF16 upstream y aplica cuantizacion post-entrenamiento con TensorRT ModelOpt. En v0.4 el lm_head se re-cuantiza desde la fuente BF16 original a NVFP4 W4A16, con verificacion byte a byte de que las 98.304 filas mapeadas por `d2t` coinciden con el lm_head NVFP4 del modelo principal, de modo que los logits de drafter y target se mantienen consistentes. El recorte de vocabulario conserva los tokens BPE base `[0, 98028)` y el bloque especial final `[248044, 248320)`, descartando el bloque intermedio `[98028, 248044)`. No se documentan datos de entrenamiento, numero de tokens ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens por paso de verificacion (1 ancla y 7 propuestas) para acelerar la generacion del target Qwen4-35B-A3B.
- Generacion de texto por delegacion: el drafter no tiene embedding, tokenizer ni chat template propios; los hereda del modelo objetivo.
- Razonamiento y matematicas: las evaluaciones cubren GSM8K, MATH-500 y AIME 2026 con modo thinking activado.
- Generacion de codigo: evaluado en HumanEval y MBPP.
- Conversacion multi-turno: evaluado en MT-Bench con 80 conversaciones (160 turnos).
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio en este repositorio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el drafter incrementa los tokens aceptados por paso (hasta 5,8 en GSM8K en modo greedy), lo que reduce el numero de pasos de verificacion y el coste por token generado en despliegues con vLLM.
- Despliegue en estaciones DGX Spark (GB10): la cuantizacion NVFP4 y el recorte de vocabulario reducen el fichero del drafter a 575 MiB, lo que permite mantener target y drafter residentes en memoria unificada de 128 GB.
- Servicio de razonamiento matematico: con una longitud aceptada media de 5,017 en MATH-500 y 3,982 en AIME 2026 a temperatura 1,0, es adecuado para pipelines de resolucion de problemas donde la latencia domina.
- Asistencia de codigo en IDE o CI: las metricas en HumanEval (4,519) y MBPP (4,521) a temperatura 1,0 indican buen aprovechamiento en generacion de parches y autocompletado, integrable en pipelines de revision automatizada.
- Chat conversacional de baja latencia: aunque MT-Bench muestra menor aceptacion (2,785 a temperatura 1,0), sigue aportando aceleracion en dialogos multi-turno con contexto largo, hasta 40.960 tokens evaluados.
- Investigacion en decodificacion especulativa: sirve como banco de pruebas reproducible para comparar estrategias de cuantizacion del lm_head (MXFP8 frente a NVFP4) y su impacto en la tasa de aceptacion.
- Evaluacion de coherencia drafter-target: el mapeo `d2t` y la verificacion byte a byte permiten estudiar como afecta el recorte de vocabulario a la calidad de las propuestas.

## Benchmarks y rendimiento

Los datos publicados miden la longitud aceptada (`AL`: tokens de salida divididos entre pasos de verificacion) sobre 2.430 llamadas con contexto de servicio de 40.960 tokens, modo thinking y plantilla de chat por defecto.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Agregado (6 datasets) | 2.430 | 4,354 | 4,664 |

La columna T=1.0 uso temperature=1.0, top_p=0.95 y top_k=20. No se publican resultados de calidad del modelo objetivo (MMLU, exactitud en GSM8K, pass@1 en HumanEval) en la informacion disponible, solo metricas de aceptacion del drafter.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 575 MiB en NVFP4 (602.897.092 bytes); la version BF16 upstream ocupa mas (665 MiB el fichero local previo, con lm_head en MXFP8).
- Cache KV del drafter: 5.120 bytes por token en BF16, unos 5 MiB por cada 1.000 tokens de contexto.
- Hardware objetivo declarado: NVIDIA DGX Spark con GB10 (SM121a). El plugin y el build estan adaptados a esa plataforma.
- GPU recomendadas: GB10 para el caso documentado; otras GPU Blackwell con soporte NVFP4 en vLLM son compatibles en teoria, pero no estan verificadas en la informacion disponible.
- No cabe como modelo autonomo en GPU de consumo: necesita el target Qwen4-35B-A3B completo, que exige mucha mas memoria (el target NVFP4 de referencia es `RadixArk/Qwen4-35B-A3B-NVFP4`).
- Despliegue: vLLM con el plugin `qwen4-dflash-plugin` instalado con `pip install -e plugin/`; el upstream documenta SGLang. No hay soporte indicado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la ganancia se expresa como longitud aceptada por paso (hasta 5,8 en GSM8K greedy).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Cuantizacion | Licencia | Servidor |
|---|---|---|---|---|---|---|
| Este repo (DFlash2 VocaTrim v0.4) | Draft especulativo | 596.583.680 | 1.048.576 | NVFP4 W4A16 | no disponible | vLLM + plugin |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Draft especulativo | 395.158.784 | 1.048.576 | BF16 | no disponible | SGLang |
| Qwen/Qwen4-35B-A3B | MoE generativo (target) | 35B totales / 3B activos | no disponible | BF16 y variantes | no disponible | vLLM, SGLang |
| RadixArk/Qwen4-35B-A3B-NVFP4 | MoE generativo cuantizado (target) | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | vLLM |

La comparativa directa con otros drafters (Eagle3, Medusa) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target Qwen4-35B-A3B no puede generar texto, ya que carece de embedding, tokenizer y cabeza de salida propios.
- Dependencia de un plugin de terceros: el servicio exige `qwen4-dflash-plugin`, alojado en el repositorio del autor, que no modifica vLLM pero amplia su comportamiento; su mantenimiento y compatibilidad futura no estan garantizados.
- Build local no oficial: el autor advierte explicitamente de que no es el checkpoint BF16 upstream tal cual, por lo que los resultados pueden diferir de la referencia.
- Evaluacion limitada en contexto: las pruebas usan 40.960 tokens y no establecen la calidad de aceptacion a la longitud maxima configurada de 1.048.576.
- Recorte de vocabulario: se descartan 150.016 ids intermedios; el mapeo `d2t` debe aplicarse correctamente o los logits seran inconsistentes.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue del drafter.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al heredar el comportamiento del target, cualquier sesgo de este se propaga.
- Rendimiento dependiente del hardware: el build esta ajustado a SM121a (GB10); en otras arquitecturas el soporte NVFP4 y del plugin puede no funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio del plugin y build SM121a: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Target NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
