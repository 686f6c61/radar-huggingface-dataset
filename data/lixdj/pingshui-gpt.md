# lixdj/pingshui-gpt

## Resumen

Pingshui-GPT es una familia de modelos GPT de escala reducida entrenados desde cero para la generación de poesía clásica china (poesía regulada y ci de la dinastía Song). Lo desarrolla el autor independiente lixdj y se publica bajo licencia MIT. El modelo resuelve un problema muy concreto: generar composiciones que respeten las estrictas reglas de prosodia del sistema Pingshui (tonos planos y oblicuos, rimas, patrones de cada cipai), algo que los modelos generalistas de gran tamano incumplen con frecuencia.

La release v12.0 publica dos checkpoints principales: `v11_sm_grpo` (29,4M parametros, 115 MB) y `v12_modern_100m_grpo` (103,2M parametros, 404 MB). Ambos son modelos a nivel de caracter con tokenizador propio de 11.137 caracteres, entrenados sobre un corpus de 320.756 poemas deduplicados (22,33 millones de caracteres). La relevancia actual reside en que demuestra que un modelo diminuto, con decodificacion restringida y alineamiento por RL, puede superar a modelos de 32B en el cumplimiento de reglas prosodicas formales.

La arquitectura combina RoPE, RMSNorm, SwiGLU, QK-Norm y GQA en la variante de 100M, con un esquema de entrenamiento que incluye Muon hibrido, DPO y GRPO multi-paso. El contexto es corto (384 tokens), coherente con la longitud de una composicion poetica clasica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (RoPE + RMSNorm + SwiGLU + QK-Norm); v12 con GQA 16Q:4KV, 18 capas, dim 704 |
| Parametros totales | 29,39M (`v11_sm_grpo`) / 103,16M (`v12_modern_100m_grpo`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | chino clasico (zh) |
| Licencia | MIT |
| Formato de pesos | SafeTensors sin pickle, con verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only a nivel de caracter. La variante v12-Modern emplea 18 capas, 704 dimensiones ocultas, 16 cabezas de consulta y 4 de clave/valor (GQA), con RoPE, RMSNorm, SwiGLU y QK-Norm. El preentrenamiento se realizo desde cero con un optimizador hibrido Muon (momentum ortogonalizado mediante Newton-Schulz de 5 pasos sobre matrices 2D) mas AdamW, funcion de perdida con Logit Z-Loss (1e-4) y label smoothing (0.05), seguido de una fase de annealing WSD en dos etapas con EMA de pesos (0.99). Todo el preentrenamiento de v12 se completo en 1.109,5 segundos en una unica AMD Instinct MI300X de 192 GB.

El corpus consta de 320.756 poemas y ci deduplicados (22,33 millones de caracteres) extraidos de textos de dominio publico del repositorio `chinese-poetry/chinese-poetry`, con un vocabulario de 11.137 caracteres. El alineamiento posterior incluye mas de 30.000 pares de preferencia puntuados por reglas compuestas de prosodia/cipai y por un juez `Qwen2.5-32B-Instruct`, seguido de DPO sin dropout y GRPO multi-paso con prompts por lotes (mu=2) y penalizaciones de diversidad anti-colapso. En inferencia se aplica una decodificacion restringida (Decode v3) con tabla estatica de rimas Pingshui de 8.079 caracteres, bloqueo de rima en el primer verso, imposicion de tonos en las posiciones 2/4/6 de cada verso, eliminacion de terminaciones sanping y reranking multidimensional (N=5).

## Capacidades

- Generacion de poesia clasica china en formatos de verso regulado: wujue (5jj), qijue (7jj), wulu (5lv) y qilu (7lv).
- Generacion de ci de la dinastia Song en 16 patrones cipai distintos.
- Generacion de poesia de estilo antiguo (guti).
- Cumplimiento de prosodia Pingshui: tonos planos/oblicuos, rimas y patrones internos de verso.
- Decodificacion restringida opcional para forzar el cumplimiento estricto de las reglas.
- Reranking de candidatos (N=5) para maximizar la conformidad prosodica.
- Alineamiento por preferencias (DPO) y RL (GRPO) orientado a calidad estetica y diversidad.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- Modelo exclusivamente monoidioma (chino clasico); no soporta instrucciones en lenguaje natural moderno ni conversacion general.

## Casos de uso

- Generacion de poemas regulados con prosodia estricta: el modelo produce wujue, qijue, wulu y qilu respetando tonos y rimas Pingshui; con Decode v3 y reranking N=5 alcanza el 100% de conformidad estricta en el benchmark del autor, lo que lo hace adecuado para herramientas de composicion asistida.
- Creacion de ci por cipai: permite generar composiciones para 16 patrones cipai concretos, util para aplicaciones educativas o de entretenimiento sobre poesia Song.
- Herramienta educativa de prosodia: al generar exclusivamente composiciones conformes, sirve como material de referencia para ensenar las reglas de tonos y rimas del chino clasico.
- Generacion en CPU o dispositivos de bajos recursos: el checkpoint de 29,4M (115 MB) produce poemas en segundos en CPU o MPS, lo que habilita demos web, plugins o apps moviles sin GPU.
- Corpus sintetico para investigacion: util para aumentar datasets de poesia clasica con ejemplos etiquetados prosodicamente, por ejemplo para entrenar o evaluar otros modelos.
- Filtrado y evaluacion prosodica: la tabla Pingshui y el decodificador restringido pueden reutilizarse como componente de validacion de composiciones generadas por otros sistemas.
- Experimentacion en alineamiento RL a pequena escala: el pipeline DPO + GRPO con recompensas basadas en reglas sirve como caso de estudio reproducible de RLHF en dominios con recompensa verificable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el Pingshui Strict Prosody Benchmark (200 versos regulados + 64 ci de 16 cipai):

| Metrica | v11 29,4M | v12 103,2M |
|---|---|---|
| Prosodia estricta Pingshui (sin restricciones) | 93,5% | 89,5% |
| Puntuacion de tono intra-verso (sin restricciones) | 99,82% | 98,95% |
| Tasa de rima incorrecta (sin restricciones) | 1,0% | no disponible |
| Prosodia estricta (Decode v3 + Rerank N=5) | 100% | no disponible |
| Coincidencia exacta de cipai en ci Song | no disponible | 26,56% |
| Perplejidad en holdout (pre-RL, HQ+EMA) | no disponible | 30,91 |
| Perplejidad en holdout (post-GRPO) | no disponible | 35,75 |

La model card menciona ademas una comparativa frente a Qwen2.5-32B en regimen sin restricciones, pero los valores completos de esa tabla no estan incluidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para ambos checkpoints en precision de entrenamiento (115 MB y 404 MB de pesos); el overhead de inferencia es minimo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo esta pensado para CPU y Apple MPS.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU; la inferencia en CPU produce poemas en segundos segun el autor.
- Opciones de despliegue: PyTorch nativo (libreria declarada), SafeTensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma cuantificada; el autor indica inferencia instantanea en CPU/MPS para el checkpoint de 29,4M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prosodia estricta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingshui-GPT v11 | 29,4M | 384 | 93,5% (100% con decodificacion) | MIT | Hugging Face + GitHub |
| Pingshui-GPT v12 | 103,2M | 384 | 89,5% | MIT | Hugging Face + GitHub |
| Qwen2.5-32B-Instruct | 32B | 32K (tipico) | inferior segun la comparativa del autor (valores no incluidos) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en poesia clasica china en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma y de dominio muy restringido: solo chino clasico y poesia; no es un modelo de proposito general.
- Contexto muy corto (384 tokens), adecuado para una composicion pero no para conversaciones o documentos largos.
- Perplejidad post-GRPO superior a la pre-RL (35,75 frente a 30,91), lo que sugiere una posible perdida de modelado de lenguaje a cambio de conformidad con las recompensas.
- La coincidencia exacta de cipai en ci Song es baja (26,56%), por lo que la generacion de ci es menos fiable que la de versos regulados.
- Riesgo de alucinacion en el sentido de composiciones formalmente correctas pero semanticamente incoherentes o repetitivas; las penalizaciones de diversidad mitigan el colapso pero no lo eliminan.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el benchmark es propio (pingshui-benchmark-200), lo que limita la comparabilidad externa.
- Licencia MIT permite uso comercial, pero el corpus subyacente procede de textos de dominio publico; conviene revisar la procedencia de los datos de preferencia generados con Qwen2.5-32B-Instruct.
- No hay soporte documentado de tool calling, agentes ni despliegue en servidores de inferencia estandar (vLLM, TGI), lo que complica su integracion en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/lixdj/pingshui-gpt
- Repositorio GitHub: https://github.com/saudademjj/pingshui-gpt
- Release v12.0: https://github.com/saudademjj/pingshui-gpt/releases/tag/v12.0
- Release v10.0 (legacy): https://github.com/saudademjj/pingshui-gpt/releases/tag/v10.0
- Informe completo de benchmarks: benchmarks/V12_RESULTS.md (en el repositorio)
- Ejemplo de uso en HF: examples/hf_quickstart.py (en el repositorio)
- Corpus de origen: https://github.com/chinese-poetry/chinese-poetry
