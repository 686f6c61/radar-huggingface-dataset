# GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM

## Resumen

Muse Glimmer 1.5 30B INT4 assistant vLLM es un drafter (modelo borrador) comunitario de decodificacion especulativa para vLLM, derivado del asistente INT4 oficial de Meta para la familia Muse Glimmer 1.5 30B. Lo publica el usuario GuilhermeCBR y no esta respaldado ni afiliado a Meta. Su funcion es acelerar la inferencia de los checkpoints INT4-vLLM e INT4-Hybrid de la misma familia, generando tokens candidatos que el modelo objetivo valida en paralelo.

El modelo conserva intactos los codigos de 4 bits y los offsets originales de Meta, pero reorganiza el layout de pesos (36 matrices, escalas repetidas a grupos de 128, offsets fraccionarios almacenados como `weight_offset_corr`) para que vLLM lo cargue con el kernel Marlin en lugar de un lector personalizado. Requiere el parche `0001` del repositorio `muse-glimmer-1.5-int4-vllm-ampere` del autor.

Su relevancia es practica: con siete tokens de borrador y dos tarjetas graficas, alcanza 1,78 tokens por paso frente a los 1,72 del drafter oficial de Meta en la misma sesion, con un peso de solo 1,67 GiB. Es una pieza de infraestructura de inferencia, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3 segun las etiquetas del repositorio); drafter de decodificacion especulativa DFlash-2 |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; el fichero safetensors pesa 1,67 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (codigos de 4 bits de Meta, escalas en BF16 repetidas a grupos de 128, offsets como `weight_offset_corr` en float32); configuracion `compressed-tensors` en `config.json` |
| Idiomas soportados | No disponible (la evaluacion del proyecto incluye ingles y portugues de Brasil) |
| Licencia | Apache-2.0 (con la politica de uso de Meta aplicable) |
| Formato de pesos | safetensors (1,8 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificacion especulativa basado en la arquitectura DFlash-2, pensado para acompanar a un modelo objetivo de mayor tamano dentro de vLLM. No se ha entrenado desde cero: sus pesos derivan del asistente INT4 de Meta para Muse Glimmer 1.5 30B, y el trabajo del autor consiste en una conversion de layout sin recuantizar los codigos de 4 bits.

Los cambios respecto a los ficheros originales son: codigos empaquetados como palabras int32, escalas convertidas a BF16 y repetidas al grupo del kernel (128), offsets sustituidos por `weight_offset_corr` y un `quantization_config` de compressed-tensors en `config.json`. El sobrecoste de tamano frente al drafter INT4 de Meta es de 0,04 GiB (1,67 frente a 1,63 GiB). No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de tokens de borrador para decodificacion especulativa en vLLM, validados por un modelo objetivo INT4-vLLM o INT4-Hybrid.
- Aceleracion de generacion de prosa y de codigo: 1,78 tokens por paso con siete tokens de borrador en dos tarjetas, frente a 1,72 del drafter de Meta.
- Integracion con el kernel Marlin de vLLM mediante el parche `0001` del repositorio del autor.
- Compatibilidad con despliegue en paralelo de tensor (tensor parallel) en configuraciones multi-GPU.
- No es un modelo de proposito general: no se documentan capacidades de razonamiento autonoma, tool calling, agentes, vision ni modo de pensamiento.
- Capacidades multilingues: no disponibles; las pruebas del proyecto cubren prosa y codigo en ingles y portugues de Brasil.

## Casos de uso

- Aceleracion de servidores vLLM en produccion: usar este drafter junto a Muse-Glimmer-1.5-30B-INT4-vLLM para reducir la latencia de decodificacion por token en despliegues con dos o cuatro RTX 3090, donde el proyecto reporta 95/333 tok/s (prosa/codigo) con dos tarjetas y 82-83/203 tok/s con cuatro.
- Generacion de codigo asistida de baja latencia: el proyecto mide 333 tok/s en codigo con dos RTX 3090 en paralelo de tensor 2, lo que lo hace adecuado para autocompletado en IDE o pipelines de generacion de codigo donde el tiempo por token es critico.
- Inferencia sobre hardware Ampere: al usar el layout de Marlin, permite decodificacion especulativa en GPUs Ampere (RTX 3090) donde el asistente NVFP4 de Meta no se ejecuta de forma nativa.
- Evaluacion comparativa de drafters: sirve como referencia para medir el impacto de distintos borradores (INT4 frente a NVFP4) sobre el mismo modelo objetivo en condiciones controladas.
- Despliegue con vision: compatible con el checkpoint INT4-Hybrid con torre de vision cargada, segun las mediciones del proyecto en configuracion tensor parallel 2 x pipeline parallel 2.
- Reproduccion de experimentos de decodificacion especulativa: el repositorio del autor publica las mediciones de calidad (top-1, perplejidad, KL frente a BF16) y velocidad de toda la familia, lo que permite reproducir y auditar los resultados.

## Benchmarks y rendimiento

Los datos disponibles corresponden al drafter y a la familia de checkpoints del proyecto. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este drafter concreto.

| Metrica | Valor |
|---|---|
| Tokens por paso (7 tokens de borrador, 2 tarjetas, prosa) | 1,78 (INT4-vLLM) |
| Tokens por paso del drafter de Meta (misma sesion) | 1,72 |
| Tokens por paso (INT4-Hybrid) | No disponible |
| Tamano del safetensors | 1,67 GiB |
| Diferencia de tamano frente al drafter INT4 de Meta | +0,04 GiB |

Contexto de la familia (modelo objetivo, no el drafter):

| Modelo | GiB | GSM8K | 2x RTX 3090 prose/code (tok/s) | 4x RTX 3090 prose/code (tok/s) |
|---|---:|---:|---|---|
| Meta BF16 | 55,46 | 0,9750 | No cabe | 34-35 / 103 |
| Meta INT4 | 14,92 | 0,9727 | 79 / 324 | No medido |
| INT4-vLLM | 15,51 | No medido | 95 / 333 | 82-83 / 203 |
| INT4-Hybrid | 16,64 | 0,9719 | 84 / 231 | 74-104 / 193 |
| W4 | 16,99 | 0,9727 | 99 / 277 | 80-84 / 237 |
| W8 | 29,39 | 0,9750 | No medido | 61-64 / 126 |

Las velocidades son decodificacion de una sola peticion con el drafter DFlash-2; las columnas de dos y cuatro tarjetas no son comparables entre si. GSM8K se evaluo con 1.319 preguntas y una ejecucion por checkpoint.

## Requisitos de hardware

- VRAM del drafter: 1,67 GiB de pesos en safetensors; el consumo total depende del modelo objetivo, no solo del borrador.
- Modelo objetivo asociado: INT4-vLLM ocupa 15,51 GiB y INT4-Hybrid 16,64 GiB, por lo que el conjunto completo requiere dos GPUs de 24 GB o mas.
- GPUs recomendadas: RTX 3090 (Ampere) en configuracion 2x o 4x; el proyecto usa tensor parallel 2 y pipeline parallel 2. No hay datos para A100, H100 ni otras arquitecturas.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) en pareja o cuarteto; no se documenta ejecucion en una sola tarjeta de consumo.
- Opciones de despliegue: vLLM con el parche `0001` del repositorio `muse-glimmer-1.5-int4-vllm-ampere`; usa el kernel Marlin. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 95/333 tok/s (prosa/codigo) con 2x RTX 3090 e INT4-vLLM; 82-83/203 tok/s con 4x RTX 3090. Con 7 tokens de borrador se alcanzan 1,78 tokens por paso.

