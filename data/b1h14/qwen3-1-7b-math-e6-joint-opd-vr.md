# B1h14/qwen3-1.7b-math-e6-joint-opd-vr

## Resumen

B1h14/qwen3-1.7b-math-e6-joint-opd-vr es un ajuste fino del modelo base Qwen3-1.7B-Base orientado a razonamiento matematico, publicado por el usuario B1h14 como parte de una ablacion experimental sobre tecnicas de destilacion. El modelo no busca ser un producto final, sino un punto de control reproducible (ronda 3) dentro de un estudio que compara la mezcla conjunta de destilacion on-policy (OPD) y aprendizaje por refuerzo con recompensa verificable (RLVR) frente a una secuencia limpia de etapas.

El experimento concluye que inyectar recompensas de resultado directamente en el paso denso de KL degrada ligeramente el rendimiento frente a la ronda 0 (74,0% en Val-Dev frente a 73,5% en la ronda 3), lo que respalda la hipotesis de que las etapas secuenciales superan a la mezcla conjunta. El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con 1.720.574.976 parametros (aproximadamente 1,7 mil millones) y un repositorio de 3,5 GB.

Por su tamano y su enfoque en matematicas, resulta relevante para quienes investigan destilacion de modelos grandes a pequenos y tecnicas de RLVR, asi como para experimentos de razonamiento matematico en entornos con recursos limitados. Su ventana de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el profesor se uso en 4-bit AWQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros, y se ajusta mediante un esquema de destilacion con un profesor de mayor tamano: Qwen/Qwen3-8B-AWQ cuantizado en 4-bit AWQ (5,78 GiB). El entrenamiento combina destilacion on-policy (OPD) con un paso denso de divergencia KL inversa sobre los 32 tokens mas probables (Top-32 LSM Reverse-KL) y un gradiente de politica basado en recompensa verificable (RLVR).

La innovacion del experimento E6 consiste en mezclar las recompensas de resultado directamente en el paso de KL denso, en lugar de mantener etapas secuenciales separadas. Los resultados muestran que esta mezcla conjunta se mantiene por debajo de la ronda 0 en las tres rondas evaluadas (73,0%, 73,5% y 73,5% frente a 74,0%), lo que confirma que las etapas secuenciales limpias superan a la mezcla. Los datos de entrenamiento provienen del dataset B1h14/qwen3-math-distillation-training-data. No se especifican el numero total de tokens ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion y aritmetica de varios pasos.
- Resolucion de problemas tipo MATH-500, GSM8K y AMC23, con cadenas de razonamiento relativamente largas (765 tokens de media en MATH-500).
- Generacion con decodificacion greedy, asi como muestreo con multiples candidatos (maj@4, pass@4, self-consistency).
- Capacidad conversacional segun el pipeline declarado (text-generation con etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion de modelos: sirve como punto de control reproducible (ronda 3) para replicar el experimento E6 y comparar mezcla conjunta frente a etapas secuenciales de OPD y RLVR.
- Evaluacion de tecnicas RLVR: permite medir el efecto de inyectar recompensas verificables en el paso de KL denso sobre el rendimiento en Val-Dev-200 y MATH-500.
- Generacion de soluciones matematicas en entornos con recursos limitados: con 1,7 mil millones de parametros cabe en GPU de consumo y puede desplegarse para resolver problemas de aritmetica y algebra de nivel escolar y competicion.
- Aprendizaje automatico de matematicas: el modelo puede generar cadenas de razonamiento paso a paso (con 765 tokens de media en MATH-500) utiles como material de estudio o para anotacion automatica de soluciones.
- Auto-consistencia en produccion de bajo coste: las metricas maj@4 (74,2% en MATH-500) y pass@4 (80,8%) permiten usar muestreo multiple para mejorar la fiabilidad en tareas de verificacion.
- Base para ajustes finos adicionales: al ser un modelo pequeno con licencia Apache 2.0, sirve como punto de partida para experimentos de destilacion o RLVR en dominios especificos.
- Evaluacion comparativa de profesores cuantizados: permite estudiar el impacto de usar un profesor de 8B en 4-bit AWQ sobre un estudiante de 1,7B.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MATH-500 (n=500), greedy | 67,0% |
| MATH-500, S@1 | 66,25% |
| MATH-500, maj@4 | 74,2% |
| MATH-500, pass@4 | 80,8% |
| MATH-500, tokens medios | 765,0 (truncados: 13,4%) |
| GSM8K (300-slice, OOD), greedy | 84,67% |
| GSM8K, tokens medios | 323,6 (truncados: 1,67%) |
| AMC23 (n=40, OOD), greedy | 37,5% |
| AMC23, S@1 | 38,12% |
| AMC23, maj@4 | 42,5% |
| AMC23, pass@4 | 62,5% |
| AMC23, tokens medios | 1355,0 (truncados: 42,5%) |
| Val-Dev-200 held-out, greedy | 74,0% |
| Val-Dev-200, tokens medios | 683,5 (truncados: 8,0%) |

Ademas, la model card reporta la evolucion por rondas del experimento: ronda 0 con 74,0%, ronda 1 con 73,0%, ronda 2 con 73,5% y ronda 3 con 73,5% en Val-Dev. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1 GB, aunque estos formatos no se distribuyen oficialmente en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- Opciones de despliegue: transformers (metodo documentado en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e6-joint-opd-vr | 1,72 B | no disponible | Destilacion matematica con OPD + RLVR | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ | 8 B (profesor) | no disponible | Modelo mayor cuantizado en 4-bit | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion (ablacion E6, ronda 3) y no un modelo afinado para produccion; su rendimiento queda por debajo de la ronda 0 del propio experimento.
- Riesgo de alucinacion en razonamiento matematico: la truncacion en AMC23 alcanza el 42,5% con una media de 1355 tokens, lo que indica que muchas cadenas se cortan antes de concluir.
- Limitacion idiomatica: la model card declara unicamente ingles, por lo que el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se especifica; el truncamiento observado sugiere un limite practico que afecta a problemas largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B-Base conviene revisar las condiciones del modelo base.
- Solo 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El profesor se uso en cuantizacion 4-bit AWQ, lo que puede introducir ruido en la senal de destilacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e6-joint-opd-vr
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Notebook complementario (referenciado en la model card): `submission/additional_experiments/additional_experiments.ipynb`
