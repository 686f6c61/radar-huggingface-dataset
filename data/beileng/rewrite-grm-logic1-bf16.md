# beileng/rewrite-grm-logic1-bf16

## Resumen

`rewrite-grm-logic1-bf16` es un modelo de recompensa generativo por pares (Pairwise GenRM) especializado en la tarea de reescritura de novelas en chino para eliminar el "sabor a IA". Lo desarrolla el usuario `beileng` como pieza del sistema `rewrite4`, y se construye mediante ajuste fino sobre `Qwen/Qwen4-35B-A3B`, un modelo base de arquitectura MoE. Recibe el texto original junto con dos candidatos de reescritura (A y B), analiza las diferencias en una fase de razonamiento y emite una de cuatro etiquetas de preferencia: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`.

El modelo está pensado como recompensa en línea para el algoritmo de refuerzo BRPO del proyecto `rewrite4-flash`, y su variante `logic` prioriza la detección de errores lógicos y factuales (causalidad invertida, contradicciones de personajes, errores de persona o sujeto-objeto, saltos espaciotemporales, vicios de lenguaje y copia literal de fragmentos) frente a la calidad estilística, que queda en segundo plano. Se distribuye en BF16 sin cuantizar (unos 105,8 GiB), lo que lo convierte en referencia de precisión y matriz para cuantizaciones posteriores.

Su relevancia radica en que cubre un nicho poco servido: evaluación automática de calidad narrativa en chino con criterios interpretables y con un protocolo de doble pasada documentado para mitigar el sesgo de posición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), modelo base `Qwen/Qwen4-35B-A3B` |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | No disponible en la informacion proporcionada (la nomenclatura del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | BF16 en este repositorio; existe variante FP8 (`rewrite-grm-logic1-fp8`) y LoRA (`rewrite-grm-logic1-lora`) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 (sujeta a los terminos de Qwen) |
| Formato de pesos | safetensors (BF16, ~105,8 GiB; tamano del repo 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con unos 56,8 mil millones de parametros totales. Sobre esa base se ha realizado un ajuste fino supervisado con el conjunto `beileng/rewrite-grm-logic-v1` para convertirlo en un juez generativo por pares. El proceso de inferencia es de dos fases: primero genera un bloque de razonamiento delimitado por etiquetas think donde compara por segmentos el original y los dos candidatos, y despues emite una etiqueta de cuatro niveles donde `++` indica superioridad clara y `+` superioridad leve.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Si describe el proposito del ajuste: sesgar la evaluacion hacia la deteccion de fallos logicos y factuales, y documentar en un informe tecnico las configuraciones, curvas de validacion y datos de evaluacion en dos dominios. Tambien recomienda un protocolo de doble pasada con decodificacion voraz (`temperature = 0`) para reducir el sesgo de posicion: si la primera comparacion `(A, B)` devuelve `++` se acepta; si devuelve `+`, se repite con `(B, A)` y solo se confirma cuando ambas pasadas apuntan al mismo candidato.

## Capacidades

- Evaluacion comparativa por pares de dos reescrituras frente a un texto original en chino.
- Razonamiento explicito previo al dictamen (etiquetas think) que hace auditable la decision.
- Deteccion de errores logicos y factuales: causalidad invertida, contradicciones de personajes y escenario, confusiones de persona gramatical, saltos espaciotemporales o de atrezo, vicios de lenguaje y copia literal del original.
- Salida estructurada en cuatro niveles de preferencia (`[[A++]]`, `[[A+]]`, `[[B+]]`, `[[B++]]`).
- Uso como recompensa en bucles de aprendizaje por refuerzo (BRPO) y en filtrado automatico por lotes.
- Plantillas de entrada diferenciadas para dominio literario general y para dominios marginales.
- Soporte de despliegue en vLLM con parser de razonamiento `qwen4`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo fuera del chino.

## Casos de uso

- Filtrado automatico de reescrituras en produccion editorial: el modelo compara cada candidato con el original y descarta los que introducen contradicciones de trama o errores de persona, usando el protocolo de doble pasada para evitar decisiones espurias por sesgo de posicion.
- Recompensa en linea para RL (BRPO): se integra en el bucle de `rewrite4-flash` con `temperature = 0` y `--reasoning-parser qwen4` para puntuar cada par generado durante el entrenamiento.
- Control de calidad en pipelines de traduccion o adaptacion de novelas: se usa como juez final antes de publicar, priorizando la coherencia logica sobre el estilo.
- Deteccion de copia literal: la salida de razonamiento permite localizar fragmentos en los que el candidato reproduce el original sin reescribir, algo util para auditar cumplimiento de requisitos.
- Evaluacion comparativa de versiones de un sistema de reescritura: sirve para decidir entre dos checkpoints o dos prompts midiendo cuantas veces uno supera al otro en el conjunto de validacion.
- Investigacion en modelos de recompensa generativos: al estar en BF16 y acompanado de informe tecnico, es adecuado como referencia de precision para estudiar el sesgo de posicion y el efecto de las plantillas.
- Generacion de datos de preferencia: las etiquetas de cuatro niveles pueden convertirse en pares de entrenamiento para ajustar modelos de reescritura mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe tecnico (`TECHNICAL_REPORT.md`) con curvas de validacion y datos de evaluacion en dos dominios, pero esos numeros no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM para BF16: el repositorio ocupa unos 105,8 GiB en pesos, por lo que la inferencia en precision completa requiere del orden de 110-120 GiB de VRAM sumando cache KV y overhead.
- GPU recomendadas para BF16: configuraciones multi-GPU de clase H100 80 GB (al menos dos), A100 80 GB o H200; no cabe en una unica GPU de 80 GB.
- Alternativa cuantizada: la variante FP8 (`rewrite-grm-logic1-fp8`) reduce el requisito a aproximadamente la mitad y es la opcion recomendada por el autor para servicio y RL en linea.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 de 24 GB) en BF16 ni en FP8; seria necesario cuantizar a 4 bits para acercarse, algo no documentado en la informacion disponible.
- Despliegue: vLLM con `--reasoning-parser qwen4`, `--language-model-only`, `--trust-remote-code` y `--max-model-len 16384`; si no se activa el parser hay que enviar `skip_special_tokens: false` para no perder la etiqueta de cierre de razonamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rewrite-grm-logic1-bf16` | ~56,8B (MoE) | No disponible (ejemplo con 16k) | Juez por pares en chino para reescritura | Apache-2.0 | Hugging Face |
| `rewrite-grm-logic1-fp8` | ~56,8B (MoE) | No disponible | Igual, en FP8 | Apache-2.0 | Hugging Face |
| `rewrite-grm-logic1-lora` | Adaptador LoRA sobre Qwen4-35B-A3B | No disponible | Igual, en formato LoRA | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` | ~56,8B (MoE) | No disponible | Modelo base generativo | Licencia Qwen | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de recompensa generativos.

## Limitaciones y advertencias

- Sesgo de posicion documentado: el autor recomienda doble pasada con `(A, B)` y `(B, A)` para las decisiones leves (`+`), lo que implica duplicar coste computacional en esos casos.
- Modelo especializado y monoidioma: solo chino y solo la tarea de reescritura de novela; no es un asistente generalista.
- Riesgo de alucinacion en el razonamiento: al ser un juez generativo, el bloque de analisis puede contener afirmaciones no sustentadas en los textos, aunque la etiqueta final sea correcta.
- Dependencia de plantillas: el resultado varia segun la plantilla usada (dominio general o marginal) y segun si se muestran las puntuaciones JEV; el autor indica que ocultarlas endurece la deteccion de errores de persona y vicios locales.
- Restricciones de licencia: Apache-2.0 en los pesos, pero sujeta a los terminos de Qwen; el autor pide uso solo para investigacion y prohibe usos ilegales o contrarios a las normas.
- Documentacion incompleta en la model card: faltan datos de entrenamiento, contexto maximo oficial y resultados cuantitativos, que solo aparecen (presuntamente) en el informe tecnico.
- Repositorio muy pesado (113,7 GB): inviable para entornos con almacenamiento o ancho de banda limitados sin recurrir a las variantes FP8 o LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Informe tecnico: https://huggingface.co/beileng/rewrite-grm-logic1-bf16/blob/main/TECHNICAL_REPORT.md
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Variante FP8: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Variante LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Coleccion rewrite-GRM: https://huggingface.co/collections/beileng/rewrite-grm-6b22a9981cdddcb78f414536
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
