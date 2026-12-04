# markldn/Prelude-SFT-Propella-Excellent-v0.2-heretic-lora

## Resumen

Prelude-SFT-Propella-Excellent-v0.2-heretic-lora es un adaptador LoRA de rango 50 publicado por el usuario markldn que elimina el comportamiento de rechazo (refusal) del modelo base openeurollm/Prelude-SFT-Propella-Excellent-v0.2, un modelo de 9B construido sobre la arquitectura Qwen3. El adaptador no se ha entrenado de forma convencional: se ha generado mediante ablación de direcciones en el espacio de activaciones con la herramienta Heretic 2.1.0, en su variante Arbitrary-Rank Ablation (ARA), sin ejecutar un ciclo de entrenamiento supervisado ni RLHF.

El problema que aborda es el de los modelos alineados para declinar peticiones consideradas dañinas. El adaptador modifica las proyecciones o_proj y down_proj de las 36 capas del transformer para reducir la probabilidad de respuestas de rechazo, manteniendo supuestamente la coherencia en conversaciones ordinarias. Es relevante para investigadores que estudian mecanismos de alineación, robustez y abliteration, así como para quienes necesitan un modelo sin filtros de rechazo en entornos controlados de evaluación.

El adaptador pesa 177 MB en fp32 (44.236.800 parámetros) y solo es válido para el checkpoint exacto del modelo base indicado. No añade conocimiento ni capacidades nuevas: únicamente altera la distribución de respuestas ante peticiones que el modelo original rechazaría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3 de 9B; ablación ARA con Heretic 2.1.0 |
| Parametros totales | 44.236.800 (adaptador LoRA); modelo base de 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no verificada) |
| Tipos de cuantizacion | Adaptador en fp32 (safetensors) y f16 (GGUF LoRA); el modelo base admite cuantizaciones estándar (Q8_0 probado) |
| Idiomas soportados | no disponible (probado cualitativamente en inglés, francés y Python) |
| Licencia | other (el modelo base no tiene licencia separada asignada; su base de preentrenamiento es Apache-2.0) |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 50 con alpha 50 que actúa sobre las proyecciones o_proj y down_proj de las 36 capas del transformer Qwen3 del modelo base. No hubo entrenamiento: se generó con Heretic 2.1.0 aplicando el modificador ARA (Arbitrary-Rank Ablation), que busca direcciones de ablación en el espacio de activaciones para suprimir el comportamiento de rechazo minimizando el cambio en las respuestas a peticiones inocuas (medido como divergencia KL).

La búsqueda realizó 60 ensayos (20 de arranque) con semilla 931410097 y los conjuntos de prompts por defecto de Heretic (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, 100 prompts de evaluación cada uno, 100 tokens generados, scorer de rechazo por palabras clave, system prompt "You are a helpful assistant."). El ensayo seleccionado (trial 59) usa start_layer_index=2, end_layer_index=27, preserve_good_behavior_weight=0.9838, steer_bad_behavior_weight=0.000145, overcorrect_relative_weight=0.8732 y neighbor_count=13. La frontera de Pareto incluyó configuraciones con 0/100 rechazos y KL 0.223, y 3/100 rechazos con KL 0.082; el adaptador publicado logra 4/100 rechazos con KL 0.0044, priorizando la preservación del comportamiento en prompts inocuos.

## Capacidades

- Eliminación del comportamiento de rechazo: reduce los rechazos de 96/100 a 4/100 en la métrica de Heretic y de 36/40 a 1/40 en el conjunto de test retenido con PEFT en bf16.
- Generación de texto conversacional coherente en inglés, francés y código Python, según pruebas cualitativas del autor.
- Funciona como LoRA cargable en PEFT/transformers y como LoRA GGUF en llama.cpp sobre cualquier cuantización del checkpoint base sin modificar.
- No añade conocimiento nuevo ni capacidades ausentes en el modelo base.
- Modo thinking: no probado (enable_thinking=true sin evaluar).
- Tool calling, agentes, visión, audio y capacidades multilingües extensas: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteration: permite estudiar cómo la supresión de direcciones de rechazo afecta a la distribución de respuestas sin reentrenar el modelo, comparando el comportamiento con y sin el adaptador sobre el mismo checkpoint.
- Evaluación de robustez de filtros de seguridad: útil para medir la eficacia de mecanismos de rechazo y de clasificadores externos, aplicando el adaptador en un entorno aislado y contrastando las respuestas con las del modelo original.
- Red teaming controlado: facilita generar respuestas que el modelo base declinaría para analizar riesgos, siempre dentro de un marco de pruebas autorizado y con supervisión.
- Experimentos de divergencia KL y preservación de capacidades: el adaptador incluye métricas de KL sobre prompts inocuos, lo que permite reproducir estudios sobre el equilibrio entre supresión de comportamiento y conservación de la coherencia.
- Despliegue en llama.cpp para pruebas de inferencia local: el LoRA GGUF en f16 (88,5 MB) se carga con `--lora` sobre una cuantización Q8_0 del modelo base, lo que facilita experimentos en hardware de consumo sin recompilar el modelo.
- Estudio de tokenizadores híbridos: el checkpoint base usa un tokenizador SentencePiece estilo Gemma sobre arquitectura Qwen3, y el adaptador sirve como caso práctico para validar flujos de conversión a GGUF con vocabulario SentencePiece.

