# HyperionGrayAI/cybermodels-codereview

## Resumen

HyperionGrayAI/cybermodels-codereview (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por HyperionGrayAI dentro de su familia de "Cybermodels". El adaptador esta especializado en revision de codigo, refactoring y calidad de codigo seguro, con un enfoque declarado estrictamente defensivo y de ingenieria de sistemas. El entrenamiento se realizo con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion sparse de rank 4 sobre `lm_head`.

El modelo no es un modelo autonomo: requiere cargar el base Qwen/Qwen3-Coder-Next y aplicar encima el adaptador. Se distribuye junto a un indice SQLite FTS5 de referencia offline (`references.sqlite`) y los resultados de evaluacion held-out. Con 30 descargas y 0 likes en el momento de redactar esta ficha, se trata de un artefacto muy reciente (creado el 21 de diciembre de 2026) y de adopcion incipiente.

Su relevancia radica en dos puntos: el uso de un metodo de ajuste sin GPU (MeZO sobre pTPU VNNI) y la combinacion de LoRA con recuperacion FTS5, que en la evaluacion del autor eleva la precision top-1 de 51,71% (base, sin recuperacion) a 93,24% (LoRA con recuperacion). La model card no proporciona datos de arquitectura, tamano de parametros, contexto, cuantizaciones ni benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) aplicado sobre Qwen/Qwen3-Coder-Next (transformer, adaptacion sparse rank-4 en `lm_head`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA sobre Qwen/Qwen3-Coder-Next, con adaptacion sparse en `lm_head` de rango 4. La model card describe el entrenamiento como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradientes tipo zeroth-order (MeZO) ejecutada sobre pTPU VNNI, con un esquema de promediado "native averaged". No se especifican hiperparametros, numero de pasos, tamano de lote ni numero de tokens de entrenamiento.

El dataset de entrenamiento se describe como preguntas y respuestas mas votadas de Code Review StackExchange sobre refactoring idiomatico, claridad algorítmica, prevencion de bugs y patrones de codigo limpio. El autor afirma que no hay fuga de pasajes entre los splits de entrenamiento y held-out ("zero passage leakage"). Se incluye un indice SQLite FTS5 de referencia offline (`references.sqlite`) para recuperacion en tiempo de inferencia, lo que sugiere un flujo de tipo RAG sobre la base de conocimiento de Code Review.

No se mencionan RLHF, DPO ni otra fase de alineacion. Tampoco se detallan los datos de entrenamiento del modelo base Qwen/Qwen3-Coder-Next en esta model card.

## Capacidades

- Revision de codigo en ingles: deteccion de patrones limpos e idiomaticos, sugerencias de refactoring.
- Prevencion de bugs y analisis de calidad de codigo.
- Generacion de texto asistida por recuperacion: puede combinarse con el indice FTS5 incluido (`references.sqlite`) para fundamentar respuestas.
- Enfoque declarado en seguridad defensiva y conocimiento de ingenieria de sistemas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento ("thinking").
- Capacidad multilingue: el campo `language` solo lista `en`, por lo que no hay soporte documentado para otros idiomas.

## Casos de uso

- Revision de pull requests en CI/CD: aplicar el adaptador sobre Qwen/Qwen3-Coder-Next para comentar calidad e idiomaticidad del codigo, con el indice FTS5 para respaldar las sugerencias con ejemplos de Code Review.
- Auditoria de codigo seguro: usar el modelo como primer filtro sobre diffs para detectar patrones de riesgo, dentro de un flujo estrictamente defensivo.
- Asistente de refactoring en el IDE: generar propuestas de refactoring localizadas en ingles, apoyadas en recuperacion sobre el indice de referencia.
- Formacion interna de desarrolladores: generar explicaciones de buenas practicas basadas en casos reales de Code Review StackExchange.
- Base para RAG empresarial offline: el indice SQLite FTS5 es local y sin dependencia de red, adecuado para entornos sin acceso externo.
- Evaluacion comparativa de LoRA sin GPU: replicar el metodo MeZO/pTPU en entornos con recursos limitados, usando el `eval/scores.json` del autor como referencia.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados por el autor (sin fuga train/test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1812 | 51,71% | 51,32% | 2,642 | 2,650 |
| Con recuperacion FTS5 (`test-rag`) | 2233 | 92,92% | 93,24% | 0,346 | 0,338 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. En la condicion sin recuperacion, el adaptador no mejora al base (ligeramente inferior en Top-1 y NLL); la mejora aparece en el escenario con FTS5, donde el LoRA supera al base en Top-1 (+0,32 puntos) y reduce la NLL de 0,346 a 0,338.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida, datos no proporcionados en la documentacion disponible.
- GPU recomendadas: no disponible por la misma razon; el adaptador en si es pequeno, el coste lo impone el base.
- Cabida en GPU consumer: no disponible.
- Opciones de despliegue: la libreria declarada es `peft`; no se documentan soporte para vLLM, llama.cpp, Ollama o TGI. Existen artefactos de tipo safetensors, por lo que encaja en un flujo PEFT con Transformers y requiere cargar el base.
- Latencia y throughput: no disponible.
- Nota relevante: el entrenamiento se realizo "sin GPU" (MeZO sobre pTPU VNNI), pero esto aplica al proceso de ajuste, no a la inferencia del base.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-codereview | LoRA sobre Qwen3-Coder-Next | en | apache-2.0 | HF (30 descargas, 0 likes) |
| Qwen/Qwen3-Coder-Next (base) | Modelo completo | no disponible | no disponible | HF |
| Adaptadores LoRA de seguridad defensiva en la familia cybermodels | LoRA | no disponible | no disponible | destacados por el autor (cybermodels-v0.4) |

No se dispone de benchmarks comparativos con otros adaptadores de revision de codigo ni de datos de tamano, contexto o rendimiento del modelo base, por lo que no es posible una comparativa numerica rigurosa. Los modelos comparables de la misma categoria (LoRA de revision de codigo y seguridad defensiva) no estan identificados en la informacion disponible.

## Limitaciones y advertencias

- Modelo solo en ingles; no hay soporte documentado para castellano ni otros idiomas.
- Requiere el modelo base Qwen/Qwen3-Coder-Next; las especificaciones tecnicas, contexto y requisitos de hardware dependen de el y no estan documentados aqui.
- En la condicion sin recuperacion (`test-closed`), el LoRA no mejora al base: Top-1 ligeramente peor (51,32% frente a 51,71%) y NLL mayor (2,650 frente a 2,642). El beneficio depende del uso del indice FTS5.
- Los resultados publicados son del propio autor, con evaluacion interna y dataset recortado (1812-2233 tokens); no hay validacion independiente.
- Riesgo de alucinacion no cuantificado; el adaptador esta orientado a defensa y revision de codigo, fuera de ese dominio su comportamiento no esta caracterizado.
- El autor declara ambito estrictamente defensivo; no se documenta evaluacion de seguridad ofensiva ni restricciones de uso mas alla de la licencia Apache 2.0.
- Repo de 0,0 GB y artefactos minimos (`adapter_model.safetensors`, `adapter_config.json`, `references.sqlite`, `eval/scores.json`, `release.json`); no hay garantia de mantenimiento futuro.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-codereview
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
