# beileng/rewrite-grm-logic1-fp8

## Resumen

rewrite-grm-logic1-fp8 es un modelo de recompensa generativo por pares (Pairwise GenRM) especializado en la evaluación de reescrituras de novelas en chino. Lo desarrolla el usuario beileng y está construido sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos (según el nombre del modelo base). Su función es recibir un texto original y dos candidatos de reescritura (A y B), analizar sus diferencias en etiquetas think y emitir un veredicto en cuatro niveles: A++, A+, B+ o B++.

El modelo está orientado a la detección de errores lógicos y factuales en reescrituras: causalidad invertida, contradicciones de personajes o ambientación, errores de pronombres y sujeto-objeto, saltos temporales o de utilería entre párrafos, vicios gramaticales evidentes y copia literal extensa del original. El estilo literario se considera un criterio secundario. Se entrenó con el dataset abierto beileng/rewrite-grm-logic-v1 y se emplea como recompensa en el bucle de aprendizaje por refuerzo en línea BRPO del proyecto rewrite4-flash.

La relevancia actual radica en su uso como juez automático para pipelines de mejora de texto con RL: permite puntuar pares de candidatos de forma determinista (decodificación greedy) y con verificación bidireccional para mitigar el sesgo posicional. Se distribuye en cuantización FP8 por bloques de 128×128, con un tamaño de repositorio de 60,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | FP8 por bloques de 128×128 (existe variante bf16 y LoRA en el mismo proyecto) |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 (con cláusula de que los términos concretos se rigen por la normativa oficial de Qwen) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B y se ha ajustado como juez generativo por pares. El proceso de inferencia espera una única mensaje de usuario rellenado con una plantilla de doble dominio (plantilla literaria general y plantilla de dominio marginal) que incluye las variables JEV_OVERVIEW (media y solapamiento JEV de los dos candidatos), ORIGINAL, CAND_A y CAND_B. La salida sigue el formato de etiquetas think con el análisis y, a continuación, un veredicto entre A++, A+, B+ y B++.

El entrenamiento se realizó sobre el dataset beileng/rewrite-grm-logic-v1. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO; remite al informe técnico TECHNICAL_REPORT.md para la configuración completa de entrenamiento, curvas de validación y datos de evaluación dual. La innovación principal es el enfoque en "logic": el modelo prioriza la detección de fallos lógicos y factuales sobre la calidad estilística, y se recomienda un protocolo de verificación bidireccional (intercambiar A y B cuando el veredicto es "+") para eliminar el sesgo posicional débil.

## Capacidades

- Evaluación comparativa por pares de dos reescrituras frente a un original, con veredicto en cuatro niveles (A++, A+, B+, B++).
- Razonamiento explícito en etiquetas think antes del veredicto, con análisis párrafo a párrafo de las diferencias.
- Detección de errores lógicos: causalidad invertida, contradicciones de personajes y ambientación, errores de pronombres y sujeto-objeto, saltos temporales o de utilería, vicios gramaticales y copia literal extensa.
- Uso como modelo de recompensa en aprendizaje por refuerzo en línea (BRPO) y en filtrado automático por lotes.
- Decodificación determinista recomendada (temperature = 0) para reproducibilidad.
- Compatibilidad con el parser de razonamiento de vLLM (`--reasoning-parser qwen4`) y con `skip_special_tokens: false` si no se activa el parser.
- Capacidad multilingüe limitada al chino; no se documentan capacidades de visión, audio ni tool calling.

## Casos de uso

- Filtrado automático de reescrituras en producción editorial: el modelo compara dos candidatos generados por un sistema de reescritura y descarta el que presenta errores lógicos, reduciendo la revisión humana a los empates.
- Modelo de recompensa en RL en línea (BRPO): se usa como juez en el bucle de entrenamiento de rewrite4-flash para puntuar pares de candidatos con decodificación greedy y verificación bidireccional.
- Control de calidad en pipelines de "des-IAización" de novelas chinas: detecta copias literales extensas del original y vicios gramaticales antes de publicar.
- Evaluación de coherencia narrativa a largo plazo: al analizar párrafos y detectar saltos temporales o de utilería entre secciones, sirve para validar reescrituras de capítulos completos.
- Selección de variantes en generación aumentada por recuperación: cuando un sistema produce varias reescrituras de un pasaje, el modelo elige la mejor pareja a pareja de forma determinista.
- Auditoría de sesgos posicionales en sistemas de evaluación: el protocolo de doble dirección (A,B) y (B,A) permite medir y corregir el sesgo de posición del propio juez.
- Investigación sobre modelos de recompensa generativos: el repositorio incluye variantes bf16 y LoRA y un informe técnico con curvas de validación, útil como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe técnico TECHNICAL_REPORT.md para datos de evaluación dual y curvas de validación, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8; se necesita al menos esa cantidad de memoria más overhead de activaciones y caché KV. Con `--max-model-len 16384` el consumo de caché KV es apreciable.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue cómodo en FP8; dos GPU de 48 GB (A6000, L40S) pueden ser necesarias si no cabe en una sola.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB en FP8 sin cuantización adicional; se requeriría una cuantización más agresiva no publicada.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen4 --language-model-only --trust-remote-code --max-model-len 16384`; también existe variante bf16 y LoRA en el mismo proyecto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite-grm-logic1-fp8 | 56,8B totales (MoE, base 35B-A3B) | no disponible (ejemplo con 16384) | Juez por pares en chino para reescritura de novelas | apache-2.0 | Hugging Face (beileng) |
| rewrite-grm-logic1-bf16 | mismos que el anterior | no disponible | Misma tarea, precisión bf16 | apache-2.0 | Hugging Face (beileng) |
| rewrite-grm-logic1-lora | adaptador LoRA sobre la base | no disponible | Misma tarea, adaptador ligero | apache-2.0 | Hugging Face (beileng) |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible | Modelo base generalista en chino | según Qwen | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgo posicional: la model card reconoce un sesgo débil de posición; se recomienda verificación bidireccional cuando el veredicto es "+".
- Riesgo de alucinación en el análisis de las etiquetas think: el modelo puede justificar veredictos con razonamientos no verificados; el veredicto final debe tratarse como señal, no como verdad absoluta.
- Idioma: solo chino (zh); no se documenta soporte para otros idiomas.
- Licencia: Apache-2.0, pero los términos concretos se rigen por la normativa oficial de Qwen; el autor indica que el modelo es solo para investigación y prohíbe usos ilegales o indebidos.
- Uso en producción: requiere decodificación greedy (temperature = 0) y, si no se activa el parser de razonamiento de vLLM, pasar `skip_special_tokens: false` para no perder la etiqueta de cierre de think.
- Contexto máximo: no documentado formalmente; el ejemplo de despliegue fija 16384 tokens, por lo que textos más largos requieren troceado.
- Sin datos de benchmarks publicados en la ficha; la evaluación debe hacerse con el informe técnico y validación propia.
- Tamaño: 60,2 GB en FP8 impide su despliegue en GPU de consumo estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Informe técnico: https://huggingface.co/beileng/rewrite-grm-logic1-fp8/blob/main/TECHNICAL_REPORT.md
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Variante bf16: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Variante LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Colección rewrite-GRM: https://huggingface.co/collections/beileng/rewrite-grm-6b22a9981cdddcb78f414536
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
