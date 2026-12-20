# Justice34567890/tp-rag-qasper

## Resumen

`Justice34567890/tp-rag-qasper` no es un modelo fundacional, sino un paquete de artefactos para un sistema de generacion aumentada por recuperacion (RAG) orientado a la tarea QASPER, desarrollado como trabajo practico del modulo M2 NLP en ESIEA. El repositorio (1,2 GB) agrupa un reranker afinado a partir de `BAAI/bge-reranker-v2-m3`, un adaptador LoRA (`lora.safetensors`) para `Qwen/Qwen2.5-3B-Instruct`, un `config.json` con umbrales y regresiones, y codigo de inferencia (`rag.py`, `final_inference.ipynb`).

El problema que resuelve es responder preguntas sobre articulos cientificos del corpus QASPER combinando recuperacion de pasajes, reordenacion con el reranker y generacion con el LLM ajustado mediante LoRA. Es relevante como ejemplo reproducible de pipeline RAG de bajo coste: el autor indica que la inferencia completa cabe en una GPU T4 de 16 GB en Kaggle o Colab.

No hay informacion publica sobre datos de entrenamiento del LLM base, composicion del dataset de ajuste, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: pipeline RAG compuesto por reranker (`BAAI/bge-reranker-v2-m3` afinado) + adaptador LoRA sobre `Qwen/Qwen2.5-3B-Instruct` (transformer decoder-only) |
| Parametros totales | No disponible para el conjunto; el LLM base `Qwen2.5-3B-Instruct` tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del LLM base, no declarada en el repo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el LLM base soporta multiples idiomas, pero el repo no lo declara) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador LoRA `lora.safetensors` y pesos del reranker en `reranker/`) |

## Arquitectura y entrenamiento

El sistema combina tres componentes: un recuperador sobre `corpus.csv`, un reranker basado en `BAAI/bge-reranker-v2-m3` afinado, y un generador que es `Qwen/Qwen2.5-3B-Instruct` con un adaptador LoRA entrenado. El codigo de inferencia (`rag.py`) expone una clase `Corpus` y una funcion `predit(C, questions, dir)` que devuelve un DataFrame listo para exportar como `submission.csv`. Los umbrales y regresiones de recuperacion se almacenan en `config.json`.

Segun la model card, el entrenamiento se realizo con los splits de train y dev de la competicion, sin usar articulos del split de test. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO sobre el adaptador. El LLM base se descarga automaticamente en tiempo de inferencia.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre articulos cientificos (tarea QASPER).
- Recuperacion y reordenacion de pasajes mediante reranker afinado.
- Ajuste parametrico ligero via LoRA sobre un LLM de 3B.
- Ejecucion en un notebook (`final_inference.ipynb`) sobre GPU T4 de 16 GB.
- API programatica minima (`rag.Corpus`, `rag.predit`) para generar submissions.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la ficha (el LLM base las soporta, pero el adaptador no las declara).

## Casos de uso

- Evaluacion academica de sistemas RAG: el pipeline permite reproducir una submission QASPER de principio a fin con `rag.predit`, util para comparar configuraciones de recuperacion y reranking en trabajos de NLP.
- Prototipado de asistentes sobre literatura cientifica: dado un corpus de articulos en CSV, el sistema recupera pasajes relevantes y genera respuestas citables, adecuado para validar ideas antes de invertir en infraestructura mayor.
- Experimentacion con LoRA en entornos de recursos limitados: el adaptador sobre `Qwen2.5-3B-Instruct` se puede cargar en una T4 de 16 GB, lo que permite iterar sobre el ajuste sin GPUs de gama alta.
- Benchmarking de rerankers: el componente `reranker/` afinado a partir de `bge-reranker-v2-m3` sirve para medir mejoras de reordenacion frente al modelo original en tareas de QA documental.
- Educacion y docencia en NLP: el repositorio incluye notebook y codigo de inferencia, lo que facilita usarlo como material didactico en asignaturas de M2.
- Base para sistemas de busqueda documental interna: el esquema recuperar-reordenar-generar se puede trasladar a corpus propios sustituyendo `corpus.csv` y reentrenando el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que la inferencia cabe en una GPU T4 de 16 GB; no se detalla el desglose por componente.
- GPU recomendadas: NVIDIA T4 (16 GB) como minimo declarado; GPUs superiores (A10, L4, A100, H100) deberian ser suficientes sin problema, aunque no se documentan mediciones.
- Cabe en GPU consumer: no confirmado; un LLM de 3B en precision reducida suele caber en GPUs de 8-12 GB, pero el repo no aporta datos.
- Opciones de despliegue: el autor proporciona `rag.py` y `final_inference.ipynb` para Kaggle o Colab; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Parametros LLM | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Justice34567890/tp-rag-qasper` | 3B (base) + LoRA | No disponible | RAG con reranker afinado | No disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | No disponible en esta ficha | LLM instruct general | No disponible en esta ficha | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | No disponible | No disponible | Reranker multilingue | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los componentes identificados en la model card; no hay datos suficientes para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Es un artefacto academico de un trabajo practico, no un modelo publicado con validacion externa; descargas y likes son cero en el momento de la consulta.
- La licencia no esta declarada, lo que impide asumir uso comercial sin consultar al autor.
- El adaptador LoRA esta entrenado para la tarea QASPER; su comportamiento fuera de ese dominio no esta documentado.
- La recuperacion depende de `corpus.csv` y de los umbrales de `config.json`; cambios en el corpus o en los umbrales pueden degradar la calidad sin aviso.
- Riesgo de alucinacion inherente al LLM base de 3B, no mitigado de forma documentada en el repositorio.
- No se declaran idiomas soportados ni evaluaciones multilingues.
- No hay benchmarks publicados que permitan estimar la calidad frente a baselines.
- La model card esta en frances y el codigo de inferencia no incluye tests ni documentacion de API mas alla del ejemplo minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Justice34567890/tp-rag-qasper
- LLM base referenciado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Reranker base referenciado: https://huggingface.co/BAAI/bge-reranker-v2-m3
