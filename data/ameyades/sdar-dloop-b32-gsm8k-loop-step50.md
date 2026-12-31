# ameyades/sdar-dloop-b32-gsm8k-loop-step50

## Resumen

Parcae-SDAR (checkpoint global step 50) es un modelo experimental de generación de texto construido sobre el backbone congelado JetLM/SDAR-1.7B-Chat-b32. Lo desarrolla el usuario ameyades y su innovación principal es una LoRA de rango 32 aplicada en las capas 14-19 que se ejecuta únicamente en una pasada latente adicional cuando un paso de denoising cae por debajo de 0,90 de confianza, con un máximo de dos pasadas extra. El objetivo declarado es mejorar el razonamiento matemático en GSM8K sin modificar el backbone de 2.043.409.408 parámetros totales.

El modelo emplea una arquitectura de block diffusion (SDAR, block-diffusion, con bloques de 32 tokens y 32 pasos de denoising) combinada con remasking adaptativo low_confidence_dynamic, y se entrenó con GRPO y ajuste por KL. El checkpoint reporta 76,12% avg@3 en GSM8K con una longitud media de 212,8 tokens, frente al 71,90% avg@3 del backbone congelado con 247,8 tokens, aunque ese extra de rendimiento no se traslada a MATH-500 (49,73% frente a 49,93%).

Es relevante ahora por su enfoque poco habitual: en lugar de ampliar parámetros o contexto, introduce un mecanismo de bucle condicional sobre una LoRA pequeña que solo se activa cuando la confianza del paso es baja. El repo ocupa 4,1 GB, acumula 112 descargas y no dispone de licencia declarada, por lo que su uso comercial queda pendiente de aclaración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de block diffusion (SDAR), bloques de 32 tokens, 32 pasos de denoising, con bucle latente adaptativo condicional |
| Parametros totales | 2.043.409.408 |
| Parametros activos | No es MoE. LoRA de rango 32 en capas 14-19 (dimensión de adaptación no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers; requiere el paquete sdar_dloop para la decodificación) |

## Arquitectura y entrenamiento

El backbone SDAR-1.7B-Chat-b32 permanece congelado. La adaptación consiste en una LoRA de rango 32 en las capas 14-19 que se activa en una pasada latente extra cuando la confianza de un paso de denoising es inferior a 0,90. El mecanismo se llama Parcae-SDAR (dloop): permite como máximo dos pasadas extra. No se utiliza la llamada estándar `generate()` de Hugging Face; la decodificación se realiza con el paquete `sdar_dloop`, con remasking `low_confidence_dynamic` y una regla de inicio de bucle controlada por umbral de confianza.

El entrenamiento es de tipo GRPO con una penalización KL de peso 0,04 y tasa de aprendizaje 1,5e-5. Continuó desde un checkpoint intermedio durante 25 pasos adicionales, hasta el paso global 50 (la ruta `checkpoint-step-25` corresponde al paso 25 de esta segunda fase). Se emiten hashes SHA256 del backbone (probe64 `fac1a29ca61415d3dcd9675d` y completo `5c0de8985f8251103586c1a1`), lo que permite verificar que el backbone no se modificó. Otros hiperparámetros de entrenamiento, como el número de tokens o la composición del dataset, no están disponibles.

## Capacidades

- Generación de texto autoregresiva bloque a bloque mediante difusión por bloques (block diffusion), con longitud de bloque configurable (32 en la configuración reportada).
- Razonamiento matemático de nivel GSM8K: obtiene 76,12% avg@3 y 88,25% any@3 con el checked step 50.
- Razonamiento matemático más exigente (MATH-500): 49,73% avg@3, similar al backbone sin LoRA.
- Bucle adaptativo de baja confianza (Parçae-SDAR): hasta dos pasadas extra latentes cuando la confianza del paso cae por debajo de 0,90; se activa en aproximadamente el 46% de los pasos de denoising.
- Salida controlable mediante temperatura: temperatura 0 genera una única respuesta codiciosa; temperatura 1.0 reproduce las tres muestras reportadas.
- Conversacional en base al modelo base marcado como chat, aunque el ajuste se centra en matemáticas; no se documentan capacidades de tool calling, agentes ni multimodalidad.
- Multilenguaje: no disponible.

## Casos de uso

- Evaluación de investigación en decodificación: sirve para reproducir el benchmark de GSM8K paso 50 con el harness exacto (bloque 32, 32 pasos de denoising, remasking low_confidence_dynamic, umbral 0,90, temperatura 1.0, seed 42) y comparar la regla de bucle frente al backbone congelado.
- Comparación de políticas de bucle adaptativo: permite medir el efecto de sustituir el umbral 0,90 por una regla aleatoria (0,4622) o un bucle siempre activo (dos pasadas extra en cada paso) y analizar coste frente a precisión.
- Ajuste fino con LoRA en un backbone congelado: el repositorio sirve como caso de estudio de cuándo una LoRA pequeña con bucle condicional mejora una tarea concreta y cuándo no traslada el beneficio a nuevos dominios como MATH-500.
- Generación de soluciones matemáticas con control de longitud: con longitud media de 212,8 tokens frente a 247,8 del backbone, resulta útil en entornos que penalizan respuestas largas, aunque el sesgo hacia GSM8K debe limitar su uso.
- Pruebas de integración en pipelines de investigación: la decodificación mediante el paquete `sdar_dloop` y la CLI (`python -m sdar_dloop.generate`) permiten incorporar el checkpoint en experimentos reproducibles sobre GPU tipo A100 con la configuración reportada.
- Estudio de activación condicional y coste de latencia: comparar la latencia de 0,54 s (umbral 0,90), 0,63 s (regla aleatoria) y 0,45 s (bucle siempre activo) para evaluar compromisos de calidad y latencia en inferencia.
- Base para experimentos de ablación de LoRA: comparar la LoRA de este checkpoint con la misma LoRA aplicada en la pasada ordinaria (70,66%) o entrenada con otra tasa y KL (73,19%) para estudiar sensibilidad a hiperparámetros.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| GSM8K (avg@3) | paso global 50, umbral 0,90 | 76,12% |
| GSM8K (any@3) | paso global 50 | 88,25% |
| GSM8K (longitud media) | paso global 50 | 212,8 tokens |
| GSM8K (latencia) | paso global 50, umbral 0,90 | 0,54 s |
| GSM8K (avg@3) | backbone congelado | 71,90% |
| GSM8K (longitud media) | backbone congelado | 247,8 tokens |
| GSM8K (latencia) | backbone congelado | 0,31 s |
| GSM8K (avg@3) | LoRA en pasada ordinaria, misma tasa/KL | 70,66% |
| GSM8K (avg@3) | LoRA en pasada ordinaria, lr 2e-4, kl 0.005 | 73,19% |
| GSM8K (avg@3) | regla aleatoria, 46,19% de activación | 73,49% (0,66 pasadas extra por paso) |
| GSM8K (avg@3) | bucle siempre activo, 2 pasadas extra por paso | 74,65% |
| MATH-500 (avg@3) | paso global 50 | 49,73% |
| MATH-500 (avg@3) | backbone congelado | 49,93% |

