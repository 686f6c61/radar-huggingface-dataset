# haruaki-lab/qwen3.5-0.8b-rag-q2-generator

## Resumen

El modelo `haruaki-lab/qwen3.5-0.8b-rag-q2-generator` es un modelo de generación de texto de pequeno tamano (752 millones de parametros) desarrollado por haruaki-lab y afinado a partir de `Qwen/Qwen3.5-0.8B`. Su funcion es muy concreta: actua como generador de la segunda consulta de recuperación (Q2) dentro de un pipeline RAG multi-hop de dos pasadas. Dado un par pregunta-respuesta y los cuatro fragmentos mejor recuperados en la primera búsqueda, el modelo decide si la información es suficiente (devolviendo `NONE`) o genera una única consulta adicional que cubra el hueco informativo.

El modelo forma parte de un sistema de cuatro componentes que incluye recuperación híbrida (BM25, BGE-M3 y Ruri-v3 con RRF ponderado), reranking con cross-encoders afinados, selección de contexto mediante un bundle de ranking y un modelo respondedor separado. El repositorio también incluye los activos de selección de contexto (`v4_assets/`), lo que lo convierte en un paquete de recursos más que en un modelo aislado.

Su relevancia actual radica en que demuestra cómo un modelo de menos de mil millones de parametros, entrenado con SFT y GRPO sobre un objetivo de recuperación, puede mejorar de forma medible un pipeline de QA multi-hop en japonés, alcanzando un `0.84385` en el leaderboard público de una competición (301 preguntas) frente al `0.70930` de la línea base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3.5), multimodal image-text-to-text en el modelo base |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Revision recomendada (modelo) | 183099297f3c5067c931ca77b379268d9c9645b3 |
| Revision recomendada (assets) | 8d3d71bb... (o main) |
| Tamano del repositorio | 6.7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer decoder de la familia Qwen3.5 con capacidades multimodales en su forma original. El afinamiento lo convierte en un modelo de texto puro: la model card indica explícitamente que, al servir con vLLM, debe configurarse `limit_mm_per_prompt={"image": 0, "video": 0}` y `enable_thinking=False`. El entrenamiento se realizó en tres fases: primero un SFT sobre 17.275 ejemplos construidos a partir de resultados reales de la primera búsqueda; después un GRPO con recompensa basada en la recuperación (recall) de la consulta generada, sobre 3.200 ejemplos efectivos; y finalmente una mezcla lineal (soup) de los pesos GRPO al 70% y SFT al 30%.

La innovación principal no está en la arquitectura sino en el objetivo de entrenamiento: el modelo aprende a decidir cuándo no hace falta una segunda búsqueda (tasa de acierto de `NONE` del 96,5%) y, cuando la hace falta, a formular una consulta que maximice la recuperación de evidencia faltante. El repositorio complementa el modelo con `v4_assets/`, que contiene un identificador de pares ordenados (`pair_primary_ce`, basado en `ruri-v3-reranker-310m` y entrenado sobre 32.290 grupos con `max_length=768`) y un bundle de ranking en dos etapas (`ltr_v4_bundle.pkl`, regresión logística L2 más LightGBM con 24 dimensiones de par y 57 de nodo).

## Capacidades

- Generación de consultas de recuperación adicionales para RAG multi-hop en japonés.
- Decisión de suficiencia informativa: emite `NONE` cuando los fragmentos recuperados cubren la pregunta (96,5% de acierto en el conjunto de evaluación).
- Generación de consultas de rama alternativa (Branch-B, excluyendo el artículo principal) y de tercera pasada (Hop-3) con el mismo modelo.
- Razonamiento de cadena multi-hop sobre evidencia parcial en contexto.
- Salida determinista mediante decodificación greedy, adecuada para integrarse en pipelines automatizados.
- Identificación de evidencia primaria y selección de contexto mediante los activos `v4_assets/`.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- Capacidades multimodales del modelo base desactivadas en este afinamiento (modelo de texto).
- Capacidades multilingües limitadas al japonés.

## Casos de uso

