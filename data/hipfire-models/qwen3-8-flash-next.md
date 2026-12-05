# hipfire-models/qwen3.8-flash-next

## Resumen

Qwen3.8-Flash-Next HFQ es una compilación cuantizada del modelo base Qwen/Qwen3.8-Flash-Next, publicada por hipfire-models para su uso con la librería hipfire sobre GPUs AMD con arquitectura RDNA (etiqueta gfx1151 y, en pruebas diagnósticas, gfx1201 y gfx1100 de la Radeon RX 7900 XTX). No se trata de un modelo nuevo entrenado desde cero, sino de una distribución de pesos ya cuantizados en formato propietario HFQ, con varios niveles de precisión (MQ4, MQ3 y MQ2) pensados para equilibrar tamaño de descarga y fidelidad respecto al modelo original.

El repositorio es experimental y de gran tamaño: 1.656,5 GB en total, con un tronco MQ4 por defecto de 70,89 GB de descarga que, junto con el fichero PLE compartido en cuantización q4 (29,12 GB adicionales) o q8 (54,4 GB adicionales), supera los 100 GB en la configuración recomendada. La model card es inusualmente detallada en cuanto a metodología de evaluación: reporta distancias KLD (divergencia de Kullback-Leibler top-K) frente a referencias BF16 y FP8 sobre corpus WikiText-2 y code24, en lugar de métricas de precisión de tareas.

La relevancia actual del modelo radica en que es una de las pocas distribuciones públicas de un modelo Qwen de gran tamaño optimizada específicamente para el stack ROCm/hipfire en GPUs AMD de consumo y de estación de trabajo, un nicho tradicionalmente desatendido frente a las compilaciones GGUF para CUDA. La licencia qwen-community-1.0 y el carácter experimental de las compilaciones condicionan fuertemente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base Qwen3.8-Flash-Next no detalla arquitectura en la información proporcionada; la model card menciona "trunk experts", lo que sugiere una arquitectura MoE) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MQ4-XTS (por defecto), MQ3-XTS (mixta: 16.839 expertos W3 en frío + 7.737 expertos MQ4 en caliente), MQ2-XTS (6.306 MQ4 en caliente + 18.270 E8P en frío), MQ2-XTS-4500 (4.500 MQ4 en caliente + 20.076 E8P en frío); fichero PLE compartido en q4 o q8 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | HFQ (formato propietario de la librería hipfire), con shards PLE separados |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.8-Flash-Next más allá de referencias indirectas a "expertos" (trunk experts, expertos en frío y en caliente), lo que apunta a un diseño de mezcla de expertos (MoE) con enrutamiento por experto y posiblemente capas de atención con decodificación especulativa o atención lineal, aunque esto último no se confirma en la model card. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Lo que sí documenta extensamente la model card es el proceso de cuantización y verificación. El tronco MQ4 por defecto es una división verificada de un monolito fijado: una comprobación independiente de 1.197 tensores confirma igualdad byte a byte, con solo los 128 shards PLE extraídos a ficheros separados. La evaluación de calidad se realiza mediante KLD top-K frente a un profesor BF16 (o FP8 en el caso del corpus de asistente), con intervalos de confianza al 95 % y pruebas de significación estadística sobre deltas emparejados entre versiones. Para MQ3-XTS se reportan mejoras significativas en decodificación de asistente (−0,022933) y prellenado en frío (−0,054648), aunque esta última no alcanza significación estadística. Las compilaciones MQ2 se midieron primero mediante emulación sin pesos (tabla A) y después en tarjeta (tabla B), sin agrupar ni comparar entre niveles.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-Flash-Next, aunque la model card no las enumera explícitamente.
- Generación de código: el corpus de evaluación code24 y la mezcla HumanEval+OASST del corpus de asistente indican soporte para tareas de programación.
- Conversación multi-turno: el corpus "assistant decode" y "assistant cold prefill" sugiere uso en diálogo asistido.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Muestreo recomendado: temperatura 1,0, top_p 0,95, top_k 20.

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el nivel MQ2-XTS-4500 (44,54 GB de descarga base) permite ejecutar un modelo de gran tamaño en una Radeon RX 7900 XTX con 24 GB de VRAM mediante offload PCIe, aunque con latencia elevada y calidad degradada (KLD ≈ 0,21-0,23 frente a BF16).
- Estación de trabajo con Radeon PRO R9700 (gfx1201): el nivel MQ3-XTS está validado en esta ruta con KLD de 0,137 en WikiText-2 y 0,134 en code24, adecuado para prototipado de asistentes de código y documentación técnica.
- Servicio de generación de código en entornos AMD: el corpus code24 y la mezcla HumanEval+OASST indican que el modelo puede emplearse en pipelines de autocompletado y revisión de código, siempre que se acepte la licencia comunitaria y el estado experimental.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts y artefactos de verificación (kld/VERIFY.md) que lo convierten en un banco de pruebas para estudiar el impacto de MQ4, MQ3 y MQ2 sobre la fidelidad de un modelo grande.
- Investigación sobre cuantización mixta: la combinación de expertos W3 en frío y MQ4 en caliente en MQ3-XTS, o de E8P en frío y MQ4 en caliente en MQ2, sirve como caso de estudio de asignación dinámica de precisión por experto.
- Despliegue con la CLI hipfire: los comandos `hipfire pull qwen3.8:flash --ple auto` y `hipfire run` permiten integrar el modelo en flujos de trabajo locales sin necesidad de convertir pesos manualmente.
- Reproducción de experimentos de KLD: la documentación de builds, rutas y entornos forzados (HIPFIRE_OFFLOAD_EXEC=pcie, HIPFIRE_QWEN4_D2_DEFAULT=0) facilita replicar las mediciones en distintas GPUs AMD.

