# ameyades/parcae-sdar-b32-gsm8k-step75

## Resumen

Parcae-SDAR step 75 es un checkpoint de experimentacion de un modelo de generacion de texto basado en difusion por bloques (*block diffusion*), desarrollado por el usuario ameyades sobre el backbone congelado JetLM/SDAR-1.7B-Chat-b32. El modelo combina un backbone de 1.700 millones de parametros con un adaptador LoRA de bucle (*loop LoRA*) de 22 MB que se aplica de forma adaptativa cuando la confianza de la prediccion cae por debajo de 0.90. La idea central es un mecanismo de *looping* adaptativo: passadas adicionales de refinamiento solo se ejecutan cuando el modelo detecta incertidumbre, con un maximo de dos ciclos extra.

El checkpoint corresponde al paso 75 de un entrenamiento con GRPO partido del paso 50 (25 pasos adicionales, semilla 242, tasa de aprendizaje 1e-5, peso KL 0.04) y esta especializado en problemas de matematicas de primaria del conjunto GSM8K. Su relevancia radica en que muestra una via alternativa a los modelos autoregresivos: la decodificacion por difusion por bloques con remasking dinamico puede reducir latencia manteniendo un rendimiento competitivo (76,24 % de avg@3 en GSM8K) sin modificar los pesos del backbone.

