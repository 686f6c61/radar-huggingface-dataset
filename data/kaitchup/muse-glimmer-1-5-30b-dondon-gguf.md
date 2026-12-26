# kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF

## Resumen
Muse-Glimmer-1.5-30B-dondon-GGUF es una cuantización GGUF de precisión mixta del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kaitchup (dondon) el 23 de diciembre de 2026. El modelo base es un transformer de 27.854.794.240 parámetros (unos 30B nominales) con 52 bloques transformer, y esta cuantización lo empaqueta en un único fichero de 16,0 GB con un presupuesto de VRAM de 13,3 GB en el nivel de cuantización Q3_K_S.

El objetivo del proyecto es ofrecer una cuantización que preserve las capas sensibles (atención y embeddings) en mayor precisión mientras usa precisión mixta IQ4_XS/IQ3_S/Q4_K/Q5_K/Q6_K en el resto de bloques, permitiendo ejecutar un modelo de 30B en GPU de consumo. Se ejecuta con llama.cpp y kaiLLM, y el embedding de tokens en BF16 (2,69 GB) permanece fijado en RAM del sistema en lugar de ocupar VRAM.

Es relevante ahora porque demuestra que la cuantización heterogénea con PTQ asistido por Hessiano puede acercarse a la fidelidad del modelo original en BF16 a un coste de memoria que cabe en tarjetas consumer, manteniendo la precisión cuantitativa verificada mediante métricas de retención (KL@10, EAR@10) y evaluaciones de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 bloques (precisión mixta cuantizada en GGUF) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | Q3_K_S (precisión mixta interna: IQ4_XS, IQ3_S, Q4_K, Q5_K, Q6_K); atención y embeddings en precisión alta |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único fichero; embedding BF16 en RAM del sistema) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un transformer de 52 bloques con alrededor de 27,85 mil millones de parámetros y una ventana de contexto nativa de 262.144 tokens. Sobre esa arquitectura, kaitchup aplica cuantización post-entrenamiento (PTQ) con precisión mixta progresiva y conciencia de Hessiano, asignando niveles IQ4_XS, IQ3_S, Q4_K, Q5_K y Q6_K a los bloques centrales mientras mantiene atención y embeddings en mayor precisión para minimizar la degradación de fidelidad.

El entrenamiento original del modelo base no se detalla en la información disponible; no se indica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización en sí no es un proceso de entrenamiento adicional, sino una conversión PTQ que preserva la funcionalidad del modelo base, incluyendo soporte de decodificación especulativa DFlash-2 mediante el modelo auxiliar meta-models/Muse-Glimmer-1.5-30B-assistant en kaiLLM.

## Capacidades
- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento avanzado, incluyendo evaluación de tipo GPQA Diamond con esfuerzo de razonamiento «high».
- Generación de código de larga extensión, incluido código 3D (referenciado en evaluación como voxel-dev).
- Soporte de tool calling / function calling (parser muse_glimmer en kaiLLM).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento y modo de esfuerzo configurable.
- Decodificación especulativa opcional (DFlash-2) con el modelo assistant de meta-models.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso
- Atención al cliente automatizada: las conversaciones multi-turno de larga duración caben en los 262k tokens de contexto, manteniendo coherencia sin recortes agresivos, y el coste de memoria (13,3 GB de pesos) permite desplegar en una sola GPU consumer.
- Generación de código en producción: el soporte de tool calling y parser muse_glimmer permite integrarlo en pipelines de CI/CD o agentes de refactorización con llamadas a herramientas externas y razonamiento de varios pasos.
- Razonamiento científico asistido: la evaluación GPQA Diamond (91,4%, a −0,1 ± 1,5 puntos del BF16) lo hace apto para preguntas técnicas y de ciencias en un entorno local sin depender del BF16 para el nivel de calidad esperado.
- Asistentes de programación sobre repositorios grandes: con 262k de contexto puede ingerir múltiples ficheros y archivos de proyecto para tareas de revisión, búsqueda semántica y explicación de código.
- Generación de contenido 3D/voxel asistida: el modelo se ha evaluado en la tarea voxel-dev con EAR@10 de 96,88%, por lo que puede usarse en flujos de prototipado de geometría y objetos voxelizados.
- Despliegue local privado/offline: la combinación de 16 GB de repo, embedding en RAM y cuantización Q3_K_S permite ejecutar un modelo de 30B en estaciones de trabajo con GPU de consumo, cumpliendo requisitos de privacidad sin nube.
- Fine-tuning y experimentación académica: la licencia Apache-2.0 y los pesos en GGUF abren la puerta a estudios de cuantización, comparativas de fidelidad y verificación de propiedades de modelos abiertos de gran tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos cuantitativos publicados en la model card son métricas de fidelidad frente al modelo oficial en BF16:

