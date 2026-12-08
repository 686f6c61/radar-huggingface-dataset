# aldair166/qwen3.5-2.8b

## Resumen

Qwen3.5-2.8B es una version podada selectivamente del modelo Qwen 3.5 4B, desarrollada por el usuario aldair166. El proceso reduce la profundidad del transformer de 32 a 20 capas, lo que rebaja el recuento de parametros hasta aproximadamente 2.860 millones (2,8B), segun los pesos en safetensors publicados. El modelo conserva la arquitectura original `Qwen3_5ForCausalLM` con atencion hibrida (capas de atencion lineal combinadas con capas de atencion completa cada cuatro capas), lo que lo hace especialmente interesante para estudiar el efecto de la poda en arquitecturas hibridas.

La relevancia de esta ficha radica en que constituye un ejemplo practico de poda por capas guiada por evaluacion: en lugar de eliminar capas de forma uniforme, se puntua la contribucion de cada capa comparando estados ocultos y logits con y sin ella, y se eliminan solo las de menor impacto. El resultado es un modelo base (no ajustado a instrucciones) pensado para inferencia local eficiente, fine-tuning ligero e investigacion sobre poda y atencion hibrida.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado para portugues (`pt`) como idioma principal en la model card, aunque el autor lo describe como multilingue, y hereda del modelo original una ventana de contexto declarada de 262.144 tokens que, segun el propio autor, no ha sido validada tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida (lineal + completa), `Qwen3_5ForCausalLM` |
| Parametros totales | 2.861.543.552 (~2,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`), no validada tras la poda |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | portugues declarado en la model card; el autor indica multilingue, sin lista detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con 20 capas de decodificador (frente a las 32 del Qwen 3.5 4B original), `hidden_size` de 2560, 16 cabezas de atencion con 4 cabezas KV (GQA), `head_dim` de 256, `intermediate_size` de 9216, activacion SiLU y vocabulario de 248.320 tokens. Usa embeddings atados (`tie_word_embeddings: true`), `rope_theta` de 10.000.000 y un `partial_rotary_factor` de 0,25. La atencion es hibrida: las capas de atencion completa aparecen en las posiciones 3, 7, 9, 12, 15 y 19 (intervalo nominal de 4, alterado por la poda), mientras que el resto son capas de atencion lineal.

El entrenamiento no es un reentrenamiento: el autor aplica una poda de profundidad selectiva. Primero puntua cada capa de forma independiente comparando estados ocultos y logits con y sin la capa activa; despues ordena las capas por contribucion a la distribucion de salida; elimina solo las de menor rango; y finalmente verifica que la cadencia de atencion hibrida siga siendo coherente y que la generacion mantenga coherencia. No se documentan datos de entrenamiento, numero de tokens, ni fases de RLHF o DPO, ya que el modelo hereda los pesos del modelo base sin un post-entrenamiento adicional declarado. Tampoco se mencionan innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados del Qwen 3.5 4B, con perdida parcial por la poda.
- Generacion de codigo y matematicas a nivel de modelo base, sin garantia de formato.
- Capacidades multilingues declaradas por el autor, con portugues como idioma etiquetado.
- Soporte de tool calling / function calling: no disponible de forma nativa (requiere fine-tuning).
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidad de ventana larga nominal de 262.144 tokens, no validada tras la poda.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local en GPU de consumo: con ~2,8B parametros en bfloat16 ocupa unos 5,7 GB, por lo que cabe en tarjetas de 8 GB o mas y permite generar texto sin conexion.
- Base para fine-tuning ligero: al ser un modelo base reducido, sirve como punto de partida para QLoRA o LoRA en tareas especificas; el autor publica un adaptador QLoRA asociado.
- Investigacion sobre poda de profundidad: permite reproducir y comparar el efecto de eliminar capas en arquitecturas hibridas frente a la poda uniforme.
- Estudio de atencion lineal frente a completa: la distribucion concreta de capas lineales y completas facilita experimentos sobre que tipo de capa contribuye mas a la calidad.
- Prototipado de pipelines de generacion de texto: util para validar infraestructura de transformers, tokenizacion y despliegue antes de pasar a modelos mayores.
- Evaluacion de degradacion por poda: sirve como referencia para medir cuanto se pierde en tareas de contexto largo y lenguajes poco frecuentes respecto al 4B original.
- Servicio ligero en CPU: con cuantizacion posterior (no incluida en el repo) podria desplegarse en entornos sin GPU para tareas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 5,7 GB solo para pesos, mas memoria para el contexto y el KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3 GB (cuantizacion no publicada, requiere conversion propia).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,5-2 GB (requiere conversion propia).
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para contexto largo, A100 o H100 por el tamano del KV cache.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en bfloat16; en 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (soporte oficial), vLLM y TGI si la arquitectura `qwen3_5_text` esta soportada por la version correspondiente; llama.cpp y Ollama requeririan conversion a GGUF no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2.8B (este) | ~2,8B | 262.144 (no validado) | Apache 2.0 | Poda selectiva de 32 a 20 capas, atencion hibrida |
| Qwen 3.5 4B (base) | ~4B | 262.144 | Apache 2.0 | Modelo original sin podar, mayor capacidad |
| Qwen2.5-3B | ~3B | 32.768 | Apache 2.0 | Generacion anterior, contexto menor |
| Llama 3.2 3B | ~3B | 131.072 | Llama 3.2 Community License | Requiere aceptar licencia, no Apache |

## Limitaciones y advertencias

- No esta ajustado a instrucciones: no responde de forma fiable a formatos de chat sin fine-tuning adicional.
- Perdida de capacidades respecto al 4B original, especialmente en razonamiento de contexto largo y lenguajes poco frecuentes, segun el propio autor.
- El contexto de 262.144 tokens se hereda de la configuracion pero no se ha validado tras la poda; el comportamiento real puede degradarse mucho antes.
- Riesgo de alucinacion propio de un modelo base sin alineamiento.
- Sesgos heredados del corpus de entrenamiento original de Qwen, no evaluados ni mitigados en esta version.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen 3.5 4B y citar al autor original.
- El modelo tiene muy poca traccion (52 descargas, 0 likes) y no cuenta con validacion externa ni benchmarks publicados.
- La cuantizacion no esta incluida en el repositorio; habria que generarla y validarla por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aldair166/qwen3.5-2.8b
- Adaptador QLoRA asociado: https://huggingface.co/aldair166/qwen3.5-2.8b-qlora
- Perfil del autor: https://huggingface.co/aldair166
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
