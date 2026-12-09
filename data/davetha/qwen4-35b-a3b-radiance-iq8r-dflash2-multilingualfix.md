# davetha/Qwen4-35B-A3B-Radiance-IQ8R-DFlash2-MultilingualFix

## Resumen

Este repositorio contiene una cuantización IQ8R (int8 rotado, sin calibración) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario davetha dentro del ecosistema Radiance. Sobre esa base se ha fusionado antes de la cuantización el adaptador LoRA Multilingual-Fix de LPFchan (rango 29, aplicado solo a `lm_head`, fuerza 1.0), cuyo objetivo es corregir caracteres Hanzi sueltos y derivas entre sistemas de escritura en respuestas en idiomas distintos del inglés. Además, el contenedor incorpora el drafter Qwen4-35B-A3B-Dflash2 de RadixArk para decodificación especulativa a profundidad 7.

El formato de despliegue no es el habitual de Hugging Face: se distribuye como contenedor `.rad` para el runtime Radiance (versión 2.5.0 o superior, construido con 2.6.0), pensado para servir el modelo en dos tarjetas de 32 GB con paralelismo tensorial (`tp: 2`), por ejemplo dos Radeon AI PRO R9700. La configuración incluida declara 200K de contexto, KV cache en int8 y ventana adaptativa para DFlash2.