## Comparativa con modelos similares

| Modelo | Tamano | Layout | Uso | Rendimiento |
|---|---:|---|---|---|
| Meta INT4 assistant | 1,63 GiB | Original de Meta | Drafter para INT4 con plugin comunitario | 1,72 tokens/paso |
| Este drafter (INT4-assistant-vLLM) | 1,67 GiB | Marlin / INT4-vLLM | Drafter para INT4-vLLM e INT4-Hybrid | 1,78 tokens/paso |
| Meta NVFP4 assistant | 1,74 GiB | NVFP4 | Drafter para W4, W4W6, W6 y W8 | No medido en tokens/paso |

Los tres comparten los codigos de 4 bits de Meta; la diferencia es el layout y el kernel de carga. Segun el autor, INT4-vLLM e INT4-Hybrid deben usar este drafter, mientras que W4, W4W6, W6 y W8 deben usar el asistente NVFP4 de Meta. En una sonda indicativa con dos tarjetas, el objetivo W4 rinde 87-88/224 tok/s con el drafter NVFP4 frente a 80-89/203 con el INT4.

## Limitaciones y advertencias

- Es una compilacion comunitaria: no esta publicada, respaldada ni afiliada a Meta; se aplica la politica de uso de Meta (`USAGE_POLICY.md`) ademas de la licencia Apache-2.0.
- No es un modelo autonomo: solo funciona como drafter junto a un objetivo compatible; no genera respuestas utiles por si solo.
- Requiere un parche especifico de vLLM (`0001` del repositorio del autor); sin el, la carga con Marlin no es posible.
- La calidad del drafter no se ha evaluado de forma independiente con metricas de top-1, perplejidad o KL; solo se reportan tokens por paso en dos sesiones.
- Las mediciones de velocidad provienen de sondas cortas (dos generaciones de prosa y una de codigo) y no son comparables entre columnas de 2 y 4 tarjetas.
- No hay datos de sesgos, riesgo de alucinacion, contexto maximo ni cobertura de idiomas para este checkpoint.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- La compatibilidad con GPUs Blackwell o con cuantizaciones distintas de INT4 no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio de mediciones y parche: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo objetivo INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Modelo objetivo INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Drafter NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
