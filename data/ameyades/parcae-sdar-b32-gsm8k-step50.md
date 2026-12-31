# ameyades/parcae-sdar-b32-gsm8k-step50

## Resumen

Parcae-SDAR (checkpoint step 50) es un ajuste fino mediante LoRA sobre el backbone congelado JetLM/SDAR-1.7B-Chat-b32, un modelo de generacion de texto basado en difusion por bloques (block-diffusion) con arquitectura SDAR. Lo desarrolla el usuario de Hugging Face ameyades y esta orientado a mejorar el razonamiento matematico en GSM8K mediante un mecanismo de pasos latentes adicionales condicionados por la confianza del paso de denoising.

La innovacion principal es el bucle adaptativo ("dloop"): una LoRA de rango 32 en las capas 14-19 que solo se activa en una pasada latente extra cuando un paso de denoising tiene confianza inferior a 0.90, con un maximo de dos pasadas extra. El modelo reporta 76,12 % avg@3 en GSM8K frente al 71,90 % del backbone congelado, con un coste de latencia de 0,54 s frente a 0,31 s.

Es relevante porque demuestra que es posible aplicar adaptadores condicionales por confianza sobre modelos de difusion de texto sin reentrenar el backbone, y porque publica comparaciones controladas (McNemar, reglas de disparo alternativas) que documentan el efecto real del mecanismo. El repositorio ocupa 4,1 GB y los metadatos del Hub indican 2.043.409.408 parametros totales en los pesos guardados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion por bloques (block-diffusion), familia SDAR, con bucle latente adaptativo y LoRA rango 32 en capas 14-19 |
| Parametros totales | 2.043.409.408 (metadatos del Hub, incluye pesos del backbone y adaptador) |
| Parametros activos | no disponible (no es MoE; la LoRA tiene rango 32 sobre capas 14-19) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el repo ocupa 4,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del backbone JetLM/SDAR-1.7B-Chat-b32, que permanece congelado (se documentan hashes SHA256 del probe64 y del backbone completo). Sobre el se aplica una LoRA de rango 32 en las capas 14-19 que se ejecuta unicamente en una pasada latente adicional cuando un paso de denoising tiene menos de 0,90 de confianza, con un tope de dos pasadas extra. El entrenamiento uso GRPO con un peso KL de 0,04 y una tasa de aprendizaje de 1,5e-5, continuando 25 pasos adicionales desde el paso 25 (identificado como checkpoint-step-25 en la ruta de archivos), lo que corresponde al paso global 50.

