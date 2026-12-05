# ashishshroti14/Qwen3.5-9B-WSP

## Resumen
Qwen3.5-9B-WSP es una modificacion quirurgica del modelo Qwen/Qwen3.5-9B realizada por el autor independiente ashishshroti14 mediante una tecnica denominada Weight-Space Programming (WSP). El objetivo no es reentrenar el modelo, sino corregir una patologia concreta de decodificacion: los bucles de repeticion y razonamiento que el modelo base sufre en modo greedy, que provocan truncamientos frecuentes y un rendimiento muy degradado en tareas de razonamiento matematico. La intervencion modifica unicamente 524.288 de los 9.409.813.744 parametros (un 0,0056%), sin retropropagacion, sin ajuste fino y sin RL.

El modelo conserva la arquitectura del base Qwen3.5-9B, un transformer hibrido que combina Gated DeltaNet y atencion completa, con 9.653.104.368 parametros totales segun los safetensors del repositorio. La relevancia actual radica en que demuestra que ediciones de peso de magnitud minima, guiadas por interpretabilidad mecanistica, pueden producir mejoras de 20 a 30 puntos en benchmarks de razonamiento y matematicas, ademas de reducir el consumo de tokens de salida entre un 25% y un 49%. El autor cita como inspiracion el trabajo "Sparks of Weight-Space Programming" de Takehi et al. (MIT CSAIL, noviembre de 2026).

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos de benchmarks proceden de dicha model card y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet + atencion completa), familia Qwen 3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso) |
| Parametros modificados por WSP | 524.288 (0,0056%) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B, un transformer denso de la familia Qwen 3.5 que combina capas de Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion completa. Sobre esa base, el autor aplica el metodo `col_steer_think`, que consiste en un diagnostico contrastivo del flujo residual dentro de las etiquetas think para localizar direcciones de bucle, seguido de una orientacion condicional de columnas en la matriz `mlp.down_proj` (SwiGLU). Las capas objetivo son la 23 y la 27, y en cada una se modifican 64 columnas seleccionadas mediante una puntuacion `z_diff`.

Los hiperparametros declarados son `alpha=2.0`, `think_weight=1.0` y `vec_source=resid_loop_dir`. No hubo entrenamiento supervisado, RLHF, DPO ni retropropagacion: la edicion es puramente en espacio de pesos, guiada por interpretabilidad mecanistica. El autor incluye artefactos de reproducibilidad (`wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json`) y una auditoria de integridad bajo cuantizacion de 32 celdas que sugiere que la edicion sobrevive e incluso mitiga el colapso del modelo base en 4 bits.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas de competicion (GSM8K, MATH-500, AIME).
- Razonamiento cientifico de nivel doctorado (GPQA Diamond).
- Seguimiento de instrucciones estrictas (IFEval) con generalizacion fuera de distribucion.
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (`image-text-to-text`), aunque la model card no detalla el alcance de vision.
- Modo thinking con cierre controlado de las etiquetas think, y modo no-thinking (`enable_thinking=False`) con comportamiento estable.
- Mitigacion de bucles de repeticion en decodificacion greedy y con muestreo oficial de Qwen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita, aunque el razonamiento extendido en modo thinking es compatible con flujos multi-paso.

## Casos de uso
- Tutoria matematica automatizada: el modelo resuelve problemas de aritmetica y algebra con un 89,76% en GSM8K y un 64,00% en MATH-500 en modo greedy, lo que lo hace adecuado para asistentes educativos que necesitan respuestas correctas y cadenas de razonamiento cerradas.
- Generacion de soluciones paso a paso en produccion: la reduccion del truncamiento en GSM8K del 41,24% al 4,40% y del consumo medio de tokens de 2567 a 1313 permite desplegar pipelines de razonamiento con menor coste por consulta y menos respuestas cortadas.
- Evaluacion de modelos y reproducibilidad cientifica: los artefactos `wsp_patch.pt` y `wsp_patch_summary.json` permiten a investigadores replicar la edicion y estudiar tecnicas de Weight-Space Programming sobre otros modelos de la familia Qwen.
- Despliegue en GPU de consumo con cuantizacion 4-bit: la auditoria muestra que en NF4 4-bit el modelo alcanza un 88,0% en GSM8K y un 64,0% en MATH-500, por lo que puede ejecutarse en hardware limitado manteniendo buena parte de la mejora.
- Asistentes que deben cumplir formatos estrictos: con un 74,34% en IFEval (Inst-Strict) frente al 54,20% del base, es util para tareas donde la salida debe respetar restricciones de formato, longitud o estructura.
- Razonamiento cientifico asistido: el 49,49% en GPQA Diamond en modo greedy lo hace viable para herramientas de apoyo a investigadores que formulan preguntas de nivel avanzado y necesitan respuestas concisas (6025 tokens de media frente a 7990 del base).
- Atencion al cliente con contexto largo: aunque la longitud de contexto no se detalla, la arquitectura del base Qwen3.5-9B y el pipeline conversacional permiten gestionar dialogos multi-turno; conviene verificar la ventana real antes de desplegar.

## Benchmarks y rendimiento

Resultados de la evaluacion completa del autor (greedy `temp=0`, `presence_penalty=0.0`, `max_tokens=4096`):