Pruebas estadísticas reportadas: McNemar contra el modelo de 73,19% da empate en "resolver al menos una vez" (77 frente a 60 desacuerdos, p = 0,17), ventaja en dos de tres muestras (118 frente a 85, p = 0,024) y en las tres (203 frente a 137, p = 0,00041). El bucle se activó en el 46% de los pasos de denoising, con unas 0,88 pasadas extra por paso.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Con 2.043.409.408 parámetros en safetensors y un repo de 4,1 GB, el checkpoint en fp32 ocupa aproximadamente 8,2 GB y en fp16/bf16 aproximadamente 4,1 GB, sin contar caché KV ni el estado de denoising; estas cifras son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: el autor reporta medidas en A100 (una A100 por cada configuración de latencia). No se mencionan otras GPU.
- GPU de consumo: no hay datos que confirmen que quepa en una consumer GPU; por tamaño de pesos (unos 4,1 GB en bf16) cabría inicialmente en GPU con 8-16 GB, pero no está verificado.
- Opciones de despliegue: no se soporta `generate()` estándar de Hugging Face. La decodificación se hace a través del paquete `sdar_dloop` (CLI `python -m sdar_dloop.generate`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,54 s con umbral 0,90; 0,63 s con regla aleatoria; 0,45 s con bucle siempre activo; backbone congelado 0,31 s. El autor advierte que las latencias de regla aleatoria y bucle siempre activo se midieron cada una en su propia A100 y no son comparables en igualdad de máquina con la de 0,54 s. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parcae-SDAR step 50 | 2.043.409.408 | No disponible | 76,12% avg@3 (88,25% any@3) | 49,73% avg@3 | No disponible | Hugging Face, requiere `sdar_dloop` |
| JetLM/SDAR-1.7B-Chat-b32 (backbone congelado) | No disponible | No disponible | 71,90% avg@3 | 49,93% avg@3 | No disponible | Hugging Face |
| Parcae-SDAR LoRA en pasada ordinaria (mismo lr/KL) | No disponible | No disponible | 70,66% | No disponible | No disponible | Derivado del mismo repo |
| Parcae-SDAR LoRA en pasada ordinaria (lr 2e-4, kl 0.005) | No disponible | No disponible | 73,19% | No disponible | No disponible | Derivado del mismo repo |

No hay disponibles modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La mejora en GSM8K no se traslada a MATH-500: 49,73% frente al 49,93% del backbone congelado, lo que sugiere sobreajuste a la distribución de GSM8K.
- El uso comercial está condicionado: la licencia figura como "no disponible", por lo que no se puede asumir permiso de uso comercial ni redistribución.
- Decodificación no estándar: no funciona con `generate()` de Hugging Face; requiere el paquete `sdar_dloop` y una configuración específica (block-length 32, 32 pasos de denoising, remasking low_confidence_dynamic, umbral 0,90). Cualquier cambio en la configuración modifica los resultados.
- Idiosincrasia de la medida: las cifras dependen de un harness muy concreto (hasta 2.000 tokens nuevos, temperatura 1.0, top-p 1.0, top-k 0, tres muestras, seed 42, evaluación estricta con `\boxed{}`). Las cifras de latencia no son comparables en igualdad de máquina entre configuraciones.
- Estabilidad estadística: la ventaja frente al modelo de 73,19% es un empate en la métrica de "resolver al menos una vez" (p = 0,17) y solo alcanza significación en dos y tres de las tres muestras.
- Configuraciones extreme no probadas: un tope de una pasada extra y un tope superior a dos no se han ejecutado; no se conoce su efecto.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo, toxicidad, seguridad ni tasas de alucinación. El ajuste en matemáticas puede degradar otras capacidades del modelo base.
- Idiomas y contexto: no hay datos sobre idiomas soportados ni longitud de contexto; todo uso multilingüe o de contexto largo queda sin verificar.
- Número de descargas muy bajo (112) y sin likes, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step50
- Repositorio del autor con código y comparativa completa: https://github.com/drpheel/sdar_dloop
- Modelo base: JetLM/SDAR-1.7B-Chat-b32 (referencia de Hugging Face indicada en la model card; sin URL explícita en la información disponible)
- Ruta alternativa citada en la model card: ameyades/parcae-sdar-b32-gsm8k-step50
