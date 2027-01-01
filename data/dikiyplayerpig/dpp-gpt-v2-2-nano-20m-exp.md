# dikiyplayerpig/dpp-gpt-V2.2-nano-20m-EXP

## Resumen

dpp-gpt V2.2 nano (20M) es un modelo de lenguaje de generación de texto de arquitectura similar a Llama 3 y escala reducida, publicado por el autor dikiyplayerpig bajo licencia Apache 2.0. No es un único modelo, sino un laboratorio arquitectónico: reúne el modelo base de control (`nano 2.2`, 14 capas, `d_model` 384, 6 cabezas de atención y 2 de KV, FFN SwiGLU de 768) junto con cuatro experimentos controlados (`EXP1` a `EXP4`) entrenados desde cero con el mismo tokenizador BPE de 8.192 tokens, la misma mezcla de datos y el mismo presupuesto de 10.000 millones de tokens (38.147 pasos, contexto de 4096, `rope_theta` 50.000).

Los experimentos comparan optimizadores y arquitecturas alternativas: Muon en lugar de AdamW (`EXP1`), tablas de n-gramas Engram (`EXP2`), un transformer MoE con 32 expertos y enrutamiento top-2 más un experto compartido (`EXP3`) y un transformer con bucle de capas (`EXP4`). Todos se entrenaron en una única RTX 4060 de 8 GB y después se ajustaron con SFT en `fp32` (3.000 pasos, sin RL).

Su relevancia es de investigación abierta: con solo 21,1 millones de parámetros activos, la variante MoE supera en las cuatro tareas de `lm-eval` a un modelo denso de 140M entrenado con 34.000 millones de tokens, y ofrece checkpoints Base y SFT, pesos `safetensors` compatibles con `LlamaForCausalLM` y GGUF listos para ejecutar. El modelo se publica con fines de investigación y dispone de una comunidad muy pequeña (607 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 con RMSNorm, RoPE (`rope_theta` 50000) y FFN SwiGLU; variantes Muon, Engram, MoE y Looped |
| Parametros totales | 24.193.920 según metadatos del Hub; 21,0 M únicos en `nano 2.2` y `EXP1`, 38,0 M en `EXP2` (21,0 M activos), 141,3 M en `EXP3` MoE (21,1 M activos), 13,4 M únicos en `EXP4` (21,0 M efectivos) |
| Parametros activos | 21,0-21,1 M en las variantes estándar; 21,1 M en la variante MoE (top-2 de 32 expertos de 256 + experto compartido) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | GGUF Q8_0 y otros formatos GGUF listos para usar; `safetensors` en `fp32`; no se documentan más formatos cuantizados |
| Idiomas soportados | ruso (ru), inglés (en) y francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`LlamaForCausalLM`) para el modelo base y `EXP1`; GGUF para `EXP3` en formato `glm4moe` |

## Arquitectura y entrenamiento

El modelo base emplea 14 capas, `d_model` 384, 6 cabezas de atención con 2 de KV y un FFN SwiGLU de dimensión 768. El vocabulario es un BPE de 8.192 tokens compartido por las cinco variantes. Todas se entrenaron con exactamente 10.000 millones de tokens en 38.147 pasos y contexto de 4096, con tokenizador y mezcla de datos idénticos para que las diferencias sean atribuibles a la arquitectura o al optimizador.

Las variantes exploran tres ejes técnicos. `EXP1` sustituye AdamW por Muon (actualización 2D compatible) más AdamW, con la misma velocidad (73k tokens/s) y una mejora de 0,022 de BPB medio y de 6,2 puntos en matemáticas base. `EXP2` añade tablas Engram de n-gramas de 2 y 3 gramos con dimensión 65.536×64 en las capas L2 y L6, lo que aporta parámetros inactivos pero empeora el ajuste en tareas de formato como JSON o MCQ. `EXP3` implementa un MoE con 32 expertos de dimensión 256, selección top-2 y un experto compartido de 256 en las capas L1 a L13, con 21,1 M de parámetros activos y 141,3 M totales. `EXP4` aplica un transformer con bucle: una capa de entrada, seis capas intermedias recorridas dos veces con `loop_emb` y `loop_gate` aprendidos, y una capa de salida, lo que da 14 capas efectivas con 13,4 M de parámetros únicos.

Tras el entrenamiento base, las cinco variantes pasaron por un SFT en `fp32` de 3.000 pasos sobre el dataset `dpp-gpt-2.2-sft-dataset`, sin RL ni refuerzo. Para el modelo Muon fue necesario subir la tasa de aprendizaje del SFT a 0.0012 (frente a 0.0003) para recuperar la calidad de formato. No se especifican datos sobre RLHF ni DPO.

