# AuroraSystem/Verity-1.0-0.4B-Helium

## Resumen

Verity 1.0 Helium es un modelo juez generativo de aproximadamente 0,35B de parámetros desarrollado por Aurora System, construido mediante fine-tuning completo (full SFT) sobre el modelo base puro `LiquidAI/LFM2.5-350M`. Su función es evaluar respuestas de candidatos frente a una pregunta y una referencia, emitiendo exclusivamente un veredicto en JSON estricto. Es el modelo más pequeño y rápido de la línea Verity 1.0, pensado para comprobaciones en línea, reranking y anotación de tipo ABench.

La arquitectura subyacente es LFM2 de LiquidAI, un stack híbrido de 16 capas que combina bloques de convolución corta con bloques de atención completa, tamaño oculto 1024, 16 cabezas de consulta y 8 de KV, FF de 6656 y vocabulario de 65 536 con embeddings atados. El contexto configurado es de 128 000 tokens, aunque el entrenamiento se realizó con longitud máxima de 512.

Su relevancia radica en que ofrece un juez determinista y bilingüe (inglés y ruso) con seis modos seleccionables por prompt (FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC y AGENT), lo que permite integrarlo en pipelines de evaluación automática con un coste de cómputo muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (LiquidAI), híbrida convolución corta + atención completa, 16 capas |
| Parametros totales | 354 483 968 (~0,35B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens según configuración; entrenado con maxlen 512 |
| Tipos de cuantizacion | no disponible (el repositorio distribuye solo BF16) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | LFM 1.0 (`other`), heredada del modelo base |
| Formato de pesos | Safetensors (BF16, ~709 MB) |

## Arquitectura y entrenamiento

El modelo se apoya en el stack LFM2 de LiquidAI: 16 capas que mezclan bloques de convolución corta con bloques de atención completa, tamaño oculto 1024, 16 cabezas de consulta y 8 de KV, FF de 6656, vocabulario de 65 536 y embeddings atados. El RoPE theta es de 1 000 000 y la posición máxima configurada alcanza los 128 000 tokens.

El entrenamiento consistió en un full SFT de todos los pesos partiendo de un base puro preentrenado, sin variante Instruct, con enmascarado de pérdida sobre la respuesta (loss solo en el turno de respuesta) y alineación en fronteras BPE. Los primeros 20 tokens de cada respuesta (veredicto y puntuación) se ponderaron 8×. Hiperparámetros: 4 épocas, batch 2, acumulación 8, LR 2e-5, maxlen 512, BF16, schedule coseno y gradient checkpointing. El mejor checkpoint alcanzó un `val_loss` de 0,0542 en el paso 3280.

Los datos de entrenamiento son `sft_train.jsonl` con 1900 filas y `sft_val.jsonl` con 197 filas (split determinista). La composición del conjunto de entrenamiento es: FULL 646, COMPACT 646, CRITIQUE 262, PAIRWISE 198, RUBRIC 107 y AGENT 41. Los seis modos se entrenaron desde el base puro, de modo que el modelo solo conoce la salida en JSON estricto.

## Capacidades

- Evaluación de respuestas candidatas frente a una pregunta y una referencia, con veredicto (`correct`, `incorrect`, `partially_correct`), puntuación, confianza, reward y criterios detallados.
- Seis modos seleccionables por sufijo de prompt: FULL, COMPACT, CRITIQUE, PAIRWISE, RUBRIC y AGENT.
- Salida exclusivamente en JSON estricto, con generación determinista.
- Modo PAIRWISE para comparación A/B con empate y puntuaciones exactas.
- Modo RUBRIC para generar criterios con pesos de 1 a 3.
- Modo AGENT para evaluar trazas de agente, con tipos de error específicos (`ignored_tool_error`, `no_verification`, `contradicts_observation`, `no_final_answer`).
- Capacidad bilingüe inglés-ruso.
- No dispone de capacidades de visión, audio ni tool calling general; su única función es la emisión de veredictos JSON.

## Casos de uso

- Evaluación automática de respuestas en pipelines de LLM-as-a-judge: el modelo recibe pregunta, referencia y candidato en modo FULL y devuelve un veredicto estructurado con puntuación y errores, adecuado para anotación masiva con coste mínimo gracias a sus 0,35B de parámetros.
- Reranking de candidatos generados: en modo PAIRWISE compara dos respuestas A y B y devuelve el ganador con puntuaciones, útil para seleccionar la mejor salida entre varias generaciones.
- Comprobaciones en línea de baja latencia: en modo COMPACT emite solo una puntuación (1.0 o 0.0), lo que permite filtrar respuestas en tiempo real dentro de un servicio.
- Generación de rúbricas de evaluación: en modo RUBRIC produce criterios con pesos, que pueden alimentar sistemas de scoring posteriores o revisiones humanas.
- Auditoría de trazas de agentes: en modo AGENT analiza el historial de pasos de un agente y detecta errores como ignorar fallos de herramientas o no emitir respuesta final.
- Anotación de conjuntos de datos de evaluación: el modelo puede etiquetar pares pregunta-referencia-candidato en inglés y ruso para construir benchmarks o datasets de entrenamiento de jueces mayores.
- Crítica textual: en modo CRITIQUE genera una crítica en texto junto al veredicto y la puntuación, útil para informes de calidad de respuestas.

## Benchmarks y rendimiento

| Modelo | Parametros | Functional probe | Best val_loss |
|---|---:|---:|---:|
| Verity 1.0 Helium | ~0,35B | 27/27 | 0,0542 |

La sonda funcional de 27 casos cubre los seis modos: FULL (marcas de estrés, unidades bajo coincidencia estricta y exacta, frases idénticas en ruso/JSON, aritmética, hechos, código bueno/malo, parcialmente correcto, palabras no vistas), COMPACT (1.0/0.0), CRITIQUE, PAIRWISE (A/B/empate con puntuaciones exactas), RUBRIC (claves) y AGENT (ok/bad/historial corto). Se trata de una prueba de humo de formato y cumplimiento de modos, no de un benchmark de precisión general; no se publica puntuación ABench75 del propio juez.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,7 GB de pesos más overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer de gama baja y en CPU para inferencia puntual.
- Opciones de despliegue: transformers (librería declarada), con wrapper `judge.py` (`GenJudge`) incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verity 1.0 Helium | ~0,35B | 128 000 (entrenado a 512) | Juez generativo JSON estricto, en/ru | LFM 1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M | ~0,35B | no disponible | Base preentrenado general | LFM 1.0 | Hugging Face |
| Jueces generativos de mayor tamaño (p. ej. familia 7B-70B) | 7B-70B | variable | Evaluación de respuestas | variable | variable |

No se dispone de datos comparativos de rendimiento frente a otros jueces en la información proporcionada; la única referencia cuantitativa es la sonda funcional de 27 casos y el `val_loss` de 0,0542.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo solo emite JSON estricto, pero puede parafrasear nombres de criterios en modo RUBRIC (por ejemplo, `код полностью без ошибок` en lugar de `решение полное, без заглушек`), aunque los pesos 3/2/1 se mantienen correctos.
- Limitación de contexto: aunque la configuración admite 128 000 tokens, el entrenamiento se realizó con maxlen 512, por lo que el comportamiento más allá de esa longitud no está validado.
- Idiomas: solo inglés y ruso; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: licencia LFM 1.0 heredada del base; es necesario revisar los términos del enlace de licencia para uso comercial.
- Caveat para producción: la sonda de 27 casos es una prueba de humo de formato y cumplimiento de modos, no una medida de precisión general; no hay puntuación ABench75 publicada del juez.
- El repositorio solo distribuye el checkpoint BF16; no hay versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/AuroraSystem/Verity-1.0-0.4B-Helium
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
