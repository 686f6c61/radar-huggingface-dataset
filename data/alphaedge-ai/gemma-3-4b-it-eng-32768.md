# alphaedge-ai/gemma-3-4b-it-eng-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-eng-32768` es una version reducida (trimmed) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai. La modificacion consiste en recortar el vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que reduce el numero total de parametros un 13,66% (de 4.300.079.472 a 3.712.713.072) y disminuye la huella de memoria del modelo. El recorte se ha optimizado para ingles, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son prescindibles.

El modelo mantiene la arquitectura y el pipeline de Gemma 3 (image-text-to-text, transformers, safetensors) y esta pensado para despliegues en ingles donde el ahorro de memoria y el tamano reducido del embedding importan. Es relevante para quienes quieren servir Gemma 3 4B en hardware con VRAM limitada o reducir el coste de almacenamiento del tokenizador y de la capa de embeddings, aceptando una perdida de cobertura multilingue.

La ficha se basa exclusivamente en los metadatos del Hub y la model card proporcionada; no hay informacion sobre benchmarks, datos de entrenamiento adicionales ni requisitos de hardware publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B; multimodal image-text-to-text en el modelo base) |
| Parametros totales | 3.712.713.072 (frente a 4.300.079.472 del original; -13,66%) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo del nombre, 32768, corresponde al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero el autor no la documenta) |
| Idiomas soportados | Ingles (en); el recorte de vocabulario degrada el rendimiento en otros idiomas |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer denso de la familia Gemma 3 con capacidad de procesamiento image-text-to-text en su version original. La intervencion de alphaedge-ai no reentrena el modelo: aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en eliminar del vocabulario los tokens poco frecuentes en un corpus objetivo y reindexar las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head). El vocabulario pasa de 262.144 a 32.768 tokens (-87,50%), lo que explica la reduccion de 587.366.400 parametros.

Para seleccionar los tokens a conservar se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al ingles. No se documenta en la informacion disponible si hubo ajuste fino posterior al recorte, ni datos sobre RLHF, DPO o composicion del corpus de entrenamiento original de Gemma 3. Tampoco se especifican innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat (`apply_chat_template`) segun el ejemplo de la model card.
- Capacidad multimodal image-text-to-text heredada del modelo base (el pipeline del Hub es `text-generation`, pero los tags incluyen `image-text-to-text`).
- Razonamiento, codigo y matematicas: capacidades del modelo base Gemma 3 4B, no verificadas especificamente tras el trimming.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas; el autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en ingles.
- Capacidades especiales (modo thinking, vision, audio): vision heredada del modelo base; no se documenta modo thinking ni audio.

## Casos de uso

- Generacion de texto en ingles con memoria reducida: el modelo ocupa un 13,66% menos de parametros que Gemma 3 4B, por lo que es adecuado para servir respuestas conversacionales en ingles en GPUs con VRAM ajustada o en entornos con presupuesto de memoria estricto.
- Chatbot de atencion al cliente en ingles: la plantilla de chat y el pipeline `text-generation` permiten conversaciones multi-turno; el ahorro de memoria facilita desplegar varias instancias por GPU.
- Generacion de codigo y asistencia tecnica en ingles: al conservar la arquitectura del modelo base, puede usarse para autocompletado y explicacion de codigo en ingles, siempre que se valide el rendimiento tras el recorte.
- Clasificacion y extraccion de informacion en ingles: el menor tamano del vocabulario reduce el coste de la capa de embeddings y acelera el preprocesado en tareas de etiquetado o extraccion de entidades en ingles.
- Despliegue en el borde o en contenedores con limite de disco: el repo pesa 7,4 GB en safetensors, frente al mayor tamano del original; util para imagenes Docker o entornos con cuotas de almacenamiento.
- Prototipado rapido con transformers: el ejemplo de la model card permite cargar el modelo con `AutoModelForCausalLM` y `device_map="auto"` para pruebas locales en ingles.
- Fine-tuning ligero en ingles: al tener menos parametros en embeddings y lm_head, el ajuste con LoRA o similar requiere menos memoria, aunque no hay datos publicados sobre estabilidad del fine-tuning tras el trimming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" con 32.768 tokens, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 3.712.713.072 parametros en fp16 requiere aproximadamente 7,4 GB solo de pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria los 3,7 GB y en 4 bits unos 1,9 GB, pero el autor no publica estas cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo base Gemma 3 4B suele ejecutarse en GPUs de 8-16 GB; el recorte de vocabulario reduce ligeramente el requisito.
- Cabe en consumer GPU: probablemente si en GPUs de 8 GB o mas en cuantizacion de 8/4 bits, pero no hay datos oficiales del autor.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-eng-32768` | 3.712.713.072 | 32.768 | No disponible | Gemma | Trimmed para ingles; -13,66% de parametros |
| `google/gemma-3-4b-it` | 4.300.079.472 | 262.144 | No disponible en esta ficha | Gemma | Modelo base; multilingue |
| Otras variantes trimmed de Gemma 3 4B | No disponible | No disponible | No disponible | Gemma | No se han identificado en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre el modelo trimmed y el original; la unica comparacion publicada es de tamano de vocabulario y numero de parametros.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en ingles; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte el propio autor.
- No hay benchmarks publicados que confirmen que el rendimiento en ingles se mantiene respecto al modelo base.
- Riesgo de alucinacion: inherente al modelo base Gemma 3 4B; no se documenta evaluacion especifica tras el trimming.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Verificar compatibilidad con uso comercial segun los terminos de Gemma.
- El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`; la capacidad multimodal no esta verificada tras el recorte.
- El sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la ventana de contexto; no confundir ambos valores.
- El modelo tiene muy poca traccion en el Hub (80 descargas, 1 like) y fue actualizado en diciembre de 2026; la reproducibilidad y el mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-eng-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-4b-it-32768.png
