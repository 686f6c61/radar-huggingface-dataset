# areevai/tranche-0.15b

## Resumen

Tranche-0.15B es un modelo de extraccion de caracteristicas (feature-extraction) especializado en el dominio del credito privado, desarrollado por AreevAI. Se trata de un fine-tuning de ModernBERT-base (150M parametros) sobre el dataset LenderBench, apilado con una regresion logistica que procesa fragmentos del nombre del prestatario y la lista de prestamistas existentes. Su tarea concreta es ordenar 71 grupos de prestamistas directos estadounidenses segun la probabilidad de que se conviertan en un nuevo prestamista para un prestatario en un trimestre dado.

El modelo no es un generador de texto: es un encoder que produce puntuaciones (logits) para ranking. Su relevancia no reside en la precision bruta, sino en el coste y la latencia: aproximadamente 0,14 USD por millon de decisiones en modo batch y 20 ms por consulta en GPU, frente a los 1.312 USD por millon y 1,8 segundos de Claude Opus 5.5. Esto lo hace adecuado para cribados masivos donde un LLM resultaria economicamente inviable.

Es el hermano pequeno de Tranche-2B y forma parte del ecosistema del paper LenderBench. La licencia es Apache-2.0 y los pesos estan en safetensors, cargables con `AutoModel` de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) + cabeza de decision + regresion logistica apilada |
| Parametros totales | 149.014.272 (0,15B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `head.safetensors`, `lr_stack.npz`) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer de 150M parametros, y se fine-tunea sobre el dataset LenderBench para producir representaciones utiles en la tarea de lender-matching. Sobre el encoder se apila una regresion logistica que opera sobre fragmentos del nombre del prestatario y sobre la lista de prestamistas existentes, de modo que la prediccion final combina la senal del encoder con la componente lineal. Los pesos de la componente lineal se distribuyen como arrays planos (`lr_stack.npz`, `lr_vocab.json`), lo que permite inspeccionarla sin cargar el modelo completo.

El entrenamiento se realizo con datos hasta finales de 2024, con validacion en 2025 y test sobre 1.192 eventos prestatario-trimestre de 2026 (dos trimestres completos mas 31 eventos de un tercero). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un encoder de feature-extraction, no aplica el alineamiento conversacional. El checkpoint publicado corresponde a la semilla 0 del paper y reproduce las predicciones de test del entrenamiento segun `export_check.json` (MRR 0,2155).

## Capacidades

- Ranking de prestamistas: ordena los 71 grupos de prestamistas directos estadounidenses por probabilidad de ser nuevo prestamista de un prestatario dado.
- Entrada estructurada: acepta nombre del prestatario, trimestre y lista de prestamistas existentes (excluidos del ranking de salida).
- Extraccion de caracteristicas: al ser un modelo de feature-extraction, puede usarse para obtener embeddings del texto de entrada.
- Puntuaciones de ranking: devuelve logits utilizables para ordenar candidatos, no probabilidades calibradas.
- Integracion via API Python: el modulo `tranche.py` expone `Tranche.rank()` y la lista `m.candidates`.
- Compatibilidad con text-embeddings-inference y endpoints.
- Sin soporte de tool calling, agentes, vision ni audio: es un encoder de dominio especifico.
- Multilingue: no, solo ingles.

## Casos de uso

- Cribado masivo de oportunidades de credito: dado un prestatario y su historial de prestamistas, generar una lista corta de candidatos a nuevo prestamista para que un analista la revise, con un coste de 0,14 USD por millon de decisiones en batch.
- Priorizacion en equipos de originacion: ordenar los 71 grupos de prestamistas por probabilidad y enfocar el esfuerzo comercial en el top-10, que contiene al prestamista correcto algo menos de la mitad de las veces.
- Analisis de carteras de BDC: procesar los filings trimestrales de business development companies para inferir que prestamistas podrian entrar en una operacion concreta.
- Enriquecimiento de pipelines de datos financieros: anadir una puntuacion de afinidad prestamista-prestatario a registros ya existentes, aprovechando la latencia de 20 ms en GPU.
- Despliegue en produccion de bajo coste: servir el modelo con text-embeddings-inference o transformers en CPU (82 ms por consulta) para entornos sin GPU.
- Investigacion academica sobre credito privado: replicar o extender los resultados de LenderBench usando el checkpoint semilla 0 y el codigo del repositorio.
- Filtrado previo a revision humana: descartar candidatos improbables antes de pasar la lista a un LLM mas caro o a un analista, reduciendo el volumen de consultas costosas.

