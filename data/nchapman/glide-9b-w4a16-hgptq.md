# nchapman/GLiDE-9B-W4A16-HGPTQ

## Resumen

GLiDE-9B-W4A16-HGPTQ es una versión cuantizada a 4 bits del modelo fastino/GLiDE-9B, desarrollado por Fastino Labs y cuantizado por nchapman. Se trata de un modelo de decisión (decision model) de aproximadamente 7.900 millones de parámetros, destilado a partir de profesores de razonamiento, cuyo objetivo es emitir decisiones de clasificación y enrutamiento calibradas en un único paso forward, sin generación autorregresiva de tokens. La arquitectura declarada en los metadatos es `qwen3_5_text`, lo que lo sitúa en la familia Qwen 3.5 de texto.

La relevancia de esta variante concreta reside en la cuantización: reduce el peso en VRAM de 14,79 GiB en BF16 a 5,33 GiB en disco, un factor de 2,77×, lo que permite desplegarlo en GPUs de consumo de 8 a 12 GB. El autor afirma que se preserva la cabeza de decisión en BF16 exacto (`readout.safetensors`) mientras el backbone se cuantiza a 4 bits calibrados, manteniendo un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9996 frente al modelo base de 16 bits.

El modelo está orientado a su propio runtime, warp34, que expone endpoints sin decodificación (`/v1/decisions` y `/v1/systemone`). No es, por tanto, un modelo generativo de propósito general, sino un clasificador/enrutador de alto rendimiento pensado para integrarse en pipelines de decisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), con cabeza de decisión separada |
| Parametros totales | 7.936.684.544 (≈7,94 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con rotación Hadamard, formato compressed-tensors; cabeza de decisión en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (licencia `other`, enlazada en el repo del modelo base) |
| Formato de pesos | safetensors (compatible con transformers y compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLiDE-9B es un modelo de decisión destilado de profesores de razonamiento. En lugar de generar texto token a token, produce una decisión calibrada en un solo paso forward mediante una cabeza de lectura (readout) dedicada. La arquitectura del backbone corresponde a la familia `qwen3_5_text`, según los tags del repositorio, con aproximadamente 7,94 mil millones de parámetros.

Esta variante aplica cuantización GPTQ de 4 bits con rotación Hadamard sobre el backbone, dejando la cabeza de decisión (`readout.safetensors`) en BF16 para no degradar la calibración de las probabilidades. El resultado es un checkpoint de 5,33 GiB en disco frente a los 14,79 GiB del BF16. El autor reporta que se mantiene el 100,00% de acuerdo en la decisión top-1 y una similitud coseno de 0,9996 en los logits del readout respecto al modelo de 16 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación zero-shot: el pipeline declarado es `zero-shot-classification`, con etiquetas de decisión calibradas en un único paso forward.
- Enrutamiento y toma de decisiones: orientado a seleccionar entre opciones predefinidas (routing) con probabilidades calibradas.
- Inferencia sin decodificación: los endpoints `/v1/decisions` y `/v1/systemone` de warp34 no generan tokens, lo que reduce la latencia frente a un modelo generativo.
- Integración con tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: cabeza de decisión preservada en BF16 para calibración; compatibilidad con `compressed-tensors` y con el ecosistema transformers.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puede decidir en un solo paso forward a qué cola, departamento o agente derivar cada mensaje, aprovechando las probabilidades calibradas del readout para fijar umbrales de confianza.
- Clasificación de tickets y correos entrantes: asignación de categoría o prioridad sin generación de texto, lo que abarata el coste por petición frente a un LLM generativo.
- Moderación y filtrado previo: decisión binaria o multiclase sobre si un contenido requiere revisión humana, con umbrales ajustables a partir de la calibración.
- Guardrail en pipelines de agentes: usar `/v1/decisions` como paso de control que decide si una acción propuesta por un agente debe ejecutarse, bloquearse o escalarse.
- Clasificación de intención en asistentes de voz o chat: selección de la skill o herramienta adecuada antes de invocar un modelo generativo, reduciendo latencia y coste.
- Despliegue en hardware de borde o GPUs de consumo: al ocupar 5,33 GiB, cabe en GPUs de 8 a 12 GB, lo que permite ejecutarlo en estaciones de trabajo o servidores pequeños sin GPUs de datacenter.
- Evaluación de calidad y enrutamiento en pipelines de datos: clasificación de documentos o muestras para decidir su destino en un proceso ETL.

## Benchmarks y rendimiento

El autor reporta métricas de fidelidad de la cuantización frente al modelo base en BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 en decisiones vs. BF16 | 100,00% |
| Similitud coseno de logits del readout vs. BF16 | 0,9996 |
| Tamano en disco (W4A16) | 5,33 GiB |
| Tamano en disco (BF16) | 14,79 GiB |
| Reduccion de VRAM | 2,77× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El informe técnico del autor (TECHNICAL.md) y el repositorio warp34-quant-lab podrían contener evaluaciones adicionales, pero no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,33 GiB de pesos en W4A16, más overhead de activaciones y contexto; el autor indica que encaja cómodamente en GPUs de 8 a 12 GB.
- GPUs recomendadas: el autor apunta a GPUs de 8 a 12 GB; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: sí, cabe en GPUs de consumo de 8 a 12 GB según el autor.
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/GLiDE-9B-W4A16-HGPTQ`); compatible con transformers y compressed-tensors. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor destaca que el endpoint es de "zero-decode", lo que elimina el coste de generación token a token, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-9B-W4A16-HGPTQ (este) | ≈7,94 mil millones | no disponible | W4A16 GPTQ + Hadamard | fastino-community | Hugging Face, runtime warp34 |
| fastino/GLiDE-9B (base) | ≈7,94 mil millones | no disponible | BF16 | fastino-community | Hugging Face |
| Otras variantes de la colección Decision Models (W4A16-HGPTQ) | no disponible | no disponible | W4A16 GPTQ | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de modelos de decisión. Los datos de rendimiento comparativo entre esta variante y el modelo base se limitan a las métricas de fidelidad de cuantización indicadas arriba.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones de clasificación y enrutamiento, no para generación de texto libre; usarlo como LLM generativo no es su propósito declarado.
- No se dispone de información sobre sesgos conocidos, composición del dataset de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las decisiones calibradas pueden ser erróneas fuera de la distribución de entrenamiento; la calibración reportada es frente al modelo base, no frente a la verdad de referencia.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia `fastino-community` (categoría `other`): es necesario revisar el texto de la licencia en el repositorio del modelo base antes de cualquier uso comercial; no se confirma que permita uso comercial sin restricciones.
- Dependencia del runtime warp34 para los endpoints `/v1/decisions` y `/v1/systemone`; el soporte en otros servidores de inferencia no está confirmado.
- El repositorio tiene un volumen de descargas bajo (136) y ningún like en el momento de la consulta, lo que sugiere una adopción limitada y poca validación externa.
- La cuantización W4A16 puede degradar el rendimiento en tareas distintas de la decisión top-1; las métricas reportadas cubren solo el acuerdo de decisión y la similitud de logits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/GLiDE-9B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Licencia del modelo base: https://huggingface.co/fastino/GLiDE-9B/blob/main/LICENSE
- Runtime warp34: https://github.com/nchapman/warp34
- Repositorio de cuantización warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Colección Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe técnico: TECHNICAL.md (referenciado en la model card, sin URL directa en la información disponible)