La decodificacion se realiza con block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic` con umbral 0,90 y estrategia adaptativa. El bucle se disparo en el 46 % de los pasos de denoising, con aproximadamente 0,88 pasadas extra por paso. El harness completo de evaluacion usa hasta 2.000 tokens nuevos, temperatura 1.0, top-p 1.0, top-k 0, tres muestras y grading estricto con `\boxed{}` sobre semilla 42. Parcae-SDAR no utiliza la llamada estandar `generate()` de Hugging Face; el decoding vive en el paquete `sdar_dloop`.

## Capacidades

- Generacion de texto autoregresiva mediante difusion por bloques con longitud de bloque de 32 y 32 pasos de denoising.
- Razonamiento matematico, evaluado en GSM8K (76,12 % avg@3) y MATH-500 (49,73 % avg@3).
- Bucle latente adaptativo condicionado por confianza, con hasta dos pasadas extra por paso de denoising.
- Modo greedy determinista via temperatura 0, y muestreo multilingue via temperatura 1.0 para tres muestras.
- Formato conversacional, segun la etiqueta `conversational` del Hub.
- Compatibilidad con endpoints, segun el tag `endpoints_compatible`.

## Casos de uso

- Evaluacion de metodos de ajuste eficiente: el checkpoint sirve como referencia reproducible para comparar LoRA condicional por confianza frente a LoRA aplicada en la pasada ordinaria, usando los propios datos del autor (76,12 % frente a 70,66 % y 73,19 %).
- Investigacion en decodificacion de modelos de difusion de texto: permite probar nuevas reglas de disparo del bucle (umbral fijo, aleatorio con probabilidad 0,4622, siempre activo) y medir el compromiso entre puntuacion y latencia.
- Resolucion de problemas aritmeticos de nivel escolar: GSM8K es su dominio objetivo, con ganancia de 4,22 puntos porcentuales avg@3 sobre el backbone congelado.
- Analisis de coste computacional: con 0,54 s de latencia, 0,88 pasadas extra por paso y 212,8 tokens de media, sirve para caracterizar presupuestos de inferencia en GPUs A100.
- Estudios de robustez y reproducibilidad: los hashes SHA256 del backbone y el harness detallado (semilla 42, grading estricto) permiten replicar resultados.
- Prototipos de generacion conversacional con difusion de bloques, usando el formato conversacional y los parametros de muestreo documentados.

## Benchmarks y rendimiento

| Benchmark / variante | Resultado |
|---|---|
| GSM8K avg@3 (Parcae-SDAR, step 50) | 76,12 % |
| GSM8K any@3 | 88,25 % |
| GSM8K backbone congelado | 71,90 % avg@3, 247,8 tokens de media |
| GSM8K LoRA en pasada ordinaria (misma lr y KL) | 70,66 % |
| GSM8K LoRA en pasada ordinaria (lr 2e-4, KL 0,005) | 73,19 % |
| GSM8K regla de disparo aleatoria (p = 0,4622) | 73,49 % avg@3, 0,66 pasadas extra |
| GSM8K siempre bucle (2 pasadas extra) | 74,65 % avg@3 |
| MATH-500 avg@3 (Parcae-SDAR) | 49,73 % |
| MATH-500 avg@3 (backbone congelado) | 49,93 % |

| Metrica de coste | Parcae-SDAR | Backbone congelado |
|---|---|---|
| Longitud media (tokens) | 212,8 | 247,8 |
| Latencia | 0,54 s | 0,31 s |
| Pasos de denoising con disparo | 46 % | no aplica |
| Pasadas extra por paso | ~0,88 | 0 |

Comparaciones estadisticas reportadas: McNemar emparata en "resolver al menos una vez" frente al modelo de 73,19 % (77 vs 60 desacuerdos, p = 0,17 exacto), con ventaja de Parcae-SDAR en dos de tres sorteos (118 vs 85, p = 0,024) y en los tres sorteos (203 vs 137, p = 0,00041). La latencia de la regla aleatoria (0,63 s) y de siempre bucle (0,45 s) se midio en A100 distintas, por lo que no son comparaciones en la misma maquina.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; el repo safetensors ocupa 4,1 GB y los parametros almacenados son 2.043.409.408 (aprox. 8,2 GB en bf16/fp16; aprox. 4,1 GB en int8/fp8; aprox. 2,1 GB en int4), cifras derivadas del tamano de los pesos, no publicadas por el autor.
- GPUs de referencia: el autor uso A100; no se documentan H100 ni consumer.
- Compatibilidad con GPU consumer: no confirmada; con 4,1 GB de repo y los pesos en bf16 (alrededor de 8 GB) cabria en tarjetas de 12 GB o superiores, pero no se ha verificado en la informacion disponible.
- Opciones de despliegue: el decoding debe hacerse con el paquete `sdar_dloop` (`python -m sdar_dloop.generate`), no con `generate()` de transformers; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,54 s por respuesta con bucle adaptativo y 0,31 s con el backbone congelado; 212,8 y 247,8 tokens de media respectivamente. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR b32 gsm8k step50 | 2.043.409.408 | no disponible | 76,12 % avg@3 | no disponible | Hugging Face (ameyades), 112 descargas |
| JetLM/SDAR-1.7B-Chat-b32 (backbone) | no disponible (aprox. 1,7B por nombre) | no disponible | 71,90 % avg@3 | no disponible | Hugging Face (JetLM) |
| LoRA pasada ordinaria (lr 2e-4, KL 0,005) | rapido adaptador sobre el mismo backbone | no disponible | 73,19 % | no disponible | no disponible como repo publico |
| LoRA pasada ordinaria (lr 1,5e-5, KL 0,04) | rapido adaptador sobre el mismo backbone | no disponible | 70,66 % | no disponible | no disponible como repo publico |

No se dispone de comparativas con modelos externos de la misma categoria (por ejemplo, modelos de difusion de texto de 1-2B como LLaDA o Dream) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el Hub no declara licencia, por lo que no se puede confirmar el uso comercial.
- Idiomas no disponibles: no hay lista de idiomas soportados; el modelo es de tipo conversacional pero solo se valida en GSM8K y MATH-500.
- Contexto no disponible: no se documenta la longitud maxima de contexto del backbone.
- La ganancia en GSM8K no se traslada a MATH-500: 49,73 % frente a 49,93 % del modelo congelado, es decir, rendimiento equivalente o ligeramente inferior.
- Dependencia de un paquete externo (`drpheel/sdar_dloop`) para la decodificacion; no funciona con `generate()` estandar de transformers.
- Latencia superior al backbone congelado (0,54 s frente a 0,31 s) a pesar de generar respuestas mas cortas (212,8 frente a 247,8 tokens).
- Sensibilidad a los hiperparametros de entrenamiento: el mismo LoRA en pasada ordinaria obtiene 70,66 % con lr 1,5e-5 y KL 0,04, y 73,19 % con lr 2e-4 y KL 0,005.
- El umbral de disparo importa: la regla 0,90 (76,12 %) supera a la aleatoria (73,49 %) y a siempre bucle (74,65 %).
- No se han probado topes de una pasada extra ni superiores a dos.
- Las latencias de las variantes aleatoria y siempre bucle se midieron en A100 distintas, por lo que no son estrictamente comparables.
- Riesgo de alucinacion en dominios fuera de matematicas de nivel escolar: no hay evaluaciones de veracidad, seguridad ni sesgos.
- Modelo pequeno (2.043.409.408 parametros almacenados) con 112 descargas y 0 likes: validacion comunitaria practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
