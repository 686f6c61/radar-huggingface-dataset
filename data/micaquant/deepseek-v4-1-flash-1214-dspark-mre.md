# MicaQuant/DeepSeek-V4.1-Flash-1214-DSpark-MRE

## Resumen

DeepSeek-V4.1-Flash-1214-DSpark-MRE es un módulo drafter de decodificación especulativa (DSpark, formato `dflash`) para el modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuantizado por MicaQuant mediante su método Mica Routed-Expert (MRE). No es el modelo principal de DeepSeek: es un componente auxiliar que predice varios tokens por adelantado mientras el modelo troncal los verifica, aceptando los aciertos en un solo paso y descartando los fallos sin alterar la distribución de salida verificada.

El drafter oficial en `BF16+MXFP4` ocupa 8,506 GB; esta versión lo reduce a 4,140 GB (−51,3 %, 2,325 bpw efectivos) combinando GPTQ con Hessiana exacta de 256 columnas por experto en los expertos enrutados con un backbone denso `SmartQ6K` ponderado por activaciones. Según el autor, conserva el 99,7 % de la retención de borradores estocástica y el 100,1 % en greedy respecto al drafter oficial, y acelera la decodificación hasta un 13,9 % en GPU de 16 GB.

Su relevancia práctica es de gestión de memoria: en GPUs de 12–16 GB, liberar 4,37 GB del drafter permite mantener más expertos calientes en VRAM y reduce a la mitad el derrame del drafter a CPU, algo especialmente sensible con contexto de 512K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE enrutado (drafter de decodificacion especulativa DSpark/`dflash`); backbone denso con cuantizacion hibrida |
| Parametros totales | 14.225.362.146 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona escenarios de 512K en el modelo troncal) |
| Tipos de cuantizacion | `IQ2_XXS` en expertos enrutados; backbone denso `SmartQ6K`; mezcla de `Q6_K`, `Q8_0`, `BF16` y `F32`; GPTQ con Hessiana de 256 columnas por experto; `imatrix` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo: `DeepSeek-V4.1-Flash-1214-DSpark-MRE-IQ2_XXS.gguf`, 4,140 GB, 2,325 bpw) |

## Arquitectura y entrenamiento

El módulo es un drafter MoE enrutado que acompaña al modelo troncal `DeepSeek-V4.1-Flash-1214`. En cada ronda de generación propone varios tokens; el modelo principal los verifica y acepta el prefijo coincidente, de modo que la salida final mantiene la distribución verificada (el autor lo describe como "lossless"). La cuantización MRE aplica GPTQ con Hessiana exacta de 256 columnas por experto a los expertos enrutados (9,12 MB por experto frente a 18,80 MB del oficial, 2,06× menor) y un backbone denso `SmartQ6K` ponderado por activaciones, con `imatrix`. El backbone no-experto residente en VRAM baja de 1.281,6 MB a 630,7 MB (−50,8 %). El peso `conf_proj.weight` se mantiene bit-exacto, por lo que los umbrales por defecto (`conf=0.12`, `cum=0.50`) son directamente compatibles sin recalibrar.

No se dispone de datos sobre el entrenamiento del drafter original (número de tokens, composición del dataset, uso de RLHF/DPO). El autor indica que la cuantización se validó con `--sampler-test 200` (4/4 PASS) y sobre 882 ventanas offline: 92,40 % de acuerdo Top-1 y 0,9828 de similitud coseno frente al drafter oficial.

## Capacidades

- Decodificación especulativa: predice varios tokens por ronda para que el modelo troncal los verifique; los desajustes se descartan sin cambiar la distribución de salida.
- Compatibilidad troncal-agnóstica: funciona con cualquier cuantización GGUF de `DeepSeek-V4.1-Flash-1214` (`FP8`, `Q8_K_XL`, `Q4_K_XL`, `Q3`, `IQ2_XS`, `GSQ-RCO`, `UD-IQ1_M` de Unsloth, etc.).
- Integración directa: mismos umbrales por defecto que el drafter oficial, sin recalibración.
- Modo conversacional: la model card lo etiqueta como `conversational` y `endpoints_compatible`.
- No es un modelo generativo autónomo: no razona, no sigue instrucciones ni genera texto por sí mismo; su única función es proponer borradores para acelerar la decodificación del modelo principal.

## Casos de uso

- Despliegue en GPU de 12–16 GB (RTX 4060 Ti, 5060 Ti, 5070 Ti 16 GB, 4080): el ahorro de 4,37 GB de VRAM permite mantener más expertos del modelo troncal calientes en GPU y reduce el derrame del drafter a CPU, con ganancias verificadas de +10,4 % a +13,9 % en RTX 5070 Ti 16 GB.
- Inferencia con contexto largo (512K): al reducir el backbone residente a 630,7 MB y el derrame de CPU del 20,1 % al 10,2 %, el drafter deja más presupuesto de VRAM para la caché KV del modelo principal.
- Servidores con 24–32 GB (RTX 3090, 4090, 5090): libera 4,37 GB de RAM/almacenamiento con el 99,7 % de fidelidad y deja margen para asignaciones mayores de `DS4_DRAFT_VRAM` y caché KV.
- Reducción de tamaño de descarga y almacenamiento: el artefacto pasa de 8,51 GB a 4,14 GB, útil en entornos con cuotas de disco o despliegues en contenedores.
- Aceleración de pipelines de chat interactivo: con temperatura 1,0 y `top_p=1,0`, la tasa de aceptación pura del drafter es del 80,3 % frente al stock ajustado, lo que reduce la latencia por ronda un 15,8 %.
- Evaluación comparativa de cuantizaciones: sirve como pieza fija al medir el impacto de distintas cuantizaciones del tronco (`UD-IQ1_M`, `Q4_K_XL`, etc.) sin que el drafter introduzca variación.

