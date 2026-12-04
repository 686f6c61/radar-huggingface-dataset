# llaa33219/CWEM-KAN-LM-10.8M-en-chat

## Resumen

CWEM-KAN-LM-10.8M-en-chat es un modelo de generacion de texto a nivel de byte desarrollado por el autor independiente llaa33219 dentro de la serie CWEM-KAN-LM. Su particularidad es que no emplea tokenizador: el vocabulario son los 256 valores de byte UTF-8 y el modelo predice el siguiente byte directamente. Esto elimina el sesgo de tokenizacion y permite abordar cualquier idioma o formato, aunque a costa de secuencias mas largas.

El modelo se construye sobre el backbone V7 CWEM-KAN, una variante de Kolmogorov-Arnold Network (KAN) que expande cada conexion en una base de wavelets de Chebyshev evaluada como producto matricial. La secuencia se procesa con dos mezcladores FIR causales en profundidad y una capa feed-forward KAN, con cabeza de salida atada a los embeddings.

Con 10.767.104 parametros, contexto de 256 bytes y licencia Apache 2.0, es el miembro mas grande y con mejor perplejidad de validacion en ingles de la serie. Resulta relevante como banco de pruebas de arquitecturas KAN a escala reducida y como modelo de investigacion sobre modelado byte-level, no como alternativa a LLMs de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero con backbone V7 CWEM-KAN (Chebyshev-wavelet KAN), byte-level |
| Parametros totales | 10.767.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles de configuracion: `d_model = 512`, `hidden_dim = 1024`, `degree = 3` (ordenes locales T_0..T_3), `levels = 2` (N = 4 soportes), cabeza atada al embedding de tokens, vocabulario de 256 bytes.

## Arquitectura y entrenamiento

El modelo es byte-level puro: el texto se codifica en UTF-8, el modelo predice el siguiente byte y los limites de documento se marcan con EOS = byte 0 (NUL), un byte ordinario del vocabulario. La pila consta de embedding de token mas embedding posicional aprendido (vocab 256), dos mezcladores FIR causales en profundidad, cada uno dentro de LayerNorm con conexion residual, una LayerNorm final y el backbone feed-forward V7 CWEM-KAN dentro de una conexion residual, con cabeza de salida atada.

El backbone V7 es una KAN de matriz de evaluacion con wavelets de Chebyshev: cada arista aprende una funcion univariante expandida en una base wavelet compacta, evaluada como `Y = Psi @ W`. La base usa N = 2^levels soportes que particionan el dominio mapeado [-1, 1], con recurrencia estable de Chebyshev para T_m. Incluye un grid warp aprendido (N-1 logits por caracteristica que parametrizan un mapa monotono de nudos libres), continuidad c0 exacta en los bordes de soporte y calculo en fp32 de extremo a extremo con grafos CUDA estaticos multi-paso y AdamW fusionado capturable.

El entrenamiento parte del checkpoint base en ingles `CWEM-KAN-LM-10.8M-en-base` y se ajusta finamente sobre HuggingFaceTB/smoltalk (config `all`, 200.000 filas) con la plantilla simple `User: {content}\nAssistant: {content}\n`. Se usaron 747.000.498 bytes de entrenamiento y 15.244.909 de validacion, 97.648 pasos y 399.966.208 bytes vistos (aproximadamente 0,54 epocas). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador ni reglas de merge.
- Conversacion multi-turno con plantilla simple de etiquetas de rol (`User:`, `Assistant:`, `System:`).
- Prediccion de cualquier secuencia UTF-8 al operar sobre bytes, aunque el ajuste es solo en ingles.
- Capacidad de modelado de documentos con delimitacion por byte NUL como EOS.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo thinking.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en arquitecturas KAN: sirve como implementacion de referencia funcional del backbone V7 CWEM-KAN para experimentos academicos sobre redes de Kolmogorov-Arnold.
- Estudio de modelado byte-level: permite analizar el comportamiento de modelos sin tokenizador en corpus pequenos y comparar con variantes token-level.
- Generacion de texto corto en ingles: adecuado para completar o responder mensajes breves dentro de la ventana de 256 bytes.
- Prototipado de pipelines de chat ligeros: la plantilla de roles simple facilita integrarlo en demos educativas de conversacion.
- Banco de pruebas de tecnicas de entrenamiento: su receta reproducible (97.648 pasos, smoltalk) sirve para validar grafos CUDA estaticos y AdamW fusionado.
- Experimentos de delimitacion de documentos: el uso de byte NUL como EOS es un caso de estudio para estrategias de separacion de muestras sin tokens especiales.
- Evaluacion de perplejidad byte-level: util como linea base de referencia para modelos de 10M de parametros en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion byte-level | HuggingFaceTB/smoltalk | 3,405 |

Comparativa dentro de la serie (mejor perplejidad de validacion byte-level, segun el manifiesto del autor):

| Tamano | Parametros | en base | en scratch | en chat |
|---|---|---|---|---|
| 100k | 100.048 | 5,64 | 4,47 | 4,52 |
| 1,11M | 1.112.096 | 4,95 | 3,79 | 3,46 |
| 10,8M | 10.767.104 | 8,19 | 6,61 | 3,40 |

Nota del autor: la perplejidad byte-level no es comparable con la perplejidad token-level, y las tres recetas se validan sobre datos distintos, por lo que las columnas no son directamente comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 10,8M de parametros (unos 43 MB de pesos mas activaciones y estado de contexto de 256 bytes).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: la model card solo declara safetensors; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI, y su arquitectura KAN no estandar probablemente requiera el codigo del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-en-chat | 10,8M | 256 bytes | Byte-level KAN (Chebyshev-wavelet) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-chat | 1,11M | 256 bytes | Byte-level KAN, misma serie | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-en-base | 10,8M | 256 bytes | Byte-level KAN, sin ajuste de chat | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano (10,8M de parametros): capacidad de razonamiento y conocimiento factual muy limitada.
- Ventana de contexto de solo 256 bytes, insuficiente para conversaciones o documentos largos.
- Entrenado unicamente en ingles; el rendimiento en otros idiomas no esta respaldado.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera de patrones vistos en smoltalk.
- La perplejidad byte-level no es comparable con metricas token-level de otros modelos.
- La arquitectura KAN no estandar puede no ser compatible con herramientas de inferencia convencionales.
- Los resultados de benchmarks son declarados por el autor y no estan verificados.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-en-chat
- Repositorio de codigo: https://github.com/llaa33219/cwem-kan
- Logo del proyecto: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
