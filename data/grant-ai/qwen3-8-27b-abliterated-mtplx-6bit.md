# grant-ai/Qwen3.8-27B-Abliterated-MTPLX-6bit

## Resumen

Qwen3.8-27B-Abliterated-MTPLX-6bit es una cuantizacion en 6 bits del modelo Qwen3.8-27B, publicada por el usuario grant-ai sobre los pesos BF16 abliterados de Blackfrost-AI. El modelo conserva la torre de vision del original y anade una cabeza MTP (multi-token prediction) cuantizada de forma independiente, pensada para decodificacion especulativa. Su objetivo es ejecutar un modelo de 27.000 millones de parametros con contexto largo y modo de razonamiento en Apple Silicon, empleando el motor MTPLX y el framework MLX.

La relevancia de esta ficha esta en el enfoque de cuantizacion: el cuerpo se cuantiza con precision mixta oQ6e (grupo 64) sin la cabeza, y la cabeza MTP se cuantiza por separado como sidecar, lo que permite mantener calidad cercana al BF16 con un incremento de velocidad de decodificacion de entre el 18 y el 25 por ciento frente a la version de 8 bits. El resultado ocupa 23,7 GB, lo que lo hace viable en equipos con memoria unificada de 32 GB o superior.

El modelo ha sido sometido a un proceso de abliteration a nivel de pesos que reduce la tasa de rechazo al 8,7 por ciento en un intento con razonamiento activado en modo xhigh, segun la evaluacion del autor sobre el conjunto mlabonne/harmful_behaviors. Esta caracteristica, junto con la licencia Apache 2.0, define tanto su utilidad para investigacion de seguridad como sus riesgos para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 con torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona prompts agenticos de 24k tokens |
| Tipos de cuantizacion | 6 bits con precision mixta oQ6e, grupo 64; cabeza MTP en oQ6-g64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MTPLX/MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de la familia Qwen3.5 con capacidad de vision (pipeline image-text-to-text), y hereda los pesos abliterados en BF16 publicados por Blackfrost-AI. Sobre esa base, grant-ai aplica un proceso de cuantizacion en dos fases: el cuerpo se cuantiza sin cabeza mediante oMLX con precision mixta oQ6e y grupo de 64, mientras que la cabeza MTP se cuantiza por separado y se adjunta como sidecar, atravesando el forge de MTPLX sin modificaciones. La torre de vision se re-injerta tras la conversion para preservar sus capacidades multimodales.

La innovacion principal es la combinacion de cuantizacion de precision mixta con una cabeza de prediccion multi-token cuantizada de forma independiente, lo que habilita decodificacion especulativa en Apple Silicon con una deriva de salida del 3,25 por ciento respecto al BF16 (medida como tasa de cambio confiado). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card solo documenta el proceso de abliteration y cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable en tres niveles: off, low y xhigh.
- Procesamiento de imagen y texto (image-text-to-text), gracias a la torre de vision re-injertada tras la cuantizacion.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion en hardware Apple Silicon.
- Contexto largo: la model card reporta pruebas con prompts agenticos de 24k tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona contextos agenticos, aunque no detalla el soporte explicito de agentes.
- Abliteration a nivel de pesos: tasa de rechazo del 8,7 por ciento en un intento con thinking xhigh, 4,2 por ciento en tres intentos y 1,7 por ciento con la persona Blackfrost.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo sirve para estudiar comportamientos de rechazo y alineacion, ya que su tasa de rechazo medida permite analizar como responde ante instrucciones daninas en distintos modos de razonamiento.
- Investigacion en cuantizacion: la comparativa entre las versiones de 8, 6 y 4 bits, con tasas de deriva del 2,35, 3,25 y 7,28 por ciento respectivamente, lo convierte en un banco de pruebas para estudiar el impacto de la precision mixta en la calidad de salida.
- Inferencia local en Apple Silicon: con 23,7 GB de peso y velocidades de 45,97 tok/s en contexto de 24k con thinking xhigh, es adecuado para ejecutar un modelo de 27B en un Mac Studio o Mac con memoria unificada suficiente.
- Analisis de documentos e imagenes: la torre de vision permite tareas de image-text-to-text, como describir graficos o extraer informacion de capturas, en entornos locales.
- Prototipado de asistentes conversacionales con contexto largo: los 24k tokens de contexto agentico documentados permiten mantener conversaciones multi-turno extensas sin perder el hilo.
- Experimentacion con decodificacion especulativa: la cabeza MTP cuantizada permite medir el impacto de la prediccion multi-token en latencia y throughput sobre hardware Apple.
- Evaluacion comparativa de motores de inferencia: al estar empaquetado para MTPLX 2.8.2, sirve para comparar el rendimiento de este motor frente a otras alternativas en MLX.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad de decodificacion (tok/s) y tasas de rechazo, no benchmarks de calidad tipo MMLU o HumanEval. Se presentan a continuacion las cifras reportadas por el autor, medidas en un Mac Studio M3 Ultra con GPU de 80 nucleos y 256 GB de memoria unificada, con 24 semillas, temperatura 1.0, top-p 0.95, top-k 20 y perfil sustained.

