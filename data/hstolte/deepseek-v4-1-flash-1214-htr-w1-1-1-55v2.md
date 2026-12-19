# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2 es una cuantizacion mixta de precision del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario hstolte. Se trata de una variante de la familia HTR-W1.1 que aplica un esquema de cuantizacion modular denominado "quarter-bit fractional trellis" con `generator="rdna24"`, orientado a hardware AMD RDNA 2.4 (Strix Halo, gfx1151). El modelo conserva el presupuesto de routed-MoE de la release base de 1.55 bpw (98,50 GiB estimados), pero redistribuye la asignacion de bits hacia capas identificadas como "Fisher-hot".

La relevancia de esta release radica en su enfoque de cuantizacion selectiva: 14 capas "hot" reciben el mismo plan por experto que la release de 1.65 bpw (archivos byte-identicos), 11 capas "quiet" se recodifican con menor precision (media `w13` K1.03, `w2` K1.46) y las 15 capas restantes permanecen identicas a la release base de 1.55 bpw. El objetivo es mantener el modelo dentro de 128 GB de memoria unificada, un requisito tipico de equipos con APU Strix Halo.

El repositorio ocupa 269,7 GB e incluye, ademas de los pesos cuantizados, componentes sin cuantizar (normas, routers y escalas en BF16/FP32), un draft de 3 capas DSpark-5 MTP a K2.00, tablas n-gram `lm4` de 4 bits para L1 y L14 (~55,3 GB cada una) y ficheros de calibracion (`hessians_dense/`, `routing_stats.safetensors`) para permitir intercambios sin recalibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con backbone transformer, draft DSpark-5 MTP y Engram SSD |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 mixed-precision, quarter-bit fractional trellis (`generator="rdna24"`); routed MoE a 1,5518 bpw de media (`w13` 1,4217 bpw, `w2` 1,8120 bpw); backbone K4/K5; draft K2.00; Engram `lm4` 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards con SHA-256 en `manifest.json`), componentes `unquantized/` en BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (familia V4.1-Flash-1214) con backbone transformer, expertos compartidos (`shared_experts/`) y un modulo Engram SSD que incorpora tablas n-gram de 4 bits (`lm4`) en las capas L1 y L14. Sobre esa arquitectura, esta release aplica cuantizacion HTR-W1.1 con asignacion diferenciada por capa:

- Capas hot boosteadas (`L01, L23, L27, L29–L39`, 14 capas): plan por experto identico a la release de 1.65 bpw, archivos byte-identicos.
- Capas quiet recortadas (`L04–L11, L16–L18`, 11 capas): recodificadas con K1.03 medio en `w13` y K1.46 en `w2` (frente a K1.52 de la release base).
- 15 capas restantes: byte-identicas a la release base de 1.55 bpw.

Los histogramas de niveles K para `w13` (K1.00: 5456, K1.25: 3393, K1.50: 2459, K1.75: 770, K2.00: 2203, K2.50: 1079) y `w2` (K1.00: 1554, K1.25: 3377, K1.50: 2122, K1.75: 1751, K2.00: 2663, K2.50: 2389, K3.00: 1504) documentan la distribucion de precision efectiva.

El backbone denso (`dense/`, `shared_experts/`) usa K5 en `head`, `shared_experts`, `attn.{wq_a,wkv,wo_b}` y `engram.wkv`, y K4 en `attn.wq_b` y `attn.wo_a.g0..7`. El draft consta de 3 capas DSpark-5 MTP a K2.00. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan en la informacion disponible).
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repo figura como no disponible).
- Decodificacion especulativa: si, mediante el draft de 3 capas DSpark-5 MTP incluido en `draft/`.
- Memoria n-gram / Engram SSD: si, con tablas `lm4` de 4 bits en L1 y L14 (~55,3 GB cada una).
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en APU Strix Halo: el modelo esta disenado para encajar en 128 GB de memoria unificada con un presupuesto de routed-MoE de 98,50 GiB, lo que permite ejecutar un MoE de gran tamano en equipos con GPU integrada RDNA 3.5 (gfx1151) sin GPU discreta.
- Servidores con memoria unificada de gran capacidad: el formato HTR-W1.1 con `generator="rdna24"` esta optimizado para kernels AMD, por lo que resulta adecuado en nodos con APU o GPUs RDNA donde el ancho de banda de memoria es el cuello de botella.
- Evaluacion comparativa de esquemas de cuantizacion: al compartir calibracion, backbone, draft y Engram con la release base de 1.55 bpw, permite medir el efecto de redistribuir bits hacia capas Fisher-hot frente a una asignacion uniforme.
- Experimentacion con decodificacion especulativa: el draft DSpark-5 MTP a K2.00 incluido permite probar tecnicas de speculative decoding sobre el modelo cuantizado.
- Pipelines de investigacion que requieren modelos MoE de gran escala con licencia permisiva: la licencia MIT del repo facilita su uso en entornos academicos y comerciales sin restricciones de redistribucion.
- Sustitucion sin recalibracion: los ficheros `hessians_dense/` y `routing_stats.safetensors` permiten intercambiar planes de cuantizacion entre las releases de la familia (1.55 base, 1.55v2, 1.65 bpw, K3Plus) sin repetir el proceso de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion de calidad (KL teacher-forced en float64 con vocabulario completo, Top-1, Top-5 y PPL sobre 16 documentos held-out de 1.024 tokens en 6 dominios, frente a la release oficial FP8/FP4) esta pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada: 98,50 GiB para el routed-MoE segun la model card; el repo completo ocupa 269,7 GB en disco, pero la memoria necesaria en inferencia depende de los componentes cargados (backbone, draft, tablas Engram).
- Memoria unificada: disenado explicitamente para encajar en 128 GB de memoria unificada (APU Strix Halo).
- GPU objetivo: AMD RDNA 2.4 / gfx1151 (Strix Halo); el generador de cuantizacion es `rdna24`.
- Compatibilidad con GPU consumer: no disponible; no se indica soporte para RTX 4090, A100 o H100.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Presupuesto routed MoE | Capas hot | Draft | Licencia | Repo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 (base 1.55 bpw) | 1,55 bpw | asignacion uniforme | 3 capas DSpark-5 MTP K2.00 | MIT | hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1 |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2 (este repo) | 1,5518 bpw | 14 hot boosteadas + 11 quiet recortadas | 3 capas DSpark-5 MTP K2.00 | MIT | hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2 |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw | 1,65 bpw | 14 hot boosteadas | 3 capas DSpark-5 MTP K2.00 | MIT | hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw |
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus | 3,125 bpw asimetrico K3/K4 | no disponible | no disponible | MIT | hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus |

No se dispone de datos de rendimiento comparativo entre estas releases en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion de calidad pendiente: no hay resultados publicados de KL, Top-1, Top-5 ni PPL frente a la release oficial FP8/FP4, por lo que la degradacion real de la cuantizacion no esta cuantificada.
- Hardware especifico: el generador `rdna24` y las etiquetas `strix-halo` / `gfx1151` indican que la cuantizacion esta optimizada para AMD RDNA 2.4; el rendimiento en otras arquitecturas no esta documentado.
- Repositorio muy grande: 269,7 GB, con tablas Engram de ~55,3 GB cada una; la descarga y el almacenamiento requieren planificacion.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones de la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, que no se detalla en la informacion disponible.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto efectiva tras la cuantizacion.
- Sin datos de sesgos ni riesgo de alucinacion especificos de esta release.
- Descargas y likes a cero en el momento de la consulta: release muy reciente (creada el 2026-12-19) sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.55v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release base 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Release 1.65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Release K3Plus: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-K3Plus
