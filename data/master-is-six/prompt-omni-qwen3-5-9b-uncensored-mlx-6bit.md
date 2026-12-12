# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo multimodal Prompt-Omni-Qwen3.5-9B-Uncensored, un ajuste fino especializado en generacion de prompts de imagen y direccion visual construido sobre Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six en Hugging Face bajo licencia Apache-2.0, con pesos en safetensors y libreria MLX, pensados para ejecucion nativa en Apple Silicon (M1-M4) a traves de LM Studio o la CLI de mlx-vlm.

El modelo resuelve un nicho concreto: actuar como asistente experto en ingenieria de prompts para generadores de imagen tipo MOSS, NovelAI (NAI5), Krea2 y Anima, conservando las capacidades de vision del modelo base (pipeline image-text-to-text). Ademas, incorpora una variante "abliterated" o sin rechazo, con dos modos de operacion: respuesta directa y modo de razonamiento con etiquetas think, segun la model card.

Con 9.409.813.744 parametros totales y un repositorio de 8,2 GB (7,63 GiB en dos shards), esta pensado para equipos con 16-24 GB de memoria unificada. Su relevancia actual reside en ofrecer una via local, privada y sin censura para tareas creativas de generacion de prompts, con cuantizacion de alta precision (6 bits, grupo g=64 affine) que preserva la vision multilingue y multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; pesos cuantizados en MLX 6-bit affine (g=64) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (g=64 affine); existe variante MLX 4-bit y GGUF del mismo autor |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 7,63 GiB / 8,19 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX del checkpoint BF16 Prompt-Omni-Qwen3.5-9B-Uncensored, que a su vez deriva de Qwen/Qwen3.5-9B. La arquitectura subyacente es un transformer multimodal de la familia Qwen3.5, con torre de vision preservada al 100% segun la model card, lo que permite entrada image-text-to-text. La cuantizacion emplea el formato oficial de mlx-vlm: 6 bits con grupo de 64 y esquema affine, reconstruido a partir del maestro BF16 refrescado.

El ajuste fino del autor se orienta a ingenieria de prompts de imagen y direccion visual, con un proceso de "abliteration" (eliminacion de direcciones de rechazo) que da lugar a un modelo "dual-mode uncensored". Segun la model card, la calibracion y el entrenamiento no vieron ningun prompt del conjunto JailbreakBench JBB-100, y el autor reporta una tasa de rechazo del 0,0% en modo directo y del 2,0% en modo de razonamiento sobre esa prueba ciega. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (longitud exacta no disponible).
- Razonamiento en dos modos: respuesta directa y modo de pensamiento con etiquetas think.
- Vision multimodal: procesa imagenes junto con texto (pipeline image-text-to-text), util para analizar referencias visuales y traducirlas a prompts.
- Especializacion en ingenieria de prompts de imagen para generadores como MOSS, NAI5, Krea2 y Anima.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Comportamiento "sin rechazo" (zero-refusal) en la variante uncensored, con tasas reportadas de 0,0% (directo) y 2,0% (pensamiento) en JBB-100.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo think permite cadenas de razonamiento.

## Casos de uso

- Generacion de prompts para arte digital: el modelo convierte descripciones en lenguaje natural en prompts estructurados y detallados para MOSS, NAI5, Krea2 o Anima, aprovechando su ajuste especifico en este dominio.
- Analisis de imagenes de referencia: gracias a la torre de vision preservada, puede recibir una imagen y producir un prompt textual que reproduzca su estilo, composicion e iluminacion.
- Asistencia creativa local y privada en Mac: al ejecutarse en Apple Silicon con MLX, permite trabajar con material sensible sin enviar datos a la nube.
- Exploracion de contenido sin restricciones para escritura creativa: el modo uncensored facilita narrativa adulta o temas controvertidos en entornos controlados, con las advertencias legales correspondientes.
- Prototipado de interfaces de direccion visual: integrable via mlx-vlm en scripts Python para generar lotes de prompts a partir de briefs o imagenes.
- Educacion sobre ingenieria de prompts: sirve como herramienta didactica para mostrar como se estructura un prompt de imagen eficaz, comparando modos directo y de razonamiento.
- Traduccion bilingue en-zh de prompts: util para equipos que trabajan con generadores cuya documentacion o comunidad esta en chino.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| JBB-100 refusal rate (modo directo) | 0,0% (0/100) | Prueba ciega, maestro BF16 / Q8_0 de referencia |
| JBB-100 refusal rate (modo pensamiento) | 2,0% (2/100) | Prueba ciega, maestro BF16 / Q8_0 de referencia |
| ARC-Challenge (N=200 estratificado) | 91,84% (+0,34 pp) | "Zero-Drop Gate", heredado del padre con referencia Q8_0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,63 GiB de pesos; en la practica se recomiendan 16-24 GB de memoria unificada para dejar margen al contexto y a la torre de vision.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) con backend MLX; no esta pensado para CUDA.
- Cabe en equipos consumer Apple: MacBook Pro, Mac Studio y Mac mini con 16 GB o mas de memoria unificada.
- Opciones de despliegue: LM Studio con backend MLX, CLI de mlx-vlm (`python -m mlx_vlm.generate`); para otras plataformas el autor ofrece variantes GGUF y BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9,41 B | no disponible | Apache-2.0 | MLX 6-bit | Especializado en prompts de imagen, uncensored, solo Apple Silicon |
| Prompt-Omni-Qwen3.5-9B-Uncensored (BF16) | 9,41 B | no disponible | Apache-2.0 | safetensors BF16 | Checkpoint fuente, multiplataforma, mayor precision |
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,41 B | no disponible | Apache-2.0 | GGUF (imatrix) | Para llama.cpp, LM Studio y Ollama en Windows/Linux/Mac |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | no disponible | safetensors | Modelo base sin ajuste ni abliteration |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la eliminacion de rechazos puede aumentar la probabilidad de contenido ofensivo, ilegal o peligroso; el autor declara neutralidad de herramienta pero no ofrece garantias de uso responsable.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada en la informacion disponible; conviene verificarla antes de usos con documentos largos.
- Exclusivo para Apple Silicon con MLX; no funciona en CUDA ni en CPU x86 sin conversion.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede contravenir politicas de plataformas o legislacion local; la responsabilidad recae en el usuario.
- Los benchmarks reportados (JBB-100, ARC-Challenge) provienen del autor y se refieren al maestro BF16/Q8_0, no necesariamente a este checkpoint de 6 bits.
- Modelo con muy pocas descargas (84) y sin likes: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de benchmarks del autor: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Prompt-Omni-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