Es un artefacto de investigacion, no un modelo de produccion: no usa la llamada `generate()` estandar de Hugging Face y requiere el paquete `sdar_dloop` para la decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion por bloques (block diffusion) y adaptador LoRA de bucle adaptativo; backbone congelado JetLM/SDAR-1.7B-Chat-b32 |
| Parametros totales | No disponible de forma verificada (el repo ocupa 4,1 GB; el adaptador loop LoRA pesa 22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base es conversacional; no se declaran idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` completo y `loop_adapter_step75.safetensors` como adaptador de 22 MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone `JetLM/SDAR-1.7B-Chat-b32`, que se mantiene completamente congelado (hashes SHA256 de sondeo y completos documentados en la model card: `fac1a29ca61415d3dcd9675d` para el probe64 y `5c0de8985f8251103586c1a1` para el backbone completo). Lo que se entrena es el *loop LoRA*: un adaptador de 22 MB que se reaplica en ciclos adicionales de refinamiento. El mecanismo de decodificacion es difusion por bloques con longitud de bloque 32, 32 pasos de denoising y estrategia de remasking `low_confidence_dynamic`. La pasada extra se activa solo si la confianza cae por debajo de 0.90 y se limita a dos ciclos adicionales como maximo.

El entrenamiento utiliza GRPO (Group Relative Policy Optimization) como algoritmo de optimizacion. Este checkpoint (step 75) continua desde el step 50 durante 25 pasos mas con semilla 242, tasa de aprendizaje 1e-5 y peso KL de 0.04. La model card senala que el step 50 es el checkpoint a citar (76,12 % avg@3) porque la diferencia de +0.13 puntos respecto al step 75 (76,24 %) no es estadisticamente significativa (z = 0.19). Ademas, se realizaron ablaciones del disparador de bucle sobre los pesos del step 50: un inicio aleatorio de pasada extra obtuvo 73,49 % y un bucle fijo de dos pasadas extra obtuvo 74,65 %, ambos por debajo del 76,12 % con umbral 0.90.

## Capacidades

- Generacion de texto y respuesta conversacional, heredada del modelo base JetLM/SDAR-1.7B-Chat-b32.
- Razonamiento matematico de primaria, evaluado especificamente en GSM8K (1.319 problemas de test).
- Refinamiento iterativo adaptativo: ejecuta pasadas extra de denoising por bloques solo cuando la confianza de los tokens esta por debajo de 0.90.
- Salida en formato `\\boxed{}` para respuestas numericas, con evaluacion estricta.
- Decodificacion greedy determinista con temperatura 0 y muestreo con temperatura 1.0, top-p 1.0 y top-k 0.
- Informacion sobre capacidades de tool calling, function calling, agentes o vision: no disponible en la documentacion proporcionada.

## Casos de uso

- Investigacion sobre decodificacion por difusion por bloques: permite comparar el rendimiento y la latencia de un modelo de difusion por bloques con *looping* adaptativo frente a generacion autoregresiva en descriptores de razonamiento similares (GSM8K).
- Evaluacion de tecnicas de inferencia adaptativa: sirve para reproduccir experimentos de "cuando refinar" (umbral de confianza 0.90) y medir su impacto frente a bucle fijo o inicio aleatorio, tal como se documenta en las ablaciones.
- Estudio de adaptadores LoRA de bucle: al mantener el backbone congelado, se puede analizar como un adaptador de solo 22 MB modifica la calidad de la decodificacion iterativa.
- Banco de pruebas para educacion matematica asistida: el 76,24 % avg@3 en GSM8K lo hace viable para estudios académicos sobre generacion de soluciones paso a paso, aunque no para produccion.
- Validacion de implementaciones de decodificacion personalizada: el modelo exige el comando `python -m sdar_dloop.generate` (no funciona con `generate()` estandar), lo que lo convierte en un caso de prueba para portar decodificacion de difusion por bloques a otros frameworks.
- Comparativas metodologicas de benchmarking: proporciona cifras reproducibles (temperatura 1.0, tres muestras, seed 42, se grading estricto `\\boxed{}`) utiles para publicaciones sobre evaluacion de modelos de razonamiento.

## Benchmarks y rendimiento

Datos publicados en la model card para GSM8K (1.319 problemas de test, tres muestras, grading estricto `\\boxed{}`, temperatura 1.0, block length 32, 32 denoising steps, umbral de confianza 0.90):

| Metrica | Valor |
|---|---|
| GSM8K avg@3 (step 75) | 76,24 % |
| GSM8K any@3 (step 75) | 87,64 % |
| Longitud media | 202,3 tokens |
| Latencia | 0,53 s |
| GSM8K avg@3 (step 50, checkpoint de referencia) | 76,12 % |
| Diferencia step 75 vs step 50 | +0,13 puntos (z = 0,19, no significativa) |
| Ablacion: inicio aleatorio de pasada extra (step 50) | 73,49 % avg@3 |
| Ablacion: bucle fijo de dos pasadas extra (step 50) | 74,65 % avg@3 |

No hay comparativa publicada con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica verificada. El repositorio completo ocupa 4,1 GB, por lo que con pesos en bf16 (4,1 GB en safetensors) se necesita en torno a ese tamano de memoria mas el sobrecoste de activaciones; no se puede confirmar sin el configuracion exacta del backbone.
- GPU recomendadas: no disponible. El comando de ejecucion usa `--device cuda`, sin precisar modelo de GPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo (4,1 GB), pero no se documenta GPU concreta ni cuantizacion probada.
- Opciones de despliegue: no usa vLLM, llama.cpp, Ollama ni TGI segun la documentacion. Requiere el paquete `sdar_dloop` con el comando `python -m sdar_dloop.generate` y no funciona con la llamada `generate()` estandar de transformers.
- Latencia y throughput: latencia media de 0,53 s por muestra reportada en GSM8K con la configuracion de 3 muestras. Throughput no disponible.

## Comparativa con modelos similares

No hay comparativa directa publicada en la informacion disponible. El checkpoint pertenece a la misma familia que su base (JetLM/SDAR-1.7B-Chat-b32) y su predecesor (step 50); no se dispone de datos de modelos alternativos con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido.
- Idiomas soportados no declarados; el modelo parece orientado a ingles por el conjunto GSM8K, pero no se confirma.
- La diferencia entre el step 75 y el step 50 no es estadisticamente significativa (z = 0,19); la propia model card indica que el step 50 es el checkpoint a citar.
- No es compatible con `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` externo (repositorio en GitHub), lo que anade dependencia de codigo de terceros.
- No hay datos sobre sesgos, alucinaciones, longitud de contexto real ni comportamiento fuera del dominio matematico.
- Artefacto de investigacion con 107 descargas y 0 likes; no se documenta estabilidad en produccion ni pruebas fuera de GSM8K.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir de la cifra de 1.7B del nombre del backbone sin confirmacion.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step75
- Repositorio de codigo y comparativa: https://github.com/drpheel/sdar_dloop
- Modelo base (referenciado en la model card): JetLM/SDAR-1.7B-Chat-b32