## Capacidades

- Generación de texto en ruso, inglés y francés, con el ruso y el inglés como idiomas más documentados.
- Razonamiento aritmético y matemático básico: 58,5% en la suite interna de matemáticas de `EXP3` tras SFT.
- Salida estructurada en JSON: 79,1% en la variante MoE.
- Llamada a herramientas: 44,4% en la suite interna de `tools` de la variante MoE.
- Seguimiento de instrucciones: 13,9-17,5% en la suite interna `instr` de las variantes.
- Comprensión lectora de pasajes cortos: 32,2% en `EXP3`.
- Generación de código de nivel principiante y scripts pequeños: 22,1% en `pysmall` para MoE.
- Escritura creativa limitada: poemas y ensayos cortos con puntuaciones bajas y muy variables.
- Conversación básica: no está optimizado para chat multi-turno de calidad.
- No se documentan capacidades de visión, audio, agentes ni modo de razonamiento ampliado.

## Casos de uso

- Experimentación académica con arquitecturas MoE a pequeña escala: `EXP3` permite estudiar enrutamiento de expertos y eficiencia de parámetros activos sobre un único equipo de gama doméstica.
- Educación y demostración de optimizadores: los cinco checkpoints permiten comparar AdamW, Muon, Engram, MoE y Looped en las mismas condiciones, útil en cursos de formación de modelos.
- Prototipado rápido de aplicaciones de texto: la versión GGUF de `EXP3` se ejecuta en LM Studio a 754 tokens por segundo, lo que permite integraciones de bajo coste en herramientas personales.
- Generación de salidas JSON en pipelines ligeros: el 79,1% en la suite JSON permite usar el modelo como extractor de campos en entornos restringidos de memoria, con validación posterior.
- Completado de texto multiidioma en ruso, inglés y francés: el contexto de 4096 tokens cubre documentos y diálogos cortos en las tres lenguas soportadas.
- Aplicaciones embebidas y de bajos recursos: con 21 M de parámetros activos y pesos GGUF de 148 MB (Q8_0), cabe en dispositivos sin GPU.
- Evaluación comparativa de cuantización: la disponibilidad de pesos `fp32` y GGUF permite medir el efecto de cuantizar en un modelo de tamaño controlado.

## Benchmarks y rendimiento

Resultados de preentrenado base (10.000 millones de tokens, 0-shot `lm-eval`) y SFT:

| Modelo | BPB avg5 | BPB avg9 | HellaSwag | ARC-Easy | PIQA | BoolQ | Math base | Math SFT | Suite (12) | Media (13) | IFEval (p / i) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXP3 MoE (Muon) | 0.862 | 0.834 | 28.97 | 37.46 | 60.23 | 61.96 | — | 58.5% | 21.25% | 24.11% | 15.7 / 28.1 |
| EXP2 Engram (Muon) | 0.950 | 0.931 | — | — | — | — | 49.0% | 46.9% | 14.14% | 16.66% | — |
| EXP1 Muon | 0.975 | 0.961 | — | — | — | — | 40.8% | 37.3% | 15.97% | 17.62% | — |
| nano 2.2 (AdamW) | 0.997 | 0.983 | 27.85 | 33.04 | 57.45 | 38.04 | 34.6% | 28.2% | 16.81% | 17.69% | 13.5 / 27.1 |
| EXP4 Looped (AdamW) | 1.043 | 1.038 | 27.55 | 31.36 | 56.09 | 39.54 | 29.0% | 24.6% | 12.85% | 13.75% | — |
| Ref: 2.2 flash 140M (34B) | 0.903 | 0.877 | 27.50 | 35.94 | 58.22 | 56.57 | 57.6% | 50.9% | 19.61% | 22.02% | 13.1 / 23.6 |

Desglose de la suite interna de 13 benchmarks tras SFT en `fp32` (sin RL; 2.450 preguntas RU/EN/FR × 2 pasadas y 2.200 tareas aritméticas):

