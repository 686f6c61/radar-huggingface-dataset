# Justice34567890/tp-rag-qasper

## Resumen

tp-rag-qasper es un sistema de generacion aumentada por recuperacion (RAG) publicado en Hugging Face por el usuario Justice34567890, desarrollado como proyecto academico del modulo TP M2 NLP de la escuela ESIEA por el equipo TSOBENG_NKENGMO_WEI (Joycy Daniella Tsobeng Kenfack, Justin Andy Nkengmo Nguemo y Bowen Wei). No es un modelo de lenguaje entrenado desde cero, sino un pipeline RAG completo orientado a responder preguntas sobre articulos cientificos del corpus QASPER, compuesto por un reranker afinado, un adaptador LoRA y codigo de inferencia con votacion entre nueve respuestas.

El repositorio combina cuatro artefactos: una carpeta `reranker/` con `BAAI/bge-reranker-v2-m3` afinado, un adaptador `lora.safetensors` para `Qwen/Qwen2.5-3B-Instruct` (que se descarga automaticamente), un `config.json` con umbrales y regresiones, y `rag.py` con la logica de inferencia. El sistema esta pensado para ejecutarse en un GPU T4 de 16 GB en Kaggle o Colab y procesa las 601 preguntas del conjunto de test en aproximadamente 45 minutos con la votacion activada.

Su relevancia es acotada: se trata de un artefacto de competicion y evaluacion academica, no de un modelo de proposito general listo para produccion. El repo ocupa 1.2 GB y acumula 32 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG: reranker `BAAI/bge-reranker-v2-m3` afinado + adaptador LoRA sobre `Qwen/Qwen2.5-3B-Instruct` |
| Parametros totales | No disponible (el modelo base Qwen2.5-3B-Instruct tiene 3B; el adaptador LoRA no reporta su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-3B-Instruct es multilingue, pero la ficha no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) y pesos del reranker en el directorio `reranker/` |
| Tamano del repositorio | 1.2 GB |
| Pipeline declarado | No disponible |
| Descargas / likes | 32 descargas, 0 likes |

## Arquitectura y entrenamiento

El sistema es un pipeline RAG en dos etapas. Primero, un reranker basado en `BAAI/bge-reranker-v2-m3` afinado sobre el corpus de la competicion ordena los pasajes recuperados. Segundo, un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-3B-Instruct` genera la respuesta final a partir del contexto recuperado. La inferencia incluye un mecanismo de votacion entre nueve respuestas generadas, configurable mediante el campo `"vote"` en `config.json`; desactivarlo reduce el tiempo de ejecucion aproximadamente tres veces.

El entrenamiento se realizo con los conjuntos de train y dev de la competicion QASPER. La model card afirma explicitamente que ningun articulo del conjunto de test se utilizo durante el entrenamiento. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Responder preguntas sobre articulos cientificos del corpus QASPER mediante recuperacion y reranking de pasajes.
- Generacion de respuestas condicionadas al contexto recuperado usando `Qwen/Qwen2.5-3B-Instruct` con adaptador LoRA.
- Votacion entre nueve respuestas para reducir variabilidad, a costa de mayor latencia.
- Procesamiento por lotes de las 601 preguntas del conjunto de test en aproximadamente 45 minutos sobre un T4 de 16 GB.
- Modo rapido sin votacion configurable desde `config.json`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion academica de sistemas RAG: el pipeline sirve como referencia reproducible para comparar tecnicas de recuperacion, reranking y generacion sobre QASPER en un entorno de curso o competicion.
- Punto de partida para experimentos con LoRA sobre Qwen2.5-3B-Instruct: el adaptador y el codigo `rag.py` permiten reproducir el setup y sustituir componentes (retriever, reranker, modelo base) para medir su impacto.
- Extraccion de respuestas sobre literatura cientifica: dado un conjunto de articulos en formato CSV, el sistema localiza pasajes relevantes y sintetiza respuestas a preguntas concretas.
- Prototipado rapido en entornos con recursos limitados: al caber en un T4 de 16 GB y ejecutarse en Kaggle o Colab, es util para validar ideas de RAG sin infraestructura dedicada.
- Linea base para comparativas internas: cualquier equipo que desarrolle su propio pipeline RAG sobre QASPER puede usar este sistema como referencia cuantitativa (tiempo, votacion, umbrales).
- Estudio de tecnicas de votacion en generacion: el parametro `"vote"` permite medir el compromiso entre latencia y calidad de respuesta en un caso controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline esta disenado para ejecutarse en un GPU T4 de 16 GB. No se detalla el desglose entre reranker, modelo base y adaptador LoRA.
- GPU recomendadas: NVIDIA T4 (16 GB) como entorno de referencia documentado en la model card; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no se documenta explicitamente; el requisito de 16 GB sugiere que una RTX 4090 (24 GB) podria ejecutarlo, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: Kaggle o Colab mediante `3_inference.ipynb`, o ejecucion local con el modulo `rag.py` (`rag.Corpus()`, `rag.predit(...)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 45 minutos para las 601 preguntas del test con votacion activada (nueve respuestas por pregunta); con `"vote": false` la ejecucion es aproximadamente tres veces mas rapida.

## Comparativa con modelos similares

| Sistema | Tipo | Modelo base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tp-rag-qasper | Pipeline RAG con LoRA | Qwen2.5-3B-Instruct + bge-reranker-v2-m3 | No disponible | No disponible | Hugging Face (32 descargas) |
| Qwen2.5-3B-Instruct | LLM instruct | Propio | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| BAAI/bge-reranker-v2-m3 | Reranker | Propio | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los componentes que la model card identifica explicitamente. No se dispone de datos de rendimiento de tp-rag-qasper frente a alternativas, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: la ficha no indica que idiomas soporta el pipeline; el modelo base Qwen2.5-3B-Instruct es multilingue, pero el adaptador LoRA se entreno sobre QASPER, un corpus en ingles.
- Dominio muy restringido: el sistema esta afinado para preguntas sobre articulos cientificos del corpus QASPER; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: como todo sistema RAG con un LLM de 3B, puede generar respuestas no fundamentadas en el contexto recuperado; la votacion entre nueve respuestas mitiga parcialmente este riesgo pero no lo elimina.
- Reproducibilidad dependiente de la competicion: el pipeline requiere los CSV de la competicion QASPER (`corpus.csv`, `test.csv`), que no se distribuyen en el repositorio.
- Sin benchmarks publicados: no hay metricas de calidad (EM, F1, ROUGE) en la informacion disponible, por lo que no se puede evaluar su rendimiento frente a otras lineas base.
- Proyecto academico: el autor es un usuario individual y el modelo se publico como trabajo de curso; no hay garantia de mantenimiento ni soporte.
- Dependencia de descarga automatica: el adaptador LoRA requiere descargar `Qwen/Qwen2.5-3B-Instruct` en tiempo de ejecucion, lo que anade una dependencia externa y consume ancho de banda y VRAM adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Justice34567890/tp-rag-qasper
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Reranker base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Corpus QASPER (referencia del dataset): no disponible en la informacion proporcionada
