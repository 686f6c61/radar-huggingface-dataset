# AuroraSystem/Verity-1.0-1.2B-Beryllium

## Resumen

Verity 1.0 Beryllium 1.2B es un modelo generativo de evaluacion (LLM-as-a-judge) desarrollado por Aurora System sobre el modelo base puro `LiquidAI/LFM2-1.2B`. Su proposito es recibir una pregunta, una referencia y una respuesta candidata, y emitir exclusivamente un veredicto en JSON estricto, sin ningun otro formato de salida. Se trata del modelo insignia de la linea Verity 1.0 y el que presenta la separacion mas fiable de sus seis modos de operacion (FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC y AGENT).

El modelo parte de un base preentrenado puro (no Instruct) y se ajusta mediante un adaptador LoRA en dos fases que posteriormente se fusiona en los pesos base. Con aproximadamente 1.170 millones de parametros en BF16, esta disenado para tareas de evaluacion automatizada de respuestas, puntuacion con rubricas, comparacion por pares y auditoria de agentes, con salida determinista y esquemas JSON fijos.

Su relevancia radica en que cubre un nicho concreto: modelos pequenos, bilingues (ingles y ruso) y con salida estrictamente estructurada para pipelines de evaluacion, alineacion y reward modeling, donde la consistencia del formato importa tanto como la calidad del juicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (LiquidAI), tipo `lfm2` |
| Parametros totales | ~1,2B (1.170.340.608) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en config; entrenado con maxlen 384 |
| Tipos de cuantizacion | no disponible (el repo solo distribuye BF16) |
| Idiomas soportados | Ingles y ruso |
| Licencia | LFM 1.0 (`other`), heredada del modelo base |
| Formato de pesos | Safetensors (BF16, ~2,34 GB) |

## Arquitectura y entrenamiento

La pila LFM2 consta de 16 capas que combinan bloques de convolucion corta con bloques de atencion completa, con tamano oculto de 2048, 32 cabezas de consulta y 8 cabezas KV, tamano de feed-forward de 12288, vocabulario de 65.536 y embeddings atados. El valor de RoPE theta es 1.000.000 y el numero maximo de posiciones configurado es de 128.000 tokens.

El ajuste se realizo con un adaptador LoRA (r16 / alpha 32 / dropout 0.05) en dos etapas, con enmascaramiento de perdida sobre la respuesta (solo se calcula la perdida en la respuesta) y alineacion en fronteras BPE; los primeros 20 tokens de cada respuesta (veredicto y puntuacion) reciben un peso 8x. La etapa 1 uso LR 2e-4, batch 2, acumulacion 8, maxlen 384 y 2 epocas, alcanzando un `val_loss` minimo de 0,01605 en el paso 1640. La etapa 2 (reanudacion) aplico sobremuestreo de pares (train + pairwise x3 copias extra, hasta 2494 filas), LR 1e-4 y 2 epocas, con `val_loss` minimo de 0,00789 en el paso 2360. El adaptador se fusiono despues en los pesos base.

Los datos de entrenamiento consisten en `sft_train.jsonl` con 1900 filas y `sft_val.jsonl` con 197 filas (particion determinista). La composicion del entrenamiento es: FULL 646, COMPACT 646, CRITIQUE 262, PAIRWISE 198, RUBRIC 107 y AGENT 41. Todos los modos se entrenaron desde un base preentrenado puro, sin base SFT/Instruct.

## Capacidades

- Generacion de veredictos en JSON estricto como unico formato de salida.
- Seis modos seleccionables mediante sufijo de prompt: FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC y AGENT.
- Evaluacion con campos `verdict`, `score`, `confidence`, `reward` y `criteria` desglosados (correctness, instruction_following, completeness, factuality).
- Deteccion de errores con `span`, `type`, `expected` y `severity` (major/minor).
- Auditoria con indicadores de conflicto de referencia, pregunta ambigua, manipulacion del juez y evidencia insuficiente.
- Comparacion por pares con esquema `{"winner","score_a","score_b"}` (A/B/tie).
- Generacion de rubricas con criterios ponderados (peso 1..3).
- Evaluacion de agentes: `errors[].span` como identificador de paso y tipos `ignored_tool_error`, `no_verification`, `contradicts_observation` y `no_final_answer`.
- Capacidad bilingue ingles-ruso.
- Generacion determinista.
- No dispone de tool calling ni de capacidades de vision o audio segun la informacion disponible.