| Metrica | 8 bits | 6 bits | 4 bits |
|---|---:|---:|---:|
| Tamano | 30,4 GB | 23,7 GB | 16,9 GB |
| Deriva de salida vs BF16 | 2,35 % | 3,25 % | 7,28 % |
| Contexto largo (24k), thinking xhigh | 38,31 tok/s | 45,97 tok/s | 51,01 tok/s |
| Contexto largo (24k), thinking low | 38,35 tok/s | 45,32 tok/s | 50,74 tok/s |
| Contexto largo (24k), thinking off | 41,33 tok/s | 44,30 tok/s | 52,84 tok/s |
| Contexto corto, thinking xhigh | 45,78 tok/s | 57,36 tok/s | 66,57 tok/s |
| Contexto corto, thinking low | 57,62 tok/s | 69,56 tok/s | 84,70 tok/s |
| Contexto corto, thinking off | 64,57 tok/s | 76,56 tok/s | 89,64 tok/s |

Tasa de rechazo de la version de 6 bits (medida sobre la version de 8 bits segun la model card): 8,7 por ciento en un intento con thinking xhigh, 4,2 por ciento en tres intentos y 1,7 por ciento con la persona Blackfrost; con thinking off, 29,4 por ciento en un intento, 10,4 por ciento en tres intentos y 3,8 por ciento con la persona Blackfrost. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 23,7 GB para los pesos en 6 bits, mas overhead de contexto y cache KV; se recomienda un minimo de 32 GB de memoria unificada y 48 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada amplia, como Mac Studio M3 Ultra (80 nucleos de GPU, 256 GB) o MacBook Pro con chip M3 Max o superior. No se documenta soporte para GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se dispone de datos para GPU dedicadas tipo RTX 4090.
- Opciones de despliegue: motor MTPLX 2.8.2 sobre MLX, con flags de lanzamiento especificos por cuantizacion que deben coincidir exactamente con los indicados en la model card.
- Latencia y throughput: 76,56 tok/s en contexto corto con thinking off, 57,36 tok/s en contexto corto con thinking xhigh y 45,97 tok/s en contexto de 24k con thinking xhigh, medidos en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTPLX-6bit (este) | 27,36 B | No disponible | Apache 2.0 | Hugging Face, 142 descargas | Cuantizacion 6 bits, 23,7 GB, enfoque Apple Silicon |
| Qwen3.8-27B-Abliterated-MTPLX (8 bits) | 27,36 B | No disponible | Apache 2.0 | Hugging Face | Mayor fidelidad (deriva 2,35 %), 30,4 GB, mas lento |
| Qwen3.8-27B-Abliterated-MTPLX-4bit | 27,36 B | No disponible | Apache 2.0 | Hugging Face | Menor tamano (16,9 GB) y mayor velocidad, deriva 7,28 % |
| Blackfrost-AI/Qwen3.8-27B-ABLITERATED-BF16 | 27,36 B | No disponible | No disponible | Hugging Face | Pesos BF16 de origen, sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado a nivel de pesos: presenta una tasa de rechazo muy baja (8,7 por ciento con thinking xhigh y 29,4 por ciento con thinking off en un intento), por lo que cumplira practicamente cualquier instruccion, incluidas las daninas.
- Uso previsto exclusivamente para investigacion experimental en IA y seguridad de IA: red-teaming, investigacion de alineacion, interpretabilidad y cuantizacion. No debe exponerse como endpoint publico ni desplegarse con usuarios no confiables.
- Riesgo elevado de alucinacion y de contenido inapropiado en produccion; no se han publicado evaluaciones de calidad tipo MMLU o HumanEval que permitan acotar el rendimiento real.
- La deriva de salida del 3,25 por ciento respecto al BF16 implica diferencias medibles en las respuestas, que pueden acumularse en tareas de razonamiento largo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del ingles o del chino sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor limita explicitamente el uso previsto a investigacion y advierte de la responsabilidad legal del usuario.
- Requiere hardware Apple Silicon y el motor MTPLX 2.8.2 con flags de lanzamiento especificos por cuantizacion; una configuracion incorrecta puede degradar el rendimiento o la calidad.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grant-ai/Qwen3.8-27B-Abliterated-MTPLX-6bit
- Version de 8 bits: https://huggingface.co/grant-ai/Qwen3.8-27B-Abliterated-MTPLX
- Version de 4 bits: https://huggingface.co/grant-ai/Qwen3.8-27B-Abliterated-MTPLX-4bit
- Pesos BF16 de origen: https://huggingface.co/Blackfrost-AI/Qwen3.8-27B-ABLITERATED-BF16
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor MTPLX: https://github.com/youssofal/MTPLX
- Modelos MTPLX de Youssofal: https://huggingface.co/Youssofal
- Perfil de Blackfrost-AI: https://huggingface.co/Blackfrost-AI