## Benchmarks y rendimiento

Datos relativos publicados por el autor (RTX 5070 Ti 16 GB, 96 GB DDR5, Ryzen 7 9700X, Windows 11, `maya-ds4` con ajustes de tronco sin pérdida, muestreo estocástico `temp=1.0, top_p=1.0`, umbrales `conf=0.12` y `cum=0.50`):

| Métrica | Oficial DSpark | MRE (`IQ2_XXS`) | Cambio |
|---|---:|---:|---:|
| Tamano de archivo | 8,506 GB | 4,140 GB | −51,3 % |
| Precision efectiva | MXFP4 + BF16 | 2,325 bpw | Hibrida |
| Backbone no-experto en VRAM | 1.281,6 MB | 630,7 MB | −50,8 % |
| Tamano por experto enrutado | 18,80 MB | 9,12 MB | 2,06× menor |
| Retencion offline (882 ventanas) | 100,0 % | 99,7 % estoc. / 100,1 % greedy | 92,40 % Top-1, 0,9828 coseno |

| Tronco y contexto | vs. sin drafter | vs. stock por defecto | vs. stock mismo ajuste | Latencia por ronda | Derrame CPU del drafter | Tasa de aceptacion pura |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-IQ1_M`, 32K (8 prompts, estoc.) | +25,6 % | +11,9 % | +10,4 % | −15,8 % | 20,1 % → 10,2 % (−49,3 %) | 80,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son mediciones de velocidad y fidelidad del drafter, no de calidad del modelo troncal.

## Requisitos de hardware

- VRAM del drafter: 4,14 GB en disco; backbone residente en VRAM de 630,7 MB; 9,12 MB por experto enrutado cargado.
- GPU de 12–16 GB (RTX 4060 Ti, 5060 Ti, 5070 Ti 16 GB, 4080): escenario recomendado por el autor; verificado en RTX 5070 Ti 16 GB.
- GPU de 24–32 GB (RTX 3090, 4090, 5090): ahorro de 4,37 GB con margen para `DS4_DRAFT_VRAM` y caché KV.
- Memoria unificada de 128 GB o más: reduce huella y descarga, pero la ganancia de velocidad suele ser menor.
- Despliegue: runtime `maya-ds4` del autor con ajustes `DS4_GEMM_F16=0`, `DS4_YOCO_CONE=0`, `DS4_IQ_FP8=0`, `DS4_DENSE_FP8=0`, `DS4_ATTN_FP8=0` y sin omisión de expertos; descarga con `hf download`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: −15,8 % de latencia por ronda y +10,4 % a +13,9 % de velocidad de decodificación frente al stock con los mismos ajustes en GPU de 16 GB; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Tamano | Precision | Fidelidad vs. oficial | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DSpark oficial (`BF16+MXFP4`) | 8,506 GB | MXFP4 + BF16 | 100 % (referencia) | MIT (segun el modelo base) | Hugging Face |
| **DSpark MRE (`IQ2_XXS`)** | 4,140 GB | 2,325 bpw hibrida | 99,7 % estoc. / 100,1 % greedy | MIT | Hugging Face |
| Sin drafter (`--dspark none`) | 0 GB | no aplica | no aplica | no aplica | integrado en el runtime |

No se dispone de información sobre otros drafters cuantizados comparables para DeepSeek-V4.1-Flash-1214.

## Limitaciones y advertencias

- No es un modelo completo: no genera texto ni responde instrucciones por sí solo; requiere el troncal `deepseek-ai/DeepSeek-V4.1-Flash-1214` y un runtime compatible con DSpark/`dflash`.
- Los benchmarks publicados son relativos y de un único banco de pruebas (RTX 5070 Ti 16 GB, Windows 11, `maya-ds4`); el propio autor indica que la optimización de runtime sigue en curso.
- La retención del 99,7 % implica una pérdida mínima de aceptación de borradores frente al drafter oficial; la salida verificada no cambia, pero la aceleración puede variar según el tronco y el contexto.
- La cuantización `IQ2_XXS` es de precisión muy baja (2,325 bpw); el autor la valida con pruebas de muestreo y ventanas offline, pero no hay evaluación independiente de terceros.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación; estos dependen del modelo troncal.
- Licencia MIT según los metadatos del Hub y la model card; conviene verificar las condiciones del modelo base antes de uso comercial.
- El repositorio tiene 16 descargas y 2 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MicaQuant/DeepSeek-V4.1-Flash-1214-DSpark-MRE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Descarga directa del GGUF: https://huggingface.co/MicaQuant/DeepSeek-V4.1-Flash-1214-DSpark-MRE/blob/main/DeepSeek-V4.1-Flash-1214-DSpark-MRE-IQ2_XXS.gguf