| Benchmark | Split | Qwen3.5-9B base | Qwen3.5-9B-WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 69,75% | 89,76% | +20,01 pts |
| MATH-500 | Test completo (n=500) | 41,20% | 64,00% | +22,80 pts |
| IFEval (Prompt-Strict) | n=541, zero-shot OOD | 49,54% | 69,69% | +20,15 pts |
| IFEval (Inst-Strict) | n=541, zero-shot OOD | 54,20% | 74,34% | +20,14 pts |

Pruebas adicionales fuera de distribucion y con muestreo oficial de Qwen (`temperature=0.6, top_p=0.95, top_k=20, presence_penalty=1.5`):

| Benchmark | Decodificacion / modo | Base | WSP | Delta | Tokens medios (base -> WSP) |
|---|---|---|---|---|---|
| MATH-500 (n=500) | Muestreo oficial (8k) | 67,20% | 81,60% | +14,40 pts | 5144 -> 2936 (1,75x mas rapido) |
| AIME 2024+2025 (n=60) | Muestreo oficial (8k) | 8,33% (5/60) | 38,33% (23/60) | +30,00 pts | 8089 -> 6393 |
| AIME 2024+2025 (n=60) | Greedy (8k) | 8,33% (5/60) | 31,67% (19/60) | +23,34 pts | 8061 -> 7068 |
| GPQA Diamond (n=198) | Greedy (8k, OOD) | 45,45% | 49,49% | +4,04 pts | 7990 -> 6025 |
| MMLU-Pro (n=420) | Thinking, greedy (4k, OOD) | 62,14% | 67,62% | +5,48 pts | 3702 -> 2423 (1,53x mas rapido) |
| MMLU-Pro (n=420) | Non-thinking | 32,38% | 33,81% | +1,43 pts | 477 -> 476 |
| HumanEval (n=164) | Greedy (4k, OOD) | 90,85% | 87,20% | -3,65 pts | 949 -> 939 |

Metricas de eficiencia y mitigacion de bucles:

| Metrica | Base | WSP |
|---|---|---|
| Truncamiento GSM8K (`finish_reason=length`) | 41,24% | 4,40% |
| Tokens de salida medios en GSM8K | 2567,0 | 1313,1 |
| Truncamiento MATH-500 | 71,60% | 32,40% |
| Tasa de cierre de etiquetas think en MATH-500 | 32,40% | 86,20% |
| Truncamiento IFEval | 58,41% | 27,91% |

Auditoria de cuantizacion (vLLM, greedy, GSM8K n=300 y MATH-500 n=200):

| Precision | GSM8K base -> WSP | MATH-500 base -> WSP | Tokens medios GSM8K |
|---|---|---|---|
| BF16 | 72,7% -> 90,3% | 46,0% -> 67,5% | 2596 -> 1314 |
| FP8 | 69,7% -> 91,0% | 42,5% -> 67,5% | 2512 -> 1279 |
| NF4 4-bit | 58,0% -> 88,0% | 40,0% -> 64,0% | 2851 -> 1441 |
| W4A16-RTN 4-bit | 47,0% -> 84,7% | 33,0% -> 56,0% | 3448 -> 1719 |

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 19,3 GB de pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB para inferencia comoda.
- VRAM estimada en FP8: en torno a 10 GB de pesos, viable en GPUs de 16-24 GB.
- VRAM estimada en 4-bit (NF4 o W4A16): en torno a 5-6 GB de pesos, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- GPUs recomendadas para produccion: A100 40/80 GB, H100 80 GB, L40S o RTX 4090 para despliegues de menor escala.
- Opciones de despliegue: la model card cita vLLM para la auditoria de cuantizacion; tambien es compatible con transformers. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo se documentan reducciones relativas de tokens de salida (25%-49% menos) y aceleraciones de 1,53x a 1,75x en benchmarks concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-WSP | 9,65B | No disponible | 89,76% | 64,00% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | 69,75% | 41,20% | Apache 2.0 | Hugging Face |
| Alternativas de ~9B de otras familias | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es contra el modelo base, del que deriva. No se dispone de datos verificables de otros modelos de tamano similar en la informacion proporcionada, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias
- El modelo hereda los sesgos y riesgos de alucinacion de Qwen3.5-9B; la edicion WSP no corrige sesgos ni mejora la veracidad factual.
- En HumanEval se observa una regresion de -3,65 puntos (de 90,85% a 87,20%) en prompts cortos de codigo donde el base ya cerraba las etiquetas think en el 97% de los casos; el autor lo reconoce como un trade-off del valor `alpha=2.0`.
- Los resultados de benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible; conviene consultar la model card del base Qwen3.5-9B antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B por si imponen requisitos adicionales.
- El modelo tiene un unico like y 136 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La tecnica WSP se apoya en un paper de noviembre de 2026 y en artefactos de reproducibilidad del autor; la robustez de la edicion frente a futuras versiones del base o a otros entornos de cuantizacion no esta garantizada.
- El pipeline declarado es `image-text-to-text`, pero la model card no detalla el rendimiento en tareas de vision; no debe asumirse paridad con el base en ese dominio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-9B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia citado: Takehi et al., "Sparks of Weight-Space Programming", MIT CSAIL, noviembre de 2026 (sin enlace directo en la informacion disponible)
- Artefactos de reproducibilidad incluidos en el repositorio: `wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json`, `eval_harder_results.json` y `quantization_4scale.png`
