# beileng/rewrite-grm-logic1-bf16

## Resumen

`rewrite-grm-logic1-bf16` es un modelo de recompensa generativo por pares (Pairwise GenRM) en chino, desarrollado por el usuario `beileng`, especializado en evaluar reescrituras de novelas chinas para eliminar el "sabor a IA" (去 AI 味). El modelo recibe un texto original y dos candidatos de reescritura (A y B), genera una cadena de razonamiento y emite un veredicto en cuatro niveles: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`, donde `++` indica una ventaja clara y `+` una ventaja leve. La variante `logic` se centra en detectar errores lógicos y factuales (causalidad invertida, contradicciones de personajes, pronombres mal referenciados, saltos temporales o de objetos, errores gramaticales graves, copia literal extensa), usando el estilo solo como criterio secundario.

Está construido sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE de 56.823.261.843 parámetros totales, mediante un ajuste fino LoRA en BF16 sobre el dataset `beileng/rewrite-grm-logic-v1` (1.834 pares de entrenamiento). Su función principal es servir como modelo de recompensa para una fase posterior de RL (BRPO) del modelo `rewrite4-flash`. Es relevante porque aborda un problema poco cubierto: la evaluación automática y fiable de calidad lógica en tareas de reescritura creativa en chino, con sesgo de posición controlado y métricas de consistencia reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, ~3B activos, pero no se detalla en la ficha) |
| Longitud de contexto | 16.384 tokens (valor recomendado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 (pesos completos); existe variante FP8 (`rewrite-grm-logic1-fp8`) y LoRA (`rewrite-grm-logic1-lora`) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, una arquitectura MoE. El ajuste se realizó con LoRA en BF16 sobre el dataset `rewrite-grm-logic-v1` (1.834 pares de entrenamiento, con reparto equilibrado A gana : B gana de 917 : 917 y distribución por niveles 251 / 666 / 667 / 250). El profesor para generar las etiquetas fue `4-Argon`. La pérdida empleada es entropía cruzada con peso 1.0 uniforme sobre toda la secuencia `[[veredicto]]`, es decir, se entrena tanto la cadena de razonamiento como el veredicto final.

Los rangos LoRA se determinaron con un sondeo inicial de rango 64 durante 75 pasos y posteriormente se ajustaron mediante el espectro de valores singulares denoised con teoría de matrices aleatorias: `q_proj=12`, `k_proj=16`, `v_proj=16`, `o_proj=16`, `in_proj_qkv=12`, `in_proj_z=12`, `out_proj=16`, `shared_gate=12`, `shared_up=12`, `shared_down=24`, `expert_down=8`, totalizando 226,5 M de parámetros entrenables. El entrenamiento usó batches de 8 (4 A gana + 4 B gana, estratificados por registro y fuerza), 2 épocas (460 pasos), learning rate 6e-5 con schedule WSD (28 pasos de calentamiento, annealing 1-sqrt desde el paso 322 durante 138 pasos), longitud de secuencia 11.520 sin truncamientos, y una GPU RTX PRO 6000 Blackwell de 96 GB (~31,5 s/paso). La validación de la entropía cruzada de la cadena de razonamiento bajó monótonamente desde 1,1744 (paso 75) hasta 1,0197 (paso 460), sin retorno.

## Capacidades

- Evaluación comparativa de dos reescrituras de un texto original en chino, con veredicto en cuatro niveles.
- Generación de cadena de razonamiento explícita (etiquetas think) antes del veredicto, útil para auditoría.
- Detección de errores lógicos y factuales: causalidad invertida, contradicciones entre personajes o escenarios, pronombres mal referenciados, saltos temporales o de objetos, errores gramaticales graves y copia literal extensa.
- Evaluación de pares con sesgo de posición controlado: el modelo se entrenó con reparto equilibrado A/B y se midió el sesgo de posición (54,4 % en la evaluación de validación; 51,4 % en un conjunto ciego de 500 pares).
- Capacidad de servir como modelo de recompensa en pipelines de RL (BRPO) mediante reglas de doble pasada (invertir A y B y comprobar consistencia).
- Manejo de contenido NSFW (adulto) en el dominio de novelas chinas, con aviso explícito de uso solo para mayores de 18 años.
- No se reportan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Evaluación automática de reescrituras en producción editorial: el modelo permite filtrar candidatos generados por LLMs para "quitar el sabor a IA" en novelas chinas, detectando errores lógicos que otros evaluadores basados en estilo pasan por alto.
- Modelo de recompensa en RL (BRPO): puede usarse como reward model en un pipeline de refuerzo para el modelo `rewrite4-flash`, aplicando la regla de doble pasada (si el veredicto es `+`, invertir A y B y comprobar consistencia) para reducir el sesgo de posición.
- Control de calidad en pipelines de generación de contenido: integrar el modelo como paso de verificación tras un generador de reescrituras para descartar candidatos con contradicciones internas antes de publicar.
- Auditoría de datasets de reescritura: usar el modelo para puntuar pares y detectar muestras problemáticas o sesgadas en conjuntos de datos de entrenamiento.
- Investigación en evaluación generativa (GenRM): el modelo sirve como caso de estudio de un GenRM con cadena de razonamiento y veredicto estructurado, con métricas de consistencia y sesgo de posición publicadas.
- Selección de variantes en herramientas de escritura asistida: en una aplicación de reescritura de novelas, el modelo puede elegir entre dos propuestas generadas por el sistema y devolver la mejor según criterios lógicos.
- Benchmarking de modelos de reescritura: usar el modelo como juez para comparar dos versiones de un mismo sistema de reescritura en chino.

## Benchmarks y rendimiento

Evaluación en `val.jsonl` (100 pares, veredictos nativos de 4-Argon, sin inversión de posición, 50 A gana : 50 B gana), con pesos FP8 y vLLM, 1.000 juicios completos (generación de 1.578.232 tokens, 0 fallos de parseo, 0 etiquetas think sin cerrar):

| Metrica | Todo | NSFW | SFW | Verdad `++` | Verdad `+` |
|---|---:|---:|---:|---:|---:|
| Precisión greedy orden directo | 72,0 % | 68,3 % | 77,5 % | 76,7 % | 70,0 % |
| Precisión greedy orden inverso | 69,0 % | 70,0 % | 67,5 % | 83,3 % | 62,9 % |
| Precisión muestreo orden directo (T=0,6) | 71,0 % | 68,8 % | 74,4 % | 80,8 % | 66,8 % |
| Precisión muestreo orden inverso | 68,8 % | 67,5 % | 70,6 % | 79,2 % | 64,3 % |
| Precisión voto mayoritario 8 muestras | 74,0 % | 68,3 % | 82,5 % | 83,3 % | 70,0 % |
| Consistencia directo/inverso (greedy) | 73,0 % | 75,0 % | 70,0 % | 73,3 % | 72,9 % |
| Consistencia directo/inverso (muestreo emparejado) | 71,2 % | 72,9 % | 68,8 % | 76,7 % | 68,9 % |
| Proporción asignada a ranura A (ideal 50 %) | 54,4 % | 55,0 % | 53,5 % | 53,3 % | 54,9 % |
| Proporción predicha como `++` | 27,8 % | 24,8 % | 32,2 % | 38,0 % | 23,4 % |
| Precisión cuando predice `++` | 86,3 % | 87,2 % | 85,3 % | 91,2 % | 82,9 % |
| Precisión cuando predice `+` | 63,7 % | 62,1 % | 66,4 % | 73,1 % | 60,4 % |
| `++` apunta a la misma obra en orden inverso | 83,5 % | 86,4 % | 80,0 % | 90,0 % | 79,7 % |
| Cobertura regla Stage 2 (ventaja no nula) | 75,8 % | 76,2 % | 75,0 % | 80,0 % | 73,9 % |
| Precisión regla Stage 2 | 77,6 % | 74,9 % | 81,7 % | 89,6 % | 72,0 % |
| Cobertura regla bidireccional completa | 71,2 % | 72,9 % | 68,8 % | 76,7 % | 68,9 % |
| Precisión regla bidireccional completa | 77,9 % | 74,9 % | 82,7 % | 89,1 % | 72,5 % |
| Tasa de fallo de parseo | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Tasa de etiquetas think sin cerrar | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Datos adicionales reportados:
- Con greedy (T=0), cuando el modelo predice `++` en orden directo (25 % de los casos), la precisión frente a 4-Argon alcanza el 96,0 % (24/25); cuando tanto el orden directo como el inverso dan `++` de forma consistente, la precisión es del 100,0 % (11/11).
- Con la regla de doble pasada (si el veredicto es `++`, tomar ±1; si es `+`, invertir y comprobar), en greedy la cobertura es del 76,0 % y la precisión neta del 78,9 %; los casos descartados por inconsistencia (27 %) tienen una precisión unidireccional de solo el 55,6 %.
- En un conjunto ciego de 500 pares sin etiquetar (2.000 juicios, MTP=2): proporción en ranura A del 51,4 % (NSFW 52,0 %, SFW 50,3 %), consistencia directo/inverso greedy del 75,0 % (91,1 % cuando el orden directo da `++`, y 94,6 % en NSFW), tasa de cierre de etiquetas think del 99,95 % (1.999/2.000).

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 mil millones de parámetros totales en BF16, se requieren aproximadamente 114 GB solo para pesos, más KV cache; en la práctica se recomienda la variante FP8 (`rewrite-grm-logic1-fp8`) o cuantización adicional para GPUs de menor capacidad. No se reportan cifras de VRAM por cuantización en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000 Blackwell de 96 GB. Para inferencia en BF16 se necesita hardware de clase H100 (80 GB) o A100 (80 GB) con múltiples GPUs, o la variante FP8 en una sola GPU de 80 GB o similar. No se detallan configuraciones concretas de despliegue.
- ¿Cabe en GPU de consumo? No se indica explícitamente; por el tamaño de pesos en BF16, no cabe en una GPU de consumo estándar (24 GB). Con cuantización agresiva (no documentada) podría ser posible, pero no se reporta.
- Opciones de despliegue: vLLM, con el comando recomendado `vllm serve beileng/rewrite-grm-logic1-bf16 --served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`. Sin `--reasoning-parser qwen4`, las peticiones deben incluir `"skip_special_tokens": false` para no perder las etiquetas think.
- Latencia y throughput: no se reportan valores medidos de latencia o throughput; solo se indica que en la evaluación se generaron 1.578.232 tokens en 1.000 juicios, sin tiempo total.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo se presenta junto a sus variantes de la misma familia:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| `rewrite-grm-logic1-bf16` | 56,8 B totales (MoE) | 16.384 | Apache 2.0 | safetensors BF16 | Este modelo |
| `rewrite-grm-logic1-fp8` | No disponible | No disponible | Apache 2.0 | FP8 | Variante cuantizada de la misma familia |
| `rewrite-grm-logic1-lora` | No disponible | No disponible | Apache 2.0 | LoRA | Adaptador de la misma familia |
| `Qwen/Qwen4-35B-A3B` | 56,8 B totales (MoE) | No disponible | No disponible | safetensors | Modelo base |

No se han publicado comparaciones con otros modelos de recompensa o evaluadores de reescritura en la información disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento se centran en "duelos lógicos" (una reescritura con fallo grave y otra sin fallos); el modelo no ha sido entrenado específicamente para comparar dos reescrituras sin fallos lógicos donde solo difiere el estilo.
- El formato de entrada es fijo: cambiar la plantilla de prompt o el formato del resumen JEV afecta al rendimiento. Se deben usar `PROMPT_STUDENT_NSFW.txt` o `PROMPT_STUDENT_SFW.txt` del repositorio.
- Solo se ha entrenado y probado en chino y en el dominio de reescritura de novelas chinas; no hay evidencia de generalización a otros idiomas o dominios.
- Sesgo de posición medido: 54,4 % en la evaluación de validación (ideal 50 %) y 51,4 % en el conjunto ciego de 500 pares; se mitiga con la regla de doble pasada.
- El modelo puede producir contenido NSFW; la model card advierte que los datos de entrenamiento y evaluación incluyen novelas para adultos y que el uso está restringido a investigadores y desarrolladores mayores de 18 años.
- La model card declara que el modelo es solo para fines de investigación y pide no usarlo para generación ilegal o que infrinja normas.
- Riesgo de alucinación en la cadena de razonamiento: no se reportan métricas específicas de fidelidad del razonamiento más allá de la entropía cruzada de validación.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de contenido de la model card (uso solo para investigación, mayores de 18 años) deben tenerse en cuenta en producción.
- El repositorio ocupa 113,7 GB; el despliegue requiere infraestructura con suficiente almacenamiento y VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Variante LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
