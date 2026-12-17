# Alextsmail/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold

## Resumen

GLM-5.3-Flash Dense EXL3 K6/K8 Add-on (EAQ Dense v3) es un paquete de cuantizacion complementario de 6,26 GiB publicado por el usuario Alextsmail para el modelo base zai-org/GLM-5.3-Flash. No es un modelo independiente: es un add-on que sustituye las proyecciones densas y el `lm_head` del checkpoint cuantizado Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold, manteniendo intactos los 164 GiB de expertos enrutados del modelo original.

El paquete cuantiza 316 modulos (1.264 tensores) con una media de 6,87 bits por peso (bpw): 119 proyecciones criticas (residuales, cuellos de botella y salida) a 8 bpw y 197 proyecciones decodificables a 6 bpw. La calibracion se realizo de forma secuencial capa por capa con 327.680 tokens reales (160 x 2.048) sobre el checkpoint EXL3 de 4 bpw, con codebook `mul1` y refit conjunto de escalas `su`/`sv`.

Su relevancia radica en que permite ejecutar GLM-5.3-Flash con calidad cercana a BF16 (paridad estadistica en HumanEval: 96,0 % frente a 95,9 %) en hardware de consumo profesional como 2x NVIDIA DGX Spark, con un contexto de 512K mediante pool de KV paginado en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con expertos enrutados (MoE) en el modelo base; el add-on cuantiza solo proyecciones densas y `lm_head` |
| Parametros totales | No disponible (el add-on pesa 6,26 GiB; el checkpoint base completo ocupa 164 GiB en expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | 512K (configurado con pool de KV paginado FP8 E4M3, 3.411 paginas) |
| Tipos de cuantizacion | EXL3 K8 (8 bpw) y K6 (6 bpw); media 6,87 bpw; codebook `mul1`; trellis + `suh`/`svh` |
| Idiomas soportados | No disponibles (calibracion multilingue con code, wiki, C4, tecnico y multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (`dense-exl3-eaq-v3.safetensors` 5,67 GiB + `dense-exl3-lmhead-eaq-v3.safetensors` 605,3 MiB) |

## Arquitectura y entrenamiento

El add-on se acopla al loader opt-in `TF_GLM_DENSE_EXL3` de TensorFold (PR #6249) y se calibra directamente sobre el checkpoint Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold. La cuantizacion es secuencial, capa por capa, capturando matrices Hessian a traves de los expertos enrutados EXL3 de 4 bpw de Mia con enrutamiento top-8 normal. El dataset de calibracion consta de 327.680 tokens reales (160 x 2.048) repartidos entre codigo, wiki, C4, textos tecnicos y multilingues, sin ruido sintetico.

La asignacion de precision es quirurgica: las 119 proyecciones no agrupadas (MLP densos L0-L2, `o_proj`, `shared_experts.down_proj`, `q_a_proj`, `kv_a_proj_with_mqa`) suben a K8 con un error proxy medio de 0,000008, mientras que las 197 proyecciones elegibles para `group5` (KDA `q`/`k`/`v` cuantizadas individualmente, `q_b_proj`, `shared_experts.gate`/`up`) se mantienen en K6 con error medio 0,000078. El `lm_head` se calibra sobre los estados ocultos finales post-L44 con `proxy_err = 0,000009`. Se preserva la ruta de decodificacion agrupada `tf_exl3_group5` y el prefill nativo en Tensor Core `dsv41_pfdense_k{12,16}`.

## Capacidades

- Generacion de texto y codigo con calidad estadisticamente equivalente a BF16 en HumanEval (96,0 % frente a 95,9 %).
- Razonamiento y resolucion de tareas de programacion con verificacion de ejecucion (172 tareas combinadas, 96,2 %).
- Soporte multilingue en generacion de codigo (100 % en tareas francesas).
- Ejecucion con decodificacion especulativa y verificacion byte-exacta de TensorFold.
- Contexto largo de hasta 512K tokens mediante pool de KV paginado en FP8 E4M3.
- Compatibilidad con modo thinking on/off (los benchmarks se ejecutaron con thinking off).
- Tool calling y capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el add-on mantiene paridad BF16 en HumanEval (96,0 %) con 96,6 tok/s agregados, lo que permite integrarlo en pipelines de revision y autocompletado sin degradar la calidad respecto al modelo sin cuantizar.
- Despliegue en hardware de consumo profesional: con 6,26 GiB adicionales sobre el checkpoint base, el modelo completo cabe en 2x NVIDIA DGX Spark (GB10) con TP=2 sobre ConnectX-7 RoCE, habilitando inferencia local de un modelo de 164 GiB en expertos.
- Atencion al cliente con contexto largo: los 512K tokens de ventana con pool de KV paginado permiten conversaciones multi-turno extensas con 3 streams concurrentes de 524K y 10 GiB de cache de prompt.
- Generacion de codigo multilingue: el 100 % en tareas francesas verificadas por ejecucion lo hace adecuado para entornos con requisitos de idioma no ingles.
- Evaluacion de calidad de cuantizacion: el paquete sirve como referencia reproducible (script `tools/quantize_dense_eaq_v3.py`) para investigar tecnicas EAQ (Expert-Aligned Quantization) sobre modelos MoE.
- Servicio de inferencia de alto rendimiento: 101 tok/s en decodificacion estructurada y 50,1 tok/s en prosa inglesa sobre DGX Spark, adecuado para aplicaciones interactivas con latencia controlada.
- Investigacion en cuantizacion: la comparativa de NLL emparejado por token (1.051 tokens, 12 dominios) y las metricas MAE/RMSE permiten validar tecnicas de cuantizacion frente a baselines RTN Q6 y Q8.

## Benchmarks y rendimiento

| Benchmark | Muestras | EAQ Dense v3 | Referencia | Delta |
|---|---:|---:|---:|---:|
| HumanEval (N=5, T=0,7) | 820 | 96,0 % | 95,9 % (BF16 dense) | +0,1 pts [-1,2, +1,5] |
| Codigo frances (N=5, T=0,7) | 40 | 100,0 % | 100,0 % (BF16 dense) | +0,0 pts |
| Combinado 172 tareas (N=5) | 860 | 96,2 % (857/860 stop, 96,6 tok/s) | 96,0 % (BF16 dense) | +0,1 pts [-1,2, +1,4] |
| HumanEval greedy (T=0) | 164 | 95,1 % | 95,7 % (MiaAI HF card) | varianza de muestra unica |
| NLL medio emparejado (1.051 tokens, 12 dominios) | - | 1,50665 | 1,50609 (BF16/Q8) | +0,00056 ± 0,00470 (0,12 sigma) |
| Token MAE vs BF16 | - | 0,07150 | 0,00000 | -18,3 % vs Q6 RTN |
| Token RMSE vs BF16 | - | 0,15229 | 0,00000 | -15,1 % vs v2 |
| Max abs Delta NLL | - | 1,3939 | 0,0000 | -32,3 % vs v2 |
| `quality.py` 4-passage NLL | - | 0,74507 | 0,75353 (Q8 ref) | mejora sobre Q8 |
| 10 preguntas greedy | 10 | 10/10 | 10/10 (Q8 ref) | paridad |
| Frances `end_of_turn` | 48 | 2/48 (P mean 0,86) | 1/48 (BF16 ref) | - |

Throughput en 2x DGX Spark (TP=2, ConnectX-7 RoCE):

| Metrica | EAQ Dense v3 (512K FP8 paged) | EAQ Dense v2 | MiaAI 1104 Q8 |
|---|---:|---:|---:|
| Decode estructurado (mediana de 3) | 101,0 tok/s | 104,5 tok/s | ~89,7 tok/s |
| Decode prosa inglesa (mediana de 3) | 50,1 tok/s | 52,4 tok/s | ~34,5-39,5 tok/s |
| Decode codigo frances (mediana de 3) | 65,1 tok/s | 66,4 tok/s | ~62,0 tok/s |

## Requisitos de hardware

- VRAM para el add-on: 6,26 GiB adicionales sobre el checkpoint base de 164 GiB en expertos (total aproximado 170 GiB para el modelo completo).
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10 `sm_121`) con TP=2 sobre ConnectX-7 RoCE, configuracion verificada en produccion.
- Consumer GPU: no cabe en una unica GPU de consumo; requiere al menos 2 unidades DGX Spark o hardware con memoria agregada equivalente.
- Opciones de despliegue: TensorFold Zig v1.3.8+ con loader `TF_GLM_DENSE_EXL3` (PR #6249); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 101,0 tok/s en decodificacion estructurada, 50,1 tok/s en prosa inglesa, 65,1 tok/s en codigo frances (medianas de 3 ejecuciones).
- Contexto: 512K con pool de KV paginado FP8 E4M3, 3.411 paginas, 3 streams concurrentes de 524K y 10 GiB de cache de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EAQ Dense v3 (este add-on) | 6,26 GiB densos + 164 GiB expertos | 512K | HumanEval 96,0 %; NLL 1,50665 | MIT | Hugging Face (0 descargas) |
| EAQ Dense v2 | 9x K8 + 307x K6 | 512K | NLL 1,50926; RMSE 0,17935 | No disponible | Hugging Face |
| MiaAI denseq6 (RTN Q6) | Q6 | No disponible | NLL 1,50565; MAE 0,08749 | No disponible | Hugging Face |
| MiaAI 1104 Q8 | Q8 | No disponible | NLL 0,75353 (quality.py); ~89,7 tok/s estructurado | No disponible | Hugging Face |
| TensorFold BF16 dense | BF16 | No disponible | HumanEval 95,9 % | No disponible | Referencia interna |

## Limitaciones y advertencias

- El add-on no es autonomo: requiere el checkpoint base Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold (164 GiB) y el loader `TF_GLM_DENSE_EXL3` de TensorFold para funcionar.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion de la comunidad ni issues reportados.
- El rendimiento de decodificacion en prosa inglesa (50,1 tok/s) es inferior al de decodificacion estructurada (101,0 tok/s), lo que puede afectar aplicaciones conversacionales.
- La comparativa de calidad se limita a HumanEval, tareas francesas y NLL emparejado en 1.051 tokens; no se han publicado resultados en MMLU, GSM8K ni otros benchmarks generales.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles formalmente; la calibracion incluye datos multilingues pero no se especifica la cobertura.
- Restricciones de licencia: MIT para el add-on, pero la licencia del modelo base zai-org/GLM-5.3-Flash debe verificarse por separado para uso comercial.
- La cuantizacion K6 en 197 proyecciones introduce un error proxy medio de 0,000078 frente a 0,000008 en las K8; el impacto en tareas sensibles a precision no esta cuantificado.
- El contexto de 512K depende de la configuracion especifica de pool de KV FP8 y de TensorFold Zig v1.3.8+; otras configuraciones pueden reducir la ventana efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/Alextsmail/GLM-5.3-Flash-Dense-EXL3-K6-TensorFold
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint cuantizado base: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- PR TensorFold #6249: https://github.com/ashhart/TensorFold/pull/6249
- Receta 2x DGX Spark Zig: https://github.com/Alexbob0/glm53-flash-tensorfold-zig-2x-dgx-spark