| Checkpoint | VRAM (GB) | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| **dondon Q3_K_S** | **13,3** | **0,1235** | **92,14%** | **94,53%** | **96,88%** | **91,4%** |
| chimachima IQ2_M | 11,5 | 0,1407 | 91,41% | 93,91% | 96,16% | 88,9% |
| unsloth UD-IQ2_XXS | 10,1 | 0,2925 | 85,76% | 90,26% | 94,16% | 88,4% |
| ISTA-DASLab GSQ-RCO IQ3_S | 10,7 | 0,2692 | 86,93% | 90,96% | 94,43% | 87,9% |
| unsloth UD-IQ2_M | 11,5 | 0,2432 | 87,89% | 92,06% | 95,41% | 88,9% |
| unsloth UD-Q3_K_XL | 13,3 | 0,1818 | 90,24% | 93,30% | 96,60% | 90,9% |
| ggml-org Q4_K_M | 17,8 | 0,1465 | 90,79% | 94,17% | 97,07% | 88,9% |
| unsloth UD-Q5_K_XL | 20,3 | 0,0467 | 95,87% | 97,03% | 98,75% | 89,4% |
| ggml-org Q8_0 | 28,2 | 0,0339 | 96,99% | 97,86% | 99,27% | 90,9% |
| Muse-Glimmer-1.5-30B (OFICIAL BF16) | — | — | — | — | — | 91,5% |

En GPQA Diamond (198 preguntas, effort=high, contexto 262k), la diferencia emparejada frente al BF16 oficial para dondon Q3_K_S es de −0,1 ± 1,5 puntos, lo que indica que la pérdida inducida por la cuantización está dentro del error de medición.

## Requisitos de hardware
- VRAM estimada para inferencia: 13,3 GB de pesos en la versión Q3_K_S; el embedding de tokens BF16 (2,69 GB) se fija en RAM del sistema, por lo que se recomienda un sistema con al menos 16 GB de RAM adicional.
- GPU recomendadas: cualquier GPU con ≥13,3 GB de VRAM dedicada; modelos de referencia en la comparativa oscilan entre 10,1 GB y 28,2 GB según cuantización (por ejemplo, Q4_K_M de 17,8 GB o Q8_0 de 28,2 GB).
- Cabe en GPU consumer: sí, con Q3_K_S (13,3 GB), por ejemplo tarjetas de 16 GB o superiores; no típicamente en tarjetas de 8 GB o 12 GB.
- Opciones de despliegue: llama.cpp (llama-server con `-ot token_embd.weight=CPU`) y kaiLLM (servidor compatible con OpenAI incluyendo DFlash-2). No se menciona soporte para vLLM, TGI, Ollama.
- Latencia y throughput: no disponibles. La model card incluye comandos de arranque con `--temp 1.0 --top-p 0.95 --top-k 64`, pero sin cifras de rendimiento.

## Comparativa con modelos similares
No se dispone de una comparativa con modelos de familia equivalente fuera de los propios GGUFs del mismo modelo base. Los competidores directamente comparables son cuantizaciones GGUF del mismo Muse-Glimmer-1.5-30B:

| Modelo / cuantización | Parámetros | Contexto | VRAM (GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dondon Q3_K_S (este) | ~27,85B | 262k | 13,3 | Apache-2.0 | Hugging Face (kaitchup) |
| chimachima IQ2_M | ~27,85B | 262k | 11,5 | Apache-2.0 (según base) | Hugging Face (kaitchup) |
| unsloth UD-Q3_K_XL | ~27,85B | 262k | 13,3 | Apache-2.0 (según base) | Hugging Face (unsloth) |
| ggml-org Q4_K_M | ~27,85B | 262k | 17,8 | Apache-2.0 (según base) | Hugging Face (ggml-org) |

La ventaja clave de dondon Q3_K_S sobre alternativas con presupuesto de VRAM similar (UD-Q3_K_XL, 13,3 GB) es una mejor fidelidad: KL@10 0,1235 frente a 0,1818, y EAR@10 92,14% frente a 90,24% en `hc2`, junto con 91,4% frente a 90,9% en GPQA Diamond.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos del modelo base.
- Riesgo de alucinación: el modelo es de 30B y el autor recomienda probarlo antes de confiar en las métricas; conviene validar en dominios críticos.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens, pero la cuantización no amplía ni reduce este límite; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial, siempre que se cumplan las obligaciones de atribución y avisos de la licencia del modelo base.
- Caveat de precisión: una parte importante de la calidad proviene de la atención/embeddings en alta precisión; los bloques centrales están en Q3–Q6, por lo que la degradación puede variar según la tarea, y el embedding requiere RAM del sistema que no se contabiliza en el presupuesto de VRAM.
- Requisitos de arranque: en llama.cpp es importante pasar `-ot token_embd.weight=CPU` para mantener el embedding en RAM y no exceder la VRAM; los comandos de la model card son la referencia.
- No se documenta soporte fuera de llama.cpp y kaiLLM, ni rendimiento de vLLM/TGI/Ollama; la cuantización es un único fichero Q3_K_S, sin variantes Q4/Q5/Q8 de este autor.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-dondon-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo assistant para DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Cuantización kaiPTQ (chimachima): https://huggingface.co/kaitchup/Muse-Glimmer-1.5-30B-chimachima-kaiPTQ
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- GGUF de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Repositorio SLQ (métrica EAR): https://github.com/IST-DASLab/SLQ
- Paper SLQ (arXiv:2605.02404): https://arxiv.org/abs/2605.02404
- Paper adicional referenciado (arXiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper adicional referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
