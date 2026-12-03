# joebos/Second-1.1-4B

## Resumen

Second-1.1-4B es un modelo de lenguaje especializado en la explicación y el análisis de partidas de ajedrez, desarrollado por el usuario joebos y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, con 4.205.751.296 parámetros, orientado a generar explicaciones fundamentadas (grounded) sobre posiciones y jugadas de ajedrez, presumiblemente a partir de partidas de Lichess. Su propósito es servir como motor de revisión post-partida, no como jugador.

El modelo se ha entrenado mediante SFT seguido de aprendizaje por refuerzo (GRPO con tres flujos y variante GDPO), optimizando contra once comprobaciones deterministas de una función de recompensa denominada Reward v3. Además, se ha destilado a partir de un modelo mayor, Second-1.1-27B, lo que sugiere una estrategia de destilación para transferir capacidades de un modelo grande a uno de 4B parámetros.

Es relevante ahora porque ocupa un nicho muy concreto —explicación de ajedrez con verificación automática de calidad— y porque su autor publica benchmarks congelados sobre un conjunto de 320 ítems, además de pesos GGUF para despliegue local y una extensión de navegador que bloquea su uso en partidas en vivo. La licencia Apache 2.0 facilita su uso comercial y su integración en herramientas de estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada; existen pesos GGUF en repo aparte |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en `joebos/Second-1.1-4B-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con 4.205.751.296 parámetros. No se especifica en la información disponible si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia; el tag `qwen3_5_text` indica que se trata de la variante textual de dicha familia.

El entrenamiento combina dos fases: primero un ajuste supervisado (SFT) y después aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) en una configuración de tres flujos y variante GDPO, guiado por once comprobaciones deterministas de la función Reward v3. Adicionalmente, el modelo se ha destilado desde Second-1.1-27B, un modelo mayor de la misma familia. No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de la referencia a Lichess como fuente de partidas.

## Capacidades

- Generación de texto conversacional orientada a la explicación de ajedrez.
- Análisis y explicación de posiciones y jugadas en formato de revisión post-partida.
- Razonamiento fundamentado (grounded) sobre el estado de una partida, con verificación mediante comprobaciones deterministas de recompensa.
- Capacidad de destilación de un modelo mayor (27B) para reproducir su comportamiento explicativo con menor coste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está diseñado para revisión, no para juego autónomo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de explicación con control de longitud (banda objetivo de longitud) y veredicto de precisión reportado en benchmarks.

## Casos de uso

- Revisión post-partida en aplicaciones de ajedrez: el modelo genera explicaciones de las jugadas de una partida ya finalizada, integrándose en un flujo que le pasa la secuencia de movimientos y recibe texto explicativo. Es adecuado por su entrenamiento específico con datos de Lichess y su función de recompensa orientada a la calidad explicativa.
- Extensión de navegador para estudio: el autor publica una extensión de Chrome que usa el modelo y falla de forma cerrada en partidas en vivo y puzles, de modo que el modelo se emplea únicamente en contextos de análisis posterior.
- Generación de comentarios de partidas para plataformas de ajedrez: el modelo puede producir anotaciones con una longitud controlada (banda objetivo del 100 % en los benchmarks) para publicar resúmenes de partidas en webs o boletines.
- Herramienta educativa para clubes y academias: explicaciones en inglés de errores y planes en posiciones concretas, útil para material de entrenamiento de jugadores intermedios.
- Despliegue local con llama.cpp, Ollama o LM Studio: gracias a los pesos GGUF publicados, el modelo puede ejecutarse en equipos sin GPU dedicada para sesiones de estudio sin conexión.
- Investigación en RL para dominios verificables: el modelo sirve como caso de estudio de GRPO con recompensas deterministas (Reward v3) en un dominio con reglas formales como el ajedrez.
- Filtrado y evaluación de explicaciones generadas: las once comprobaciones de Reward v3 pueden reutilizarse como validador automático de textos de ajedrez en pipelines de control de calidad.

## Benchmarks y rendimiento

Resultados publicados sobre el conjunto congelado `testset-1.1` (320 ítems, Reward v3):

| Métrica | Resultado |
|---|---|
| Hard-fail rate | 3,75 % (12/320) |
| Mean reward | 0,9418 |
| Verdict accuracy | 99,44 % |
| Length in target band | 100,0 % |
| Debiased rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-head vs Second-1.1-2B | 155W–88L–77T (60,49 % LC-WR, 80,0 % swap agreement) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.205.751.296 parámetros, en fp16 serían necesarios aproximadamente 8,4 GB de pesos; en cuantizaciones de 8 bits, unos 4,2 GB; en 4 bits, unos 2,1 GB, más overhead de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060/4060/4070) debería bastar en cuantización de 4-8 bits; para fp16 se recomienda una GPU con 16 GB o más (RTX 4080/4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cuantizaciones GGUF de 4-8 bits; el repo GGUF está pensado para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los pesos GGUF; el repo principal en safetensors permite vLLM o TGI, aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B | 4,2 B | no disponible | Explicación de ajedrez | Apache 2.0 | Hugging Face (repo principal y GGUF) |
| Second-1.1-27B | no disponible | no disponible | Explicación de ajedrez (modelo mayor del que se destila) | no disponible | Referenciado en la model card |
| Second-1.1-2B | no disponible | no disponible | Explicación de ajedrez (variante menor) | no disponible | Referenciado en la model card |
| Qwen/Qwen3.5-4B | 4 B (aproximado) | no disponible | Modelo base generalista | no disponible | Hugging Face |

La comparación con alternativas generalistas de 4B parámetros no está documentada en la información disponible; los únicos puntos de referencia publicados son las variantes 2B y 27B de la propia familia Second.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un modelo especializado en ajedrez: su uso fuera de ese dominio no está validado y probablemente degrade su calidad.
- Riesgo de alucinación en la evaluación de posiciones: aunque el verdict accuracy reportado es del 99,44 %, el hard-fail rate del 3,75 % indica que una parte de las salidas no supera las comprobaciones deterministas.
- La model card restringe el uso previsto a revisión post-partida y estudio; la extensión oficial bloquea su uso en partidas en vivo y puzles, por lo que un uso en juego activo iría contra el diseño declarado.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-4B puede heredar sesgos del modelo base.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con partidas muy largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de un despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B
- Pesos GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Demo estática: https://huggingface.co/spaces/joebos/second-chess-demo
- Código fuente y extensión de Chrome: https://github.com/kleinebossie/second
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
