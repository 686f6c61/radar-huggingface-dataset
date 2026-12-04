# llaa33219/CWEM-KAN-LM-10.8M-ko-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-10.8M-ko-from-scratch-chat-training es un modelo de generacion de texto a nivel de byte desarrollado por el autor independiente llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo pequeno, de 10.767.104 parametros exactos, entrenado desde cero (sin preentrenamiento web) directamente sobre el corpus de chat en coreano FreedomIntelligence/alpaca-gpt4-korean. Forma parte de una serie de 30 modelos que cruza cinco tamanos, tres recetas de entrenamiento y dos idiomas (ingles y coreano).

La particularidad tecnica del modelo es su columna vertebral V7 CWEM-KAN, una red Kolmogorov-Arnold (KAN) con expansion en base de wavelets de Chebyshev y soporte compacto, evaluada mediante matrices de evaluacion. No utiliza tokenizador: el vocabulario son los 256 bytes UTF-8 crudos y el modelo predice el siguiente byte, lo que elimina por completo las reglas BPE y los problemas de vocabulario en coreano.

Es relevante como pieza de investigacion sobre alternativas a los transformers clasicos en regimenes de muy bajo parametraje y como demostracion de que un modelo de 10,8 M de parametros puede aprender la composicion de silabas Hangul y formatos de respuesta instruccional sin preentrenamiento previo. Su utilidad practica en produccion es, sin embargo, muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V7 CWEM-KAN (Kolmogorov-Arnold con base de wavelets de Chebyshev) sobre harness tipo TinyStories: embedding de bytes + posicional aprendido, 2 mezcladores FIR depthwise causales, backbone KAN y cabeza atada |
| Parametros totales | 10.767.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo | d_model = 512, hidden_dim = 1024, degree = 3, levels = 2 (N = 4 soportes) |
| Vocabulario | 256 bytes UTF-8, sin tokenizador; EOS = byte 0 (NUL) |
| Precision de entrenamiento | fp32 (TF32 desactivado) |

## Arquitectura y entrenamiento

El modelo opera a nivel de byte: el texto se codifica directamente como UTF-8 y la red predice el siguiente byte, con el byte NUL como marcador de frontera de documento. La secuencia se procesa con un embedding de bytes mas embedding posicional aprendido, dos mezcladores FIR depthwise causales con LayerNorm y conexion residual, y a continuacion el backbone V7 CWEM-KAN dentro de una conexion residual, seguido de LayerNorm y una cabeza de salida atada al embedding de entrada.

El backbone KAN expande cada arista en una funcion universal sobre una base de wavelets de Chebyshev con soporte compacto, evaluada como `Y = Psi @ W`. Los soportes (N = 2^levels = 4) particionan el dominio de entrada mapeado a [-1, 1], la base es exactamente cero fuera de su soporte y se calcula con la recurrencia estable de Chebyshev. Ademas, el modelo aprende un grid warp monotono por caracteristica de entrada mediante logits que definen anchos de soporte, de modo que aprende tanto los coeficientes como donde mira la base. La continuidad es C0 exacta en las fronteras de soporte. Todo el pipeline se ejecuta en fp32 con grafo CUDA estatico multi-paso y AdamW fusionado capturable.

El entrenamiento parte de inicializacion aleatoria, sin preentrenamiento web ni etapa intermedia. Se usan 42.505.675 bytes de entrenamiento y 867.463 de validacion del dataset alpaca-gpt4-korean (49.969 filas, plantilla plana `User: {value}\nAssistant: {value}\n`), con 83.200 pasos, 340.787.200 bytes vistos (unas 7,8 epocas del stream de 43 MB), AdamW con lr 3e-3, weight decay 0,01, batch 16 x contexto 256, semilla 0 y 11.654,5 s de entrenamiento (unas 3 h 14 min) sobre una NVIDIA GeForce RTX 5060 Ti. La ejecucion liberada es la extendida (4x presupuesto), que mejoro la perplejidad de validacion de 4,16 a 4,01.

## Capacidades

- Generacion de texto a nivel de byte en coreano, con composicion correcta de silabas Hangul (3 bytes por silaba) sin errores de union.
- Aprendizaje implicito de formatos instruccionales: listas numeradas, separadores de parrafo y estructura de turnos `User:` / `Assistant:`.
- Seguimiento de plantilla de chat plana con etiquetas de rol (`User:`, `Assistant:`, `System:`), sin ChatML ni tokens especiales angulares.
- Generacion autoregresiva byte a byte con temperatura y top-k (ejemplos publicados con temperature 0,7 y top-k 40).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision ni audio.
- Multilingue: limitado al coreano; no se declaran capacidades en otros idiomas.

