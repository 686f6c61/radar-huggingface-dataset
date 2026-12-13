# haiping/Qwen3-Reranker-0.6B-WorkOrder

## Resumen

Qwen3-Reranker-0.6B-WorkOrder es un ajuste fino del reranker Qwen3-Reranker-0.6B de Alibaba Qwen, publicado por el usuario haiping. El modelo resuelve un problema muy concreto: emparejar una nueva solicitud de reparacion domestica con ordenes de trabajo historicas. Para ello distingue tres tipos de relacion entre la consulta y el documento: recuperacion (mismo elemento y mismo tipo de averia), exclusion (una averia con una causa descartada) y razonamiento (una condicion que relaciona dos elementos del registro).

Tecnicamente es un transformer de 595.776.512 parametros (aproximadamente 0,6B) con arquitectura heredada del reranker Qwen3, licencia Apache-2.0 y pesos en safetensors BF16. Se distribuye tambien una version cuantizada en FP8 para el motor de inferencia velox. El modelo cubre un dominio amplio de instalaciones del hogar: sanitarios, griferia, climatizacion, calderas, conductos, termos, piscinas, puertas, ventanas, garajes, tejados, canalones, armarios, electrodomesticos, control de plagas y limpieza.

Su relevancia radica en que demuestra como un ajuste fino pequeno y con datos sinteticos puede mejorar de forma notable una tarea de ranking especializada sin sacrificar demasiado rendimiento general, y en que documenta con transparencia el metodo de interpolacion de pesos y la evaluacion sobre conjuntos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3-Reranker-0.6B), ajuste fino con LoRA fusionado |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors) y FP8 para velox (filas FP8, proyecciones down del MLP en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Hugging Face) y `.vi` para velox |

## Arquitectura y entrenamiento

El modelo parte del reranker Qwen3-Reranker-0.6B, un transformer decoder denso de aproximadamente 0,6B parametros. El ajuste fino se realizo con LoRA (r = 16, alpha = 32) sobre las proyecciones q, k, v, o, gate, up y down, manteniendo congelados los pesos base. Se uso una tasa de aprendizaje de 2e-4, tamano de lote 32 y 1,2 epocas sobre 99.337 pares. El adaptador se fusiono en los pesos finales y despues se aplico una interpolacion: los pesos publicados son `base + 0.5 * (fine-tuned - base)`, lo que conserva la mayor parte de la ganancia en el dominio y reduce la perdida de capacidad de recuperacion general respecto al ajuste completo.

Los datos de entrenamiento son exclusivamente sinteticos: ordenes de trabajo y formulaciones de solicitudes generadas a partir de una taxonomia de 52 elementos y 249 tuplas (elemento, averia, causa), incluyendo ordenes con sintomas cruzados en las que el problema reportado difiere del hallado por el tecnico. Las etiquetas de retrieve, exclude y reason provienen de reglas sobre la taxonomia, complementadas con filas de destilacion que preservan las puntuaciones del modelo base en pares sin etiquetar. No se usaron datos de clientes y se eliminaron las solicitudes casi duplicadas de las descripciones de evaluacion (Jaccard de palabras mayor o igual a 0,6). El prompt y la puntuacion son los del modelo base: score = P("yes") a partir de los logits `[no, yes]` del ultimo token, con un umbral de 0,3 en la evaluacion.

## Capacidades

- Ranking de pares consulta-documento para la tarea de emparejamiento de solicitudes de reparacion con ordenes de trabajo historicas.
- Distincion entre relaciones de recuperacion, exclusion y razonamiento dentro del dominio de reparacion del hogar.
- Puntuacion calibrada mediante la probabilidad del token "yes" frente a "no", compatible con el formato del modelo base.
- Ajuste fino sobre dominios de sanitarios, griferia, HVAC, calderas, conductos, termos, piscinas, puertas, ventanas, puertas de garaje, tejados, canalones, interior y exterior, armarios, electrodomesticos, control de plagas y limpieza.
- Cobertura de ordenes de inspeccion, reparacion, mantenimiento y sustitucion.
- Inferencia tanto en transformers (BF16) como en el motor velox (FP8).
- No dispone de capacidades de generacion de texto libre, tool calling, agentes, vision ni audio: es un modelo de ranking.

## Casos de uso

