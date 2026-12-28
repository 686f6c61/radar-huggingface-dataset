# G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA

## Resumen

Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA es un conjunto de cinco adaptadores LoRA (rango 8) entrenados mediante supervisión (SFT) sobre el modelo base Qwen/Qwen3.5-2B-Base, en la revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`. Cada adaptador corresponde a una semilla de entrenamiento distinta (201 a 205) y resuelve una tarea concreta: text-to-SQL sobre bases de datos SQLite del conjunto de datos Spider (xlangai/spider). El modelo recibe el esquema de las tablas y una pregunta en inglés, invoca una herramienta `execute_sql` para ejecutar una consulta de solo lectura, observa el resultado y termina con una respuesta breve; la última consulta ejecutada es la respuesta final.

El artefacto es un experimento controlado del proyecto LLM-Post-Training-Lab para medir el efecto de GRPO frente a más SFT en la misma tarea. En las 1.034 preguntas de Spider dev, los adaptadores GRPO resolvieron el 51,0 % de media frente al 53,5 % del control con más SFT, una diferencia de -2,6 puntos porcentuales con intervalo del 95 % de -5,8 a +0,7, calificada como no concluyente. El modelo es relevante como referencia reproducible para investigar tool use y ajuste supervisado en modelos pequeños de 2B parámetros con 4 GB de memoria GPU en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer Qwen/Qwen3.5-2B-Base (revision b1485b2fa6dfa1287294f269f5fb618e03d52d7c) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base se ejecuta en bfloat16 segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B-Base, un transformer de aproximadamente 2.000 millones de parámetros. Los pesos del adaptador son LoRA de rango 8 en formato safetensors gestionados con la librería peft; deben aplicarse directamente sobre el modelo base y nunca sobre otro adaptador. El repositorio contiene cinco adaptadores, uno por semilla de entrenamiento: la semilla 201 en la raíz y las semillas 202 a 205 en los subdirectorios `seed-202` a `seed-205`.

El entrenamiento es exclusivamente supervisado (SFT) sobre consultas del conjunto de datos Spider (xlangai/spider), con un prompt en inglés que describe el esquema de tablas SQLite. Cada consulta se genera mediante la herramienta `execute_sql`, con un máximo de 3 llamadas y 512 tokens nuevos por pregunta. Este brazo actúa como control frente al brazo GRPO publicado en G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA, bajo el mismo prompt, formato de esquema y herramienta. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en inglés y resolución de preguntas sobre bases de datos SQLite mediante text-to-SQL.
- Tool calling y function calling: invoca la función `execute_sql` para ejecutar una consulta SQL de solo lectura.
- Razonamiento multi-paso acotado: hasta 3 llamadas a la herramienta por pregunta, una por respuesta, con observación del resultado entre llamadas.
- Soporte de agentes con bucle de herramienta: inspecciona el resultado de la consulta y decide si reejecutar o finalizar.
- Capacidad de corrección iterativa: si la consulta falla o no responde a la pregunta, puede emitir una nueva consulta.
- Idiomas: inglés únicamente.
- Capacidades especiales: modo de tool use con etiquetas think no disponibles en la información; el modelo base Qwen3.5-2B oficial se menciona sin thinking en la comparativa de la model card.

## Casos de uso

- Atención a usuarios finales sobre bases SQLite: el adaptador convierte preguntas en inglés en consultas SQL ejecutables contra el esquema, con verificación del resultado mediante `execute_sql`, lo que reduce respuestas incorrectas al cotejar la salida real.
- Automatización de consultas sobre catálogos internos: sectores como inventario, finanzas o educación pueden integrar el adaptador en un backend que expone el esquema y deja al modelo decidir la consulta, con un máximo de 3 llamadas para mantener la latencia controlada.
- Agentes de análisis de datos en modo lectura: el bucle de tool calling permite inspeccionar una tabla, corregir la consulta y reportar un resumen en lenguaje natural, lo que encaja en asistentes de BI con bases small/medium.
- Benchmarking reproducible de post-entrenamiento: al ser el brazo control de un experimento GRPO con cinco semillas, sirve para evaluar metodologías de ajuste en modelos de 2B con resultados publicados (51,0 % GRPO frente a 53,5 % SFT en Spider dev, 1.034 preguntas).
- Prototipado de pipelines text-to-SQL con recursos limitados: al requerir unos 4 GB de VRAM en bfloat16, es viable en una RTX 4090 o en una A10 para entornos de desarrollo y validación de esquemas.
- Validación de consultas antes de producción: se puede usar como generador de candidatos SQL que luego se comprueban con el mismo motor SQLite y reglas de seguridad, reduciendo el coste de revisión manual.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Spider dev (1.034 preguntas) - adaptador SFT (control, promedio de semillas) | 53,5 % |
| Spider dev - adaptador GRPO (promedio de semillas) | 51,0 % |
| Diferencia GRPO - SFT | -2,6 pp (intervalo 95 %: -5,8 a +0,7), no concluyente |
| GRPO frente al modelo base sin entrenar con 3 ejemplos en el prompt | +10,3 pp (intervalo: +6,3 a +14,4) |
| GRPO frente a Qwen3.5-2B oficial sin thinking y 3 ejemplos | +6,1 pp (intervalo: +2,0 a +10,2) |

El modelo base sin entrenar con 3 ejemplos en el prompt queda 10,3 puntos por debajo del GRPO y el Qwen3.5-2B oficial sin thinking queda 6,1 puntos por debajo, pero el control SFT supera ambos, por lo que la ganancia atribuida a RL no es concluyente. No se publican otros benchmarks (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en bfloat16 para el modelo base con el adaptador aplicado, según la model card.
- GPU recomendadas: RTX 4090, A10 o superiores para inferencia en bfloat16; A100/H100 no son necesarias para esta tarea.
- Compatibilidad con GPU de consumo: sí, cabe en una RTX 4090 con margen amplio.
- Despliegue: la documentación muestra el uso con PyTorch 2.11.0, transformers 5.27.1 y peft 0.22.0; se puede servir con vLLM o llama.cpp una vez fusionado el adaptador con el modelo base (no se detalla el proceso de fusión en el README).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA | 2B base + LoRA r8 | No disponible | 53,5 % | cc-by-sa-4.0 | Hugging Face (PEFT) |
| G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA | 2B base + LoRA r8 | No disponible | 51,0 % | cc-by-sa-4.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-2B (oficial, sin thinking, 3 ejemplos) | 2B | No disponible | 6,1 pp por debajo del GRPO | Segun el modelo base | Hugging Face |

## Limitaciones y advertencias

- El adaptador debe aplicarse directamente sobre el modelo base y nunca sobre otro adaptador.
- Entrenado solo en inglés; no se reportan capacidades multilingües.
- La licencia cc-by-sa-4.0 exige atribución y compartir derivados bajo la misma licencia, lo que condiciona su uso comercial.
- Resultados limitados a Spider y a un prompt y herramienta concretos; la model card advierte explícitamente de que no supone una mejora general del modelo.
- El experimento no demuestra que GRPO y SFT sean equivalentes: el intervalo del 95 % no excluye cero.
- Riesgo de alucinación de tablas o columnas no presentes en el esquema, aunque el bucle `execute_sql` permite detectar y corregir errores de sintaxis o referencias.
- El límite de 512 tokens nuevos y 3 llamadas por pregunta restringe consultas complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de redacción, y no se publican métricas de latencia ni de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA
- Adaptador GRPO: https://huggingface.co/G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Proyecto de investigación: https://github.com/G1lollipop/LLM-Post-Training-Lab
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
