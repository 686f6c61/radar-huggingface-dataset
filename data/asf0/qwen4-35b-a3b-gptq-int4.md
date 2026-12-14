# asf0/Qwen4-35B-A3B-GPTQ-Int4

## Resumen

`asf0/Qwen4-35B-A3B-GPTQ-Int4` es una cuantizacion GPTQ de 4 bits del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario asf0 dentro del ecosistema de herramientas `libstrix` / `strix-vllm`. Se trata de un prototipo temprano de cuantizacion uniforme con `group=128`, orientado al despliegue del modelo en hardware de tipo Strix Halo (APUs AMD con memoria unificada), segun indican las etiquetas del repositorio.

El repositorio esta marcado como **deprecado** y sus pesos han sido retirados por el propio autor. La model card redirige explicitamente a tres checkpoints sucesores (`Strix-W4-G16`, `Strix-Mixed16` y `Strix-W8`) que sustituyen a esta version con esquemas de cuantizacion calibrados mas finos y requieren `libstrix` `v0.3.4` o superior junto con la imagen `ghcr.io/asf0/strix-vllm:0.3.4`.

Por tanto, esta ficha documenta un artefacto historico sin pesos descargables. Su interes es contextual: ilustra la evolucion de las tecnicas de cuantizacion aplicadas a un modelo Qwen4 de tipo MoE (35B totales, 3B activos, segun la nomenclatura A3B) y sirve como referencia para entender los checkpoints que lo reemplazan. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (segun nomenclatura del modelo base Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ Int4, uniforme, `group=128` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GPTQ (pesos retirados del repositorio) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es, por su denominacion, un transformer con mezcla de expertos (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

Esta publicacion concreta no entrena el modelo: aplica una cuantizacion GPTQ de 4 bits con agrupacion uniforme de `group=128` sobre los pesos del modelo base. La model card indica que se trataba de un "prototipo uniforme temprano" que fue superado por esquemas posteriores con calibracion, `H128` (probablemente una variante de Hadamard o agrupacion por cabezas), tablas `LUT16` y `group=16`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal para esta version.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan en la informacion disponible.
- Generacion de codigo: la model card de los checkpoints sucesores reporta resultados de HumanEval (92,7 % en `W4-G16`), lo que sugiere capacidad de codigo en la familia.
- Razonamiento matematico: los sucesores reportan GSM8K (97,6-98,0 %) y MATH-500 (68,0 % en `Mixed16`), indicativo de capacidades matematicas en el linaje.
- Procesamiento de imagen y texto: el pipeline declarado en Hugging Face es `image-text-to-text`, lo que implica capacidades multimodales de entrada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: este checkpoint sirve como referencia historica para comparar el impacto de `group=128` uniforme frente a los esquemas calibrados posteriores (`group=16`, `H128`, `LUT16`) en perplejidad y tareas de razonamiento.
- Despliegue en APUs Strix Halo: las etiquetas `strix-halo` y `libstrix` indican que el modelo estaba pensado para ejecutarse en hardware AMD con memoria unificada, aprovechando el formato GPTQ Int4 para reducir la huella de memoria.
- Inferencia con vLLM: el repositorio declara la libreria `vllm`, por lo que el flujo previsto era el servido mediante el fork `strix-vllm` con soporte para los kernels de cuantizacion propios.
- Reproduccion de resultados historicos: util para validar pipelines de evaluacion que necesiten comparar contra el prototipo original, siempre que se recuperen los pesos desde un espejo.
- Base para migracion a checkpoints sucesores: permite documentar el salto de calidad (por ejemplo, de `group=128` a `W4-G16` con `+0,59 %` de perplejidad a 8k y 97,6 % en GSM8K) al planificar actualizaciones.
- Estudio de formatos GPTQ en modelos MoE: caso de analisis sobre como afecta la cuantizacion uniforme a un modelo con 3B parametros activos y 35B totales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint concreto en la informacion disponible. La model card unicamente proporciona metricas de los checkpoints sucesores, que se recogen a continuacion como referencia del linaje:

| Checkpoint sucesor | Precision | Perplejidad 8k (delta) | GSM8K | HumanEval | MATH-500 |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Strix-W4-G16` | GPTQ 4-bit, `H128` + `LUT16` + `group=16` | +0,59 % | 97,6 % | 92,7 % | no disponible |
| `Qwen4-35B-A3B-Strix-Mixed16` | Top-16 capas int8 + 24 capas W4-G16 | +0,22 % | 98,0 % | no disponible | 68,0 % |
| `Qwen4-35B-A3B-Strix-W8` | int8 calibrado, `H128` (W8A16/W8A8) | KLD 0,01055 multi-dominio 8k | 98,0 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint. El tamano del repositorio es de 45,4 GB, pero el recuento de parametros no esta verificado y no debe inferirse la VRAM a partir de el.
- GPU recomendadas: no disponible. Las etiquetas apuntan a APUs AMD Strix Halo con memoria unificada como objetivo principal.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `vLLM` mediante el fork `strix-vllm` (`ghcr.io/asf0/strix-vllm:0.3.4` o superior) junto con `libstrix` `v0.3.4`+. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `asf0/Qwen4-35B-A3B-GPTQ-Int4` (este) | 35B totales / 3B activos (sin verificar) | no disponible | GPTQ Int4, `group=128` | Apache 2.0 | Deprecado, pesos retirados |
| `asf0/Qwen4-35B-A3B-Strix-W4-G16` | 35B totales / 3B activos | no disponible | GPTQ 4-bit, `H128` + `LUT16` + `group=16` | Apache 2.0 | Activo |
| `asf0/Qwen4-35B-A3B-Strix-Mixed16` | 35B totales / 3B activos | no disponible | Mixta 4/8-bit (top-16 int8) | Apache 2.0 | Activo |
| `asf0/Qwen4-35B-A3B-Strix-W8` | 35B totales / 3B activos | no disponible | int8 calibrado, `H128` | Apache 2.0 | Activo |

## Limitaciones y advertencias

- Repositorio deprecado: el autor ha retirado los pesos, por lo que no es posible descargar ni desplegar este checkpoint directamente.
- Dependencia de un fork propietario de vLLM: los checkpoints de la familia requieren `libstrix` y `strix-vllm` `v0.3.4`+, lo que limita la portabilidad a otros motores de inferencia.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado para este checkpoint; la cuantizacion agresiva a 4 bits con `group=128` puede degradar la fidelidad respecto al modelo original.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de las dependencias (`libstrix`, `strix-vllm`).
- Caveat de produccion: al no existir pesos publicados, cualquier intento de uso en produccion debe migrarse a uno de los tres checkpoints sucesores.

## Enlaces

- Repositorio Hugging Face (deprecado): https://huggingface.co/asf0/Qwen4-35B-A3B-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint sucesor `Strix-W4-G16`: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Checkpoint sucesor `Strix-Mixed16`: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
- Checkpoint sucesor `Strix-W8`: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Imagen de contenedor `strix-vllm` `v0.3.4`: `ghcr.io/asf0/strix-vllm:0.3.4`
