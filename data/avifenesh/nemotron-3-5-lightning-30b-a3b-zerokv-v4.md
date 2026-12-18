# Avifenesh/Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4

## Resumen

Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4 es una cabeza de decodificación especulativa (draft head) de 85,2 millones de parámetros publicada por Avifenesh como entrada para la competición White Circle Halo. No es un modelo generativo completo: se acopla al modelo objetivo congelado nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 y predice tokens candidatos que el objetivo verifica, acelerando la inferencia sin modificar los pesos del modelo base.

La innovación principal es ZeroKV: el drafter lee las claves y valores del objetivo congelado en las capas 19, 26, 33 y 42, y usa como segunda entrada el estado oculto final nueve capas después de la última capa de atención. De este modo no mantiene un historial KV propio por petición, lo que libera memoria para admitir más solicitudes concurrentes en el servidor. El repositorio ocupa 0,4 GB y contiene 61 tensores en safetensors.

Es relevante porque propone una alternativa ligera y entrenable por separado para acelerar modelos MoE grandes en despliegue con vLLM, con mediciones publicadas de throughput y una licencia OpenMDW 1.1 compatible con los términos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de decodificación especulativa sobre objetivo Nemotron-H (híbrido transformer/SSM); lee KV del objetivo en capas 19, 26, 33 y 42 más estado oculto final |
| Parámetros totales | 85.157.376 (61 tensores en model.safetensors) |
| Parámetros activos | No aplica (el drafter no es MoE; el objetivo 30B-A3B sí lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del drafter en safetensors; el objetivo se usa en BF16) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (bajo los términos del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es una red ligera de cuatro capas que consume dos señales del objetivo congelado: las claves y valores de las capas 19, 26, 33 y 42, y el estado oculto final tomado nueve capas después de la última capa de atención. Al no mantener KV propio por petición, el coste de memoria del drafter es mínimo y el espacio se reserva para pesos, memoria de trabajo y verificación del objetivo. Existe un archivo opcional arm2 que añade un lector SSM como ablación separada.

El entrenamiento se realizó en Halo con cuatro ejecuciones SFT con semilla 42. El precursor de seis capas se entrenó durante 350 y 1.100 actualizaciones; después se conservaron cuatro capas, se eliminaron los lectores SSM, se añadió realimentación de tokens y se entrenó durante 550 y 1.650 actualizaciones adicionales. El conjunto de datos Avifenesh/nemotron-tether-30b-replay contiene 18.494 filas fusionadas y 15.352 hashes de prompt distintos.

## Capacidades

- Decodificación especulativa: genera tokens candidatos que el modelo objetivo verifica, acelerando la generación.
- Lectura de KV del objetivo congelado en cuatro capas concretas (19, 26, 33 y 42) sin historial KV propio.
- Uso del estado oculto final del objetivo como segunda entrada.
- Integración con vLLM (probado en vLLM 0.32.0) para servicio de inferencia.
- Modo dinámico de número de tokens especulados (Dynamic Tether) y modo fijo (K=2, K=6).
- Realimentación de tokens durante el entrenamiento para mejorar la coherencia del drafter.
- No es un modelo de propósito general: no genera texto por sí solo ni soporta tool calling, agentes o visión de forma nativa.

## Casos de uso

- Servicio de inferencia de alto rendimiento con vLLM: acoplar el drafter al objetivo Nemotron 3.5 Lightning 30B para aumentar el throughput de generación en producción; en el barrido de 116 cargas de trabajo, Dynamic Tether alcanzó 688,83 tok/s geométricos frente a 531,44 tok/s de Plain.
- Atención al cliente con muchas peticiones concurrentes: al no mantener KV propio por petición, el drafter deja más bloques KV disponibles para el objetivo; con K=2 fijo se retuvieron 1.938 de los 1.980 bloques KV de Plain.
- Evaluación de técnicas de decodificación especulativa: el repositorio incluye scripts de reproducción (eval16.sh) y notas para comparar configuraciones K fijo y dinámico sobre 16 prompts reservados.
- Investigación en compresión de estado de drafters: ZeroKV sirve como base para estudiar lectores de KV y ablaciones con lectores SSM (archivo arm2).
- Despliegue en GPU de 96 GB: el flujo de referencia se ejecuta en una RTX PRO 6000 con la imagen Halo 1.3.0 Blackwell, adecuado para entornos de laboratorio con un solo acelerador.
- Benchmarking de latencia y throughput en pipelines de generación: permite medir la ganancia de 2,016× en tok/s de decodificación (81,818 ± 0,529 frente a 40,585 ± 0,158) sobre prompts reservados de hasta 128 tokens nuevos.

## Benchmarks y rendimiento

| Métrica | Tether (K=6 fijo) | Plain | Notas |
|---|---|---|---|
| Tokens de decodificación por segundo | 81,818 ± 0,529 | 40,585 ± 0,158 | Tres ejecuciones emparejadas, 16 prompts reservados, hasta 128 tokens nuevos |
| Coincidencia de salida completa | 6 de 16 por ejecución | — | No establece equivalencia de salida |
| Mayor diferencia de log-probabilidad en el primer split | 1,25 | — | Por encima del umbral diagnóstico de 1,0 |
| Throughput geométrico en vLLM 0.32.0 (116 cargas) | 688,83 tok/s (Dynamic Tether) | 531,44 tok/s | DSpark: 666,89 tok/s |
| Bloques KV retenidos (K=2 fijo) | 1.938 de 1.980 | — | — |

## Requisitos de hardware

- VRAM para el drafter: el repositorio ocupa 0,4 GB en safetensors; los pesos del drafter son de 85,2 M de parámetros.
- VRAM para el objetivo: se requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 en BF16, que domina el consumo de memoria.
- GPU de referencia: una RTX PRO 6000 de 96 GB con la imagen Halo 1.3.0 Blackwell.
- GPU consumer: no disponible; el objetivo de 30B en BF16 no cabe en GPUs consumer habituales.
- Despliegue: vLLM (probado en 0.32.0) y el flujo Halo del repositorio; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81,818 tok/s de decodificación con K=6 fijo frente a 40,585 tok/s de Plain en el entorno de prueba; 688,83 tok/s geométricos con Dynamic Tether en el barrido de vLLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4 | Drafter especulativo ZeroKV | 85,2 M (drafter) | No disponible | 81,818 tok/s decodificación (K=6) | OpenMDW 1.1 |
| DSpark | Drafter especulativo | No disponible | No disponible | 666,89 tok/s geométricos en vLLM | No disponible |
| Plain (sin drafter) | Objetivo sin especulación | 30B totales (A3B activos) | No disponible | 531,44 tok/s geométricos en vLLM | Términos del modelo base NVIDIA |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo BF16 de NVIDIA y no genera texto por sí solo.
- El resultado de 2,016× de throughput no establece equivalencia de salida; la mayor diferencia de log-probabilidad en el primer split fue 1,25, por encima del umbral de 1,0.
- Solo coincidió con la salida completa de Plain en 6 de 16 prompts reservados por ejecución.
- Los pesos del objetivo siguen siendo propiedad de NVIDIA y se rigen por sus términos; la licencia OpenMDW 1.1 se aplica al drafter bajo esos términos.
- No hay datos publicados de idiomas soportados, longitud de contexto ni cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una entrada de competición, no un artefacto con adopción contrastada.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-ZeroKV-v4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup: https://huggingface.co/spaces/Avifenesh/nemotron-tether
- Notas de reproducción: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/tether/README.md
- Envío: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/submission.yaml
- Rama de envío: https://github.com/avifenesh/halo/tree/ft-nemotron-dualstate
- Cabeza medida: https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether/tree/81170f80ea4cfa4ba1673ca0183212a47ddf0fe7
- Dataset: https://huggingface.co/datasets/Avifenesh/nemotron-tether-30b-replay
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
