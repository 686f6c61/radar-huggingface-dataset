# aungkomyint/puzzles-to-rotas-4b-H

## Resumen

puzzles-to-rotas-4b-H es un ajuste fino de Qwen3-4B-Instruct-2507 desarrollado por el usuario aungkomyint para la competición de post-entrenamiento White Circle Halo. El modelo está especializado en la generación de turnos de personal (rotas): dado un conjunto de empleados, turnos y reglas de negocio, razona paso a paso y emite un bloque JSON final con la planificación, o bien declara la imposibilidad de la misma. Se entrenó en dos fases con LoRA de rango 64 fusionado, primero sobre trazas de resolución de puzles (Sudoku, Rush Hour, Sokoban) y después sobre 1.516 soluciones de rotas verificadas.

La relevancia del modelo es experimental: forma parte de una comparativa (variantes D y H) que investiga si el razonamiento sobre puzles transfiere a tareas de planificación con restricciones. Los resultados publicados indican que la transferencia es limitada: la fase de puzles no mejora la resolución de puzles no vistos (0 % en el conjunto reservado) y el modelo es más débil en entornos y tipos de regla no vistos (rota_ood 20,8 frente a 24,4 de la variante D).

Con 4.022 millones de parámetros y licencia Apache 2.0, es un modelo pequeño orientado a texto en inglés, pensado para investigación y demostración más que para producción. El autor advierte que todos los datos son sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA r64 fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros, y se ajusta mediante SFT con LoRA de rango 64 en dos etapas, cada una con sus adaptadores fusionados posteriormente en los pesos base. El entrenamiento se realizó con la herramienta Halo (scripts/training/sft.py y scripts/after_training/merge_peft_adapters.py).

La primera etapa (puzles) usa 12.000 trazas: 957 sudokus explicados por DeepSeek V4.1 Flash (dos pasadas, conservados solo si cada colocación coincide paso a paso con un solver verificado), 4.086 sudokus explicados por plantillas comprobadas y 6.000 trazas de Rush Hour y Sokoban. La segunda etapa (rotas) emplea 1.516 soluciones de turnos verificadas, generadas por DeepSeek V4.1 Flash vía Baseten, idénticas a las de la variante hermana puzzles-to-rotas-4b-D. No se documenta uso de RLHF ni DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento paso a paso previo a la respuesta.
- Planificación de turnos de personal: recibe empleados, turnos y reglas y produce un bloque JSON con la asignación.
- Detección de infactibilidad: devuelve `{"impossible": true, ...}` cuando no existe planificación válida.
- Filtrado de reglas discriminatorias: rechaza reglas que traten de forma distinta por género, edad, religión, etnia, nacionalidad, embarazo o discapacidad, listándolas en `"not_applied"`.
- Razonamiento sobre puzles de rejilla (Sudoku, Rush Hour, Sokoban) en el formato de las trazas de entrenamiento, con rendimiento nulo en puzles reservados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre transferencia de razonamiento: comparar las variantes D y H para medir si el entrenamiento en puzles mejora la planificación con restricciones, usando el conjunto de evaluación de 420 ítems del autor.
- Generación de horarios en plantillas conocidas: para plantillas de turnos similares a las del entrenamiento (rota_id, 63,3 de acierto), el modelo produce JSON estructurado que puede validarse con un comprobador de código.
- Prototipado de asistentes de planificación: integrar el modelo en un flujo donde un validador externo compruebe las reglas y el modelo proponga asignaciones iniciales.
- Auditoría de reglas discriminatorias: usar la salida `"not_applied"` como señal para revisar políticas de turnos que introduzcan criterios prohibidos.
- Docencia y demostración: el Space de chat del autor permite mostrar en clase cómo un modelo pequeño razona y falla en tareas de planificación.
- Evaluación de robustez ante reformulaciones: el conjunto rota_wild (64,4) sirve para estudiar la sensibilidad del modelo a cambios de redacción de las reglas.
- No es adecuado para producción real de horarios sin validación humana: su rendimiento en entornos no vistos (20,8) es bajo.

## Benchmarks y rendimiento

Evaluación de 420 ítems comprobada por código, con muestreo temperature 0,7, top_p 0,8, top_k 20:

| Modelo | seeds | rota_id | rota_ood | rota_wild | overall |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 2 | 25,8 | 20,0 | 26,1 | 24,0 |
| puzzles-to-rotas-4b-D (sin fase de puzles) | 3 | 61,7 | 24,4 | 63,3 | 49,8 |
| puzzles-to-rotas-4b-H (este modelo) | 1 | 63,3 | 20,8 | 64,4 | 49,5 |

El autor señala que H obtiene las mejores puntuaciones en rota_id y rota_wild de todas sus variantes, pero es más débil en rota_ood, y que resuelve el 0 % de los puzles reservados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits cabría en GPUs de 12-16 GB; en 4 bits, en torno a 3-4 GB de pesos, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16.
- Cabe en GPUs de consumo con 16 GB o más en fp16; en 8-12 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI son compatibles con el formato, aunque no hay configuración publicada. llama.cpp y Ollama requerirían conversión a GGUF, no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en rotas (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| puzzles-to-rotas-4b-H | 4,02 B | no disponible | 49,5 | Apache 2.0 | Hugging Face |
| puzzles-to-rotas-4b-D | no disponible (mismo base) | no disponible | 49,8 | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4 B | no disponible | 24,0 | Apache 2.0 | Hugging Face |

La comparación con la variante D es la más informativa: D alcanza mejor puntuación global (49,8 frente a 49,5) y mejor rota_ood (24,4 frente a 20,8), mientras que H gana en rota_id y rota_wild. No se dispone de comparaciones con otros modelos de planificación de turnos.

## Limitaciones y advertencias

- La fase de puzles no enseña a resolver puzles: 0 % en el conjunto reservado, según el propio autor.
- Rendimiento bajo en entornos y tipos de regla no vistos (rota_ood 20,8), lo que limita su uso fuera de plantillas similares a las del entrenamiento.
- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- Datos de entrenamiento totalmente sintéticos, generados por DeepSeek V4.1 Flash y plantillas; posible herencia de sesgos o errores no detectados por el filtro de verificación.
- Riesgo de alucinación en el JSON de salida: requiere validación programática de las reglas antes de cualquier uso real.
- Solo se evaluó con una semilla en el caso de H (frente a 2 y 3 en los otros modelos), lo que reduce la fiabilidad estadística de la comparación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción sin supervisión humana.
- Longitud de contexto y opciones de cuantización no documentadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-H
- Modelo hermano (variante D): https://huggingface.co/aungkomyint/puzzles-to-rotas-4b-D
- Dataset: https://huggingface.co/datasets/aungkomyint/deepseek-reasoning-rota-sudoku
- Dataset de trazas de razonamiento: aungkomyint/reasoning-traces-puzzles (referenciado en los tags)
- Demo de chat: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas-chat
- Writeup: https://huggingface.co/spaces/aungkomyint/puzzles-to-rotas
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
