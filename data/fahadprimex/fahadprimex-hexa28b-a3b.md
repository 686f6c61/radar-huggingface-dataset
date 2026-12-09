# FahadPrimeX/FahadPrimeX-Hexa28B-A3B

## Resumen

FahadPrimeX-Hexa28B-A3B es un modelo derivado por poda y reentrenamiento a partir de Qwen/Qwen3.5-35B-A3B, desarrollado por el usuario FahadPrimeX. El autor aplica una reduccion fisica del 20,1% de los expertos del backbone MoE (de 256 a 200 expertos por capa, 2.240 expertos eliminados en total), pasando de 35,107B parametros totales a 28,056B manteniendo los 3B parametros activos y la ventana de contexto nativa de 256K tokens del modelo base.

Sobre ese backbone podado se aplica un reajuste en forma cerrada (ridge refit) de las matrices de los expertos de 512x512, que el autor reporta como una reduccion del error del 58,8% (de 2,03% a 0,83%) en las 40 capas, seguido de un proceso de "curacion" en BF16 y de una fase de RL denominada HexaThink, que colapsa seis angulos de razonamiento en uno mediante ReST-GRPO multi-longitud.

El modelo es relevante por dos motivos: primero, demuestra una via de compresion agresiva de MoE con reajuste analitico en lugar de destilacion completa; segundo, incluye artefactos de RL (adaptador HexaLoRA y sintetizador neuronal) y reporta mejoras notables en GSM8K (de 82,0% a 90,0-90,5%) a costa de una caida en MMLU (de 65,0% a 61,0%). La licencia es Apache 2.0 y el repo pesa 56,3 GB en safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), podado de 256 a 200 expertos por capa |
| Parametros totales | 28.056.163.696 (28,056B) |
| Parametros activos | 3B |
| Longitud de contexto | 256K tokens (nativa, heredada del modelo base) |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q4_K_M (~15,7 GB) y Q8_0 (~29,8 GB) en repo aparte |
| Idiomas soportados | No disponible (el tag "arabic" sugiere enfasis en arabe, sin detalle de cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 35,107B parametros totales y 3B activos. El proceso de construccion consta de cuatro etapas segun la model card: (1) deduplicacion fisica de expertos, eliminando 56 expertos por capa (de 256 a 200) y 2.240 expertos en total, lo que reduce el total de parametros un 20,08%; (2) un ridge refit en forma cerrada sobre las matrices de los expertos de 512x512 en las 40 capas, que el autor cifra en una reduccion del error del 58,8% (de 2,03% a 0,83%); (3) una fase de curacion ("healing") en BF16 balanceada; y (4) HexaThink, una fase de reinforcement learning que combina seis angulos de razonamiento en uno mediante ReST-GRPO multi-longitud con cuatro rondas.

El pipeline declarado es reinforcement-learning y los tags incluyen pruning, ridge-refit y hexathink. El repo incluye el backbone BF16 completo, un adaptador HexaLoRA de seis angulos (`hexathink_artifacts/hexalora_full_rl_6angle_adapter/`), un sintetizador neuronal (`hexathink_rl_synth_full_prod_28b.pt`) descrito como RL verificable invariante a longitud con colapso de 6 a 1, y los informes JSON de benchmarks y de knockout causal (de 1/6 a 6/6). No se detalla la composicion del dataset de RL ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento HexaThink que consolida seis angulos en una sola trayectoria.
- Razonamiento matematico: mejoras reportadas en GSM8K y MATH de competicion respecto al baseline.
- Codigo: capacidad heredada del modelo base Qwen3.5, sin benchmarks de codigo publicados en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la model card; se asume herencia del modelo base, pendiente de validacion.
- Capacidades de agente: el pipeline de RL y el sintetizador sugieren uso en tareas verificables multi-paso, sin detalle de integracion con frameworks de agentes.
- Multilingue: tag "arabic" presente; cobertura exacta de idiomas no disponible.
- Contexto largo: ventana nativa de 256K tokens.
- Adaptador LoRA de RL incluido para reproducir la fase HexaThink.

## Casos de uso

- Razonamiento matematico en produccion: el modelo reporta 90,0-90,5% en GSM8K-100/200 frente al 82,0% del baseline, por lo que es adecuado para resolucion de problemas aritmeticos de varios pasos en pipelines de evaluacion o tutoria automatizada.
- Procesamiento de documentos largos: con 256K tokens de contexto nativo puede ingerir contratos, informes o bases de codigo extensas en una sola pasada sin fragmentacion.
- Despliegue en hardware limitado: al reducir el total de parametros un 20,08% y mantener 3B activos, la version GGUF Q4_K_M (~15,7 GB) cabe en GPUs de consumo de 24 GB, lo que abarata el coste de inferencia frente al modelo base.
- Investigacion en compresion de MoE: los artefactos de poda, ridge refit y los informes de knockout causal permiten reproducir y auditar la metodologia de reduccion de expertos.
- Fine-tuning con LoRA: el adaptador HexaLoRA incluido sirve como punto de partida para adaptaciones de dominio con RL verificable.
- Experimentacion con RL: el sintetizador neuronal y los informes de ReST-GRPO permiten estudiar el colapso de multiples angulos de razonamiento en una sola politica.
- Asistencia en arabe: el tag "arabic" sugiere uso en tareas de generacion y razonamiento en ese idioma, aunque la cobertura no esta documentada.

## Benchmarks y rendimiento

| Benchmark | Baseline 35,1B | Hexa28B-A3B (6->1) | Oracle |
|---|---|---|---|
| WikiText-2 (perplejidad) | 11,113 | No disponible | - |
| MMLU-100 | 65,0% | 61,0% | - |
| GSM8K-100 | 82,0% | 90,0% | 97,0% |
| GSM8K-200 | No disponible | 90,5% | - |
| MATH-100 (competicion) | No disponible | 40,0% | 64,0% |

Datos tomados de la model card sobre splits oficiales no vistos. El autor reporta ademas una reduccion del error de reconstruccion del 58,8% (2,03% a 0,83%) en el ridge refit de 40 capas. No se han publicado resultados de benchmarks de codigo ni de tareas multilingues en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completo ~56 GB; GGUF Q8_0 ~29,8 GB; GGUF Q4_K_M ~15,7 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M y Q8_0 respectivamente.
- Cabe en GPU de consumo: si, con Q4_K_M (~15,7 GB) en tarjetas de 24 GB como RTX 4090 o RTX 3090.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16 (verificar soporte de la arquitectura qwen3_5_moe en la version concreta); transformers para carga directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | MMLU | GSM8K | Licencia |
|---|---|---|---|---|---|---|
| FahadPrimeX-Hexa28B-A3B | 28,056B | 3B | 256K | 61,0% | 90,0% | Apache 2.0 |
| Qwen3.5-35B-A3B (base) | 35,107B | 3B | 256K | 65,0% | 82,0% | Apache 2.0 |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con el modelo base muestra una mejora de 8 puntos en GSM8K-100 y una perdida de 4 puntos en MMLU-100, con un 20,08% menos de parametros totales. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos y el ridge refit pueden degradar capacidades no medidas en los benchmarks publicados (codigo, multilingue, tareas de conocimiento general), como sugiere la caida de MMLU.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de los resultados reportados por el autor.
- No se documenta la composicion del dataset de RL ni el proceso de evaluacion, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin mitigaciones documentadas especificas.
- Cobertura de idiomas no disponible; el tag "arabic" sugiere un sesgo hacia ese idioma sin datos cuantitativos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-35B-A3B debe verificarse por si impone condiciones adicionales.
- El soporte de tool calling y de integracion con frameworks de agentes no esta confirmado en la model card.
- El contexto de 256K puede requerir tecnicas de atencion eficiente o cuantizacion KV para caber en VRAM realista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B
- Version GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
