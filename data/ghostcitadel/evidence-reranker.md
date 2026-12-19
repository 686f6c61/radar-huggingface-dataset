# ghostcitadel/evidence-reranker

## Resumen

EvidenceRank es un cross-encoder multilingue (ingles y sueco) para reranking de pasajes en tareas de recuperacion de evidencia, desarrollado por Ghost Citadel. Se construye como un adaptador LoRA sobre el modelo base BAAI/bge-reranker-v2-m3, congelado en la revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`, y anade una cabeza de scoring entrenada para el pipeline `text-ranking` de sentence-transformers.

El modelo resuelve el problema de ordenar pasajes candidatos ya recuperados (por ejemplo, mediante RRF sobre un pool de 50 documentos) segun su relevancia para una consulta de investigacion. Su relevancia actual es mas metodologica que de rendimiento: la model card documenta de forma transparente un resultado negativo, en el que el adaptador no mejora el endpoint primario de cobertura@5 frente al BGE congelado (0,8444 frente a 0,8750), lo que lo convierte en un caso interesante de evaluacion reproducible y de estudio diagnostico de adaptacion LoRA.

El repositorio ocupa 0,1 GB y contiene el adaptador y la cabeza de scoring, no los pesos completos fusionados. La carga nativa requiere PEFT y el modelo base exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer con adaptador LoRA sobre BAAI/bge-reranker-v2-m3 |
| Parametros totales | No disponible (el adaptador tiene 2.230.273 parametros entrenables, incluida la cabeza de scoring) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_length configurado en inferencia y entrenamiento) |
| Tipos de cuantizacion | No disponible (la model card solo documenta FP32 en CPU y FP16 en GPU durante entrenamiento) |
| Idiomas soportados | Ingles (en) y sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT + cabeza de scoring); requiere cargar el base BAAI/bge-reranker-v2-m3 por separado |

## Arquitectura y entrenamiento

EvidenceRank es un cross-encoder basado en BAAI/bge-reranker-v2-m3 al que se le aplica un adaptador LoRA de rango 8, alpha 16 y dropout 0,05 sobre las proyecciones query, key y value, con el modulo `classifier` incluido en `modules_to_save`. El adaptador y la cabeza de scoring suman 2.230.273 parametros entrenables. La longitud maxima es de 384 tokens, con batch de dispositivo 1 y acumulacion de gradientes de 16.

El entrenamiento uso 480 grupos sinteticos independientes (mas 96 de desarrollo), cada uno con un pasaje relevante y cuatro candidatos dificiles, con grupos de entidad, incidente, ascendencia, linaje, traduccion y parafrasis disjuntos. Se optimizo con `CrossEncoderTrainer` de sentence-transformers y la funcion de perdida listwise `LambdaLoss` (`NDCGLoss2PPScheme`), durante 3 epocas (90 pasos) con LR 1e-4, semilla 20261219, en una NVIDIA T4 con FP16. El tiempo de entrenamiento fue de 177,64 s con unos 7.060 MiB de pico de memoria GPU. Los pasos 30, 60 y 90 empataron en cobertura@5 y nDCG@10 de desarrollo (ambos 1,0), y la regla de desempate selecciono el paso 30. La perdida media de entrenamiento fue 0,04280.

## Capacidades

- Reranking de pasajes candidatos para una consulta dada, devolviendo una puntuacion escalar de relevancia por par (query, pasaje).
- Recuperacion de evidencia en ingles y sueco, con soporte para grupos de parafrasis y traduccion.
- Integracion con el pipeline `text-ranking` de sentence-transformers mediante `CrossEncoder`.
- Carga nativa con PEFT (`PeftModel.from_pretrained`) sobre el modelo base congelado.
- Inferencia en CPU en FP32 documentada con un ejemplo ejecutable (`cpu_inference.py`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Reranking en pipelines RAG de investigacion: tras una recuperacion inicial con RRF sobre un pool de documentos, el modelo reordena los candidatos y asigna una puntuacion de relevancia por pasaje. Es adecuado porque opera sobre pares (consulta, pasaje) con ventana de 384 tokens, suficiente para fragmentos de evidencia.
- Busqueda documental en sueco: el adaptador cubre explicitamente el sueco y se ha evaluado en ese idioma (nDCG@10 de 0,4149 frente a 0,4144 del base congelado), por lo que sirve para ordenar resultados en corpus suecos.
- Soporte a investigaciones internas con documentos acotados por caso: la model card lo restringe a pasajes ya autorizados por rol, acotados al caso y vigentes en el tiempo, un escenario tipico de sistemas de cumplimiento o auditoria.
- Evaluacion reproducible de adaptadores LoRA: el repositorio incluye scripts de entrenamiento, seleccion, trazas y resultados por caso, lo que permite reproducir el experimento y comparar contra el base congelado.
- Prototipado en CPU: gracias al ejemplo de inferencia en CPU en FP32, puede desplegarse en entornos sin GPU para validar el pipeline antes de escalar.
- Analisis de metricas de ranking en investigacion: util para estudiar el efecto de LoRA sobre metricas secundarias (nDCG@10, MRR) frente a metricas primarias (cobertura@5) en tareas de recuperacion de evidencia.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un reto de 48 casos no vistos, con pools RRF de 50 documentos autorizados y recall@50 de 0,875 en ambos idiomas. El endpoint primario (cobertura@5 media por familia de fuentes independientes) fue 0,8750 para el BGE congelado frente a 0,8444 para EvidenceRank, con delta emparejado de -0,0306 (intervalo bootstrap por familias del 95%: -0,0639 a 0,0000; 0 familias positivas y 3 negativas).

| Metodo | Idioma | Coverage@5 | nDCG@10 | Recall@5 | MRR |
|---|---|---:|---:|---:|---:|
| Frozen BGE | Ingles | 0,8929 | 0,3289 | 0,3333 | 0,3142 |
| EvidenceRank | Ingles | 0,8452 | 0,3721 | 0,3333 | 0,4288 |
| Frozen BGE | Sueco | 0,8810 | 0,4144 | 0,3594 | 0,5990 |
| EvidenceRank | Sueco | 0,8690 | 0,4149 | 0,3438 | 0,5698 |

El recall de contradicciones fue cero para todos los metodos comparados. Las citas invalidas y los errores de version fueron cero; 12 casos sin fuente requerida se reportan por separado como abstencion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento en forma real alcanzo unos 7.060 MiB de pico en una T4 con FP16. Al ser un adaptador LoRA sobre un reranker base, la inferencia es ligera y cabe en GPU consumer.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento); cualquier GPU consumer con suficiente VRAM para el base bge-reranker-v2-m3 en FP16 es suficiente.
- Cabe en GPU consumer: si, y tambien en CPU en FP32 segun el ejemplo oficial.
- Opciones de despliegue: sentence-transformers con `CrossEncoder` y PEFT para carga nativa; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato de tiempo es el entrenamiento (177,64 s, 90 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (coverage@5, ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvidenceRank (este) | Adaptador LoRA de 2.230.273 parametros entrenables sobre base | 384 tokens | 0,8452 | Apache 2.0 | Hugging Face (adaptador + cabeza) |
| BAAI/bge-reranker-v2-m3 (base congelado) | No disponible | No disponible | 0,8929 | Apache 2.0 | Hugging Face (pesos completos) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa relevante es contra su propio modelo base: EvidenceRank mejora nDCG@10 (0,3721 frente a 0,3289) y MRR (0,4288 frente a 0,3142) en ingles, pero empeora cobertura@5 y no mejora en sueco. No se dispone de datos de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora el endpoint primario frente al base congelado; el resultado es un estudio diagnostico pequeno (48 casos) y no evidencia de rendimiento poblacional.
- El recall de contradicciones fue cero en todos los metodos comparados.
- Solo debe usarse para ordenar pasajes ya acotados al caso, autorizados por rol y vigentes en el tiempo; la relevancia de evidencia no equivale a acuerdo, frescura, independencia ni prueba.
- Las copias deben colapsarse por procedencia fuera del pipeline.
- Ventana de contexto limitada a 384 tokens, lo que restringe el tamano de los pasajes.
- Solo ingles y sueco; no hay soporte documentado para otros idiomas.
- El repositorio contiene un adaptador y una cabeza de scoring, no pesos completos fusionados; la carga requiere PEFT y la revision exacta del base.
- Los datos de entrenamiento son sinteticos y ficticios, lo que limita la generalizacion a dominios reales.
- No hay datos de cuantizacion, latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/evidence-reranker
- Dataset asociado (protocolo, codigo, trazas y resultados por caso): https://huggingface.co/datasets/ghostcitadel/the-missing-evidence
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Revision del base: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- Revision del adaptador seleccionado: https://huggingface.co/ghostcitadel/evidence-reranker/tree/ae60a960412899324f7d1b208f1a112711554540
- Repositorio del autor: https://huggingface.co/ghostcitadel