## Benchmarks y rendimiento

La model card no reporta métricas de precisión de tareas (MMLU, HumanEval, GSM8K). Publica distancias KLD top-K, que miden la divergencia distribucional respecto a una referencia y no deben interpretarse como exactitud.

| Nivel | Corpus | Referencia | Ruta | KLD medio | IC 95 % |
|---|---|---|---:|---:|---|
| MQ4-XTS | WikiText-2 | BF16 (profesor) | Diagnóstico, overlay OFF | 0,104865 | No disponible |
| MQ4-XTS | code24 | BF16 (profesor) | Diagnóstico, overlay OFF | 0,098913 | No disponible |
| MQ3-XTS | WikiText-2 | BF16 | Prefill, 32 × 512 ctx | 0,137031 | [0,123022; 0,150604] |
| MQ3-XTS | code24 | BF16 | Prefill, 24 × 512 ctx | 0,134368 | [0,116136; 0,153730] |
| MQ3-XTS | Asistente | FP8 | Decode, 64 seq | 0,071951 | [0,041595; 0,103647] |
| MQ3-XTS | Asistente | FP8 | Prefill en frío, 64 seq | 0,074448 | [0,047190; 0,099977] |
| MQ3-XTS (7900 XTX) | WikiText-2 | BF16 | Diagnóstico, D2-OFF | 0,140131 | Diferencia vs R9700: −0,004769 [−0,012641; +0,002368] |
| MQ3-XTS (7900 XTX) | code24 | BF16 | Diagnóstico, D2-OFF | 0,143923 | Diferencia vs R9700: +0,009555 [+0,001604; +0,018288] |
| MQ2-XTS (6.306 calientes) | WikiText-2 | FP8 (emulación) | Peso solamente | 0,1851 | No disponible |
| MQ2-XTS (6.306 calientes) | code24 | FP8 (emulación) | Peso solamente | 0,1981 | No disponible |
| MQ2-XTS-4500 | WikiText-2 | FP8 (emulación) | Peso solamente | 0,2078 | No disponible |
| MQ2-XTS-4500 | code24 | FP8 (emulación) | Peso solamente | 0,2077 | No disponible |
| MQ2-XTS (6.306 calientes) | WikiText-2 | FP8 | Decode en tarjeta | 0,1966 | No disponible |
| MQ2-XTS (6.306 calientes) | code24 | FP8 | Decode en tarjeta | 0,2083 | No disponible |
| MQ2-XTS (6.306 calientes) | WikiText-2 | FP8 | Prefill en tarjeta | 0,2106 | No disponible |
| MQ2-XTS (6.306 calientes) | code24 | FP8 | Prefill en tarjeta | 0,2112 | No disponible |
| MQ2-XTS-4500 | WikiText-2 | FP8 | Decode en tarjeta | No medido | No disponible |
| MQ2-XTS-4500 | code24 | FP8 | Decode en tarjeta | 0,2192 | No disponible |
| MQ2-XTS-4500 | WikiText-2 | FP8 | Prefill en tarjeta | 0,229 | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: los totales de la model card son sumas aritméticas de ficheros, no memoria mínima. Configuración por defecto MQ4-XTS + PLE q4: 100,01 GB (93,14 GiB); con PLE q8: 125,29 GB (116,68 GiB). MQ3-XTS + PLE q4: 88,23 GB (82,17 GiB). MQ2-XTS + PLE q4: 76,02 GB (70,79 GiB). MQ2-XTS-4500 + PLE q4: 73,66 GB (68,60 GiB).
- El fichero PLE es obligatorio en tiempo de servicio; `--ple auto` elige q4 en gfx1151 y q8 en otras rutas, combinando ambas en hosts con GPUs mixtas.
- GPUs validadas o mencionadas: gfx1151 (RDNA, ruta principal), gfx1201 (Radeon PRO R9700) para MQ3-XTS y gfx1100 (Radeon RX 7900 XTX) para pruebas diagnósticas de MQ3 y MQ2.
- No cabe en GPUs de consumo de 8-16 GB. En una RX 7900 XTX de 24 GB solo es viable con offload PCIe forzado y en modo no productivo.
- Opciones de despliegue: exclusivamente la librería y CLI hipfire (`hipfire pull`, `hipfire run`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato HFQ no es compatible con ellos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next HFQ (este) | No disponible | No disponible | HFQ (hipfire) | qwen-community-1.0 | Hugging Face, 114 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | Pesos originales (BF16, presumiblemente) | qwen-community-1.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | No disponible | No disponible | GGUF | Según el cuantizador | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de tareas ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Modelo experimental: la etiqueta "experimental" y el carácter diagnóstico de varias mediciones (overlay OFF, D2-OFF, offload PCIe forzado) indican que no está validado para producción.
- Calidad degradada respecto al base: el KLD de MQ4-XTS (0,105 en WikiText-2) y, sobre todo, de MQ2 (0,19-0,23) implican divergencia distribucional notable frente a BF16; no se reportan métricas de exactitud de tareas.
- Las cifras de KLD no son comparables entre niveles ni entre rutas: la propia model card advierte que no deben agruparse ni usarse como ranking cruzado.
- El nivel MQ3-XTS no está soportado en la RX 7900 XTX con el binario publicado `ca0aee9c9`; requiere una compilación posterior (W3-slab).
- Dependencia total del stack hipfire y del formato HFQ: no hay interoperabilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a entornos AMD con esta herramienta.
- Requisitos de almacenamiento y memoria muy elevados (más de 70 GB solo para el tronco MQ4 y más de 100 GB con PLE q4).
- Licencia qwen-community-1.0: es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en castellano si el modelo base no lo cubre bien.
- Riesgo de alucinación y sesgos: no documentados en la model card; se heredan los del modelo base, que tampoco se detallan.
- El repositorio tiene 114 descargas y 1 like, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/qwen3.8-flash-next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Verificación KLD de MQ4: https://huggingface.co/hipfire-models/qwen3.8-flash-next/blob/main/kld/VERIFY.md
- Licencia: https://huggingface.co/hipfire-models/qwen3.8-flash-next/blob/main/LICENSE
