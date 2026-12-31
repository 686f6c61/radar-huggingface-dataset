# ameyades/parcae-sdar-b32-gsm8k-step25

## Resumen

Parcae-SDAR (step 25) es un checkpoint de ajuste fino con GRPO sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. El modelo combina un backbone SDAR congelado con un adaptador LoRA de rango 32 aplicado en las capas 14 a 19, que solo se activa durante una pasada latente adicional cuando un paso de denoising cae por debajo de un umbral de confianza de 0,90. Se permiten como maximo dos pasadas extra.

El entrenamiento corresponde a los primeros 25 pasos de GRPO con tasa de aprendizaje 2e-5, peso KL de 0,04, semilla 42 y el conjunto de entrenamiento GSM8K (7.473 problemas). El modelo esta orientado a razonamiento matematico con decodificacion por difusion por bloques (block diffusion), y reporta un 74,70% de avg@3 en GSM8K, frente al 71,90% del modelo congelado en el mismo arnes de evaluacion.

Es relevante porque documenta una tecnica de computo adaptativo: el adaptador solo se ejecuta condicionalmente segun la confianza del paso de denoising, y el autor incluye ablaciones del disparador sobre los pesos del paso 50. El propio autor indica que el checkpoint a citar es el paso 50 y que este es un punto anterior de la misma ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (SDAR, sdar_dloop) con adaptador LoRA de rango 32 en capas 14-19 |
| Parametros totales | No disponible (recuento sin verificar; el autor no infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, `loop_adapter_step25.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del backbone SDAR-1.7B-Chat-b32, que se mantiene congelado durante todo el ajuste. Sobre el se aplica un adaptador LoRA de rango 32 en las capas 14 a 19 que solo entra en juego en una pasada latente extra cuando la confianza de un paso de denoising es inferior a 0,90, con un maximo de dos pasadas adicionales. El mecanismo de decodificacion es `low_confidence_dynamic` remasking con longitud de bloque 32 y 32 pasos de denoising. El autor publica hashes SHA256 del backbone (probe64 `fac1a29ca61415d3dcd9675d` y backbone completo `5c0de8985f8251103586c1a1`) para verificar que no se modifico.

El ajuste se realizo con GRPO durante 25 pasos, tasa de aprendizaje 2e-5, peso KL de 0,04, semilla 42, sobre GSM8K train (7.473 problemas). No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de GSM8K. El propio autor incluye ablaciones del disparador ejecutadas sobre los pesos del paso 50: un arranque aleatorio de la pasada extra obtuvo 73,49% avg@3 y un bucle constante de dos pasadas extra obtuvo 74,65%, ambos por debajo del 76,12% del disparador con umbral 0,90.

El modelo no utiliza la llamada estandar `generate()` de Hugging Face; la decodificacion se realiza mediante el paquete `sdar_dloop`.

## Capacidades

- Generacion de texto y razonamiento matematico orientado a problemas de aritmetica de varios pasos (GSM8K).
- Resolucion de problemas con respuesta final en formato `\boxed{}` (evaluacion estricta).
- Decodificacion por difusion por bloques con remasking dinamico guiado por confianza.
- Computo adaptativo: pasadas latentes adicionales condicionadas por umbral de confianza (hasta dos).
- Modo greedy (temperatura 0) y muestreo (temperatura 1.0; top-p 1.0, top-k 0) para generar varias respuestas por problema.
- Conversacional, segun los tags del modelo (`conversational`), heredado del chat base.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en razonamiento matematico: replicar el arnes de GSM8K (bloque 32, 32 pasos de denoising, umbral 0,90, tres muestras, semilla 42) para medir avg@3 y any@3 frente al backbone congelado (71,90%).
- Estudio de decodificacion adaptativa: comparar estrategias de disparo del adaptador (low_confidence_dynamic frente a arranque aleatorio o bucle fijo) reutilizando las ablaciones descritas por el autor.
- Investigacion sobre computo condicional en modelos de difusion: analizar el coste y beneficio de las pasadas latentes extra (hasta dos) cuando la confianza cae por debajo de 0,90, con latencia reportada de 0,55 s.
- Generacion de soluciones paso a paso con traza de razonamiento que termina en `\boxed{}`: util como generador de datos sinteticos de cadenas de razonamiento para entrenar correctores o verificadores de aritmetica.
- Prototipado de agentes de resolucion aritmetica con best-of-n: usar varias muestras a temperatura 1.0 (avg@3 74,70%, any@3 86,88%) y un verificador externo para seleccionar la mejor respuesta.
- Comparacion de metodos de ajuste de bajo rango sobre backbone congelado: el repositorio separa el adaptador LoRA de 22 MB (`loop_adapter_step25.safetensors`) del checkpoint completo (`model.safetensors`, 4,1 GB), lo que facilita aislar los efectos del adaptador.
- Replicacion de resultados: verificar con los SHA256 publicados del backbone (probe64 y completo) que el modelo base no fue modificado durante el ajuste.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| GSM8K avg@3 | 74,70% | Arnes: bloque 32, 32 pasos de denoising, umbral 0,90, max. 2.000 tokens nuevos, temperatura 1.0, seed 42, 1.319 problemas |
| GSM8K any@3 | 86,88% | Mismo arnes |
| Longitud media de respuesta | 217,1 tokens | Mismo arnes |
| Latencia | 0,55 s | Mismo arnes |
| Modelo congelado (mismo arnes) | 71,90% | Referencia del backbone sin adaptador |
| Ablacion: arranque aleatorio de pasada extra (pesos paso 50) | 73,49% avg@3 | Ejecutada sobre pesos del paso 50 |
| Ablacion: dos pasadas extra siempre (pesos paso 50) | 74,65% avg@3 | Ejecutada sobre pesos del paso 50 |
| Disparador 0,90 (pesos paso 50) | 76,12% avg@3 | Ejecutada sobre pesos del paso 50 |

## Requisitos de hardware

- VRAM estimada: no disponible. El autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del recuento de parametros. El repo ocupa 4,1 GB en disco, pero no se confirma el tamano real del modelo.
- GPU recomendadas: no disponible; la ejecucion de ejemplo usa `--device cuda`.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Despliegue: la decodificacion se realiza con el paquete `sdar_dloop` (`python -m sdar_dloop.generate`) con opciones `--adaptive-loop`, `--block-length 32`, `--denoising-steps 32`, `--confidence-threshold 0.90`, `--strategy low_confidence_dynamic`, `--num-extra-loops 2`. No se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia: 0,55 s reportada bajo el arnes de evaluacion; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K avg@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR b32 GSM8K step 25 | No disponible | No disponible | 74,70% | No disponible | Hugging Face (ameyades/parcae-sdar-b32-gsm8k-step25) |
| JetLM/SDAR-1.7B-Chat-b32 (backbone congelado) | 1,7B (por nombre del modelo) | No disponible | 71,90% (mismo arnes) | No disponible | Hugging Face (JetLM/SDAR-1.7B-Chat-b32) |
| Parcae-SDAR step 50 | No disponible | No disponible | 76,12% | No disponible | No disponible |

Datos de otros modelos de la misma categoria: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es un punto intermedio (paso 25 de GRPO); el propio autor indica que el checkpoint a citar es el paso 50, que obtiene 76,12% avg@3.
- Licencia no disponible: el uso comercial queda sin definicion legal hasta que el autor o el modelo base especifiquen condiciones.
- Idiomas no disponibles: no se puede garantizar el comportamiento fuera del dominio evaluado (GSM8K en ingles).
- Riesgo de alucinacion no medido; no hay evaluaciones de factualidad ni de seguridad en la informacion disponible.
- No se usa la llamada estandar `generate()` de Hugging Face: la integracion requiere el paquete `sdar_dloop` y sus parametros de decodificacion especificos.
- Los resultados reportados dependen del arnes concreto (bloque 32, 32 pasos, umbral 0,90, max. 2.000 tokens, temperatura 1.0, seed 42) y no son comparables directamente con otros formatos de evaluacion.
- Las ablaciones del disparador se realizaron sobre los pesos del paso 50, no sobre los de este checkpoint (paso 25).
- El recuento de parametros no esta verificado y el tamanio del repo (4,1 GB) no debe usarse para estimar los requisitos de VRAM.
- No se documentan sesgos conocidos; los datos de entrenamiento se limitan a GSM8K train (7.473 problemas), lo que restringe la generalizacion fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Repositorio de codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