## Casos de uso

- Evaluacion automatizada de respuestas en pipelines de RLHF/DPO: el modelo actua como juez generativo que puntua respuestas candidatas frente a una referencia y devuelve un reward en el rango [-1, 1] junto con criterios desglosados, adecuado para alimentar senales de recompensa.
- Filtrado de calidad en conjuntos de datos: en modo COMPACT, el modelo devuelve unicamente una puntuacion 1.0/0.0, lo que permite clasificar a gran escala respuestas correctas e incorrectas con un coste de tokens minimo.
- Comparacion de modelos por pares: en modo PAIRWISE, el modelo elige entre dos candidatos A y B con puntuaciones asociadas, util para torneos de evaluacion o seleccion de checkpoints.
- Generacion de rubricas de evaluacion: en modo RUBRIC, el modelo produce criterios ponderados a partir de una tarea, que pueden reutilizarse como plantillas de evaluacion en sistemas posteriores.
- Auditoria de agentes: en modo AGENT, el modelo revisa el historial de un agente y detecta fallos como errores de herramienta ignorados, ausencia de verificacion o contradicciones con observaciones, util para depurar sistemas multi-paso.
- Retroalimentacion explicativa: en modo CRITIQUE, el modelo emite una critica textual junto al veredicto y la puntuacion, adecuado para interfaces que muestran al usuario por que una respuesta es incorrecta.
- Control de calidad en atencion al cliente: el modelo puede evaluar respuestas generadas frente a referencias internas y marcar errores de factualidad o cumplimiento de instrucciones antes de enviarlas al usuario final.

## Benchmarks y rendimiento

| Modelo | Parametros | Sonda funcional | Mejor val_loss |
|---|---:|---:|---:|
| Verity 1.0 Beryllium | ~1,2B | 27/27 | 0,00789 |

La sonda funcional de 27 casos construidos a mano sobre los pesos BF16 pasa en su totalidad y cubre los seis modos: FULL (marcas de estres, unidades bajo coincidencia estricta y exacta, RU/JSON/frases identicas, aritmetica, hechos, codigo bueno/malo, parcialmente correcto, palabras no vistas), COMPACT (1.0/0.0), CRITIQUE, PAIRWISE (A/B/tie con esquemas exactos), RUBRIC y AGENT. Se trata de una prueba de humo funcional de cumplimiento de formato y modo, no de un benchmark de precision general; no se publica puntuacion ABench75 del propio juez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en BF16 para los pesos; no se dispone de estimaciones para cuantizaciones alternativas.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM para BF16; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM en BF16.
- Opciones de despliegue: transformers con el wrapper `GenJudge` incluido en el repositorio (`judge.py`); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Verity 1.0 Beryllium | ~1,2B | 128.000 (config), entrenado a 384 | Juez generativo JSON estricto, 6 modos, EN/RU | LFM 1.0 (`other`) | Hugging Face |
| LiquidAI/LFM2-1.2B | ~1,2B | 128.000 | Base preentrenado puro | LFM 1.0 | Hugging Face |
| LFM2.5-1.2B-Instruct | ~1,2B | 128.000 | Instruct generalista | LFM 1.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros jueces generativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo emite JSON estricto; no es adecuado para generacion de texto libre ni conversacion abierta.
- La ventana de contexto configurada es de 128.000 tokens, pero el entrenamiento se realizo con maxlen 384, por lo que el rendimiento mas alla de esa longitud no esta validado.
- Cobertura linguistica limitada a ingles y ruso.
- La licencia LFM 1.0 (`other`) heredada del base impone restricciones que deben revisarse antes de uso comercial.
- Riesgo de alucinacion en los juicios: el modelo puede emitir veredictos o explicaciones incorrectas, especialmente fuera de la distribucion de entrenamiento.
- El conjunto de entrenamiento es pequeno (1900 filas) y el modo AGENT tiene solo 41 ejemplos, lo que puede limitar su robustez en escenarios complejos.
- La sonda funcional de 27 casos es una prueba de formato y modo, no una medida de precision general; no hay benchmark publico del juez.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio solo distribuye pesos BF16; no se incluyen adaptadores LoRA separados.

## Enlaces

- Hugging Face: https://huggingface.co/AuroraSystem/Verity-1.0-1.2B-Beryllium
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2-1.2B/blob/main/LICENSE