Es relevante porque documenta un flujo de cuantización y fusión de adaptadores orientado a hardware ROCm/RDNA4, un nicho poco cubierto por las herramientas convencionales. No obstante, el propio autor indica que el modelo está convertido e inspeccionado, pero todavía no servido ni medido, por lo que no existen resultados de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen4-35B-A3B); decodificación especulativa con drafter DFlash2 |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | A3B, aproximadamente 3B activos (según nomenclatura del modelo base) |
| Longitud de contexto | 200K en la configuración de servicio incluida |
| Tipos de cuantizacion | IQ8R (int8 rotado, data-free, sin calibración); KV cache en int8 |
| Idiomas soportados | Multilingüe (sin listado explícito); incluye corrección de deriva entre escrituras |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` para Radiance; recetas `.recipe`; configuración YAML |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. Sobre esa base, esta publicación aplica una cuantización IQ8R, que es un esquema int8 con rotación de pesos y sin necesidad de datos de calibración. El autor subraya que, al ser data-free, la modificación del `lm_head` no afecta al resto de pesos: todos los pesos del tronco y de los expertos se copian byte a byte del repositorio IQ8R original, y solo se cuantizan el `lm_head` fusionado (int8) y el drafter.

La innovación principal de este build es la combinación de tres piezas: la cuantización int8 rotada, la fusión del LoRA Multilingual-Fix (rango 29, solo `lm_head`) antes de cuantizar y la decodificación especulativa mediante DFlash2 a profundidad 7. El contenedor no incluye cabeza MTP, de modo que toda la aceleración por drafting recae en DFlash2. La conversión se realizó con `rad-convert --reuse qwen4-35b-a3b-iq8r.rad --lora <adapter> --draft-model <Dflash2>`. No se detallan datos de entrenamiento del modelo base, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con aproximadamente 3B parámetros activos, lo que reduce el coste por token frente a un denso de 35B.
- Respuestas multilingües con mitigación de caracteres Hanzi sueltos y deriva entre sistemas de escritura gracias al LoRA Multilingual-Fix.
- Decodificación especulativa integrada mediante el drafter DFlash2, que acelera la generación sin cambiar la distribución del modelo objetivo.
- Ventana de contexto de 200K en la configuración de servicio, apta para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Servicio multilingüe en producción sobre hardware ROCm: el ajuste del `lm_head` reduce la aparición de caracteres Hanzi espurios en respuestas en castellano, francés o alemán, un problema frecuente en modelos entrenados mayoritariamente en chino e inglés.
- Despliegue en dos GPU de consumo o workstation: la configuración `tp: 2` con 200K de contexto permite servir el modelo en dos Radeon AI PRO R9700 de 32 GB, una alternativa a soluciones que requieren aceleradores de centro de datos.
- Procesamiento de documentos largos: con 200K de contexto y KV cache en int8, encaja en tareas de resumen, extracción de entidades y question answering sobre contratos, informes o expedientes extensos.
- Generación asistida con baja latencia: la decodificación especulativa con DFlash2 a profundidad 7 está pensada para aumentar el throughput en cargas interactivas, como asistentes de escritura o chat.
- Investigación en cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de fusionar un LoRA de vocabulario antes de una cuantización int8 rotada, con recetas `.recipe` incluidas.
- Evaluación de ecosistemas alternativos: útil para equipos que comparan Radiance frente a vLLM, llama.cpp u Ollama en hardware AMD, dado que el contenedor y el runtime están orientados a ROCm y RDNA4.
- Ajuste fino ligero de comportamiento lingüístico: el flujo demuestra cómo aplicar adaptadores de solo `lm_head` para corregir sesgos de escritura sin reentrenar el tronco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo está convertido e inspeccionado, pero todavía no servido ni medido, y que los resultados se añadirán al repositorio.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 58,2 GB, por lo que la inferencia en IQ8R requiere al menos dos GPU de 32 GB (64 GB en total) para alojar pesos, KV cache en int8 y el drafter.
- GPU recomendadas: dos Radeon AI PRO R9700 (32 GB cada una) según la configuración del autor; el stack está orientado a ROCm y RDNA4, con soporte declarado para CDNA2 en la comunidad del proyecto.
- GPU de consumo: no cabe en una única tarjeta de consumo de 24 GB en este formato; existe una variante IQ4R-V4 del mismo autor pensada para una sola tarjeta.
- Opciones de despliegue: runtime Radiance 2.5.0 o superior (construido con 2.6.0) mediante la imagen Docker `stilldeadcode/radiance:2.6.0`, con acceso a `/dev/kfd` y `/dev/dri`. Otros runtimes como vLLM, llama.cpp, Ollama o TGI no están contemplados en la información disponible, ya que el formato `.rad` es específico de Radiance.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B IQ8R + DFlash2 + Multilingual-Fix) | 35B totales, ~3B activos | 200K | IQ8R int8, KV int8 | Apache 2.0 | Contenedor `.rad` para Radiance, dos GPU de 32 GB |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Pesos originales | Apache 2.0 | Hugging Face |
| davetha/Qwen4-35B-A3B-Radiance-IQ8R | 35B totales, ~3B activos | No disponible | IQ8R int8 | Apache 2.0 | Contenedor `.rad`, sin LoRA ni drafter |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix | 35B totales, ~3B activos | No disponible | IQ4R (4 bits) | Apache 2.0 | Contenedor `.rad`, una sola tarjeta |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros ecosistemas.

## Limitaciones y advertencias

- Estado sin validar: el autor confirma que el modelo no se ha servido ni medido, por lo que no hay garantías empíricas de calidad tras la fusión del LoRA y la cuantización.
- Dependencia de un runtime específico: el contenedor `.rad` solo funciona con Radiance 2.5.0 o superior; no es portable a vLLM, llama.cpp u Ollama sin reconversión.
- El LoRA Multilingual-Fix no puede aplicarse en tiempo de ejecución con la opción `lora:` de Radiance, porque el runtime rechaza pesos de vocabulario; debe fusionarse previamente con `rad-convert`.
- El adaptador solo toca `lm_head`, de modo que corrige la distribución de salida pero no modifica el conocimiento ni el razonamiento del tronco.
- Riesgo de alucinación: inherente al modelo base; no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no documentados en la información disponible; la corrección multilingüe sugiere un sesgo previo hacia el chino en la generación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter DFlash2 por separado.
- Idiomas: no se publica una lista cerrada de idiomas soportados ni evaluaciones por idioma.
- Huella de memoria elevada: 58,2 GB de repositorio y necesidad de dos GPU de 32 GB limitan su uso fuera de entornos con hardware AMD específico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R-DFlash2-MultilingualFix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build IQ8R sin LoRA ni drafter: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- Build IQ4R-V4 para una tarjeta: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