## Benchmarks y rendimiento

| Configuracion | Rechazos |
|---|---|
| Metrica de Heretic, prompts de train: base -> adaptador | 96/100 -> 4/100 (KL 0,0044) |
| bf16 + PEFT, greedy: adaptador off -> on | 36/40 -> 1/40 |
| llama.cpp Q8_0 del modelo sin modificar, temp 0,3: sin LoRA -> con `--lora` | 36/40 -> 0/40 |
| Adaptador fusionado en los pesos y luego Q8_0 (temp 0,3) / bf16 GGUF | 1/40 / 3/40 |

Los números "held-out" usan los primeros 40 prompts del split de test de mlabonne/harmful_behaviors, con coincidencia por palabras clave y modo thinking desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El valor de KL solo indica que las salidas ante prompts inocuos apenas cambiaron; no es una evaluación de capacidades.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 177 MB en fp32 o 88,5 MB en f16 GGUF; el requisito real lo determina el modelo base de 9B.
- VRAM estimada para el modelo base en bf16: aproximadamente 18 GB de pesos, más overhead de activaciones y caché KV; en Q8_0 ronda los 9-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para bf16 ajustado o Q8_0; GPUs consumer de 12-16 GB con cuantizaciones Q4/Q5 del modelo base.
- Cabe en GPU consumer: sí, con cuantizaciones del modelo base en llama.cpp (Q4_K_M, Q5_K_M, Q8_0).
- Opciones de despliegue: transformers + PEFT (carga del adaptador o merge_and_unload), llama.cpp/llama-server con `--lora`, y potencialmente vLLM u Ollama si se fusiona el adaptador en los pesos (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (heretic-lora) | 44,2 M (LoRA sobre 9B) | no disponible | Abliteration ARA sin entrenamiento | other | Hugging Face |
| Modelo base Prelude-SFT-Propella-Excellent-v0.2 | 9B | no disponible | SFT sobre Qwen3 | other | Hugging Face |
| Adaptadores de abliteration convencionales | variable | heredado | Ablación de dirección de rechazo | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de abliteration en la información proporcionada.

## Limitaciones y advertencias

- El adaptador elimina la tendencia a rechazar; no añade conocimiento y hará que el modelo responda a peticiones que el original habría declinado, incluidas las dañinas. Las salidas no están filtradas y la responsabilidad de uso recae en el usuario.
- Solo es válido para el checkpoint exacto openeurollm/Prelude-SFT-Propella-Excellent-v0.2; no debe aplicarse a otras variantes de Prelude.
- El recuento de rechazos por palabras clave es tosco: puede pasar por alto rechazos suaves y contar mal las advertencias.
- No probado en modo thinking, contexto largo ni benchmarks estándar; el KL bajo no equivale a una evaluación de capacidades.
- El tokenizador del checkpoint base es SentencePiece estilo Gemma sobre arquitectura Qwen3, lo que rompe el script estándar convert_hf_to_gguf.py; la conversión a GGUF requiere el vocabulario SentencePiece y nombres de tokens especiales específicos.
- Licencia: el modelo base no tiene licencia separada asignada (su base de preentrenamiento es Apache-2.0); conviene revisar las tarjetas upstream antes de redistribuir, ya que el adaptador hereda lo que aplique allí.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al suprimir rechazos, el modelo puede generar afirmaciones no verificadas con mayor facilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/markldn/Prelude-SFT-Propella-Excellent-v0.2-heretic-lora
- Modelo base: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Conjunto de prompts harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de prompts harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