- RAG multi-hop en japonés para atención al cliente: el modelo recibe los cuatro fragmentos iniciales y decide si generar una consulta de seguimiento, evitando búsquedas innecesarias y reduciendo latencia en consultas simples.
- Sistemas de búsqueda documental empresarial: integrado tras un primer recuperador híbrido, refina la segunda pasada y mejora el recall de evidencia en preguntas que requieren cruzar dos artículos.
- Asistentes de investigación sobre Wikipedia o corpus enciclopédicos: la validación se realizó sobre un corpus Wikipedia con títulos y preguntas sin solapamiento, lo que lo hace adecuado para dominios enciclopédicos.
- Pipelines de QA competitivos: el sistema completo alcanzó `0.84385` en un leaderboard público con métrica combinada de EM y CID, lo que lo hace útil como componente de referencia en competiciones de QA.
- Moderación de la profundidad de recuperación: la alta tasa de acierto en `NONE` permite usarlo como guardián que decide cuándo detener la expansión de consultas en un pipeline agéntico.
- Selección de contexto en producción: los activos `v4_assets/` permiten reducir de hasta 240 candidatos a 5 o 7 fragmentos finales, lo que disminuye el coste de tokens del modelo respondedor.
- Experimentación académica: sirve como ejemplo reproducible de GRPO aplicado a un objetivo de recuperación con un modelo de menos de mil millones de parametros.

## Benchmarks y rendimiento

| Componente | Métrica | Antes | Después |
|---|---|---|---|
| Generador Q2 | Acierto en `NONE` (1-hop innecesario) | 0,6500 (SFT previo) | 0,965 |
| Pair-Primary-CE (`v4_assets`) | Top-1 de evidencia primaria / MRR (600 grupos) | 0,3733 / 0,6284 | 0,6700 / 0,8121 |
| Pipeline de recuperación | Primary Recall@7 tras selección (1.650 preguntas) | — | 94,36% (QA natural 94,67% / sintético 94,25%) |
| Pipeline E2E | Leaderboard público (301 preguntas, 0,5·EM + 0,5·CID) | 0,70930 | 0,84385 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB de pesos más overhead de activaciones y caché KV; cómodo en cualquier GPU consumer con 4 GB o más.
- En cuantización de 8 bits cabría en GPUs integradas o de gama baja; en 4 bits, por debajo de 1 GB de pesos (aunque no se documentan cuantizaciones oficiales).
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el modelo es lo suficientemente pequeño para cualquier acelerador moderno.
- Despliegue con Transformers (ejemplo oficial incluido en la model card) y con vLLM, requiriendo `limit_mm_per_prompt={"image": 0, "video": 0}` y `enable_thinking=False`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; con `max_new_tokens=48` y decodificación greedy la generación es muy corta, lo que sugiere latencias bajas en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-q2-generator | 752 M | no disponible | ja | Apache-2.0 | Generación de consultas RAG |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe | Apache-2.0 | Modelo generalista multimodal |
| haruaki-lab/qwen3.5-0.8b-rag-answerer | ~0,8 B (presumible) | no disponible | ja | no disponible | Respondedor RAG con citas |
| ruri-v3-reranker-310m-for-multihop | 310 M | no disponible | ja | Apache-2.0 | Reranking cross-encoder |

La comparación se limita a los modelos referenciados en la propia model card; no se dispone de datos de benchmarks cruzados con alternativas externas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Diseñado para una tarea muy concreta (generación de Q2); su uso como modelo de chat general no está validado.
- El modelo base es multimodal, pero este afinamiento desactiva la visión; servirlo sin las restricciones indicadas puede producir comportamiento inesperado.
- Riesgo de alucinación en la consulta generada: si el modelo produce una consulta irrelevante, el pipeline puede recuperar evidencia incorrecta; la métrica de recall mitiga pero no elimina este riesgo.
- La tasa de acierto del 96,5% en `NONE` se midió sobre el conjunto de evaluación del autor; puede degradarse en dominios distintos al corpus Wikipedia utilizado.
- El bundle `ltr_v4_bundle.pkl` se distribuye como pickle de Python, lo que implica riesgos de seguridad al cargarlo desde fuentes no verificadas.
- Licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento incluyen JaQuAD (CC BY-SA 3.0) y JGLUE, cuyas condiciones de atribución conviene revisar antes de redistribuir derivados.
- Los activos `v4_assets/` dependen de revisiones concretas del repositorio; fijar la revisión es necesario para reproducibilidad.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-q2-generator
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo respondedor del pipeline: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-answerer
- Reranker Ruri multi-hop: https://huggingface.co/haruaki-lab/ruri-v3-reranker-310m-for-multihop
- Reranker BGE multi-hop: https://huggingface.co/haruaki-lab/bge-reranker-v2-m3-for-multihop
- Modelo base del reranker: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset Wikipedia del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JGLUE (Yahoo Japan): https://github.com/yahoojapan/JGLUE
