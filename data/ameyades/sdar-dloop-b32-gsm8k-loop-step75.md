# ameyades/sdar-dloop-b32-gsm8k-loop-step75

## Resumen

SDAR-DLoop B32 GSM8K step 75 es un checkpoint de texto generativo desarrollado por el usuario de Hugging Face ameyades, obtenido al continuar el ajuste del modelo base JetLM/SDAR-1.7B-Chat-b32 durante 25 pasos adicionales (desde el paso 50) sobre el conjunto de matematicas GSM8K. El modelo combina una arquitectura de difusion por bloques (block-diffusion) con un mecanismo de bucle adaptativo (DLoop) implementado mediante un adaptador LoRA de 22 MB, de modo que el backbone permanece congelado y el aprendizaje se concentra en el adaptador.

La innovacion principal es la decodificacion adaptativa: el modelo ejecuta una pasada extra unicamente cuando su confianza queda por debajo de un umbral de 0,90, con un maximo de dos pasadas adicionales. Segun la model card, este esquema obtiene un 76,24 % de avg@3 en GSM8K (87,64 % any@3), con una longitud media de 202,3 tokens y una latencia de 0,53 s, frente a estrategias de bucle fijo o aleatorio que rinden menos.

Es relevante ahora porque publica los pesos junto con un pipeline de decodificacion propio (`sdar_dloop.generate`) en lugar de usar `generate()` estandar de Hugging Face, lo que lo convierte en un caso interesante para investigadores que exploran decodificacion no autoregresiva y razonamiento matematico en modelos de menos de 2.000 millones de parametros. El checkpoint no es el recomendado para citar: la propia model card indica que el paso 50 (76,12 %) es la referencia, ya que la mejora del paso 75 (+0,13 puntos, z = 0,19) no es estadisticamente significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (SDAR) con bucle adaptativo DLoop sobre LoRA; backbone congelado |
| Parametros totales | No disponible de forma verificada; el nombre del modelo base indica 1,7B y el recuento del repositorio no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` completo y `loop_adapter_step75.safetensors` de 22 MB) |

## Arquitectura y entrenamiento

El modelo parte de JetLM/SDAR-1.7B-Chat-b32, un backbone de difusion por bloques con bloques de longitud 32 y 32 pasos de desruido. Sobre ese backbone congelado se entrena un adaptador LoRA de 22 MB, denominado loop adapter, que es lo unico que aprende. La decodificacion se realiza con estrategia `low_confidence_dynamic` de remasking: se ejecuta una pasada extra solo si la confianza cae por debajo de 0,90, con un maximo de dos pasadas adicionales. El checkpoint se ha afinado con GRPO (KL weight 0,04, learning rate 1e-5, semilla 242) y los hashes SHA256 del backbone (probe64 `fac1a29ca61415d3dcd9675d`, completo `5c0de8985f8251103586c1a1`) permiten verificar su integridad.

El entrenamiento publicado es el paso 75, continuación durante 25 pasos adicionales del paso 50. No se dispone de informacion alternativa sobre el numero total de tokens de entrenamiento, la composicion del dataset (mas alla de GSM8K para el ajuste) ni sobre estadisticas del proceso de RLHF/DPO. La innovacion tecnica clave es el bucle adaptativo: la model card reporta ablaciones sobre los pesos del paso 50 donde un inicio aleatorio de la pasada extra obtiene 73,49 % avg@3 y un bucle fijo de dos pasadas 74,65 %, ambos por debajo del 76,12 % del umbral 0,90.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel GSM8K, evaluados con calificacion estricta de `\boxed{}`.
- Razonamiento de multiples pasos mediante el mecanismo de bucle adaptativo DLoop.
- Decodificacion por difusion por bloques (block length 32, 32 pasos de desruido), no autoregresiva en el sentido clasico.
- Muestreo configurable: temperatura 0 para respuesta greedy unica y temperatura 1,0 con top-p 1,0 y top-k 0 para las tres muestras reportadas.
- Conversacion multi-turno segun el tag `conversational` heredado del modelo base.
- Compatibilidad declarada con `transformers` (requiere el paquete `sdar_dloop` para la generacion).
- Endpoints compatibles segun el tag `endpoints_compatible`.
- No disponible: tool calling, uso de agentes, capacidades multilingues, vision, audio o modo de pensamiento explicito.

## Casos de uso

- Evaluacion comparativa de decodificacion: el modelo permite reproducir el protocolo de harness (block length 32, 32 pasos de desruido, remasking `low_confidence_dynamic`, umbral 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, tres muestras) para contrastar estrategias de bucle fijo frente a adaptativo.
- Investigacion en difusion por bloques: sirve como punto de partida para estudiar como el bucle adaptativo afecta la calidad de generacion con un backbone congelado de ~1,7B parametros.
- Ajuste fino sobre dominios matematicos: el adaptador LoRA de 22 MB se puede reentrenar con GRPO sobre conjuntos especificos (GSM8K, problemas aritmeticos) manteniendo el backbone fijo, lo que reduce el coste de personalizacion.
- Analisis de umbral de confianza: permite construir curvas de rendimiento frente a umbral (0,90 frente a alternativas) y comparar con los valores publicados de 76,24 % avg@3 y 87,64 % any@3.
- Prototipado en entornos sin llamada estandar a `generate()`: su pipeline `sdar_dloop.generate` es util cuando se necesita un esquema de muestreo no autoregresivo con control explicito de pasadas adicionales.
- Estudio de latencia y longitud de salida: con 202,3 tokens de media y 0,53 s de latencia, es adecuado para caracterizar el compromiso entre calidad (avg@3) y coste computacional en decodificacion no autoregresiva.
- Generacion de razonamientos matematicos verificables: la salida en formato `\boxed{}` simplifica la extraccion y el grading automatizado en pipelines de evaluacion.

## Benchmarks y rendimiento

| Benchmark | Step 75 | Step 50 (referencia citada) | Ablacion: inicio aleatorio | Ablacion: bucle fijo 2 pasadas |
|---|---|---|---|---|
| GSM8K avg@3 | 76,24 % | 76,12 % | 73,49 % | 74,65 % |
| GSM8K any@3 | 87,64 % | No disponible | No disponible | No disponible |
| Longitud media | 202,3 tokens | No disponible | No disponible | No disponible |
| Latencia | 0,53 s | No disponible | No disponible | No disponible |

Protocolo del benchmark: 1.319 problemas de test de GSM8K, block length 32, 32 pasos de desruido, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, calificacion estricta `\boxed{}`, semilla 42. La diferencia emparejada del paso 75 frente al paso 50 es de +0,13 puntos con z = 0,19, es decir, no estadisticamente significativa. Las ablaciones se realizaron sobre los pesos del paso 50. No se han publicado resultados de MMLU, HumanEval u otros benchmarks fuera de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,1 GB, pero la model card advierte que el recuento de parametros no esta verificado y no se deben inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la documentacion; el comando de ejemplo usa `--device cuda`.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: paquete `sdar_dloop` (comando `python -m sdar_dloop.generate`) con dependencia de `transformers` y CUDA; endpoint compatible segun los tags. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 0,53 s en la configuracion de evaluacion (tres muestras, hasta 2.000 tokens nuevos, temperatura 1,0). Throughput no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria o tamano.

## Limitaciones y advertencias

- El paso 75 no es el checkpoint recomendado para citar: la mejora sobre el paso 50 (+0,13 puntos, z = 0,19) no es estadisticamente significativa y la propia model card indica que el paso 50 es la referencia.
- La decodificacion depende del paquete externo `sdar_dloop`; el modelo no funciona con `generate()` estandar de Hugging Face.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de VRAM ni tamano de pesos a partir de el.
- No se documentan sesgos conocidos ni tasas de alucinacion; el ajuste se limita a GSM8K, por lo que cabe esperar menor calidad fuera de matematicas escolares.
- No hay informacion sobre licencia, lo que impide confirmar el uso comercial y obliga a consultar el repositorio del backbone.
- No hay informacion sobre idiomas soportados ni longitud de contexto, por lo que no se puede garantizar comportamiento multilingue ni conversaciones largas.
- El comando de ejemplo referencia `--model-dir ameyades/parcae-sdar-b32-gsm8k-step75`, mientras que el repositorio publicado es `ameyades/sdar-dloop-b32-gsm8k-loop-step75`; conviene verificar la ruta antes de ejecutar.
- El tag `endpoints_compatible` esta presente, pero no se detalla ninguna configuracion de despliegue en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step75
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
