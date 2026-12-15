# alphaedge-ai/gemma-3-1b-it-bar-16384

## Resumen

`alphaedge-ai/gemma-3-1b-bar-16384` es una variante podada (trimmed) de `google/gemma-3-1b-it` optimizada para el idioma bavaro (codigo ISO `bar`). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming de vocabulario descrita por Hugging Face para reducir el vocabulario original de 262.144 tokens a 16.384, lo que recorta el tamano del modelo un 28,31% (de 999.885.952 a 716.770.432 parametros) y reduce su huella de memoria.

El modelo conserva la arquitectura `gemma3_text` y el fine-tuning conversacional del original, pero su vocabulario esta especializado en bavaro, por lo que su rendimiento en otros idiomas se degrada de forma notable. Es relevante para desarrolladores que necesiten un modelo pequeno y ligero para generacion de texto en bavaro, con despliegue sencillo en entornos con recursos limitados.

El proceso de minado del vocabulario se realizo sobre 88.675 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo se distribuye en formato safetensors y esta gobernado por los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (gemma3_text), transformer decoder-only |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | bavaro (`bar`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atencion por ventanas y RoPE. No se ha reentrenado desde cero: se parte de `google/gemma-3-1b-it` (ya instruido y conversacional) y se aplica una poda de vocabulario mediante la tecnica de trimming, que elimina los tokens poco frecuentes en bavaro y conserva solo 16.384 entradas del vocabulario original de 262.144 (reduccion del 93,75%).

El conjunto de minado empleado para decidir que tokens conservar fue `lbourdois/fineweb-2-trimming`, con 88.675 textos en bavaro. No se especifican en la informacion disponible el numero de tokens de entrenamiento adicional ni si hubo etapas de RLHF o DPO posteriores al trimming; el modelo base si incorpora el ajuste instruccional de Gemma 3 IT.

## Capacidades

- Generacion de texto conversacional en bavaro.
- Razonamiento y respuesta a instrucciones heredados del ajuste IT de Gemma 3.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, aunque degradada por la reduccion de vocabulario.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado tras el trimming.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas.
- Capacidades multilingues: limitadas al bavaro; el propio autor advierte de que el rendimiento en otros idiomas puede degradarse.
- Capacidad especial: modelo podado para reducir memoria y tamano en despliegue.

## Casos de uso

- Generacion de texto en bavaro en aplicaciones locales: el modelo puede producir respuestas conversacionales en bavaro con una huella de memoria reducida (716 millones de parametros), adecuado para prototipos y demos en entornos con poca VRAM.
- Chatbot dialectal para atencion ciudadana: integrable en interfaces conversacionales en bavaro para responder consultas sencillas, aprovechando el formato de chat del modelo base.
- Despliegue en dispositivos de borde: al ocupar menos de 1,4 GB en el repositorio y ~717M de parametros, puede ejecutarse en GPUs de consumo o incluso CPU con cuantizacion, para tareas de generacion de texto sin conexion.
- Experimentacion academica con tecnicas de trimming: util como caso de estudio reproducible para investigar el impacto de la poda de vocabulario en el rendimiento por idioma.
- Generacion de contenido dialectal para medios locales: redaccion asistida de textos breves en bavaro (noticias, resenas, descripciones) en flujos editoriales con revision humana.
- Fine-tuning ligero posterior: al ser un modelo pequeno, sirve como base para LoRA/QLoRA en tareas especificas en bavaro con coste de entrenamiento bajo.
- Evaluacion comparativa de modelos podados: referencia para medir la perdida de calidad frente al `gemma-3-1b-it` original en tareas de generacion en bavaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 (716M de parametros); menos de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo indicado en la model card), `text-generation-inference` (tag `text-generation-inference`), `endpoints_compatible`; compatible con llama.cpp/Ollama si se convierte a GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-bar-16384` | 716.770.432 | no disponible | bavaro | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | no disponible en la informacion | multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B | no disponible | no disponible | segun idioma | Gemma Terms of Use | Hugging Face |

El modelo comparado mas directo es su base `google/gemma-3-1b-it`: mismo linaje y licencia, pero con vocabulario completo (262.144 tokens) y soporte multilingue, a cambio de un 28,31% mas de parametros. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del bavaro puede degradarse gravemente, ya que se eliminaron tokens no frecuentes en bavaro.
- Riesgo de alucinacion inherente a los modelos de 1B de parametros, especialmente en tareas de razonamiento complejo.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir la del modelo base sin verificarla.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use, que incluyen condiciones de uso aceptable y obligaciones de atribucion; revisar antes de uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- Capacidades de tool calling y agentes no verificadas tras el trimming.
- No se han publicado benchmarks que confirmen el rendimiento tras la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-bar-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
