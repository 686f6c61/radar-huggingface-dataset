# mitsutani/tenhou-houou-qwen3-110m

## Resumen

Tenhou Houou Qwen3 110M es un modelo de lenguaje causal especializado en secuencias de partidas de mahjong riichi, desarrollado por el usuario mitsutani y publicado en Hugging Face. Se trata de un `Qwen3ForCausalLM` de 110.689.280 parámetros entrenado desde cero sobre el conjunto de datos `mitsutani/tenhou-houou-sequences`, que recoge partidas de cuatro y tres jugadores bajo las reglas de la mesa Houou de Tenhou entre 2011 y 2024.

El modelo no es un asistente conversacional general, sino un generador y evaluador de secuencias de juego en una gramática cerrada de 731 tokens construida sobre 333 átomos. Genera y puntúa tanto vistas de información completa (`view:complete`) como vistas de un solo jugador con información imperfecta (`view:A` a `view:D`), lo que lo hace relevante para investigación en modelado de juegos, análisis de decisiones y evaluación de políticas en mahjong.

Su interés práctico reside en que combina un tamaño pequeño (unos 211 MiB en `bfloat16`) con una tasa de legalidad de decisiones del 99,985% y una coincidencia top-1 con acciones humanas del 77,36% en el conjunto de test, lo que permite ejecutarlo en hardware modesto para experimentos de simulación y análisis de partidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` con `tie_word_embeddings=True` |
| Parametros totales | 110.689.280 (110.127.872 de backbone + 561.408 de embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_position_embeddings=16384`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | no disponible (el vocabulario es una gramática de 731 tokens de mahjong, no texto natural) |
| Licencia | `other` / `source-data-terms-apply` (sujeta a los términos de los datos de origen de Tenhou) |
| Formato de pesos | `safetensors` (`model.safetensors`, ~211 MiB) |

Detalles adicionales de arquitectura: 16 capas, dimensión oculta 768, FFN de 2.304 con SwiGLU, 12 cabezas de consulta y 4 de clave-valor (GQA, `head_dim=64`, QK-Norm), codificación posicional RoPE con `rope_theta=1e6`. Vocabulario de 731 tokens sobre 333 átomos (`vocab.txt`, `atoms.json`), con tokens especiales `<pad>=0`, `<bos>=1`, `<eos>=2`, `<unk>=730`.

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar de Hugging Face (`Qwen3ForCausalLM`) sin código personalizado, con embeddings de palabra atados. La atención usa GQA con 12 cabezas de consulta y 4 de clave-valor, QK-Norm y RoPE con `rope_theta=1e6`. El vocabulario no es de texto natural: son 731 tokens derivados de 333 átomos que codifican la gramática exacta de las secuencias de mahjong definida en la model card del dataset.

El entrenamiento se realizó desde cero sobre `mitsutani/tenhou-houou-sequences`, usando las vistas `complete` y `A`–`D` (la vista `omniscient` quedó excluida). Cada registro se envuelve como `<bos> <tokens...> <eos>` y se empaqueta en filas de 16.384 tokens con aislamiento de atención causal por registro. El presupuesto total fue de 2,00B tokens (486.452 registros, 9.347 pasos, 2,02 × 10¹⁸ FLOPs, 262.144 tokens por paso). El optimizador combina NorMuon (`lr=0.03`) para matrices del decodificador y AdamW (`lr=0.002`, `betas=(0.9, 0.95)`, `weight_decay=0.1`) para embeddings y normas, con un 1% de warmup, decaimiento hasta el 10% del LR máximo y clipping de gradiente de 1.0.

## Capacidades

- Generación de secuencias completas de partidas de mahjong riichi en una gramática cerrada de 731 tokens.
- Puntuación (scoring) de secuencias existentes mediante log-verosimilitud negativa por registro.
- Generación en vistas de información completa (`view:complete`) y de información imperfecta de un solo jugador (`view:A`–`view:D`).
- Soporte de partidas de cuatro jugadores (`rule:p4`) y de tres jugadores (`rule:p3`), en formatos hanchan y tonpu.
- Generación de decisiones legales según las reglas: acciones de turno, descartes de riichi, descartes tras llamada, reacciones de oponente y selección de meld.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- No es un modelo multilingüe ni de texto natural: su dominio es exclusivamente la gramática de mahjong definida en el dataset.

## Casos de uso

