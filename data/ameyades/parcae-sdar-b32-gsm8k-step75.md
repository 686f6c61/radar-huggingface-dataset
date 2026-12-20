# ameyades/parcae-sdar-b32-gsm8k-step75

## Resumen

Parcae-SDAR step 75 es un checkpoint de ajuste fino mediante GRPO sobre el modelo JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. Se trata de un modelo de generacion de texto con arquitectura de difusion por bloques (block-diffusion), orientado a razonamiento matematico y evaluado especificamente sobre el conjunto de problemas GSM8K. El checkpoint corresponde al paso 75 de un entrenamiento que continua desde el paso 50 durante 25 pasos adicionales, manteniendo el backbone congelado y entrenando unicamente un adaptador LoRA de bucle (loop LoRA) de 22 MB.

La relevancia de este modelo reside en su mecanismo de decodificacion adaptativa: el modelo puede ejecutar pasadas adicionales de denoising solo cuando la confianza de la prediccion cae por debajo de un umbral de 0,90, con un maximo de dos pasadas extra. Este enfoque busca mejorar la precision en tareas de razonamiento matematico sin incrementar de forma lineal el coste computacional. El modelo alcanza un 76,24% de avg@3 en GSM8K con una latencia media de 0,53 segundos y una longitud media de 202,3 tokens.

Es importante senalar que este repositorio contiene unicamente los pesos: la logica de decodificacion reside en el paquete `sdar_dloop` y no utiliza la llamada estandar `generate()` de Hugging Face. El autor indica que el checkpoint de referencia para citar es el paso 50 (76,12%), ya que la diferencia entre ambos es de +0,13 puntos con z = 0,19, lo que no resulta estadisticamente significativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (sdar_dloop) con backbone transformer congelado y loop LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base se denomina SDAR-1.7B-Chat-b32, pero no se infiere tamano de pesos a partir de la etiqueta) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors completo y loop_adapter_step75.safetensors de 22 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de difusion por bloques (block-diffusion) denominada SDAR, con un backbone transformer congelado y un adaptador LoRA de bucle que es lo unico que aprende durante el ajuste. La decodificacion se realiza mediante un proceso de denoising con longitud de bloque 32 y 32 pasos de denoising, usando una estrategia de remasking `low_confidence_dynamic`. El mecanismo de bucle adaptativo ejecuta pasadas adicionales unicamente cuando la confianza cae por debajo de 0,90, con un maximo de dos pasadas extra.

El entrenamiento se realiza mediante GRPO (Group Relative Policy Optimization), un metodo de optimizacion de politicas basado en grupos. El checkpoint step 75 continua desde el step 50 durante 25 pasos adicionales con semilla 242, tasa de aprendizaje 1e-5 y peso KL de 0,04. El backbone permanece congelado: el LoRA es lo que aprende y el bucle es el mecanismo que lo aplica. El autor proporciona hashes SHA256 del backbone (probe64 `fac1a29ca61415d3dcd9675d` y backbone completo `5c0de8985f8251103586c1a1`) para verificar que no se modifico.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del modelo base.
- Razonamiento matematico: evaluado especificamente en GSM8K con un 76,24% de avg@3 y 87,64% de any@3.
- Decodificacion adaptativa con pasadas extra condicionadas a un umbral de confianza de 0,90.
- Generacion con temperatura 0 (respuesta greedy unica) y temperatura 1,0 (tres muestras, segun la evaluacion reportada).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, capacidades multilingues, vision o audio.

## Casos de uso

- Resolucion de problemas matematicos de primaria y secundaria: el modelo esta ajustado especificamente sobre GSM8K y puede resolver problemas aritmeticos de varios pasos con una precision del 76,24% en avg@3, adecuado para sistemas de tutoria automatizada o generacion de soluciones paso a paso.
- Evaluacion de tecnicas de decodificacion adaptativa: el mecanismo de bucle condicionado a confianza lo convierte en un banco de pruebas para investigar el equilibrio entre precision y coste computacional en modelos de difusion.
- Generacion de respuestas con coste variable: al ejecutar pasadas extra solo bajo un umbral de confianza, puede integrarse en pipelines donde se prioriza la latencia en casos faciles y se acepta mayor coste en casos dificiles.
- Investigacion en RL para modelos de difusion: el uso de GRPO con backbone congelado y LoRA de bucle sirve como referencia reproducible para experimentos de optimizacion de politicas en arquitecturas de difusion.
- Generacion de texto conversacional de proposito general: el modelo base es de chat, por lo que puede emplearse en conversaciones multi-turno, aunque no se han publicado evaluaciones fuera de GSM8K.
- Benchmarking de checkpoints intermedios: el repositorio documenta la comparacion entre step 50 y step 75, util para estudiar la estabilidad del entrenamiento y la significancia estadistica de las mejoras.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | avg@3 | 76,24% |
| GSM8K | any@3 | 87,64% |
| GSM8K (step 50) | avg@3 | 76,12% |
| Diferencia step 75 vs step 50 | puntos | +0,13 (z = 0,19) |
| Longitud media de respuesta | tokens | 202,3 |
| Latencia media | segundos | 0,53 |

El harness de evaluacion completo usa: longitud de bloque 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, correccion estricta con `\boxed{}` y semilla 42. avg@3 es la media sobre las tres muestras en los 1.319 problemas de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base se denomina SDAR-1.7B-Chat-b32, pero el autor advierte que el recuento de parametros del repo no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta mediante el paquete `sdar_dloop` con el comando `python -m sdar_dloop.generate`, usando `--device cuda`. No utiliza la llamada `generate()` estandar de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 0,53 segundos por respuesta en GSM8K, segun el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 75 | No disponible (base 1.7B) | No disponible | 76,24% avg@3 | No disponible | Hugging Face (88 descargas) |
| Parcae-SDAR step 50 | No disponible (base 1.7B) | No disponible | 76,12% avg@3 | No disponible | Mismo proyecto |
| SDAR-1.7B-Chat-b32 | 1.7B (segun nombre) | No disponible | No disponible | No disponible | JetLM |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada. La unica comparacion documentada es entre los checkpoints step 50 y step 75 del mismo proyecto.

## Limitaciones y advertencias

- La diferencia de rendimiento entre step 75 y step 50 (+0,13 puntos, z = 0,19) no es estadisticamente significativa; el autor recomienda citar el step 50 como checkpoint de referencia.
- La evaluacion se limita a GSM8K; no hay datos publicados sobre otros benchmarks, idiomas o tareas.
- No se utiliza la llamada `generate()` estandar de Hugging Face; el despliegue requiere el paquete `sdar_dloop` y su logica de decodificacion especifica.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no estan disponibles.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir de la etiqueta del modelo base.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- El modelo es un checkpoint intermedio de investigacion (step 75 de un entrenamiento GRPO), no un modelo de produccion validado.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step75
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
