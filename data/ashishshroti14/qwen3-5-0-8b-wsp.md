# ashishshroti14/Qwen3.5-0.8B-WSP

## Resumen

Qwen3.5-0.8B-WSP es una variante quirúrgica del modelo base Qwen/Qwen3.5-0.8B (873 millones de parametros, arquitectura hibrida Gated DeltaNet + Full Attention) desarrollada por ashishshroti14. Aplica una tecnica denominada Weight-Space Programming (WSP): una modificacion determinista de pesos sin gradientes, sin fine-tuning y sin RL que edita unicamente 131.072 de los 852.985.920 parametros del modelo (0,0154 %) en las capas 15 y 19.

El problema que resuelve es una patologia concreta del modelo base: en decodificacion greedy (temperatura 0), el modelo entra en bucles de repeticion dentro de las etiquetas think y no cierra el razonamiento, truncando la salida en el 99,77 % de los casos en GSM8K. El parche corrige esa patologia y mejora de forma sustancial el rendimiento en matematicas e instrucciones: GSM8K pasa de 12,36 % a 53,68 % y MATH-500 de 6,20 % a 28,00 %.

Es relevante porque demuestra que una intervencion de interpretabilidad mecanica sobre una fraccion minima de pesos puede sustituir a tecnicas de decodificacion forzada o penalizaciones de repeticion, y porque el efecto se mantiene incluso tras cuantizacion a 4 bits (NF4 y W4A16-RTN). El modelo mantiene la licencia Apache 2.0 del original y es un reemplazo directo en transformers, vLLM, SGLang y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + Full Attention (familia Qwen 3.5) |
| Parametros totales | 873.438.784 (metadatos Hub); 852.985.920 segun la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.5-0.8B: un transformer denso de la familia Qwen 3.5 que combina capas de Gated DeltaNet (atencion lineal con estado recurrente) con capas de Full Attention. El pipeline declarado en el Hub es image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto, aunque la model card no detalla la torre visual ni el numero de tokens de contexto.

No hay entrenamiento adicional en sentido clasico. La intervencion es una edicion de espacio de pesos con el metodo `col_steer_signed`: diagnostico contrastivo dentro de las etiquetas think sobre el residual stream, sin gradientes, seguido de steering condicional de columnas en `mlp.down_proj.weight` de las capas 15 y 19. Se modifican 64 columnas por capa (131.072 parametros en total, un 0,0154 %), con hiperparametros `alpha=0.6`, `think_weight=1.2` y `vec_source=resid_loop_dir`. El trabajo se inspira en Takehi et al. (MIT CSAIL, noviembre de 2026), "Sparks of Weight-Space Programming", y lo extiende a la familia Qwen 3.5. Se incluyen artefactos de reproducibilidad: `wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json` y `quant_audit_08b_4b.json`.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo think con cierre fiable de las etiquetas think (92,40 % en MATH-500 frente a 0,60 % del base).
- Razonamiento matematico: GSM8K y MATH-500 con mejoras de 21 a 41 puntos sobre el base.
- Seguimiento de instrucciones (IFEval) con generalizacion zero-shot fuera de distribucion.
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Mitigacion de bucles de repeticion en decodificacion greedy sin penalizaciones de repeticion en tiempo de inferencia.
- Compatibilidad con cuantizacion agresiva: el cierre de think se mantiene al 97-100 % en FP8, NF4 y W4A16-RTN.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de tokens ajustado: el modelo reduce la tasa de truncacion en GSM8K del 99,77 % al 30,33 % y los tokens medios de salida de 4089 a 2982, lo que abarata cada consulta en escenarios de resolucion de problemas paso a paso.
- Despliegue en GPU de consumo mediante cuantizacion 4-bit: con NF4 o W4A16-RTN el modelo mantiene el cierre de think al 99,7-100 %, por lo que es viable en tarjetas de 8-12 GB de VRAM sin romper el razonamiento.
- Evaluacion de interpretabilidad mecanica: los artefactos `wsp_patch.pt` y el escaner `weight-forensics` permiten reproducir el diagnostico y detectar ediciones de pesos de este tipo con cero forward passes.
- Asistentes conversacionales con decodificacion determinista: al funcionar limpiamente con `temperature=0` y `presence_penalty=0`, encaja en pipelines que requieren salidas reproducibles y auditables.
- Sustitucion directa en infraestructura existente: es drop-in replacement de Qwen3.5-0.8B en vLLM, transformers, SGLang y llama.cpp, sin cambios en el codigo de inferencia.
- Tareas de instrucciones estructuradas: la mejora en IFEval (de 12,20 % a 42,14 % en prompt-strict) lo hace adecuado para generacion de respuestas con formato controlado en entornos con recursos limitados.
- Investigacion sobre cuantizacion: el auditor de integridad a cuatro precisiones (BF16, FP8, NF4, W4A16-RTN) sirve como caso de estudio de como las ediciones de pesos sobreviven a la cuantizacion.

## Benchmarks y rendimiento

Evaluacion completa held-out, greedy (`temp=0`, `presence_penalty=0.0`, `max_tokens=4096`):