- Triaje de solicitudes de mantenimiento: dado un aviso nuevo de un inquilino o propietario, el modelo puntua las ordenes historicas mas parecidas para sugerir al gestor el caso de referencia antes de asignar tecnico. La ventana de contexto no esta documentada, pero el formato consulta-documento es corto por diseno.
- Deteccion de causas descartadas: cuando una solicitud indica explicitamente una exclusion ("fuga en el bano, no del inodoro"), el modelo aprende a descartar ordenes que apuntan a la causa excluida, lo que reduce falsos positivos en la recuperacion.
- Razonamiento sobre relaciones entre estancias: para avisos del tipo "problema en una habitacion causado por un elemento de otra", el modelo puntua ordenes que reflejan esa relacion causal, util en diagnostico asistido.
- Busqueda semantica sobre historicos de obra: integrado como etapa de reranking sobre los resultados de un retriever de primer nivel, mejora la precision del top-k en un corpus de cientos de ordenes.
- Enrutado a presupuestos y plantillas: al identificar la orden historica mas parecida, el sistema puede reutilizar plantillas de presupuesto, materiales y tiempos de la orden de referencia.
- Clasificacion de ordenes de inspeccion frente a reparacion: el modelo ayuda a distinguir si un aviso requiere inspeccion previa o reparacion directa segun los casos historicos con los que se empareja.
- Despliegue ligero en produccion: con 0,6B parametros y version FP8 para velox, puede ejecutarse en infraestructura modesta como etapa de ranking dentro de un pipeline de gestion de incidencias.

## Benchmarks y rendimiento

Evaluacion del reranker aislado, PyTorch BF16, exactitud con umbral 0,3 sobre el conjunto retenido (40 descripciones, 492 pares):

| Modelo | retrieve | exclude | reason |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0,81 | 0,52 | 0,81 |
| este modelo | 0,84 | 0,92 | 0,83 |

Ruta de texto completa (este reranker mas un modelo de chat de 27B que juzga los mejores candidatos para retrieve en modo veto y para reason; las exclusiones usan solo el reranker):

| | retenido | dev |
|---|---|---|
| reranker base en la misma ruta | 0,789 | 0,879 |
| este modelo | 0,892 | 0,912 |

Recuperacion en dominio general, nDCG@10 sobre 50 consultas, rerankeando pools juzgados por humanos:

| | SciFact | NFCorpus | DuRetrieval |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0,733 | 0,329 | 0,945 |
| este modelo | 0,713 | 0,329 | 0,924 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,2 GB solo para pesos; con overhead de activaciones y tokenizer, alrededor de 2-3 GB para lotes pequenos.
- VRAM estimada en FP8: aproximadamente 0,6 GB para pesos, con margen adicional para el motor velox.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en lotes pequenos; A100, H100, L40S o RTX 4090 sobran para esta carga y permiten lotes grandes.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers (formato Hugging Face), motor velox con el fichero `.vi` (importacion mediante `velox import-qwen3-reranker`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-WorkOrder | 595.776.512 | no disponible | retrieve 0,84 / exclude 0,92 / reason 0,83 (retenido) | Apache-2.0 | Hugging Face |
| Qwen3-Reranker-0.6B (base) | aproximadamente 0,6B | no disponible | retrieve 0,81 / exclude 0,52 / reason 0,81 (retenido) | Apache-2.0 | Hugging Face |
| Rerankers genericos de la familia Qwen3 | no disponible | no disponible | no disponible en esta informacion | no disponible | no disponible |

La comparativa directa mas solida es contra su modelo base, del que mejora sobre todo en exclusion (0,52 a 0,92) y mantiene un rendimiento cercano en recuperacion general (SciFact 0,733 a 0,713, DuRetrieval 0,945 a 0,924, NFCorpus sin cambios en 0,329).

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos, por lo que la formulacion real de las solicitudes puede diferir de la distribucion de entrenamiento.
- El conjunto retenido de razonamiento es muy pequeno: 12 descripciones con 35 positivos, lo que limita la fiabilidad estadistica de esa metrica.
- El emparejamiento por causa raiz compartida con sintomas distintos sigue siendo el caso mas debil para un reranker de 0,6B; por eso la ruta de produccion descrita recurre a un modelo mayor para juzgar esas solicitudes.
- La interpolacion de pesos reduce la ganancia maxima en el dominio a cambio de preservar mejor la recuperacion general; no es el ajuste completo.
- No se documentan sesgos especificos, pero al ser un modelo de ranking entrenado con una taxonomia cerrada, puede degradarse ante elementos o averias fuera de las 52 categorias cubiertas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en el ranking cuando la consulta es ambigua.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- No se especifican idiomas soportados; el entrenamiento parece orientado al ingles segun los ejemplos de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/Qwen3-Reranker-0.6B-WorkOrder
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
