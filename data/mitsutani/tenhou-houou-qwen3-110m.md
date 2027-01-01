# mitsutani/tenhou-houou-qwen3-110m

## Resumen

Tenhou Houou Qwen3 110M es un modelo de lenguaje causal de 110.689.280 parámetros entrenado desde cero por el usuario mitsutani sobre secuencias de partidas de mahjong riichi (4 y 3 jugadores) extraídas de la mesa Houou de Tenhou entre 2011 y 2024. No es un modelo de propósito general: su vocabulario está restringido a 731 tokens que codifican 333 átomos de la gramática del juego, de modo que genera y puntúa secuencias completas de partidas en lugar de texto natural.

El modelo emplea la arquitectura estándar `Qwen3ForCausalLM` de Hugging Face (16 capas, dimensión oculta 768, FFN SwiGLU de 2.304, GQA con 12 cabezas de consulta y 4 de clave-valor, RoPE con `rope_theta=1e6` y `max_position_embeddings=16384`) con embeddings atados, sin código personalizado. Se entrenó con 2.000 millones de tokens (486.452 registros, 9.347 pasos) sobre el dataset `mitsutani/tenhou-houou-sequences`, en las vistas de información completa (`view:complete`) y de información imperfecta por jugador (`view:A` a `view:D`).

