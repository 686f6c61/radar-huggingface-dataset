# Jundot/Qwen3.8-27B-oQ4h-mtp

## Resumen

Qwen3.8-27B-oQ4h-mtp es una cuantizacion de precision mixta en formato oQh del modelo Qwen/Qwen3.8-27B, un modelo denso de vision-lenguaje de 27B parametros construido sobre la arquitectura Qwen3.5. Lo publica el usuario Jundot dentro del ecosistema oQ/oMLX, un conjunto de herramientas de cuantizacion orientadas a Apple Silicon mediante MLX. El checkpoint incluye el backbone de lenguaje, el codificador visual y la cabeza de prediccion multi-token (MTP), y conserva la ventana de contexto nativa de 262.144 tokens del modelo original.

La relevancia de esta ficha esta en que no se trata de un modelo nuevo, sino de una redistribucion cuantizada que aplica una transformada de Hadamard a los pesos antes de cuantizarlos. Ese giro permite reducir el numero de escalas necesarias por grupo y reasignar los bytes ahorrados a mas bits en las capas mas sensibles, manteniendo el mismo tamano de archivo que la variante oQe equivalente. El resultado es una divergencia KL menor frente al modelo BF16, segun los datos del autor.

El checkpoint ocupa 17,5 GB en repositorio (16,3 GiB de pesos) con un promedio efectivo de 4,840 bits/peso en el backbone y 5,044 bits/peso en el total. Requiere oMLX 0.8.0 o superior con soporte oQh, y el propio autor lo marca como formato heredado (oQh v1) pendiente de migracion a oQh v2. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con layout hibrido de capas Gated DeltaNet y Gated Attention (arquitectura Qwen3.5), mas codificador visual y cabeza MTP |
| Parametros totales | 27,781B (26,896B backbone de lenguaje, 0,461B codificador visual, 0,425B cabeza MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | oQh de precision mixta: 4, 5, 6 y 8 bits con grupo 128; affine 4, 5, 6 y 8 bits con grupo 64; BF16 en capas seleccionadas. Promedio efectivo 4,840 bits/peso (backbone) y 5,044 bits/peso (total) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3.8-27B no detalla lista de idiomas en la model card de esta cuantizacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato oQh (MLX), requiere oMLX 0.8.0 o superior |
| Tamano del repositorio | 17,5 GB (16,314 GiB de pesos) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parametros con un layout hibrido que combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y capas Gated Attention clasicas. Esa mezcla busca reducir el coste computacional del contexto largo sin renunciar a la calidad de atencion completa en las capas donde mas importa. El modelo incorpora ademas un codificador visual para entrada de imagen y video, y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa interna.

Sobre el entrenamiento del modelo base no hay informacion en la model card de esta cuantizacion: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: oQh aplica una transformada de Hadamard a los pesos antes de cuantizarlos, de modo que los pesos rotados necesitan menos escalas por grupo. El espacio ahorrado se reinvierte en codigos mas anchos para los tensores mas estrechos y sensibles. La distribucion resultante asigna el 46,9% de los pesos logicos a oQh de 4 bits y el 40,7% a oQh de 5 bits, con el embedding de tokens, la cabeza de salida y la cabeza MTP mantenidos en grupos affine. Solo el 1,86% de los pesos permanece en BF16.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-27B.
- Comprension de imagen y video (pipeline image-text-to-text), gracias al codificador visual incluido en el checkpoint.
- Prediccion multi-token (MTP) para decodificacion especulativa, lo que puede acelerar la generacion en motores que la aprovechen.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos, transcripciones o conversaciones prolongadas.
- Capacidades multilingues: no documentadas explicitamente en esta model card; el autor usa FLORES+ y Aya (prompts en 7 idiomas) para medir la divergencia KL, lo que sugiere cobertura multilingue en el modelo base, pero sin lista oficial.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens y el codificador visual permiten procesar informes, contratos o papers con figuras y tablas en una sola pasada, sin trocear el documento.
- Asistencia conversacional en local sobre Apple Silicon: al ser un checkpoint MLX de 16,3 GiB, puede ejecutarse en un Mac con memoria unificada suficiente mediante oMLX, lo que encaja en escenarios de privacidad donde los datos no deben salir del equipo.
- Descripcion y comprension de video: el pipeline image-text-to-text del modelo base admite entrada de video, util para generar resumenes, subtitulos o indexacion de contenido audiovisual.
- Prototipado de agentes multimodales: la cabeza MTP y el contexto largo facilitan iteraciones rapidas en investigación sobre razonamiento multi-paso con entrada visual, aunque el soporte de tool calling no esta documentado.
- Evaluacion comparativa de cuantizaciones: este checkpoint sirve como referencia practica para medir la perdida de calidad (KL) de oQh frente a oQe y BF16 en tareas de traduccion, codigo y conversacion multilingue.
- Generacion de codigo asistida: el autor mide la divergencia KL sobre codigo Python, lo que indica que el modelo conserva capacidad de generacion de codigo; util para autocompletado o revision en entornos de desarrollo locales.
- Investigacion en eficiencia de inferencia: el formato oQh v1 permite estudiar el impacto de la rotacion de Hadamard y la asignacion no uniforme de bits en la calidad final, con datos de referencia publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica divergencia KL frente al modelo BF16, que mide fidelidad de la cuantizacion, no capacidad absoluta del modelo:

| Nivel | Tamano | KL FLORES+, oQe -> oQh | KL Aya, oQe -> oQh | KL codigo, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 9,9 GiB | 0,19 -> 0,10 (-47%) | 0,21 -> 0,11 (-46%) | 0,13 -> 0,078 (-41%) |
| oQ3 | 12,2 GiB | 0,066 -> 0,040 (-39%) | 0,082 -> 0,040 (-51%) | 0,052 -> 0,037 (-28%) |
| oQ4 | 15,2 GiB | 0,016 -> 0,012 (-26%) | 0,018 -> 0,013 (-27%) | 0,013 -> 0,012 (-13%) |

Los tamanos de la tabla excluyen el codificador visual y la cabeza MTP. El checkpoint de esta ficha corresponde al nivel oQ4 con promedio efectivo de 4,840 bits/peso en el backbone.

## Requisitos de hardware

- VRAM/memoria estimada: 16,3 GiB de pesos en el checkpoint completo; en Apple Silicon se suma el overhead del runtime oMLX (KV cache para contexto largo aparte). Con 262.144 tokens de contexto, la cache KV puede crecer de forma significativa y no esta cuantificada en la informacion disponible.
- GPU recomendadas: el formato oQh es especifico de MLX y requiere oMLX 0.8.0 o superior; esta pensado para Apple Silicon (M-series). No es compatible con CUDA ni con motores genericos como vLLM o TGI sin conversion previa.
- Cabe en GPU consumer: en Mac con memoria unificada de 24 GB o mas es viable con contexto moderado; con 32 GB o 64 GB se puede ampliar el contexto. En GPUs NVIDIA consumer no es ejecutable directamente por el formato.
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte oQh. Versiones anteriores de oMLX no pueden cargarlo. Para otros motores MLX haria falta reconvertir a un formato estandar (oQe) o al modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ4h-mtp (este) | 27,781B | 262.144 | oQh (MLX), 4,840 bits/peso backbone | Apache-2.0 | Hugging Face, requiere oMLX 0.8.0+ |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | Safetensors BF16 | Apache-2.0 | Hugging Face |
| Variante oQe equivalente (mismo nivel oQ4) | 27B | 262.144 | MLX estandar, mismo tamano que oQh | Apache-2.0 | Hugging Face / oMLX |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. La diferencia medible entre este checkpoint y la variante oQe al mismo nivel es la divergencia KL: oQh reduce la KL entre un 13% y un 27% en el nivel oQ4, con identico tamano de archivo.

## Limitaciones y advertencias

- Formato heredado: el autor marca explicitamente este checkpoint como oQh v1 y anuncia migracion a oQh v2 (trellis). Puede quedar obsoleto en futuras versiones de oMLX.
- Dependencia de motor: solo carga en oMLX 0.8.0 o superior; no funciona en versiones anteriores ni en motores MLX genericos sin reconversion.
- Plataforma: al ser MLX, esta restringido a Apple Silicon; no es desplegable en CUDA, ROCm ni TPU sin conversion.
- Perdida de calidad por cuantizacion: aunque la KL es baja (0,012 en FLORES+, 0,013 en Aya, 0,012 en codigo en el nivel oQ4), no es cero; tareas de alta precision pueden degradarse frente al BF16.
- Idiomas: la lista oficial de idiomas soportados no esta disponible en esta model card; la cobertura multilingue se infiere de los conjuntos de evaluacion (FLORES+, Aya) pero no esta garantizada.
- Tool calling, agentes y modo thinking: no documentados en esta cuantizacion; conviene verificar en la model card del modelo base antes de usarlos en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se heredan los del modelo base Qwen3.8-27B, no evaluados aqui.
- Contexto largo: la cache KV para 262.144 tokens puede consumir memoria considerable en Apple Silicon; no se publican estimaciones.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
