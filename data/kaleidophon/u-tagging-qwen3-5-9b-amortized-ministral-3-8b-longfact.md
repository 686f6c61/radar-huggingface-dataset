# kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-longfact

## Resumen

`kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-longfact` es un checkpoint publicado en Hugging Face por el usuario kaleidophon, con arquitectura declarada `qwen3_5_text` y pipeline `text-generation`. El nombre del repositorio sugiere un modelo derivado de Qwen3.5 de 9B, entrenado para una tarea de etiquetado ("u-tagging") y con componentes o datos asociados a Ministral 3 8B y a un conjunto llamado "longfact". Sin embargo, la model card está generada automáticamente y no contiene ninguna descripción funcional, por lo que la finalidad exacta del ajuste no está documentada.

El checkpoint ocupa 17,9 GB en el Hub y declara 8.953.803.264 parámetros en los metadatos, lo que encaja con un modelo denso de ~9B en precisión bf16/fp16. No se especifican licencia, idiomas soportados, longitud de contexto ni datos de entrenamiento. Se trata, por tanto, de un artefacto de investigación con documentación mínima, no de un modelo listo para producción sin validación previa por parte de quien lo vaya a usar.

Su relevancia es limitada y de nicho: puede interesar a quienes sigan experimentos de etiquetado amortizado o de evaluación de factualidad de contexto largo, pero la ausencia de model card impide recomendar su uso sin inspección directa de los pesos y del código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen3.5, transformer decoder-only según el tipo declarado) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El tag de arquitectura del Hub es `qwen3_5_text`, lo que apunta a un transformer decoder-only de la familia Qwen3.5 con torre únicamente de texto. El número de parámetros (8,95B) y el tamaño del repositorio (17,9 GB) son coherentes con pesos en bf16/fp16 sin cuantizar. No hay información sobre número de capas, dimensión oculta, cabezas de atención, tipo de atención (completa o lineal) ni sobre si se emplea decodificación especulativa.

Respecto al entrenamiento, la model card no aporta ningún dato: ni volumen de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El nombre del repositorio sugiere un ajuste sobre Qwen3.5-9B para una tarea de "u-tagging" con componentes "amortized" y referencias a Ministral 3 8B y "longfact", pero se trata de una inferencia a partir del identificador, no de información confirmada por el autor. Tampoco se documentan hiperparámetros, régimen de precisión ni infraestructura de cómputo.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` está presente, por lo que el checkpoint está formateado para diálogo.
- Etiquetado ("u-tagging"): el identificador del repositorio indica que el ajuste está orientado a una tarea de etiquetado, aunque no se documenta el esquema de etiquetas ni el formato de salida esperado.
- Contexto largo: el sufijo "longfact" sugiere evaluación o entrenamiento con contextos extensos, pero no se confirma la ventana efectiva.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión o audio: no disponible (el tag es `qwen3_5_text`, sin torre multimodal).

## Casos de uso

- Etiquetado automático de textos en pipelines de investigación: el modelo puede cargarse con `transformers` y usarse para generar etiquetas sobre entradas de texto, siempre que el usuario reconstruya el formato de prompt y el esquema de etiquetas a partir del código de entrenamiento del autor.
- Evaluación de factualidad en documentos largos: el sufijo "longfact" apunta a este tipo de evaluación; el modelo podría emplearse para puntuar o clasificar afirmaciones en contextos extensos, previa validación empírica.
- Experimentos de "amortized" tagging: útil como punto de partida para quienes investigan métodos de etiquetado amortizado, comparando sus salidas con las de un modelo base Qwen3.5-9B.
- Generación conversacional de texto en entornos de investigación: el checkpoint es compatible con el pipeline `text-generation`, por lo que puede integrarse en prototipos de chat con `transformers` o servidores compatibles con la API de endpoints.
- Destilación o generación de datos sintéticos etiquetados: si el ajuste funciona como se espera, podría usarse para producir conjuntos etiquetados que alimenten otros modelos.
- Reproducción de experimentos académicos: el checkpoint permite reproducir los resultados del autor si se dispone del código y los datos originales, algo habitual en repositorios de investigación con documentación mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 20 y 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB de pesos, más overhead; en 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16 sin cuantizar; RTX 3090/4090 con cuantización 8 bits o 4 bits para reducir requisitos.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), servidores compatibles con la API de endpoints del Hub, y en principio vLLM o TGI si la arquitectura `qwen3_5_text` está soportada por esas herramientas; llama.cpp/Ollama requerirían convertir los pesos a GGUF, no incluido en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-longfact | ~8,95B | no disponible | no disponible | Hugging Face (repo de investigación) |
| Qwen3.5-9B (base, si existe en el Hub) | ~9B | no disponible | no disponible | Hugging Face |
| Ministral 3 8B | ~8B | no disponible | no disponible | Hugging Face |
| Modelos de ~9B de la familia Llama o Mistral | ~8-9B | 8k-128k según versión | licencias abiertas o de comunidad | Hugging Face |

La comparación es aproximada: no hay datos de rendimiento del checkpoint evaluado ni confirmación de las especificaciones de los modelos de referencia en la información disponible. El checkpoint de kaleidophon es un ajuste de nicho, no un modelo generalista comparable directamente con los base.

## Limitaciones y advertencias

- Model card generada automáticamente sin información funcional: no se documenta el propósito, el formato de entrada/salida ni el esquema de etiquetas.
- Licencia no disponible: no puede asumirse uso comercial; hay que contactar con el autor o inspeccionar el repositorio antes de cualquier despliegue.
- Idiomas no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: el sufijo "longfact" sugiere contextos largos, pero no hay cifra confirmada.
- Riesgo de alucinación: al ser un ajuste de investigación sin evaluación publicada, no hay datos sobre fiabilidad factual.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del modelo base Qwen3.5-9B, que tampoco están documentados aquí.
- Sin benchmarks: no hay evidencia pública de rendimiento frente al modelo base ni frente a alternativas.
- Repositorio con 0 descargas y 0 likes: no hay señales de uso comunitario ni de validación externa.
- El nombre del repositorio mezcla referencias a Qwen3.5-9B, Ministral 3 8B y "longfact"; la relación exacta entre esos componentes no está documentada y no debe asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/kaleidophon/u-tagging-qwen3.5-9b-amortized-ministral-3-8b-longfact
- Paper citado en los tags (Lacoste et al., 2019, cálculo de impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
