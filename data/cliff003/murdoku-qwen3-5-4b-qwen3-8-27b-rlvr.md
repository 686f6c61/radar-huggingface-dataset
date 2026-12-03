# cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR

## Resumen

Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR es un ajuste fino especializado del modelo Qwen3.5-4B de Alibaba, desarrollado por el usuario independiente cliff003. Se trata de un estudiante de 4B parámetros destilado a partir del profesor Qwen3.8-27B mediante SFT y posteriormente refinado con 25 pasos de aprendizaje por refuerzo con recompensas verificables (RLVR, variante GRPO). El modelo está diseñado exclusivamente para resolver puzles de lógica del juego Murdoku, un reto de colocación en cuadrícula con pistas en lenguaje natural donde hay que identificar al asesino.

La relevancia del modelo es acotada: se presenta como un piloto que valida de extremo a extremo un pipeline de RLVR sobre un especialista estrecho. El autor reconoce explícitamente que la mejora sobre el checkpoint SFT de partida no es estadísticamente significativa (781 frente a 753 puzles resueltos de 1.000, McNemar p = 0,13), por lo que para la mayoría de propósitos el modelo SFT previo es equivalente.

Arquitectura transformer multimodal con un codificador visual de 0,33B parámetros, aunque la evaluación se realizó únicamente sobre texto en inglés. El contexto operativo es de 131.072 tokens con gestión de memoria externa. Licencia Apache-2.0 y pesos en bf16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con codificador visual de 0,33B |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (con limpieza a 32.768 al superar 49.152) |
| Tipos de cuantizacion | No disponible (solo se publican pesos bf16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (bf16, un unico archivo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de 4,66B parámetros que incluye un codificador visual de 0,33B. El pipeline de entrenamiento consta de dos fases. Primero, un SFT sobre episodios de Murdoku que produce el checkpoint Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT (paso 984, pasada 4). Después, 25 pasos de RLVR con gradiente de política relativo al grupo al estilo GRPO, operando sobre los propios tokens del estudiante, con ventaja calculada como recompensa menos la media del grupo, sin estandarización, sin término KL y sin bonus de entropía.

La función de recompensa combina 0,2 × precisión de colocación + 0,8 × resolución estricta, evaluada por un verificador exacto al final del episodio. Cada paso usó 4 puzles nuevos con 4 episodios por puzle (todos conservados), sin solapamiento con Murdoku Bench. Optimizador AdamW con learning rate constante de 2e-6, weight decay 0,01, clip ε = 0,004 (doble clip 3), una actualización por paso. Los episodios permitían hasta 40 turnos y 32.768 tokens generados por turno (81.920 en los pasos 1–7). El entrenamiento se ejecutó con el launcher de Agent Horizon sobre veRL, en 4 slices de 48 GB de GPUs NVIDIA RTX PRO 6000 Blackwell, con 98 horas-slice más 8 de prueba de humo. Los pesos apenas se movieron: el cambio L2 relativo respecto al checkpoint SFT es de 0,0017, aproximadamente 1/17 del cambio que el SFT introdujo sobre la base, y el 39,6% de los pesos del modelo de lenguaje difieren tras redondear a bf16.

## Capacidades

- Resolución de puzles de lógica Murdoku mediante razonamiento multi-paso con herramientas.
- Uso de tool calling a través de tres herramientas: `murdoku` (mostrar tablero, colocar, eliminar, marcar personas, comprobar reglas y enviar respuesta), `memory` (notas persistentes que sobreviven al vaciado de contexto) y `run_python` (ejecución en sandbox con NumPy, SciPy y OR-Tools).
- Razonamiento agéntico de hasta 50 turnos por puzle con modo thinking activado.
- Gestión de contexto largo con limpieza automática y memoria externa persistente.
- Generación de código Python para resolución de restricciones dentro del sandbox.
- Capacidad multimodal heredada de la base (image-text-to-text), aunque no evaluada en este ajuste.
- Competencia lingüística limitada al inglés en la tarea entrenada.

## Casos de uso

- Investigación en RLVR: el modelo sirve como referencia reproducible de un pipeline completo de refuerzo con recompensas verificables sobre un dominio con verificador exacto, útil para estudiar la dinámica de GRPO con pocos pasos y presupuesto reducido.
- Evaluación de destilación profesor-estudiante: permite comparar el rendimiento de un estudiante de 4B frente a un profesor de 27B (781 frente a 987 en el conjunto de test) en una tarea de razonamiento estructurado.
- Benchmarking de agentes con herramientas: su harness de tres herramientas y su protocolo de evaluación documentado lo hacen adecuado para probar frameworks de agentes (veRL, vLLM con tool calling) en tareas de planificación con verificación formal.
- Estudio de generalización en tamaño de tablero: los resultados por tamaño (266/300 en 6×6 frente a 124/200 en 9×9 y 0/60 en el ladder de 10×10 a 24×24) permiten analizar la degradación del razonamiento al crecer la instancia.
- Generación de datos sintéticos de puzles: puede usarse para producir trayectorias de resolución etiquetadas que alimenten otros entrenamientos, dado su uso de memoria persistente y Python.
- Docencia y divulgación sobre razonamiento neuro-simbólico: ilustra cómo un modelo pequeño con herramientas simbólicas (OR-Tools) supera con creces a su base sin entrenar (781 frente a 41) en una tarea de lógica.

## Benchmarks y rendimiento

Murdoku Bench, pista de texto. Un puzle cuenta como resuelto solo si la colocación y el asesino coinciden con la solución única. Intervalo de Wilson al 95% entre paréntesis. El benchmark no es público todavía.

| Conjunto | Este modelo | Qwen3.5-4B sin entrenar | Profesor Qwen3.8-27B |
|---|---|---|---|
| Test: 1.000 puzles clásicos, 6×6 a 9×9 | 781 (75,4–80,6%) | 41 | 987 |
| 6×6 (de 300) | 266 | 25 | 296 |
| 7×7 (de 300) | 246 | 14 | 297 |
| 8×8 (de 200) | 145 | 2 | 195 |
| 9×9 (de 200) | 124 | 0 | 199 |
| Ladder: 60 tableros de 10×10 a 24×24 | 0 | 0 | 35 |
| Dev: 300 puzles reservados | 225 (75/73/43/34 por tamaño) | 12 | No disponible |

Comparación con el checkpoint SFT de partida: test 781 frente a 753 (McNemar exacto p = 0,13); dev 225 frente a 225; ladder 0 frente a 2 (p = 0,5); subconjunto lite con packs manuales 152 frente a 142 (p = 0,25) y con nombres de preset desnudos 124 frente a 120 (p = 0,72). Ninguna diferencia es significativa. En el test, el modelo envió respuesta en 787 episodios, agotó turnos en 212 y alcanzó el límite de generación en 1.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos (4,54B × 2 bytes), más overhead de KV cache para contexto de 131.072 tokens, que puede requerir decenas de GB adicionales según el lote.
- GPU recomendadas: NVIDIA H100/H200 para la evaluación completa (test y ladder), tal como reporta el autor; RTX PRO 6000 Blackwell (slices de 48 GB) para réplicas lite.
- Cabe en GPU de consumo: sí en bf16 en GPUs con 16–24 GB (RTX 4090, RTX 3090) para contextos moderados; para el contexto completo de 131k se necesita más VRAM o cuantización.
- Opciones de despliegue: vLLM 0.31.0 con `--enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3` y `--max-model-len 131072`; también es compatible con el stack transformers. No se documenta soporte GGUF/llama.cpp/Ollama en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento consumió 98 horas-slice en 4 slices de 48 GB; la evaluación permitió hasta 4 horas por episodio y 120 s de timeout por llamada a `run_python`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Murdoku Bench (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR | 4,54B | 131.072 | 781/1.000 | Apache-2.0 | Hugging Face |
| Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT | 4,54B | 131.072 | 753/1.000 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base sin entrenar) | 4,66B | No disponible | 41/1.000 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (profesor) | 27B (aprox.) | No disponible | 987/1.000 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Especialista estrecho: entrenado solo con episodios de Murdoku y dependiente del harness de herramientas y los prompts de Murdoku Lab; sus capacidades generales no fueron evaluadas.
- La mejora sobre el checkpoint SFT no es estadísticamente significativa; el autor recomienda usar el SFT para la mayoría de propósitos.
- Falla por completo en tableros grandes: 0 de 60 en el ladder de 10×10 a 24×24, frente a 35 del profesor.
- Solo inglés y solo texto en la evaluación, pese a heredar capacidades multimodales sin verificar.
- Riesgo de alucinación en pistas y colocaciones no verificadas; el verificador exacto solo actúa al final del episodio.
- Dependencia de contexto muy largo (hasta 300k tokens generados por puzle) y de la herramienta `memory` para mantener el estado tras el vaciado de contexto.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está pensado para producción generalista.
- Benchmark no público: los resultados no son reproducibles de forma independiente por terceros.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5, hereda los sesgos de la base, no evaluados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-RLVR
- Checkpoint SFT de partida: https://huggingface.co/cliff003/Murdoku-Qwen3.5-4B-Qwen3.8-27B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Juego original: https://murdoku.com
- Implementación de reglas Murdoku Lab: https://github.com/EverywhereSafety/murdoku-lab
