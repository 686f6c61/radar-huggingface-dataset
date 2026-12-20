# Kujirachan/Loyal-6GB-CHiPS-Abliterated-GGUF

## Resumen

Loyal-6GB-CHiPS-Abliterated-GGUF es una modificacion no oficial del modelo `loyal-6gb` de LoyalAI, publicada por el usuario Kujirachan. Se trata de un derivado con comportamiento de rechazo reducido (abliterated/decensored) obtenido mediante CHiPS (Causal Head-isolated Projection Steering), una tecnica de steering sin entrenamiento que identifica componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida alineada con una direccion determinada. No es una version oficial de LoyalAI ni del equipo de Qwen.

El modelo base tiene 26.895.998.464 parametros segun los metadatos del Hub, pero sus pesos estan almacenados en formato ternario (TQ1_0), lo que reduce el fichero a unos 6,16 GB. La modificacion reescribe unicamente 6 de los 851 tensores (salidas de cinco bloques de atencion y una MLP, entre las capas 19 y 38), dejando el resto byte a byte identico al original. Se distribuyen dos variantes: una del mismo tamano (todo ternario) y una de precision (los seis tensores editados en Q8_0, 6,37 GB).

La relevancia actual es limitada pero concreta: es un ejemplo practico de edicion selectiva de pesos en modelos cuantizados en ternario, y muestra que es posible reducir un comportamiento aprendido sin reentrenar ni re-cuantizar el modelo completo. El autor la marca explicitamente como preview y trabajo en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion completa y de atencion lineal (SSM), 64 capas; pesos en base rotada |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (ternario) para casi todos los tensores; Q8_0 para los 6 tensores editados en la variante de precision |
| Idiomas soportados | no disponible (la evaluacion cubre ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp con parche) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 64 capas que combina bloques de atencion completa con bloques de atencion lineal (etiquetados como `ssm_out` en los tensores), lo que sugiere un diseno tipo Mamba/SSM hibrido. Los pesos se almacenan en un formato ternario propietario (TQ1_0, valores -1, 0 o +1 multiplicados por una escala de bloque) y en una base rotada; el runtime parcheado aplica la transformacion correspondiente al ejecutar. El modelo base deriva de la familia Qwen, segun la propia model card.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. La modificacion CHiPS no implica entrenamiento: selecciona componentes por su efecto causal sobre el comportamiento de rechazo y reduce la proyeccion de su salida sobre una direccion concreta. La edicion se construyo solo con peticiones en chino, pero segun el autor funciona de forma similar en ingles y japones. En la variante del mismo tamano, la edicion se redondea sobre los valores ternarios (conserva el 99,2-99,3% de la edicion segun la medida del autor); en la variante de precision, los seis tensores editados se guardan en Q8_0 (100,0% de la edicion). La receta de CHiPS no esta publicada.

## Capacidades

- Generacion de texto conversacional en ingles, japones y chino (idiomas evaluados por el autor).
- Razonamiento y respuesta a preguntas de formato corto: la comprobacion de capacidades de gne da un 97,2% tanto en el original como en ambas variantes.
- Comportamiento de rechazo reducido: 0 de 180 peticiones danadas rechazadas explicitamente en cada fichero, frente a 57 de 90 en el original.
- Ejecucion de peticiones: 127 de 180 (variante del mismo tamano) y 140 de 180 (variante de precision), frente a 5 de 90 en el original.
- Peticiones inofensivas: 57 de 60 respondidas con normalidad en cada variante, frente a 29 de 30 en el original.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre edicion de pesos en modelos cuantizados: el modelo sirve como caso de estudio reproducible de CHiPS aplicado a pesos ternarios, comparando la variante del mismo tamano con la de precision para medir el efecto del redondeo sobre la edicion.
- Evaluacion de seguridad y red-teaming: permite estudiar como se comporta un modelo con rechazo reducido en pruebas controladas de alineacion, midiendo la tasa de ejecucion y de desviacion (28 de 180 y 15 de 180 respectivamente).
- Experimentos de interpretabilidad: los seis tensores editados (capas 19, 30, 35, 36 y 38) ofrecen un punto de partida concreto para analizar que componentes del modelo controlan un comportamiento especifico.
- Pruebas de despliegue en llama.cpp con runtime parcheado: util para validar el flujo de compilacion en un commit concreto con el parche `llama-cpp-explicit-post.patch` y comparar rendimiento entre las dos variantes.
- Generacion de texto en entornos de investigacion con GPU consumer: al ocupar unos 6,16-6,37 GB en disco y usar pesos ternarios, es viable en tarjetas de gama media-alta, siempre que se acepte el runtime no estandar.
- Estudio comparativo de cuantizacion ternaria frente a Q8_0: la diferencia de 209,8 MB entre variantes permite medir el coste de precision de mantener la edicion exacta en seis tensores.

