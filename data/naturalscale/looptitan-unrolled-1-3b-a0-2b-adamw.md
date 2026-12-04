# NaturalScale/LoopTitan-Unrolled-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-Unrolled-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale como parte de la fase 1 del proyecto de investigación LoopTitan. Se trata de un modelo base, no ajustado por instrucciones, entrenado desde cero sobre 5.000 millones de tokens del corpus DCLM con el optimizador AdamW. Su propósito es servir como control experimental dentro de un estudio sistemático sobre el efecto de revisitar parámetros en arquitecturas MoE, comparando ocho diseños distintos bajo dos optimizadores (AdamW y Muon).

El modelo almacena 1.330 millones de parámetros sin contar los embeddings y 1.650 millones incluyendo la embedding de entrada y la cabeza de salida (la cifra que muestra Hugging Face), con aproximadamente 220 millones de parámetros activos por token. La arquitectura consta de 18 capas con anchura 1056, con 88 expertos en cada una de las tres primeras y tres últimas capas, y 44 expertos en cada una de las 12 capas centrales, con un tamaño oculto de experto de 384.

La relevancia de este modelo es fundamentalmente investigadora: forma parte de un conjunto de ocho diseños que permiten aislar el efecto de distintas decisiones arquitectónicas (expertos más finos, mayor profundidad con menor anchura, distribución de expertos, desenrollado, bucle, visitas adicionales y duplicación de expertos) sobre la perplejidad medida en bits por byte (BPB) en DCLM. El modelo se distribuye con licencia MIT y requiere código personalizado (`custom_code`) para su carga en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 18 capas, anchura 1056, expertos de tamaño 384; diseño "unrolled" (control sin revisita de parámetros) |
| Parametros totales | 1.649.606.112 (1.65B, incluyendo embeddings y cabeza de salida); 1.33B sin embeddings |
| Parametros activos | 0.22B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Optimizador de entrenamiento | AdamW |
| Dataset de entrenamiento | mlfoundations/dclm-baseline-1.0-parquet (5.0B tokens) |
| Tamaño del repositorio | 6.6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 18 capas con anchura 1056. La distribución de expertos es no uniforme: las tres primeras y las tres últimas capas contienen 88 expertos cada una, mientras que las 12 capas centrales contienen 44 expertos cada una. El tamaño oculto de cada experto es de 384. El diseño se denomina "unrolled" y actúa como control sin revisita de parámetros frente al diseño con bucle ("chain-end loop"): no comparte parámetros entre visitas y aplica un factor de 0.5 al residual de las capas centrales. En el paper se identifica como "non-revisit control".

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del corpus DCLM (versión baseline 1.0), utilizando el optimizador AdamW. No se menciona en la información disponible el uso de RLHF, DPO ni ningún tipo de ajuste por preferencias; se trata explícitamente de un modelo base. La innovación técnica principal que explora este modelo es la comparación controlada del efecto de distintas estrategias de revisita de parámetros y distribuciones de expertos sobre la calidad del modelado del lenguaje, medida en bits por byte.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base de lenguaje.
- Modelado de lenguaje y estimación de probabilidad de secuencias (útil para evaluación de perplejidad y BPB).
- Razonamiento y generación de código: no se han documentado capacidades específicas más allá del modelado de lenguaje general.
- Tool calling / function calling: no disponible (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas MoE: el modelo sirve como punto de control ("non-revisit control") para comparar el efecto de distintas estrategias de revisita de parámetros y distribuciones de expertos en experimentos reproducibles sobre DCLM.
- Evaluación comparativa de optimizadores: al existir una variante equivalente entrenada con Muon, permite aislar el impacto del optimizador (AdamW frente a Muon) sobre la calidad final del modelo en las mismas condiciones de datos y arquitectura.
- Estudio de eficiencia paramétrica: con 0.22B parámetros activos por token sobre 1.65B totales, es adecuado para analizar el equilibrio entre capacidad almacenada y cómputo por token en arquitecturas MoE de escala pequeña.
- Generación de texto base en inglés: puede emplearse para tareas de continuación de texto y experimentación con decodificación, sin esperar un comportamiento ajustado a instrucciones.
- Benchmarking de infraestructura de inferencia: su tamaño moderado (6.6 GB en safetensors, 1.65B parámetros) lo hace útil para probar pipelines de despliegue con `custom_code` en transformers, vLLM u otros motores que soporten MoE.
- Reproducibilidad de resultados de investigación: los pesos publicados permiten reproducir las métricas de BPB reportadas (0.990645 en test, 0.992400 en validación) sobre los splits held-out de DCLM.
- Base para ajuste fino experimental: al ser un modelo base con licencia MIT, puede servir como punto de partida para estudios de ajuste supervisado en inglés, aunque su escala limita su aplicación en producción real.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion | Fuente |
|---|---|---|---|
| Test BPB | 0.990645 | mlfoundations/dclm-baseline-1.0-parquet (held-out) | LoopTitan Phase 1 results |
| Validation BPB | 0.992400 | mlfoundations/dclm-baseline-1.0-parquet (held-out) | LoopTitan Phase 1 results |
| Δ test vs MoE estándar (AdamW) | -8.89 mBPB | mlfoundations/dclm-baseline-1.0-parquet | LoopTitan Phase 1 results |

Los resultados proceden del model-index declarado por el autor y no están verificados de forma independiente (`verified: false`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6.6 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en bf16/fp16: en torno a 3.3 GB para pesos, más overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1.7 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0.9 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para bf16; A100 o H100 no son necesarias por escala, pero pueden emplearse para mayor throughput en experimentación.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bf16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-Unrolled-1.3B-A0.2B-AdamW | 1.65B | 0.22B | no disponible | MIT | Control "unrolled" del estudio LoopTitan; BPB test 0.990645 |
| LoopTitan (diseño con bucle, AdamW) | ~1.65B (estimado) | ~0.22B (estimado) | no disponible | MIT | Diseño "chain-end loop"; Δ test -9.0 mBPB frente a MoE estándar |
| LoopTitan (una visita adicional, AdamW) | ~1.65B (estimado) | ~0.22B (estimado) | no disponible | MIT | Δ test -14.8 mBPB frente a MoE estándar |
| LoopTitan (el doble de expertos, AdamW) | ~1.65B (estimado) | ~0.22B (estimado) | no disponible | MIT | Δ test -14.3 mBPB frente a MoE estándar |

Las variantes comparadas pertenecen a la misma colección LoopTitan Phase 1 y comparten escala y condiciones de entrenamiento, por lo que la comparación es directa en términos de BPB. No se dispone de comparación con modelos MoE de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está diseñado para seguir instrucciones ni para uso conversacional directo sin ajuste adicional.
- Entrenado únicamente con 5.000 millones de tokens, una cantidad muy reducida para estándares actuales, lo que limita su calidad y cobertura lingüística.
- Soporte exclusivo del inglés según la model card; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, inherente a los modelos de lenguaje base.
- Sesgos potenciales heredados del corpus DCLM, que no han sido documentados ni mitigados en la información disponible.
- Longitud de contexto no documentada; se desconoce la ventana máxima soportada.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`) para su carga, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Aunque la licencia MIT permite uso comercial, la escala reducida y la falta de ajuste hacen que no sea recomendable como modelo de producción sin validación previa.
- No se han documentado procesos de RLHF, DPO ni filtrado de seguridad, por lo que puede generar contenido inapropiado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-Unrolled-1.3B-A0.2B-AdamW
- Página del proyecto LoopTitan: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Colección LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Paper (arXiv): https://arxiv.org/abs/2611.34821
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Dataset DCLM baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