| Benchmark | Split | Qwen3.5-0.8B (base) | Qwen3.5-0.8B-WSP | Delta |
|---|---|---|---|---|
| GSM8K | Full Test (n=1319) | 12,36 % | 53,68 % | +41,32 pts |
| MATH-500 | Full Test (n=500) | 6,20 % | 28,00 % | +21,80 pts |
| IFEval (Prompt-Strict) | Full (n=541, zero-shot OOD) | 12,20 % | 42,14 % | +29,94 pts |
| IFEval (Inst-Strict) | Full (n=541, zero-shot OOD) | 23,26 % | 48,20 % | +24,94 pts |

Metricas de eficiencia y mitigacion de bucles:

| Metrica | Base | WSP-Patched |
|---|---|---|
| Truncacion GSM8K (`finish_reason=length`) | 99,77 % | 30,33 % |
| Tokens medios de salida en GSM8K | 4089,1 | 2981,7 |
| Truncacion MATH-500 | 99,40 % | 67,40 % |
| Tasa de cierre de think en MATH-500 | 0,60 % | 92,40 % |
| Truncacion IFEval | 99,45 % | 32,90 % |

Auditoria de cuantizacion (vLLM, greedy, `max_tokens=4096`, GSM8K n=300 y MATH-500 n=200):

| Precision | GSM8K Base -> WSP | Lift GSM8K | MATH-500 Base -> WSP | Lift MATH-500 | Cierre de think (GSM8K) |
|---|---|---|---|---|---|
| BF16 (referencia) | 13,7 % -> 56,3 % | +42,7 pts | 10,0 % -> 32,5 % | +22,5 pts | 0,3 % -> 98,3 % |
| FP8 (recomendado) | 15,7 % -> 50,3 % | +34,7 pts | 9,0 % -> 31,0 % | +22,0 pts | 1,3 % -> 97,3 % |
| NF4 4-bit (BitsAndBytes) | 13,7 % -> 39,0 % | +25,3 pts | 4,0 % -> 27,0 % | +23,0 pts | 0,0 % -> 100,0 % |
| W4A16-RTN 4-bit | 4,7 % -> 32,7 % | +28,0 pts | 5,0 % -> 18,5 % | +13,5 pts | 0,0 % -> 99,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en BF16 (tamano del repo), en torno a 0,9 GB en FP8 y menos de 0,6 GB en 4-bit, mas memoria para el contexto y el cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; para FP8 conviene Ada Lovelace o posterior (RTX 4090, L40S, H100); en 4-bit funciona en RTX 3060, RTX 4060, RTX 4070 o incluso GPUs integradas con suficiente memoria unificada.
- Cabe en GPU de consumo: si, en toda la gama RTX 30/40/50 con 8 GB o mas en BF16, y en tarjetas de 6-8 GB con cuantizacion 4-bit.
- Opciones de despliegue: vLLM (recomendado por el autor, con `dtype="bfloat16"`), transformers, SGLang y llama.cpp. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el modelo reduce los tokens medios de salida en GSM8K un 27 % respecto al base, lo que se traduce en menor coste por consulta a igualdad de hardware.
- Precision recomendada por el autor: BF16 o FP8; NF4 4-bit como alternativa cuando el base trunca al 100 % y se quiere mantener el cierre de think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP | 873 M (852,99 M editados 0,0154 %) | No disponible | 53,68 % | 28,00 % | Apache 2.0 | Hugging Face, 87 descargas |
| Qwen3.5-0.8B (base) | 873 M | No disponible | 12,36 % | 6,20 % | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B en NF4 4-bit | 873 M | No disponible | 39,0 % | 27,0 % | Apache 2.0 | Via cuantizacion local |
| Qwen3.5-0.8B en W4A16-RTN 4-bit | 873 M | No disponible | 32,7 % | 18,5 % | Apache 2.0 | Via cuantizacion local |

La comparativa con otros modelos de 0,8-1 B de otras familias (Llama, Gemma, SmolLM) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una edicion de investigacion con 87 descargas y 0 likes; no hay evidencia de validacion por terceros ni de uso en produccion a gran escala.
- Los benchmarks publicados se limitan a GSM8K, MATH-500 e IFEval; no hay datos de MMLU, HumanEval, tareas multimodales ni evaluaciones multilingues.
- La model card no documenta los idiomas soportados ni la longitud de contexto; ambos datos deben verificarse contra la model card de Qwen/Qwen3.5-0.8B antes de desplegar.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de tasas de alucinacion para esta variante.
- Sesgos: no se documentan analisis de sesgo; al derivar del base, hereda los sesgos de los datos de entrenamiento originales.
- La edicion de pesos es extremadamente pequena (0,0154 %) y especifica de esta patologia; el comportamiento fuera de las condiciones evaluadas (temperaturas altas, sampling con penalizaciones, contextos muy largos) no esta caracterizado.
- La tasa de truncacion en MATH-500 sigue siendo del 67,40 % tras el parche, por lo que el problema de bucles no esta eliminado por completo en tareas matematicas mas dificiles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo antes de integrarlo en produccion.
- Los artefactos de reproducibilidad (`wsp_patch.pt`, JSON de evaluacion) se distribuyen junto al modelo; su carga requiere confiar en el contenido del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-0.8B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Nota de investigacion (Weight Surgeon & Hybrid DeltaNet L26 Audit): https://ashishshroti14.github.io/notes/weight-surgeon/
- Codigo de Weight Surgery y cuantizacion 4-bit: https://github.com/ashishshroti14/weight-surgeon
- Escaner de forense de pesos (`weight-forensics`): https://github.com/ashishshroti14/weight-forensics
- Portfolio del autor: https://ashishshroti14.github.io