- Simulación de partidas para investigación en juegos de información imperfecta: el modelo puede generar secuencias completas desde una vista de jugador (`view:A`–`view:D`) con 16.384 tokens de contexto, lo que permite estudiar políticas y trayectorias sin necesidad de un motor de reglas externo.
- Evaluación de políticas de mahjong: al puntuar secuencias con log-verosimilitud negativa por registro, se puede comparar la probabilidad asignada a decisiones humanas frente a decisiones generadas por otros agentes.
- Análisis de decisiones humanas en logs de Tenhou: la coincidencia top-1 del 77,36% en decisiones permite usar el modelo como referencia para detectar jugadas atípicas o errores en partidas reales.
- Generación de datos sintéticos legales: con una tasa de legalidad del 99,985% en decisiones y del 100,000% en selección de meld, el modelo sirve para ampliar conjuntos de entrenamiento con secuencias conformes a las reglas Houou.
- Detección de ilegalidades en secuencias: la tasa de ilegalidad del 0,0152% en decisiones permite usar el modelo como filtro para localizar tokens o decisiones que violan la gramática o las reglas.
- Estudio de asimetrías entre vistas: comparar las NLL de `complete` (2.584,91 ± 14,03) frente a `A`/`B`/`C` (2.012,59) y `D` (2.191,28 ± 12,49) permite analizar cuánta información aporta la visibilidad completa del muro.
- Prototipado en hardware de consumo: con ~211 MiB en `bfloat16` y 110,7M de parámetros, se puede ejecutar en una GPU de gama media o incluso en CPU para experimentos de bajo coste.

## Benchmarks y rendimiento

Evaluación sobre el split de test reservado de `mitsutani/tenhou-houou-sequences`.

Log-verosimilitud negativa (5.000 partidas de test / 23.799 registros):

| Split / vista | Registros | NLL / registro |
|---|---:|---:|
| Validación (todas las vistas) | 4.742 | 2.150,31 (`0,5253` / token) |
| Test (todas las vistas) | 23.799 | 2.161,35 ± 5,53 |
| Test — `complete` | 5.000 | 2.584,91 ± 14,03 |
| Test — `A` / `B` / `C` | 5.000 cada una | 2.012,59 |
| Test — `D` (solo 4 jugadores) | 3.799 | 2.191,28 ± 12,49 |

Legalidad de reglas (2.000 registros de test / 413.376 decisiones / 7.877.088 tokens, decodificación greedy):

| Ámbito | Tasa legal | Tasa ilegal |
|---|---:|---:|
| Todas las decisiones | 99,985% | 0,0152% |
| — acción de turno (`turn`) | 99,994% | 0,0061% |
| — descarte de riichi (`riichi`) | 99,720% | 0,2801% |
| — descarte tras llamada (`calldisc`) | 99,849% | 0,1512% |
| — reacción de oponente (`react`) | 99,979% | 0,0207% |
| — selección de meld (`meld`) | 100,000% | 0,0000% |
| Todos los tokens | 99,959% | 0,0409% |

Coincidencia con acciones humanas (2.000 registros de test / 413.376 decisiones / 7.877.088 tokens, greedy):

| Ámbito | Tasa de coincidencia top-1 |
|---|---:|
| Todas las decisiones | 77,36% |
| — acción de turno (`turn`) | 73,52% |
| — descarte de riichi (`riichi`) | 79,69% |
| — descarte tras llamada (`calldisc`) | 75,88% |
| — reacción de oponente (`react`) | 92,15% |
| — selección de meld (`meld`) | 81,59% |
| Todos los tokens | 84,65% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas del dominio de mahjong.

## Requisitos de hardware

- VRAM estimada para inferencia: ~211 MiB para los pesos en `bfloat16`, más el espacio de activaciones y caché KV para hasta 16.384 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño de pesos (~211 MiB) es apto para GPUs de gama baja y media; no se detallan modelos concretos.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` y `endpoints_compatible` según los tags del Hub. No se mencionan `llama.cpp`, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo es un caso específico de dominio (gramática de mahjong de 731 tokens) sin alternativas documentadas en la ficha; no se dispone de datos para comparar parámetros, contexto, rendimiento o licencia frente a otros modelos.

## Limitaciones y advertencias

- El modelo no genera texto natural ni conversación: su vocabulario es una gramática cerrada de 731 tokens de mahjong, por lo que no sirve para tareas generales de lenguaje.
- La vista `omniscient` (filas de muro) quedó excluida del entrenamiento, de modo que el modelo no cubre esa modalidad.
- La tasa de ilegalidad no es cero: 0,0152% en decisiones y 0,0409% en tokens, con un 0,2801% en descartes de riichi, por lo que en producción conviene validar las secuencias generadas con un comprobador de reglas.
- La coincidencia top-1 con acciones humanas es del 77,36% en decisiones (73,52% en acciones de turno), lo que implica que aproximadamente una de cada cuatro decisiones generadas no coincide con la acción humana registrada.
- La licencia `source-data-terms-apply` impone restricciones derivadas de los términos de los datos de origen de Tenhou; el uso comercial está sujeto a dichos términos y debe revisarse el archivo `LICENSE`.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje, pero sí el riesgo de generar secuencias sintácticamente válidas y semánticamente improbables.
- No se especifican idiomas soportados ni capacidades multilingües.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mitsutani/tenhou-houou-qwen3-110m
- Dataset de entrenamiento: https://huggingface.co/datasets/mitsutani/tenhou-houou-sequences
- Licencia: archivo `LICENSE` dentro del repositorio del modelo (https://huggingface.co/mitsutani/tenhou-houou-qwen3-110m/blob/main/LICENSE)
- Vocabulario y átomos: `vocab.txt` y `atoms.json` en el repositorio del modelo y en la model card del dataset
