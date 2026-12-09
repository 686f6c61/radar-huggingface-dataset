# lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS

## Resumen

Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS es un ajuste fino (fine-tune) del modelo Llama 3.2 1B Instruct de Meta, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generacion de texto de tipo decoder-only transformer con 1.235.814.400 parametros, derivado directamente de `unsloth/Llama-3.2-1B-Instruct` y entrenado con las librerias Unsloth y TRL de Hugging Face, segun indica la model card. El nombre del repositorio sugiere un ajuste orientado a un estilo o tarea concreta (posiblemente narrativa o roleplay), aunque la model card no documenta el dataset ni el objetivo del entrenamiento.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 1B Instruct, lo que implica una ventana de contexto de 128.000 tokens (segun la especificacion oficial de la familia Llama 3.2) y soporte nativo para ingles, con capacidades multilingues limitadas en el modelo base. La licencia declarada es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, aunque conviene verificar que la licencia del modelo base (Llama 3.2 Community License) no imponga condiciones adicionales sobre el derivado.

La relevancia de este modelo es limitada en terminos de adopcion: cuenta con 0 descargas y 0 likes en el momento de la consulta, y la model card es minima (unicamente indica el modelo base, la licencia y que se entreno con Unsloth). No se han publicado benchmarks, detalles del dataset de ajuste fino ni evaluaciones de calidad. Es, por tanto, un experimento personal de ajuste fino mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2 1B; no verificado en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama 3.2 1B Instruct de Meta, un transformer decoder-only con atencion por grupos (GQA) y 1.235.814.400 parametros. El entrenamiento se realizo con Unsloth (que optimiza el fine-tuning con kernels personalizados y reduce el uso de memoria) y la libreria TRL de Hugging Face, segun la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO o SFT, ni la duracion o hiperparametros del ajuste.

No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). El nombre del repositorio incluye terminos como "KK-SGR", "Fable" y "No-Distance", que podrian referirse a un estilo narrativo o a un dataset concreto, pero la model card no lo aclara. Tampoco se documenta si se preservaron las capacidades de tool calling o de agente del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1B parametros.
- Generacion de codigo simple y matematicas elementales, con fiabilidad limitada por la escala del modelo.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta, pero no se verifica que el ajuste fino lo conserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado; el modelo base tiene soporte limitado de otros idiomas (aleman, frances, hindi, italiano, portugues, espanol y tailandes), pero no se confirma que el ajuste fino los preserve.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con fine-tuning: el modelo sirve como ejemplo de ajuste fino de Llama 3.2 1B con Unsloth y TRL, util para desarrolladores que quieran replicar el pipeline en sus propios datasets.
- Generacion de texto creativo en ingles: el nombre "Fable" sugiere un ajuste orientado a narrativa o fabulas; podria usarse para generar cuentos o texto de ficcion, aunque sin evaluacion de calidad publicada.
- Prototipado rapido en local: con 1.2B parametros, cabe en GPU de consumo (por ejemplo, RTX 3060 o superior) en cuantizacion de 8 o 4 bits, lo que permite iterar sin infraestructura cloud.
- Chatbot de bajo coste: para aplicaciones donde la latencia y el coste importan mas que la calidad, el modelo puede gestionar conversaciones simples en ingles.
- Educacion e investigacion: util como caso de estudio de fine-tuning ligero y de los riesgos de publicar modelos sin documentacion de dataset ni evaluacion.
- Base para nuevos ajustes: al ser Apache-2.0 y derivar de Llama 3.2, puede servir como punto de partida para otros fine-tunes, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp16 (1.235.814.400 parametros x 2 bytes), unos 1,3 GB en int8 y unos 0,7 GB en int4 (sin contar overhead de activaciones y cache KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas en fp16, y en GPUs integradas o CPU con cuantizacion int4.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo), y Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1B, se espera una latencia baja (decenas de milisegundos por token en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS (este) | 1,24B | 128k (heredado) | Apache-2.0 | Hugging Face, 0 descargas | Fine-tune sin documentacion ni benchmarks |
| Llama-3.2-1B-Instruct (base) | 1,24B | 128k | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo oficial de Meta, con evaluacion publicada |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Apache-2.0 | Hugging Face, muy usado | Alternativa con mejor soporte multilingue y benchmarks publicados |
| Gemma-2-2B-it | 2,6B | 8k | Gemma Terms of Use | Hugging Face, muy usado | Mayor calidad en razonamiento, contexto menor |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2, hereda los sesgos del modelo base y los del dataset de ajuste fino, que se desconoce.
- Riesgo de alucinacion: alto en un modelo de 1B parametros, especialmente en tareas de razonamiento, matematicas o hechos verificables.
- Limitaciones de contexto o idioma: solo se declara ingles; el contexto de 128k es herencia del modelo base y no se ha verificado que el ajuste fino lo preserve.
- Restricciones de licencia: la licencia declarada es Apache-2.0, pero el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License, que impone condiciones adicionales (atribucion, nombre del modelo, etc.) que podrian aplicarse al derivado; conviene revisarlas antes de uso comercial.
- Caveats para produccion: la model card no documenta dataset, hiperparametros, evaluacion ni casos de uso previstos; el modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia de calidad ni de robustez. No se recomienda su uso en produccion sin una evaluacion propia.
- El nombre del repositorio incluye terminos ambiguos ("KK-SGR", "GPT-OSS") que no se explican en la model card y podrian inducir a confusion sobre el origen o las capacidades del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-Fable-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