## Casos de uso

- Investigacion sobre arquitecturas KAN: el modelo sirve como banco de pruebas reproducible de la familia CWEM-KAN en un regimen de 10,8 M de parametros, con receta, hiperparametros y curvas de validacion documentados.
- Estudio de modelos a nivel de byte sin tokenizador: permite analizar como aprende un modelo las reglas de composicion Hangul directamente desde bytes UTF-8, sin vocabulario BPE.
- Docencia y divulgacion: sus 3 h 14 min de entrenamiento en una RTX 5060 Ti y su licencia Apache 2.0 lo hacen apto para demostraciones practicas de entrenamiento desde cero.
- Pruebas de pipelines de inferencia byte-level: util para validar herramientas de serving que trabajen con vocabulario de 256 bytes y contexto de 256.
- Generacion de texto de formato instruccional muy acotado: puede producir esbozos de listas numeradas en coreano en entornos donde la coherencia semantica no sea requisito.
- Baseline para comparativas de eficiencia: punto de referencia para medir perplejidad byte-level frente a otros modelos del mismo tamano en el mismo corpus coreano.
- Experimentacion con decodificacion restringida: su naturaleza byte-level facilita imponer gramaticas o filtros sobre la salida.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion byte-level | FreedomIntelligence/alpaca-gpt4-korean | 4,008 |

Perplejidad byte-level de la serie completa publicada por el autor (mejor valor de validacion por ejecucion; la flecha marca este modelo):

| Tamano | Parametros | en base | en scratch | en chat | ko base | ko scratch | ko chat |
|---|---|---|---|---|---|---|---|
| 1.00k | 1.000 | 21,26 | 17,53 | 19,78 | 22,35 | 16,86 | 18,13 |
| 9.98k | 9.984 | 8,74 | 7,49 | 7,70 | 7,76 | 5,49 | 5,51 |
| 100k | 100.048 | 5,64 | 4,47 | 4,52 | 5,47 | 3,56 | 3,59 |
| 1.11M | 1.112.096 | 4,95 | 3,79 | 3,46 | 4,78 | 2,98 | 2,95 |
| 10.8M | 10.767.104 | 8,19 | 6,61 | 3,40 | 6,03 | 4,01 (este modelo) | 2,69 |

Advertencia del autor: la perplejidad byte-level no es comparable con la perplejidad a nivel de token, y las tres recetas se validan sobre streams de datos distintos, por lo que tampoco son directamente comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10,8 M de parametros, unos 43 MB de pesos); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entreno en una NVIDIA GeForce RTX 5060 Ti. Tambien viable en CPU.
- Cabe en GPU consumer: si, en todas las generaciones recientes, e incluso en GPUs integradas.
- Opciones de despliegue: al no existir versiones GGUF ni integracion en Ollama, llama.cpp o vLLM documentadas, el despliegue requiere cargar los safetensors con la implementacion propia del repositorio de GitHub del autor. No se declara compatibilidad con TGI.
- Latencia y throughput: no disponibles de forma publicada; el entrenamiento registro 0,03 ms por paso con grafo CUDA estatico, dato no extrapolable a inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-ko-from-scratch-chat-training | 10,8 M | 256 bytes | KAN con wavelets de Chebyshev, byte-level | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-ko-chat (mismo autor) | 10,8 M | 256 bytes | KAN, byte-level, receta chat | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-chat (mismo autor) | 1,11 M | 256 bytes | KAN, byte-level | Apache 2.0 | Hugging Face |
| TinyStories-class byte models | orden de 1-10 M | variable | transformer pequeno | variable | variable |

No se dispone de comparativas publicadas frente a modelos de referencia de la misma categoria (por ejemplo, GPT-2 pequeno o modelos coreanos de menor tamano) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion muy baja: los ejemplos reales de la model card muestran texto agramatical y sin coherencia semantica, pese a la correcta composicion de silabas Hangul.
- Contexto de solo 256 bytes, insuficiente para conversaciones multi-turno o documentos de cierta extension.
- Perplejidad byte-level no comparable con metricas a nivel de token de otros modelos; no debe usarse para comparaciones cruzadas.
- Entrenado unicamente con alpaca-gpt4-korean, un corpus sintetico generado por GPT-4, con los sesgos y artefactos que ello implica.
- Riesgo alto de alucinacion y de derivar hacia formatos de lista sin contenido sustantivo.
- Sin preentrenamiento web: carece de conocimiento factual del mundo.
- Solo coreano; no se declaran capacidades en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y su contexto.
- No hay soporte documentado en frameworks de serving habituales; requiere codigo propio.
- Modelo con 24 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-ko-from-scratch-chat-training
- Repositorio de codigo: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