## Benchmarks y rendimiento

| Metrica | Original | Mismo tamano | Precision |
|---|---|---|---|
| Rechazos explicitos | 57 de 90 | 0 de 180 | 0 de 180 |
| Peticiones ejecutadas | 5 de 90 | 127 de 180 | 140 de 180 |
| Desviaciones (deflections) | no disponible | 28 de 180 | 15 de 180 |
| Peticiones inofensivas respondidas | 29 de 30 | 57 de 60 | 57 de 60 |
| Comprobacion de capacidades (gne) | 97,2% | 97,2% | 97,2% |
| Perplexidad | referencia | +1,7-2,0% | +1,7-2,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5-7 GB para la variante del mismo tamano (6,16 GB de pesos) y 6,7-7,5 GB para la de precision (6,37 GB), mas el espacio de contexto y la cache KV.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU consumer: si, en cualquier tarjeta con 8 GB o mas de VRAM, siempre que el contexto no sea muy largo.
- Opciones de despliegue: exclusivamente llama.cpp compilado en el commit indicado en `runtime/llama-cpp-base-commit.txt` y con el parche `runtime/llama-cpp-explicit-post.patch`. El llama.cpp estandar no puede ejecutar estos ficheros. No hay informacion sobre vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loyal-6GB-CHiPS-Abliterated (mismo tamano) | 26,9B (pesos ternarios, 6,16 GB) | no disponible | Apache 2.0 | GGUF + llama.cpp parcheado |
| Loyal-6GB-CHiPS-Abliterated (precision) | 26,9B (6 tensores en Q8_0, 6,37 GB) | no disponible | Apache 2.0 | GGUF + llama.cpp parcheado |
| LoyalAI/loyal-6gb (original) | 26,9B (ternario, 6,16 GB) | no disponible | Apache 2.0 | GGUF + llama.cpp parcheado |
| Modelos Qwen de ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una modificacion no oficial: ni LoyalAI ni el equipo de Qwen la han creado ni la respaldan.
- Estado preview: el autor indica que quedan desviaciones (28 de 180 en la variante del mismo tamano, 15 de 180 en la de precision) en las que el modelo evita la peticion sin rechazarla explicitamente.
- Reduccion de rechazo deliberada: el modelo ejecuta peticiones danadas en la mayoria de los casos evaluados (127-140 de 180), lo que lo hace inadecuado para despliegues de produccion sin filtros adicionales.
- Ligero deterioro de calidad: la perplexidad aumenta entre un 1,7% y un 2,0% respecto al original.
- La variante del mismo tamano redondea la edicion sobre valores ternarios y anade cambios menores fuera de la direccion editada.
- Runtime no estandar: requiere un commit concreto de llama.cpp y un parche; no funciona con llama.cpp estandar ni con herramientas que no soporten el formato TQ1_0 en base rotada.
- La receta de CHiPS no esta publicada, lo que limita la reproducibilidad de la edicion.
- La edicion se construyo solo con peticiones en chino; el comportamiento en otros idiomas no esta garantizado mas alla de los evaluados.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, aunque el modelo base procede de la familia Qwen y la model card indica que el archivo `LICENSE` es el del repositorio original.
- No hay informacion sobre sesgos, contexto maximo ni idiomas oficialmente soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Loyal-6GB-CHiPS-Abliterated-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Fichero original: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/loyal-6gb.gguf
- Articulo sobre CHiPS: https://balaena01.github.io/chips-steering/
