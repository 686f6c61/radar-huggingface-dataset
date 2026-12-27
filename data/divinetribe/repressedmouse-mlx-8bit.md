# divinetribe/RepressedMouse-MLX-8bit

## Resumen
RepressedMouse-MLX-8bit es una conversion cuantizada en 8 bits del modelo multimodal Eas00000n/RepressedMouse, realizada por divinetribe para su ejecucion en Apple Silicon. El modelo original emplea la arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified), con una torre de vision que se mantiene intacta en la conversion, y un total de 12.0B parametros. Resuelve tareas de imagen-texto a texto (pipeline image-text-to-text) y tambien generacion de texto puro.

La relevancia de esta variante radica en su formato: MLX con cuantizacion de 8 bits y group size 64, que reduce el peso del modelo a 12.8 GB en tres shards mientras preserva la calidad casi sin perdidas respecto a bf16. Es ejecutable en Macs con Apple Silicon (M1 o superior) y al menos 24 GB de memoria unificada, mediante mlx-vlm o LM Studio. Para entornos Windows, Linux, Nvidia o AMD, el autor ofrece una build GGUF alternativa.

La ficha documenta los datos disponibles en la model card y metadatos de Hugging Face; cualquier dato no publicado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), multimodal con torre de vision |
| Parametros totales | 12.0B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group size 64) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 1335 tensores en 3 shards, 12.8 GB |
| Tipo de modelo | image-text-to-text |
| Tamano del repo | 12.8 GB |
| Modelo base | Eas00000n/RepressedMouse |
| Libreria | mlx-vlm |

## Arquitectura y entrenamiento
El modelo corresponde a la arquitectura gemma4_unified (clase Gemma4UnifiedForConditionalGeneration), un modelo multimodal condicional que procesa como entrada texto e imagen y genera texto. La conversion a MLX conserva la torre de vision intacta y cuantiza el conjunto a 8 bits con group size 64. El repositorio contiene 1335 tensores distribuidos en 3 shards por un total de 12.8 GB. La conversion se realizo con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas del entrenamiento. La model card si indica que la cuantizacion de 8 bits se considera "near-lossless" y reduce el tamano a la mitad respecto a bf16.

## Capacidades
- Generacion de texto puro: funciona con num_images=0 y sin argumento image.
- Comprension de imagenes y generacion de texto a partir de imagen (image-text-to-text).
- Descripcion de escenas: la model card muestra un ejemplo de descripcion de formas, colores y texto en una imagen.
- Razonamiento aritmetico basico: el test publicado resuelve correctamente 17 x 23 = 391.
- Conversacion multi-turno: la libreria mlx-vlm permite aplicar chat template; los tags incluyen "conversational".
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de audio o thinking mode: no disponible.

## Casos de uso
- Descripcion de imagenes en aplicaciones locales de Mac: el modelo procesa una imagen y devuelve una descripcion textual; es adecuado para herramientas de accesibilidad o catalogacion de fotos ejecutadas integramente en el dispositivo.
- Asistentes conversacionales en local: los tags incluyen "conversational" y llama a chat template mediante mlx-vlm; sirve para chatbots personales que no dependen de la nube.
- Automatizacion de preguntas y respuestas sobre capturas de pantalla: dado un JPEG, el modelo puede describir el contenido textual y visual; util en flujos de revision de documentacion.
- Apoyo a tareas de calculo y consultas numericas simples: el test publicado muestra resolucion correcta de multiplicaciones; puede asistir en verificaciones rapidas dentro de una UI.
- Integracion en IDE o herramientas de desarrollo en macOS: el repositorio del autor (nicedreamzapp/claude-code-local) sugiere su uso como modelo local en flujos de desarrollo asistido por codigo; sin embargo, no se documentan capacidades especificas de programacion.
- Evaluacion e investigacion en cuantizacion MLX: el repositorio sirve como referencia reproductible para comparar efectos de la cuantizacion de 8 bits sobre un modelo multimodal de 12B.
- Procesamiento de imagenes en entornos sin GPU Nvidia: al ejecutarse en memoria unificada de Apple Silicon, permite desplegar multimodalidad en portatiles Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye pruebas cualitativas: una pregunta aritmetica ("What is 17 times 23?") resuelta con la respuesta 391, y una descripcion de imagen con circulo, cuadrado y texto "MLX 42", ambas marcadas como "pass".

Rendimiento medido por el autor en un MacBook Pro M5 con 128 GB de RAM unificada, con mlx-vlm y decodificacion greedy:

| Metrica | Valor |
|---|---|
| Velocidad texto | 28.6 tokens/s |
| Velocidad imagen+texto | 20.3 tokens/s |
| Memoria pico | 13.5 GB |

## Requisitos de hardware
- VRAM/memoria unificada minima: 24 GB o mas en Apple Silicon (M1 o superior), segun la model card.
- Memoria pico observada en inferencia: 13.5 GB, medida en el test del autor.
- GPU recomendadas: Apple Silicon (serie M) con al menos 24 GB de memoria unificada; no esta disenado para GPU Nvidia o AMD (el autor remite a la build GGUF para esos casos).
- Cabida en GPU de consumo: si, en Macs de Apple Silicon; no aplica a RTX 4090 u otras GPUs dedicadas en su formato MLX.
- Opciones de despliegue: mlx-vlm (Python), LM Studio con motor MLX en Mac, o la build divinetribe/RepressedMouse-GGUF en otros entornos.
- Latencia y throughput: 28.6 tokens/s en texto y 20.3 tokens/s con imagen, medidos en un M5 con 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| RepressedMouse-MLX-8bit | 12.0B | no disponible | MLX safetensors 8-bit | apache-2.0 | 28.6 tok/s texto, 20.3 tok/s imagen (M5) | Hugging Face (0 descargas) |
| Eas00000n/RepressedMouse | 12.0B (base) | no disponible | safetensors | apache-2.0 | no disponible | Hugging Face |
| divinetribe/RepressedMouse-GGUF | no disponible | no disponible | GGUF | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de 12B o multimodales de terceros.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: presente en modelos generativos; en el test de imagen el modelo describio un circulo rojo y un cuadrado azul como "pink" y "light blue", lo que ilustra imprecisiones de color en la descripcion.
- Longitud de contexto: no declarada; no es posible garantizar rendimiento con entradas largas.
- Idiomas: no disponibles; no se puede confirmar calidad multilingue.
- Restricciones de licencia: apache-2.0 en el repo; no se documentan restricciones adicionales, pero el modelo original debe verificarse en su propia ficha.
- Requisitos estrictos de plataforma: la build MLX solo funciona en Apple Silicon; en Windows, Linux o GPUs Nvidia/AMD es imprescindible usar la build GGUF.
- Modelo de baja adopcion: 0 descargas y 0 likes en Hugging Face, creado el 2026-12-26; la validacion externa es practicamente inexistente.
- La model card advierte que el contenido del README se uso solo como material de referencia.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/divinetribe/RepressedMouse-MLX-8bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Build GGUF alternativa: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor en GitHub: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
