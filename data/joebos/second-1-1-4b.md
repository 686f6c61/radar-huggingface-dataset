# joebos/Second-1.1-4B

## Resumen

Second-1.1-4B es un modelo de lenguaje especializado en el análisis de partidas de ajedrez, desarrollado por el usuario joebos y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, con 4.205.751.296 parámetros totales, orientado especificamente a la revision post-partida y al estudio de ajedrez sobre datos de Lichess y con referencia a Stockfish. El modelo se presenta como la "desktop performance tier" de la familia Second, destilado a partir del modelo mayor Second-1.1-27B.

La relevancia del modelo radica en su enfoque verticalizado: en lugar de competir como un LLM de proposito general, Second-1.1-4B se entrena con SFT seguido de un proceso de aprendizaje por refuerzo con recompensas verificables (3-stream GDPO GRPO) bajo 11 comprobaciones deterministas de "Reward v3". Esto lo hace adecuado para ejecucion local en equipos de escritorio, con cuantizaciones GGUF disponibles para llama.cpp y una extension de navegador que bloquea su uso en partidas en vivo.

El modelo esta disenado estrictamente para revision y estudio de partidas ya jugadas, no para asistencia durante el juego. Su tamano compacto (4B) y su licencia permisiva lo convierten en una opcion accesible para desarrolladores que quieran integrar analisis de ajedrez en aplicaciones locales sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, tag qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 1024) |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo joebos/Second-1.1-4B-GGUF |

## Arquitectura y entrenamiento

Second-1.1-4B es un ajuste fino del modelo Qwen/Qwen3.5-4B, un transformer de 4.205 millones de parametros. El entrenamiento combina una fase de SFT (supervised fine-tuning) con una fase de aprendizaje por refuerzo basada en GRPO (Group Relative Policy Optimization) en su variante 3-stream GDPO, supervisada por 11 comprobaciones deterministas de recompensa verificable denominadas "Reward v3". Ademas, el modelo se destila a partir de Second-1.1-27B, el modelo mayor de la misma familia.

La innovacion tecnica principal es el uso de recompensas verificables y deterministas para el dominio del ajedrez, lo que permite optimizar el modelo hacia criterios objetivos (como la precision del veredicto, la longitud de la respuesta en banda objetivo y la tasa de fallo duro) en lugar de depender unicamente de preferencias humanas. El modelo emplea una plantilla de prompt estructurada y un template "non-thinking", documentado en el repositorio del proyecto.

## Capacidades

- Generacion de texto especializada en analisis y revision de partidas de ajedrez.
- Evaluacion de posiciones y veredictos sobre jugadas (verdict accuracy reportada del 99,44% en el testset interno).
- Razonamiento orientado a estudio post-partida con datos de Lichess y referencia a Stockfish.
- Formato de entrada estructurado mediante plantilla de prompt especifica.
- Ejecucion local en equipos de escritorio mediante cuantizacion GGUF.
- Integracion como extension de navegador (Chrome/Edge) con bloqueo en partidas en vivo.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito mas alla del template non-thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Revision post-partida en aplicaciones de escritorio: el modelo analiza partidas ya finalizadas y genera veredictos sobre jugadas concretas, aprovechando su entrenamiento especifico con recompensas verificables para producir evaluaciones consistentes.
- Extension de navegador para estudio de ajedrez: integrado en la extension publicada en Chrome Web Store, permite revisar partidas en plataformas como Lichess, con bloqueo automatico (fail-closed) durante partidas en vivo para evitar trampas.
- Herramienta de entrenamiento personal: un jugador puede cargar sus partidas y obtener analisis textuales orientados al estudio, con la ventaja de ejecucion local y sin coste por consulta.
- Demo web sin instalacion: el Space joebos/second-chess-demo permite probar el modelo directamente en el navegador para evaluar su comportamiento antes de desplegarlo.
- Integracion en pipelines de analisis por lotes: al ser un modelo de 4B con pesos safetensors y transformers, puede procesar lotes de partidas en servidores modestos para generar informes de revision.
- Desarrollo de asistentes de ajedrez locales: sirve como componente de inferencia en aplicaciones de escritorio o moviles que requieran privacidad y funcionamiento offline mediante llama.cpp y GGUF Q4_K_M.
- Investigacion en RL con recompensas verificables: el dataset joebos/second-chess-bench-1.1 y el codigo fuente permiten reproducir y estudiar el entrenamiento con GRPO/GDPO en un dominio acotado.

## Benchmarks y rendimiento

Resultados publicados en el testset congelado testset-1.1 (320 items, Reward v3):

| Metrica | Valor |
|---|---|
| Hard-Fail Rate | 3,75% (12/320) |
| Mean Reward | 0,9418 |
| Verdict Accuracy | 99,44% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,75 / 5,0 |
| Head-to-Head vs Second-1.1-2B | 155W-88L-77T (60,49% LC-WR, 80,0% swap agreement) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16 para los 4.205 millones de parametros; alrededor de 2,5-3 GB con cuantizacion Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4090); para FP16 se recomienda al menos 10-12 GB (RTX 3080, RTX 4080, A100, H100).
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con cuantizacion GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp (documentado con llama-cli y flag -hf), transformers, y presumiblemente vLLM/Ollama/TGI al ser compatible con el ecosistema transformers, aunque no se documentan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-4B | 4,2B | no disponible | Ajedrez (post-partida) | Apache 2.0 | Hugging Face, GGUF, demo web |
| Second-1.1-27B | no disponible | no disponible | Ajedrez (post-partida) | no disponible | Hugging Face |
| Second-1.1-2B | no disponible | no disponible | Ajedrez (post-partida) | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Proposito general | no disponible | Hugging Face |

La comparativa con modelos de ajedrez de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para revision y estudio de partidas ya jugadas; su uso durante partidas en vivo esta bloqueado por diseno en la extension (fail-closed).
- Solo soporta ingles, lo que limita su uso en otros idiomas.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso con partidas o historiales largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, aunque mitigado parcialmente por el entrenamiento con recompensas verificables y las comprobaciones deterministas.
- La evaluacion se basa en un testset interno (testset-1.1) y una rubrica con gemini-3.8-flash, sin benchmarks estandar independientes publicados.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones de la licencia y las politicas de las plataformas de ajedrez integradas.
- El modelo no debe emplearse como asistente en vivo en plataformas de ajedrez, ya que ello violaria las normas de juego limpio de dichas plataformas.
- No hay informacion sobre sesgos especificos ni sobre el comportamiento fuera del dominio del ajedrez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-4B
- GGUF (llama.cpp): https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Modelo mayor de la familia: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Codigo fuente y evaluaciones: https://github.com/kleinebossie/second
- Informe de evaluacion: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-4B.md
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Extension de navegador: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
