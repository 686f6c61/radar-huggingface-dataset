# flintglass/PrismRerank-4B-GGUF

## Resumen

PrismRerank-4B-GGUF es la versión cuantizada en formato GGUF de PrismRerank-4B, un modelo de reranking (reordenación de documentos recuperados) desarrollado por flintglass. El modelo base es un reranker causal de 4.021.784.576 parámetros (aproximadamente 4B) con una ventana de contexto de 32K tokens, diseñado específicamente para pipelines de generación aumentada por recuperación (RAG). Su rasgo diferencial es que está entrenado sin usar el dataset MS MARCO, lo que el autor presenta como una garantía de seguridad comercial al 100 % bajo licencia Apache-2.0.

El modelo se distribuye en tres cuantizaciones GGUF (Q4_K_M, Q8_0 y F16) pensadas para ejecutarse con llama.cpp, desde portátiles con CPU hasta GPUs de consumo. Según la model card, alcanza un 70,42 % de NDCG@10 en el agregado de siete benchmarks, un 99,17 % en LongDoc-8K y un 99,06 % en Mr.TyDi (11 idiomas), con mejoras declaradas de +1,27 puntos sobre su base 4B y +6,89 puntos sobre BAAI/bge-reranker-v2-m3.

Es relevante ahora porque ofrece una alternativa íntegramente Apache-2.0 y ejecutable en local para una de las piezas críticas de cualquier stack RAG (el reranking), con contexto largo y cobertura multilingüe, sin depender de APIs propietarias ni de datasets con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (reranker), familia Qwen3 segun tags de la model card |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (32.768) |
| Tipos de cuantizacion | Q4_K_M (2,4 GB), Q8_0 (4,0 GB), F16 (7,5 GB) |
| Idiomas soportados | Ingles y multilingue (100+ idiomas declarados; Mr.TyDi evaluado en 11 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 14,8 GB |
| Modelo base | flintglass/PrismRerank-4B |
| Descargas | 542 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo base es un reranker causal de 4B parámetros construido sobre la familia Qwen3 (según los tags de la model card) y adaptado a la tarea de scoring de relevancia documento-consulta. Frente a los rerankers de clasificación cross-encoder tradicionales, el enfoque causal permite aprovechar el preentrenamiento de un modelo generativo y su ventana de contexto de 32K tokens para puntuar documentos largos sin truncamiento agresivo. La versión GGUF conserva la arquitectura y solo cambia el formato y la precisión de los pesos.

En cuanto a datos, el autor destaca que el entrenamiento es 100 % libre de MS MARCO ("Zero MS MARCO"), lo que según su planteamiento elimina cualquier duda sobre restricciones de uso comercial derivadas de ese corpus. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de decodificación; al tratarse de un reranker, la salida relevante es la puntuación de relevancia, no la generación libre.

## Capacidades

- Reranking de documentos para pipelines RAG: puntúa pares consulta-documento y reordena los candidatos recuperados por un retriever.
- Contexto largo de 32K tokens: permite puntuar pasajes extensos o varios fragmentos sin truncar.
- Multilingüe: cobertura declarada de más de 100 idiomas y evaluación específica en 11 idiomas mediante Mr.TyDi.
- Evaluación en documentos largos: rendimiento declarado del 99,17 % en LongDoc-8K.
- Compatibilidad con llama.cpp: ejecutable mediante llama-server y el ecosistema GGUF (Ollama, bindings de Python, etc.).
- Integración con stack de embeddings: pensado para combinarse con flintglass/PrismEmbed-4B-GGUF en una pila RAG local completa.
- Endpoints compatibles: la model card incluye el tag endpoints_compatible.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio; es un modelo especializado en reranking.

## Casos de uso

- Reranking en RAG sobre corpus técnicos: tras una recuperación inicial con un modelo de embeddings, PrismRerank-4B reordena los 50-100 candidatos y deja los 5-10 más relevantes para el LLM generador, mejorando la precisión de las respuestas con contexto de 32K.
- Búsqueda empresarial interna: desplegado con llama.cpp en un servidor modesto, reordena resultados de buscadores sobre documentación interna multilingüe gracias a su cobertura de más de 100 idiomas.
- Atención al cliente con base de conocimiento: el reranker filtra artículos de ayuda antes de pasarlos al modelo generativo, reduciendo respuestas basadas en fragmentos irrelevantes.
- Reranking de documentos largos: con 32K de contexto y el 99,17 % declarado en LongDoc-8K, es adecuado para contratos, informes o papers que superan los límites típicos de 512-8K tokens de los rerankers convencionales.
- Despliegue en portátil o CPU: la cuantización Q4_K_M (2,4 GB) permite ejecutar el reranking en un portátil sin GPU, útil para prototipos y demos de RAG locales.
- Pipelines de investigación multilingüe: combinado con PrismEmbed-4B-GGUF, forma una pila RAG 100 % Apache-2.0 ejecutable en local, sin dependencias de APIs externas, para equipos con requisitos estrictos de privacidad.
- Evaluación y ajuste de sistemas de recuperación: su licencia permisiva y su naturaleza libre de MS MARCO facilitan usarlo como componente de referencia en experimentos comerciales.

## Benchmarks y rendimiento

Datos declarados en la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado | Comparativa declarada |
|---|---|---|
| All-7 NDCG@10 (agregado de 7 benchmarks) | 70,42 % | +1,27 pts sobre Base 4B; +6,89 pts sobre BAAI/bge-reranker-v2-m3 |
| LongDoc-8K | 99,17 % | +5,95 pts |
| Mr.TyDi (11 idiomas) | 99,06 % | no disponible |

No se detallan en la información disponible los resultados individuales de cada uno de los siete benchmarks del agregado All-7.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 2,4 GB de pesos (unos 3-4 GB con overhead de contexto); Q8_0 unos 4,0 GB (5-6 GB con overhead); F16 unos 7,5 GB (9-10 GB con overhead).
- GPU recomendadas: cualquier GPU con 8 GB o más para Q8_0 (RTX 3060/4060, RTX 4090); A100/H100 solo necesarias para servir muchas peticiones concurrentes con contexto completo de 32K.
- GPU de consumo: sí, cabe en GPUs de consumo desde 4 GB de VRAM con Q4_K_M y desde 8 GB con Q8_0.
- CPU: Q4_K_M está pensado explícitamente para portátiles y CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de más VRAM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| PrismRerank-4B-GGUF | 4,02B | 32K | 70,42 % All-7 NDCG@10 | Apache-2.0 | GGUF |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | 6,89 pts por debajo segun el autor | Apache-2.0 | safetensors |
| flintglass/PrismRerank-4B (base) | 4,02B | 32K | 1,27 pts por debajo del GGUF segun el autor | Apache-2.0 | safetensors |

La comparativa con bge-reranker-v2-m3 proviene exclusivamente de las cifras declaradas por el autor; no se dispone de una evaluación independiente que las confirme. No se han encontrado en la información disponible otros rerankers comparables con datos verificables.

## Limitaciones y advertencias

- Modelo especializado en reranking: no está pensado para generación de texto libre, tool calling ni tareas de agente.
- Riesgo de alucinación en las puntuaciones: como todo reranker, puede asignar relevancia alta a documentos superficialmente similares pero semánticamente irrelevantes; conviene validar con conjuntos propios.
- Cifras de benchmarks autodeclaradas: los resultados de la model card no se han verificado de forma independiente.
- Cobertura lingüística: aunque se declaran más de 100 idiomas, la evaluación multilingüe documentada se limita a 11 idiomas (Mr.TyDi) y el idioma principal es el inglés.
- Contexto: aunque soporta 32K, el rendimiento puede degradarse en pasajes cercanos al límite; la model card recomienda ctx-size 8192 en el ejemplo de despliegue.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar los términos del modelo base y de los datasets de entrenamiento más allá de la afirmación "Zero MS MARCO".
- Madurez: el repositorio tiene 542 descargas y 0 likes, con fecha de creación reciente; el soporte de la comunidad es aún limitado.
- Formato GGUF: las cuantizaciones introducen una pérdida mínima de precisión frente a F16; para máxima fidelidad debe usarse el modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismRerank-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRerank-4B
- Modelo de embeddings complementario: https://huggingface.co/flintglass/PrismEmbed-4B-GGUF
