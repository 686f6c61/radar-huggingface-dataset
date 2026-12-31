# asoba/nehanda-decision-v2

## Resumen

`nehanda-decision-v2` es un modelo de decisión especializado en juzgar si la evidencia acumulada por un agente de investigación es suficiente para completar una tarea. Lo desarrolla Asoba y se distribuye como adaptador LoRA de rango 16 más una cabeza pointer de 256 dimensiones montados sobre el backbone congelado `Qwen/Qwen3.5-0.8B-Base`, con un total de 372 tensores LoRA y 4 tensores de cabeza.

Su particularidad es que no genera texto: en un único forward pass de prefill puntúa un conjunto de preguntas tipadas `noul` (sí/no) sobre un estado textual del agente y devuelve una probabilidad calibrada P(yes) por pregunta. Las cuatro preguntas estándar son `sufficient`, `further_utility`, `missing_required` y `contradiction`. Implementa la API System-One de KEV (`POST /v1/systemone`), de modo que cualquier cliente KEV estándar funciona sin cambios.

Es relevante ahora porque ofrece una puerta de decisión de baja latencia (System-1) ejecutable en portátil o GPU de gama de 4 GB, y porque publica métricas de calibración explícitas (ECE de 0,0396 en el split DEV) además de precisión, algo poco habitual en modelos de esta escala. El repositorio ocupa 0,1 GB y la licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone LM causal congelado (Qwen3.5-0.8B-Base) + adaptador LoRA + cabeza pointer de 256 dimensiones; solo prefill, sin generación |
| Parámetros totales | No disponible (backbone de 0,8B congelado; adaptador LoRA rango 16, alpha 32, dropout 0,05 sobre todas las proyecciones de atención y MLP; 372 tensores `lora_A`/`lora_B`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_state` = 8.192 tokens en entrenamiento; `pass_tokens_max` = 24.576 |
| Tipos de cuantización | No disponible (el modelo se entrenó en bf16 sobre pesos fp32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (adaptador y cabeza); modelo base Apache-2.0 |
| Formato de pesos | safetensors (librería `keh`); calibración almacenada en `head.pt` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador de decisión construido sobre un transformer causal congelado. El backbone procesa el estado del agente en modo prefill y una cabeza pointer con proyecciones `q`/`k` de 256 dimensiones puntúa las opciones de cada pregunta `noul`, produciendo una probabilidad por pregunta en el mismo forward pass. El adaptador LoRA de rango 16 se aplica sobre todas las proyecciones de atención y MLP (372 tensores) y la cabeza añade 4 tensores. La temperatura de calibración única T = 1,0718 se guarda en `head.pt` y se aplica al cargar, por lo que las probabilidades servidas ya salen calibradas.

El entrenamiento parte del corpus `OpenResearcher/OpenResearcher-Dataset` (1.378.815 instantáneas etiquetadas, 16 shards válidos, 32.543 trayectorias), del que se extrajo una submuestra estratificada de 100.000 registros (10.000 registros por mitad, `n_per_source=1000`). Se entrenaron dos mitades disjuntas en paralelo, una GPU cada una, con warm-start desde el checkpoint final de v1 (`suff-phase2-0.8b`), y luego se fusionaron mediante media elemento a elemento de los dos adaptadores y de las dos cabezas pointer. Hiperparámetros: `epochs=1`, `lr=2e-4`, `head_lr=0.0`, `weight_decay=0.01`, `accum=8`, `batch=1`, `max_state=8192`, `pass_tokens_max=24576`, `lora=16`, `head_dim=256`. La calibración se obtuvo minimizando NLL medio con una rejilla logarítmica de 121 puntos (0,25 a 4) y se validó con 5 folds out-of-fold.

## Capacidades

- Puntuación de suficiencia de evidencia: devuelve P(yes) calibrada para las preguntas `sufficient`, `further_utility`, `missing_required` y `contradiction` sobre un estado de agente.
- Evaluación de múltiples preguntas simultáneas en un único forward pass de prefill.
- Probabilidades calibradas de serie (temperatura T = 1,0718 aplicada automáticamente), aptas para umbrales configurables.
- Compatibilidad con la API System-One de KEV (`POST /v1/systemone`) sin cambios en el cliente.
- Soporte de estados largos: hasta 8.192 tokens de estado en entrenamiento y `pass_tokens_max` de 24.576.
- No genera texto, no resume y no responde preguntas abiertas.
- Punto de partida para fine-tuning adicional con datos propios de suficiencia (`--init_from asoba/nehanda-decision-v2`).

## Casos de uso

- Puerta de decisión en bucles de agentes de investigación: el modelo evalúa el estado destilado del agente y decide si la evidencia recogida basta para responder la tarea o si debe seguir explorando; su bajo coste (0,8B, solo prefill) permite invocarlo en cada iteración del bucle.
- Gate explore → diagnose → implement en el SDLC de agentes de Asoba (`asoba/nehanda-cli`): se usa como filtro System-1 que autoriza el paso de exploración a diagnóstico e implementación cuando `sufficient` supera el umbral y `contradiction` está por debajo.
- Detección de contradicciones en evidencia acumulada: la pregunta `contradiction` alcanza 1,0000 de precisión en el split DEV, lo que permite marcar estados con información contradictoria antes de que el agente los use.
- Detección de evidencia requerida ausente: la probabilidad de `missing_required` señala qué estados necesitan más recuperación documental, útil para enrutar consultas adicionales a herramientas de búsqueda.
- Enrutado de bucles de recuperación con presupuesto limitado: con `further_utility` se prioriza qué trayectorias merecen más iteraciones de búsqueda, reduciendo coste en trayectorias con rendimiento marginal.
- Despliegue en hardware de borde o portátil: al caber en una GPU de gama de 4 GB y no requerir generación de texto, sirve como capa de decisión local en entornos sin acceso a GPU de datacenter.
- Fine-tuning sobre dominios propios: el adaptador LoRA y la cabeza pointer se pueden reentrenar con etiquetas de suficiencia propias partiendo de este checkpoint como inicialización.

## Benchmarks y rendimiento

| Panel | n | Accuracy | ECE |
|---|---|---|---|
| DEV split @ T = 1,0718 (partición held-out) | 15.000 registros / 60.000 filas | 0,9681 | 0,0396 |
| `sufficient` (DEV) | — | 0,9573 | — |
| `further_utility` (DEV) | — | 0,9575 | — |
| `missing_required` (DEV) | — | 0,9575 | — |
| `contradiction` (DEV) | — | 1,0000 | — |
| Logits sin calibrar (T = 1,0, in-sample) | 60.000 filas | 0,9671 | 0,0264 |

Datos declarados por el autor en el model-index de la model card; no verificados de forma independiente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que está pensado para portátil o GPU de 4 GB gracias al backbone de 0,8B congelado y la ejecución en modo prefill sin generación.
- GPU recomendadas: cualquier GPU de gama de 4 GB clase portátil; no se documentan requisitos de A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, según el autor, en hardware de 4 GB.
- Opciones de despliegue: servidor `kev.serve` de la librería `keh` (`python -m kev.serve --run asoba/nehanda-decision-v2 --port 8008`), expuesto en `POST /v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de juicio de suficiencia para agentes de investigación ni se publican comparativas del autor frente a alternativas.

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nehanda-decision-v2 | Backbone 0,8B congelado + LoRA rango 16 + cabeza pointer | `max_state` 8.192; `pass_tokens_max` 24.576 | Accuracy 0,9681 / ECE 0,0396 en DEV de OpenResearcher | Apache-2.0 | Hugging Face (asoba/nehanda-decision-v2) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo puntúa las preguntas `noul` que se le proporcionan; no genera texto, no resume y no responde preguntas abiertas.
- Diseñado específicamente para estados de agentes de investigación; no es un clasificador de documentos de propósito general y no debe usarse en dominios no relacionados sin re-evaluación.
- Idiomas: únicamente inglés.
- Las métricas publicadas son del propio autor y no están verificadas de forma independiente.
- Riesgo de alucinación: aunque no genera texto, sus probabilidades pueden inducir decisiones erróneas si se usan sin umbral ni supervisión; el autor desaconseja usar las probabilidades para decisiones automatizadas consecuentes sobre personas sin revisión humana.
- Restricciones de licencia: Apache-2.0 en adaptador, cabeza y modelo base, apta para uso comercial con las obligaciones de atribución de la licencia.
- El `model_lr` de la cabeza fue 0,0 durante el fine-tuning final (`head_lr=0.0`), por lo que la cabeza pointer proviene del warm-start v1 y solo el adaptador se actualizó en la fase final; conviene tenerlo en cuenta al interpretar la transferibilidad del adaptador.
- Licencia, idioma y formato declarados en la model card; la metadata de Hugging Face no informa idiomas, por lo que el único dato de idioma procede de la documentación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asoba/nehanda-decision-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Familia y librería del autor: https://huggingface.co/asoba/nehanda-decision
- Corpus de entrenamiento: https://huggingface.co/datasets/OpenResearcher/OpenResearcher-Dataset
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