| Modelo | Media (13) | Suite (12) | Math | Instr | Read | Wmath | JSON | Tools | Know | MCQ | Pysmall | Pyopen | Poem | Essay | Chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXP3 MoE | 24.11 | 21.25 | 58.5 | 13.9 | 32.2 | 9.0 | 79.1 | 44.4 | 3.2 | 23.2 | 22.1 | 6.0 | 18.6 | 1.8 | 1.5 |
| nano 2.2 | 17.69 | 16.81 | 28.2 | 14.2 | 29.0 | 6.8 | 53.1 | 49.7 | 1.0 | 24.6 | 8.1 | 1.4 | 12.7 | 0.3 | 0.7 |
| EXP1 Muon | 17.62 | 15.97 | 37.3 | 17.5 | 29.5 | 6.8 | 46.1 | 44.5 | 1.4 | 23.8 | 8.3 | 1.5 | 10.6 | 0.1 | 1.5 |
| EXP2 Engram | 16.66 | 14.14 | 46.9 | 16.1 | 29.5 | 5.8 | 30.6 | 44.6 | 1.3 | 19.6 | 8.1 | 2.6 | 10.4 | 0.3 | 0.7 |
| EXP4 Looped | 13.75 | 12.85 | 24.6 | 15.0 | 23.5 | 3.8 | 38.2 | 37.8 | 0.4 | 23.5 | 3.0 | 0.7 | 7.6 | 0.0 | 0.8 |

Advertencia: la suite de 13 benchmarks es propia del autor y no está validada de forma independiente. No hay cifras de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en GGUF Q8_0 (pesos de 148 MB para `EXP3`), y unos 2-3 GB en `fp32` para las variantes `safetensors` de 21 M de parámetros con sobrecarga de contexto.
- GPU recomendadas: no se especifica un requisito mínimo; el autor entrenó todo en una RTX 4060 de 8 GB. Cualquier GPU con al menos 8 GB puede ejecutar los pesos con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, 4060, 4070, 4090), y también en CPU.
- Opciones de despliegue: LM Studio (probado, 754 tokens por segundo con `EXP3` en GGUF `glm4moe` Q8_0), y compatibilidad con `LlamaForCausalLM` para las variantes estándar, lo que permite usar `llama.cpp`, Ollama o vLLM con los pesos convertidos; no se documenta compatibilidad con TGI.
- Latencia y throughput estimados: 754 tokens por segundo en LM Studio (EXP3 MoE Q8_0); no se publican cifras de latencia para las demás variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpp-gpt V2.2 nano / EXP3 MoE | 21,1 M activos, 141,3 M totales (MoE); 21-24 M densos | 4096 | Media suite 13 = 24,11% (MoE); JSON 79,1% | Apache 2.0 | Hugging Face, GGUF y safetensors |
| dpp-gpt 2.2 flash 140M | 140 M densos, 34B tokens | no disponible | Media suite 13 = 22,02% | no disponible | Hugging Face (mismo autor) |
| dpp-gpt 2.2 Pro 260M | 260 M densos | no disponible | 24,22% (referencia citada por el autor) | no disponible | Hugging Face (mismo autor) |

No hay otros modelos equivalentes de terceros en la información disponible. La propia documentación indica que `EXP3` MoE, con 10.000 millones de tokens, supera en las cuatro tareas de `lm-eval` al modelo denso de 140 M entrenado con 34.000 millones.

## Limitaciones y advertencias

- Modelo de investigación de escala muy pequeña (21 M de parámetros activos): el conocimiento factual es muy bajo (3,2% en `know` para MoE, 1,0% para el control).
- Calidad de chat y de redacción creativa muy limitada: ensayos y chat por debajo del 2% en la suite interna.
- Riesgo elevado de alucinación en cualquier consulta factual: no usar como fuente de información sin verificación.
- No se documentan protocolos de mitigación de sesgos; no hay evaluación de sesgos ni de seguridad.
- Idiomas soportados únicamente ruso, inglés y francés; el español no está en la lista declarada.
- Contexto de 4096 tokens: insuficiente para documentos extensos o conversaciones largas.
- La variante Engram presenta degradación notable en tareas de formato (JSON 30,6% frente a 53,1% del control) tras SFT.
- La variante Looped rinde peor en todos los benchmarks a esta escala; el autor atribuye el resultado a la capacidad de pesos únicos como cuello de botella.
- Los benchmarks de la suite de 13 tareas son diseñados por el autor, sin validación independiente.
- Licencia Apache 2.0: permite uso comercial, pero la model card está marcada como investigación y base, sin garantías de calidad para producción.
- El repo ocupa 3,4 GB, muy desproporcionado respecto al tamaño del modelo, probablemente por almacenar múltiples checkpoints y pesos `fp32`.

## Enlaces

- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-nano-20m-EXP
- Dataset de SFT: https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.2-sft-dataset
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
