# LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218

## Resumen

Llama-2-7B-GRASPrune-20pct-aligned-20261218 es un checkpoint derivado de Llama 2 7B de Meta al que se ha aplicado una poda estructurada del 20 % mediante el metodo GRASPrune, en su variante "original baseline" con un objetivo de poda del 20 %. El autor del repositorio es LiamCarter y el modelo base es `meta-llama/Llama-2-7b-hf`. El resultado es un modelo de 5.376.851.968 parametros (una reduccion del 20,2060 % respecto al original), lo que lo situa en la categoria de modelos de ~5,4 B orientados a inferencia con menor huella de memoria.

La relevancia de este checkpoint es metodologica: documenta un experimento reproducible de poda estructurada por capas sobre Llama 2, con metadatos de procedencia (dimensiones de atencion y anchuras de FFN en `meta.json`), sumas de comprobacion SHA256 y marcas temporales de generacion de pesos y de evaluacion de sentido comun (CS5). No es un modelo afinado para una tarea concreta, sino una linea base podada para comparar tecnicas de compresion.

El repositorio ocupa 10,8 GB y se distribuye como checkpoint estructurado por capas en formato safetensors, con licencia Llama 2. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con poda estructurada por capas (dimensiones de atencion y anchuras de FFN reducidas) |
| Parametros totales | 5.376.851.968 (reduccion del 20,2060 % respecto a Llama 2 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 2 7B usa 4096 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Llama 2 (llama2) |
| Formato de pesos | Safetensors (`pruned_state_dict.safetensors`), checkpoint estructurado por capas con reconstruccion via `meta.json` |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B, un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU en el bloque FFN. Sobre esa arquitectura se aplica GRASPrune, un metodo de poda estructurada que elimina canales o dimensiones completas de forma consistente entre capas, de modo que la reduccion del 20,2060 % en parametros se traduce en anchuras de FFN y dimensiones de atencion menores por capa en lugar de en una mascara dispersa.

El checkpoint no se carga como un `AutoModel` estandar: segun la model card, hay que usar el tokenizador del modelo base y reconstruir cada capa con las dimensiones de atencion y las anchuras de FFN indicadas en `meta.json` antes de cargar `pruned_state_dict.safetensors`. El autor indica que el loader `rebuild_from_meta` de GRASPrune soporta este layout. El ajuste nativo empleado es `keep_ratio=0.79`. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; los pesos se guardaron el 2026-12-16 y la evaluacion CS5 se guardo el 2026-12-17 (hora de Pekin, UTC+08:00).

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje, heredadas del modelo base Llama 2 7B.
- Razonamiento y conocimiento general de dominio abierto, en la medida en que sobrevivan a la poda del 20 %.
- Generacion de codigo y matematicas basicas, capacidades presentes en Llama 2 7B y potencialmente degradadas por la poda.
- Capacidades multilingues: no disponibles en la informacion proporcionada (Llama 2 se entrena principalmente en ingles).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no aplica ni esta documentado.
- Vision, audio u otras modalidades: no soportadas; es un modelo exclusivamente de texto.
- Evaluacion de sentido comun CS5: el autor reporta que guardo resultados CS5, pero no publica las cifras en la informacion disponible.

## Casos de uso

- Investigacion en compresion de modelos: sirve como linea base podada para comparar GRASPrune frente a otras tecnicas de poda estructurada (magnitud, Wanda, SparseGPT) sobre el mismo modelo base y el mismo objetivo del 20 %.
- Despliegue con restricciones de memoria: al reducir los parametros a 5,4 B, permite ejecutar inferencia en GPUs consumer de 16-24 GB con cuantizacion de 4 bits, donde Llama 2 7B completo queda mas justo.
- Evaluacion de degradacion por poda: util para medir cuanto cae el rendimiento en tareas de sentido comun, razonamiento o codigo tras eliminar el 20 % de parametros, comparando contra el checkpoint original.
- Generacion de texto en entornos de bajo presupuesto: para prototipos de chatbots o resumen de documentos donde el coste por token y la huella de memoria importan mas que la calidad maxima.
- Fine-tuning posterior a la poda: el checkpoint puede servir de punto de partida para recuperar calidad mediante ajuste supervisado o destilacion sobre el modelo original.
- Reproducibilidad de experimentos: los metadatos de procedencia (`provenance.json`), las sumas SHA256 y las marcas temporales permiten auditar exactamente que pesos se evaluaron y cuando.
- Banco de pruebas para loaders personalizados: el layout de checkpoint por capas con reconstruccion desde `meta.json` es un caso practico para validar implementaciones de carga no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion CS5, pero no incluye las cifras ni la comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 10,8 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, 14-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5,4-6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,7-3,5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servidores; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) en FP16, y RTX 4080/4070 Ti (16 GB) o inferiores con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB en FP16 y en tarjetas de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: al no ser un checkpoint estandar, no se puede cargar directamente con vLLM, TGI, llama.cpp u Ollama sin reconstruir primero las capas con `meta.json` y volver a exportar a un formato estandar (por ejemplo, safetensors con arquitectura compatible o GGUF). El autor indica que el loader `rebuild_from_meta` de GRASPrune soporta el layout.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7B-GRASPrune-20pct-aligned-20261218 | 5,38 B | No disponible (base: 4096) | No disponible | Llama 2 | Hugging Face, formato no estandar |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4096 | Benchmark publicado por Meta | Llama 2 | Hugging Face, formato estandar |
| Llama-2-7B podado por magnitud (20 %) | ~5,4 B | 4096 | No disponible | Llama 2 | Depende del autor |
| Mistral-7B-v0.1 | 7,24 B | 8192 | Benchmark publicado | Apache 2.0 | Hugging Face, formato estandar |

La comparativa se limita al modelo base y a alternativas de tamano cercano; no hay cifras publicadas de este checkpoint que permitan comparar calidad frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 7B, entrenado principalmente con datos en ingles; la poda puede amplificarlos al eliminar capacidades de forma no uniforme.
- Riesgo de alucinacion: igual o mayor que el del modelo base, ya que la poda reduce capacidad de modelado sin un ajuste posterior que la compense.
- Limitaciones de contexto o idioma: la informacion disponible no especifica la longitud de contexto tras la poda; el modelo base usa 4096 tokens y esta orientado al ingles.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso comercial, politica de uso aceptable y requisitos de atribucion; revisar `LICENSE.txt`, `Notice` y `USE_POLICY.md` del repositorio antes de cualquier despliegue.
- Caveat de produccion: el checkpoint no es directamente cargable con `AutoModel`; requiere reconstruir capas desde `meta.json` con el loader de GRASPrune y volver a exportar. No se han publicado benchmarks que confirmen la calidad tras la poda.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un experimento de investigacion, no de un modelo validado en produccion.
- El nombre incluye la etiqueta "aligned" y una fecha de 2026, pero la model card no documenta ningun proceso de alineacion ni de ajuste adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos de procedencia: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218/blob/main/provenance.json
- Sumas de comprobacion: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218/blob/main/LICENSE.txt
- Politica de uso aceptable: https://huggingface.co/LiamCarter/Llama-2-7B-GRASPrune-20pct-aligned-20261218/blob/main/USE_POLICY.md
- Paper o repositorio de GRASPrune: no disponible en la informacion proporcionada