Su relevancia práctica radica en que combina una tasa de legalidad de decisiones del 99,985% en decodificación greedy con una tasa de coincidencia top-1 con acciones humanas del 77,36%, lo que lo hace útil como generador de partidas sintéticas, evaluador de decisiones o componente de entornos de simulación de mahjong, todo ello en un peso de ~211 MiB en `bfloat16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` causal con `tie_word_embeddings=True`; 16 capas, oculto 768, FFN SwiGLU 2.304, GQA 12 Q / 4 KV (`head_dim=64`, QK-Norm), RoPE (`rope_theta=1e6`) |
| Parametros totales | 110.689.280 (110.127.872 de backbone + 561.408 de embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_position_embeddings=16384`) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en `bfloat16`) |
| Idiomas soportados | No aplica: el vocabulario son 731 tokens de gramática de mahjong, no texto natural |
| Licencia | `other` / `source-data-terms-apply` (enlace en `LICENSE`) |
| Formato de pesos | `safetensors` (`model.safetensors`, ~211 MiB), compatible con `transformers` y TGI |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, con normalización QK, atención agrupada (GQA) con ratio 3:1 entre cabezas de consulta y clave-valor, y embeddings de entrada y salida atados. El vocabulario de 731 tokens se define sobre 333 átomos (`vocab.txt`, `atoms.json`) con tokens especiales `<pad>=0`, `<bos>=1`, `<eos>=2` y `<unk>=730`. Cada registro se envuelve como `<bos> <tokens...> <eos>` y se empaqueta en filas de 16.384 tokens con aislamiento de atención causal por registro.

El entrenamiento consumió 2,00 mil millones de tokens (486.452 registros, 9.347 pasos, 262.144 tokens por paso, 2,02 × 10¹⁸ FLOPs) sobre las vistas `complete` y `A` a `D` del dataset; la vista `omniscient` (filas del muro) se excluyó del entrenamiento. El optimizador es una combinación de NorMuon (`lr=0.03`) para las matrices del decodificador y AdamW (`lr=0.002`, `betas=(0.9, 0.95)`, `weight_decay=0.1`) para embeddings y normas, con un 1% de warmup, decaimiento hasta el 10% del LR máximo y recorte de gradiente de 1,0. No se documenta RLHF ni DPO, ni datos de texto general.

## Capacidades

- Generación de secuencias completas de partidas de mahjong riichi en 4 y 3 jugadores bajo reglas de la mesa Houou de Tenhou.
- Puntuación de secuencias existentes (modelado de lenguaje sobre la gramática del juego), con NLL por registro y por token.
- Generación de secuencias de información completa (`view:complete`) y de información imperfecta por jugador (`view:A` a `view:D`).
- Generación de los tokens determinados por reglas: contadores del muro vivo, esperas, furiten, números de opción, melds, puntuación, actualizaciones de puntos, flujo de la ronda y `<eos>`.
- Generación de acciones de turno, descartes tras riichi, descartes tras llamada, reacciones del oponente y selección de melds.
- Decodificación greedy y por muestreo con `top_p`, con comportamiento documentado de legalidad y diversidad en cada ajuste.
- No soporta tool calling, agentes, visión, audio, razonamiento en lenguaje natural ni multilingüismo: el espacio de salida es únicamente el vocabulario de 731 tokens.

## Casos de uso

- Generación de partidas sintéticas para entrenamiento o aumento de datos: el modelo produce secuencias completas y legales (99,985% de decisiones legales en greedy sobre 413.376 decisiones), lo que permite generar volúmenes de partidas sin infracción de reglas.
- Simulación de entorno para agentes de RL: puesta al servicio como generador de transiciones en un entorno de mahjong, con 16.384 tokens de contexto suficiente para partidas largas y aislamiento causal por registro ya incorporado en el formato de entrenamiento.
- Análisis de decisiones: dado un estado parcial, el modelo puntúa acciones candidatas mediante NLL, útil como evaluador de políticas para comparar jugadores o modelos.
- Modelo de referencia (baseline) para investigación: al ser un modelo pequeño de 110M y con métricas publicadas sobre el split de test, sirve como punto de partida reproducible para comparar políticas de mahjong.
- Estimación de acciones humanas: con `top_p` entre 0,90 y 0,95 la acción humana está entre los candidatos el 96,20% y el 98,17% de las veces, lo que permite acotar la predicción a un conjunto pequeño de jugadas plausibles.
- Generación de datos de información imperfecta: usando `view:A` a `view:D`, el modelo genera vistas consistentes con lo que ve un jugador concreto, útil para entrenar agentes que no acceden al estado completo del juego.
- Detección de jugadas improbables: la coincidencia top-1 con humanos es del 77,36% global y del 92,15% en reacciones del oponente, de modo que las desviaciones grandes respecto al top-k pueden señalarse como anomalías.

## Benchmarks y rendimiento

Evaluación sobre el split de test reservado de `mitsutani/tenhou-houou-sequences`.

### Probabilidad negativa por registro (log-likelihood negativo)

| Split / vista | Registros | NLL / registro |
|---|---:|---:|
| Validación (todas las vistas) | 4.742 | 2.150,31 (0,5253 / token) |
| Test (todas las vistas) | 23.799 | 2.161,35 ± 5,53 |
| Test — `complete` | 5.000 | 2.584,91 ± 14,03 |
| Test — `A` / `B` / `C` | 5.000 cada una | 2.012,59 |
| Test — `D` (solo 4 jugadores) | 3.799 | 2.191,28 ± 12,49 |

### Legalidad de reglas, decodificación greedy (2.000 registros / 413.376 decisiones / 7.877.088 tokens)

| Ámbito | Tasa legal | Tasa ilegal |
|---|---:|---:|
| Todas las decisiones | 99,985% | 0,0152% |
| — acción de turno (`turn`) | 99,994% | 0,0061% |
| — descarte tras riichi (`riichi`) | 99,720% | 0,2801% |
| — descarte tras llamada (`calldisc`) | 99,849% | 0,1512% |
| — reacción del oponente (`react`) | 99,979% | 0,0207% |
| — selección de meld (`meld`) | 100,000% | 0,0000% |
| Todos los tokens | 99,959% | 0,0409% |

### Legalidad de reglas, decodificación top-p (100 registros `complete`, 50.009 puntos de decisión)

| `top_p` | Muestra legal | Sin candidato ilegal | Candidatos medios |
|---|---:|---:|---:|
| `greedy` | 99,982% | 99,982% | 1,00 |
| `0.80` | 99,974% | 99,892% | 1,65 |
| `0.90` | 99,961% | 99,652% | 2,07 |
| `0.95` | 99,945% | 98,992% | 2,55 |
| `0.99` | 99,851% | 86,095% | 4,50 |
| `1.00` | 99,553% | 0,000% | 731,00 |

### Tokens determinados por reglas (277.379 tokens no aleatorios)

| `top_p` | Muestra legal | Sin candidato ilegal | Candidatos medios |
|---|---:|---:|---:|
| `greedy` | 99,890% | 99,890% | 1,000 |
| `0.80` | 99,872% | 99,773% | 1,002 |
| `0.90` | 99,861% | 99,672% | 1,004 |
| `0.95` | 99,852% | 99,531% | 1,007 |
| `0.99` | 99,840% | 99,008% | 1,030 |
| `1.00` | 99,826% | 0,000% | 731,000 |

### Coincidencia con acciones humanas, greedy top-1 (2.000 registros / 413.376 decisiones)

| Ámbito | Coincidencia top-1 |
|---|---:|
| Todas las decisiones | 77,36% |
| — acción de turno (`turn`) | 73,52% |
| — descarte tras riichi (`riichi`) | 79,69% |
| — descarte tras llamada (`calldisc`) | 75,88% |
| — reacción del oponente (`react`) | 92,15% |
| — selección de meld (`meld`) | 81,59% |
| Todos los tokens | 84,65% |

### Coincidencia con acciones humanas, decodificación top-p (100 registros `complete`, 50.009 decisiones)

| `top_p` | Coincidencia muestreada | Acción humana entre candidatos | Candidatos medios |
|---|---:|---:|---:|
| `greedy` | 77,08% | 77,08% | 1,00 |
| `0.50` | 76,58% | 81,04% | 1,13 |
| `0.80` | 73,01% | 92,30% | 1,65 |
| `0.90` | 71,20% | 96,20% | 2,07 |
| `0.95` | 70,14% | 98,17% | 2,55 |
| `0.99` | 69,11% | 99,76% | 4,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~220 MiB en `bfloat16` (pesos de ~211 MiB); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de memoria libre; no requiere A100, H100 ni RTX 4090, y funciona sobradamente en GPUs de consumo (GTX 1050 Ti, RTX 3050, RTX 4060) o incluso en CPU.
- Cabe en GPU de consumo: sí, con amplio margen; el factor limitante no será la memoria sino el throughput en generaciones largas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (ejemplo en la model card), TGI (`text-generation-inference`) según los tags del repositorio, y `endpoints_compatible` para endpoints de Hugging Face. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa no documentada.
- Latencia y throughput: no disponibles; no se publican mediciones. El contexto de 16.384 tokens con FFN de 2.304 y 16 capas es viable en CPU, pero los números concretos dependen del hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se citan alternativas de mahjong ni de secuencias de juego en la model card). Como referencia de categoría general, se compara con el modelo base de la familia cuyo constructor se llama Qwen3, pero no se dispone de parámetros, contexto, licencia ni resultados de sus variantes pequeñas en esta información.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mitsutani/tenhou-houou-qwen3-110m` | 110.689.280 | 16.384 | `other` (`source-data-terms-apply`) | Tensor de safetensors en HF, 197 descargas, 1 like |
| Alternativas de dominio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no procesa ni genera texto natural: su salida son tokens de la gramática de 731 símbolos de mahjong. No sirve para tareas de texto general ni para conversación.
- No aprendió la vista `omniscient` (filas del muro): no debe utilizarse para generar estados omniscientes ni para inferir el muro completo.
- La vista `D` solo existe en partidas de 4 jugadores (3.799 registros en test), de modo que la cobertura de 3 jugadores en esa vista es limitada.
- En decodificación con `top_p=1.00` el modelo puede emitir tokens ilegales: la tasa de "sin candidato ilegal" cae al 0,000% y la muestra legal al 99,553%. Se recomienda `top_p` entre 0,90 y 0,95.
- Las mayores tasas de ilegalidad se concentran en descartes tras riichi (0,2801%) y descartes tras llamada (0,1512%) en greedy; magnitudes pequeñas, pero relevantes si se exige legalidad perfecta en un simulador.
- La licencia `other` remite a los términos de los datos de origen (`source-data-terms-apply`, ver `LICENSE`): el uso comercial no está confirmado y debe revisarse el texto de la licencia antes de producción.
- La coincidencia top-1 con jugadores humanos es del 73,52% en acciones de turno: el modelo reproduce jugadas plausibles, no necesariamente las decisiones expertas óptimas de la mesa Houou.
- Sesgo de dominio: los datos cubren Tenhou Houou 2011–2024, por lo que las distribuciones de juego reflejan esas reglas y esa época concretas.
- Repositorio reciente (creado el 2026-12-29) y con instrumentación escasa (197 descargas): no hay evidencia de uso en producción ni evaluación independiente.
- Riesgo de alucinación entendido como generación de jugadas legales pero improbables: el modelo puede encadenar secuencias formalmente válidas con poca coherencia estratégica, especialmente al muestrear con `top_p` alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mitsutani/tenhou-houou-qwen3-110m
- Dataset de entrenamiento: https://huggingface.co/datasets/mitsutani/tenhou-houou-sequences
- Licencia del repositorio: https://huggingface.co/mitsutani/tenhou-houou-qwen3-110m/blob/main/LICENSE
- Artículos, papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
