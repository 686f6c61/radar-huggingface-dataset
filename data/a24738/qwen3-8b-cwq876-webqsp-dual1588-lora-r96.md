# A24738/qwen3-8b-cwq876-webqsp-dual1588-lora-r96

## Resumen

`qwen3-8b-cwq876-webqsp-dual1588-lora-r96` es un adaptador LoRA (PEFT) publicado por el usuario A24738 sobre el modelo base Qwen/Qwen3-8B, orientado a tareas de Knowledge Graph Question Answering (KGQA). El adaptador se inicializa a partir de otro adaptador previo (`A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96`, entrenado sobre el conjunto CWQ) y se continua entrenando durante 2 epocas sobre WebQSP completo con ground truth normal, mas dos conjuntos de recuperacion por reflexion.

El entrenamiento es de tipo SFT (supervised fine-tuning) con QLoRA, con rango 96 y alpha 384, sobre las proyecciones q/k/v/o/gate/up/down del transformer. El adaptador ocupa aproximadamente 1.0 GB en el repositorio y se distribuye en formato safetensors bajo licencia Apache-2.0, heredada del modelo base.

Su relevancia es acotada: se trata de un adaptador de investigacion muy especifico para KGQA sobre grafos de conocimiento, no de un modelo generalista. Resulta util para quienes trabajen en QA sobre grafos y quieran reproducir o extender el pipeline de entrenamiento con recuperacion por reflexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA r=96 sobre modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 20000 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible de forma explicita; entrenado con QLoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3-8B, un transformer decoder-only de 8 mil millones de parametros. La adaptacion se realiza mediante LoRA con rango r=96 y alpha=384, cubriendo las proyecciones q, k, v, o, gate, up y down. El entrenamiento emplea QLoRA y SFT sobre datos de KGQA.

El proceso de entrenamiento parte de un adaptador previo entrenado sobre CWQ (con resultado 87.6) y se continua durante 2 epocas sobre WebQSP con ground truth normal, mas dos conjuntos de recuperacion por reflexion derivados de `YF0808/tot-webqsp-fullgt-dual-reflection1588-20261214`. En total se procesan 63.950 acciones supervisadas por epoca, de las cuales aproximadamente el 35% son acciones de reflexion. Se ejecutaron 2666 pasos globales con batch global 48, max_seq_len 20000 y learning rate 1e-4, alcanzando una perdida final aproximada de 0.001.

## Capacidades

- Generacion de texto y razonamiento sobre Qwen/Qwen3-8B (capacidades heredadas del base).
- Resolucion de preguntas sobre grafos de conocimiento (KGQA) en los conjuntos CWQ y WebQSP.
- Recuperacion por reflexion (reflection recovery) como estrategia de razonamiento multi-paso sobre el grafo.
- Soporte de tool calling y agentes: no documentado de forma especifica en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no documentado en la model card, aunque Qwen3-8B base lo soporta; el adaptador no lo menciona explicitamente.

## Casos de uso

- Evaluacion de KGQA sobre WebQSP: el adaptador esta disenado para responder preguntas naturales sobre grafos de conocimiento en el benchmark WebQSP, aprovechando la recuperacion por reflexion para explorar caminos en el grafo.
- Investigacion sobre razonamiento con reflexion: util para reproducir el esquema dual reflection (acciones de recuperacion + reflexion) y medir su impacto en la precision sobre grafos.
- Transferencia entre benchmarks de KGQA: sirve como ejemplo de transferencia CWQ -> WebQSP con un adaptador LoRA, para estudiar generalizacion entre dominios de grafos.
- Fine-tuning continuo de Qwen3-8B: puede usarse como punto de partida para nuevos adaptadores sobre tareas de QA estructurado, dado que el adaptador se carga con PEFT sobre el base.
- Investigacion academica de metodos PEFT: el rango 96 y alpha 384 son valores atipicos que permiten estudiar el efecto de rangos altos en tareas de QA estructurado.
- Integracion en pipelines de evaluacion offline: al ser un adaptador ligero (~1 GB), puede cargarse junto al base en entornos de evaluacion con GPU de 24 GB o superiores para reproducir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un valor de referencia de 87.6 sobre CWQ para el adaptador del que se parte, pero no se reportan metricas finales de WebQSP ni de otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-8B en bf16 requiere aproximadamente 16-20 GB de VRAM; en cuantizacion 4-bit (QLoRA/GGUF Q4) puede ejecutarse con 6-8 GB. El adaptador LoRA anade menos de 1 GB.
- GPU recomendadas: A100 40GB, H100, L40S para entrenamiento; RTX 4090 (24 GB) para inferencia en bf16; RTX 3090/4080 con cuantizacion 4-bit.
- Cabe en consumer GPU: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-cwq876-webqsp-dual1588-lora-r96 | LoRA r=96 sobre 8B | 20000 (entrenamiento) | Adaptador PEFT para KGQA | Apache-2.0 | Hugging Face |
| A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96 | LoRA sobre 8B | No disponible | Adaptador PEFT para KGQA (CWQ) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la ficha | Modelo base generalista | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en KGQA sobre CWQ y WebQSP; su rendimiento fuera de esos dominios no esta documentado.
- No se reportan metricas finales de evaluacion en la model card; el valor 87.6 corresponde al adaptador previo sobre CWQ, no al resultado final de este adaptador.
- Sesgos conocidos: no disponibles; al heredar el base Qwen3-8B, arrastra los sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; el adaptador no elimina este riesgo en tareas fuera de KGQA.
- Idiomas soportados: no documentados; se asume el soporte multilingue del base, pero no esta verificado para este adaptador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del cumplimiento de la licencia del modelo base Qwen3-8B.
- Requiere cargar el adaptador sobre Qwen/Qwen3-8B con PEFT; no es un modelo autonomo.
- El max_seq_len de entrenamiento (20000) no garantiza el contexto efectivo del base; conviene verificar la ventana real de Qwen3-8B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/A24738/qwen3-8b-cwq876-webqsp-dual1588-lora-r96
- Adaptador previo: https://huggingface.co/A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de reflexion: https://huggingface.co/datasets/YF0808/tot-webqsp-fullgt-dual-reflection1588-20261214