## Benchmarks y rendimiento

Test sobre 1.192 eventos prestatario-trimestre de 2026. MRR es mean reciprocal rank; un ranking aleatorio puntua 0,077.

| Modelo | Top-1 | Top-10 | MRR |
|---|---|---|---|
| Este checkpoint (semilla 0) | -- | 0,435 | 0,215 |
| Paper, Tranche-0.15B, media de 3 semillas | 0,108 | 0,438 | 0,216 ± 0,001 |
| Tranche-2B, media de 3 semillas | 0,108 | 0,444 | 0,219 ± 0,007 |
| Regresion logistica | 0,106 | 0,433 | 0,215 |
| Gradient boosting sobre features de historial | 0,108 | 0,498 | 0,227 |
| Regla de popularidad reciente | 0,093 | 0,440 | 0,210 |
| Claude Opus 5.5 zero-shot | 0,087 | 0,411 | 0,198 |
| Claude Opus 5.5 con 8 ejemplos recuperados | 0,114 | 0,451 | 0,226 |

Diferencias pareadas frente a Claude Opus 5.5 zero-shot: +0,018 MRR (IC 95% −0,002 a 0,038), no significativa. Frente a Claude Opus con ejemplos: −0,010 (−0,027 a 0,007), no significativa. Frente a regresion logistica: +0,001 (−0,001 a 0,003), sin mejora medible. En test estricto point-in-time el modelo puntua 0,219. Reajustado con datos hasta 2025, puntua 0,256 sobre 2026.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 150M parametros, la inferencia en fp16 requiere aproximadamente 0,3 GB de VRAM; en fp32, unos 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090 y similares son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 y practicamente cualquier GPU moderna.
- Despliegue: transformers, text-embeddings-inference, endpoints compatibles; el modulo `tranche.py` gestiona la carga y el scoring.
- Latencia: 20 ms por consulta en GPU y 82 ms en CPU, segun la model card.
- Throughput: no disponible en la informacion proporcionada; el coste de 0,14 USD por millon de decisiones en batch sugiere un throughput alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR (test 2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tranche-0.15B | 0,15B | no disponible | 0,216 | Apache-2.0 | Pesos en HF |
| Tranche-2B | 2B | no disponible | 0,219 | no disponible | Pesos en HF |
| Tranche-GBM | no disponible | no aplica | 0,303 (0,264 point-in-time) | no disponible | Solo codigo, sin pesos |
| Claude Opus 5.5 zero-shot | no disponible | no disponible | 0,198 | propietaria | API |
| Claude Opus 5.5 con 8 ejemplos | no disponible | no disponible | 0,226 | propietaria | API |

## Limitaciones y advertencias

- Entrenado solo con filings de business development companies, que cubren una parte del credito privado; no observa prestamistas que rechazaron o perdieron una operacion.
- La tarea es dificil: el prestamista correcto queda primero aproximadamente una de cada nueve veces y en el top-10 algo menos de la mitad de las veces.
- Una regla simple de popularidad reciente alcanza MRR 0,210, muy cerca del modelo; la ventaja sobre heuristicas es limitada.
- El encoder no aporta mejora medible sobre la regresion logistica con la que se apila.
- No supera de forma significativa a Claude Opus 5.5 en las comparaciones pareadas del paper.
- El modelo se beneficia de reajustarse con nuevos filings; los pesos publicados estan entrenados con datos hasta 2024 y el comportamiento de los prestamistas cambia con el tiempo.
- El pipeline de datos fue revisado por modelos de IA, que encontraron y corrigieron tres defectos.
- Las puntuaciones son logits, no probabilidades calibradas; no deben interpretarse como tales.
- Solo soporta ingles.
- Es una ayuda de cribado para personas, no un tomador de decisiones; nada de lo anterior constituye asesoramiento financiero.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento derivan de filings publicos de la SEC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areevai/tranche-0.15b
- Modelo hermano Tranche-2B: https://huggingface.co/areevai/tranche-2b
- Dataset LenderBench: https://huggingface.co/datasets/areevai/lenderbench
- Repositorio de codigo: https://github.com/AreevAI/lenderbench
- Paper (DOI): https://doi.org/10.5281/zenodo.24774264
