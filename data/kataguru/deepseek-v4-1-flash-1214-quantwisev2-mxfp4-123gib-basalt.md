# kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt

## Resumen

DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt es una cuantización mixta de precisión del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el autor kataguru bajo la metodología QuantWise v2 y el formato de pesos Basalt (runtime v10.1). El modelo parte de una arquitectura MoE de 40 capas y 384 expertos por capa, sin poda de neuronas (35.389.440 neuronas SwiGLU intactas) y con un reparto de precisión en tres bandas para los expertos enrutados: MXFP4 para los expertos más calientes, IQ2_XXS e IQ1_M para el resto, hasta un total de 122,998 GiB en expertos.

El problema que resuelve es doble: conservar la calidad de escritura creativa, corrección de estilo y traducción multilingüe que suelen degradarse en checkpoints podados de 58-72 GiB, y a la vez reducir el peso lo suficiente para ejecutar un modelo con 1 M de contexto, visión y decodificación especulativa DSpark en un equipo con 48 GiB de VRAM más RAM de sistema. Es relevante ahora porque demuestra que un MoE de gran tamaño puede desplegarse en GPU de consumo con cuantización por filas de neurona y streaming desde NVMe, sin eliminar neuronas.

La ficha se publica bajo licencia MIT, con tablero de modelo en Hugging Face de 353,1 GB de tamaño de repositorio, 146 descargas y soporte declarado para inglés, finés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (transformer) de 40 capas x 384 expertos x 2.304; visión ViT/mmproj; decodificación especulativa DSpark; memoria Engram en tabla FP8 |
| Parametros totales | no disponible (el modelo base declara 35.389.440 neuronas SwiGLU; no se indica el número total de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (contexto elástico FP8, 1 M) |
| Tipos de cuantizacion | MXFP4 (reempaquetado bit-exacto), IQ2_XXS, IQ1_M; tronco denso y atención en Q8_0; expertos compartidos en Q8_0; Engram en FP8; KV cache en FP8 |
| Idiomas soportados | Inglés, finés y multilingüe (12 scripts no latinos probados en traducción: ZH, RU, AR, KA, HY, AM, MY, KM, TH, TA, HI, EL) |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`), con componentes `gguf` (Q8_0), `mmproj` para visión y perfil binario de expertos `--expert-profile` |

## Arquitectura y entrenamiento

El checkpoint base es deepseek-ai/DeepSeek-V4.1-Flash-1214, un MoE de 40 capas con 384 expertos por capa y dimensión 2.304. Sobre ese checkpoint se aplica QuantWise v2, una cuantización mixta global por filas de neurona en tres bandas: las proyecciones `gate` y `up` se reparten en MXFP4 (5,17 %, bit-exacto con error 0,0), IQ2_XXS (19,30 %) e IQ1_M (75,54 %, con `mxfp4_zsign` e imatrix recortada); las `down_proj` combinan 1.164 expertos en MXFP4 bit-exacto con 14.196 en IQ1_M. El tronco denso (atención y expertos compartidos) va en Q8_0 oficial, y la tabla de memoria Engram se mantiene completa en FP8 (188,833 GiB), transmitida bajo demanda desde NVMe mediante `O_DIRECT`.

No hay poda de neuronas ni ajuste con SGD (`0 %` REAP, `0-SGD`), y el firewall sin ponderar `fw_alpha = 0.0` más una prioridad creativa de 1,5x preservan el 98,53 % de la energía STEM/código y el 98,94 % de la literatura creativa en MXFP4. La metodología y el ablation L4 están recogidos en el artículo QuantWise de J. Katajisto (2026), publicado en Zenodo (10.5281/zenodo.25586970). No se documentan en la model card datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO: se trata de una cuantización de un checkpoint preexistente, no de un modelo entrenado desde cero. El runtime Basalt v10.1 incluye además un perfil de 41 carriles de expertos y las herramientas Kide v3 (control deslizante `/v1/creativity` de 0 a 100 %) y DSpark (`spec=8`).

## Capacidades

- Generación de texto y prosa creativa en inglés y finés, con emparejamiento nativo con el control deslizante de creatividad de Kide v3.
- Corrección de pruebas y edición estilística de idioma a mismo idioma (`fi -> fi`, `en -> en`), incluyendo corrección de gramática, fraseo, tono y vocabulario repetitivo.
- Traducción multilingüe de alta fidelidad, incluida la traducción de libros completos, con terminología consistente gracias al contexto de 1 M.
- Razonamiento, matemáticas y programación: la model card declara la preservación del 98,53 % de la energía STEM/código y del 100 % de las neuronas.
- Capacidades de visión mediante el componente nativo `vision/mmproj` (pipeline `image-text-to-text`).
- Soporte de contexto largo elástico en FP8 (1.048.576 tokens).
- Decodificación especulativa DSpark (`spec=8`) para aumentar el rendimiento.
- Modo de razonamiento mediante etiquetas think.
- Capacidad multilingüe en 12 scripts no latinos para traducción, con 0/120 de sangrado de scripts CJK/cirílico.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Corrección y edición literaria: el modelo pasa de `fi -> fi` y `en -> en` corrigiendo gramática, fraseo y tono en una sola pasada, lo que lo hace adecuado para editoriales y autores que necesitan revisión estilística sin sangrado de scripts.
- Traducción de libros completos: con 1 M de contexto y término consistente de terminología, se pueden traducir capítulos enteros o libros en una sola sesión manteniendo nombres propios y entidades geográficas, un punto donde los modelos podados fallan.
- Escritura creativa asistida: el control deslizante de creatividad de Kide v3 (0-100 %) permite ajustar la intensidad estilística, útil para ficción literaria sin tópicos ni colapso.
- Localización multilingüe a finés: traducción desde 12 scripts no latinos (chino, ruso, árabe, georgiano, armenio, amárico, birmano, jemer, tailandés, tamil, hindi y griego) con 29/30 muestras semánticamente correctas, válido para catálogos y documentación.
- Desarrollo asistido con contexto largo: la ventana de 1 M permite incorporar repositorios o documentación extensa en la misma sesión, útil para refactorización y revisión de código.
- Análisis de imágenes con texto: el componente `mmproj` permite describir, extraer información o razonar sobre imágenes en el mismo pipeline que la generación de texto.
- Despliegue local con perfil de expertos: en equipos con 48 GiB de VRAM y NVMe, el perfil de 41 carriles permite servir el modelo con caché en disco y 33,9 s de carga en frío, adecuado para entornos de investigación sin clúster.

## Benchmarks y rendimiento

La model card aporta resultados comparativos de la línea DeepSeek-V4.1-Flash-1214, medidos en vivo sobre BIGIPA (1x RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB, 48 GiB de VRAM, 122 GiB de RAM de sistema, SSD NVMe, Basalt v10.1, `gpu-mode=peer`, `kv=fp8`, `ctx=1.048.576`, `spec=8`, `images=on`):

| Metrica | Valor |
|---|---|
| `Kotus-200` (fi) | no disponible en el extracto |
| `ultra_tricky` (70) | 82,9 % (frente a 77,1 % en v1) |
| `Euro-120` sangrado CJK/cirílico | 0/120 |
| `OOD-30` (12 scripts) | no disponible en el extracto |
| Traducción 12 scripts no latinos a fi | 29/30 semánticamente correctas, 0 sangrado, 0 alucinaciones de entidades geográficas |
| Carga en frío desde NVMe | 33,9 s |
| Memoria residente | 133,3 GiB entre GPU y RAM; 17 GiB de RAM libre, 0 swap |
| Velocidad de la versión recomendada v3 (referencia) | 39,6-51,6 tok/s (+59 % a +78 % respecto a v2) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni EvalPlus en la información disponible para esta versión concreta; la model card cita 92,7 % de EvalPlus HumanEval+ únicamente para la versión v3 recomendada.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 328,64 GiB en disco, con 122,998 GiB en expertos, 188,833 GiB en Engram, 8,445 GiB de tronco denso, 0,905 GiB de visión y 7,429 GiB de DSpark. La model card indica 133,3 GiB residentes entre GPU y RAM y transmisión de Engram bajo demanda desde NVMe.
- GPU recomendadas: el hardware validado es 1x RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB (48 GiB de VRAM totales) con 122 GiB de RAM de sistema y SSD NVMe. La model card referencia explícitamente Blackwell para el soporte MXFP4.
- Ejecución en GPU de consumo: sí, con un presupuesto de 48 GiB de VRAM combinados más RAM y NVMe, aunque con requisitos altos de almacenamiento y memoria de sistema. No se especifica ejecución en una única GPU de 16-24 GB.
- Opciones de despliegue: runtime Basalt v10.1 (formato `.basalt` con `gguf` Q8_0 integrado, perfil de expertos `--expert-profile` y parámetros `gpu-mode=peer`, `kv=fp8`, `ctx=1.048.576`, `spec=8`, `images=on`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y rendimiento: carga en frío de 33,9 s; para esta versión v2 no se detallan tok/s, que sí se publican para la v3 recomendada (39,6-51,6 tok/s).

## Comparativa con modelos similares

| Modelo | Poda | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantWiseV2-MXFP4-123GiB.basalt (este) | 0 %, 35.389.440 neuronas | 122,998 GiB (MXFP4 + IQ2_XXS + IQ1_M) | 1 M | MIT | Hugging Face, 146 descargas |
| QuantWise v3 Basalt (recomendado por el autor) | 0 % | 2,24x más expertos por capa en VRAM; +59 % a +78 % de velocidad (39,6-51,6 tok/s); 92,7 % EvalPlus HumanEval+ | 1 M | no disponible | Hugging Face (`kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt`) |
| SpitTake-58Gb | Poda agresiva (reducción de 58-72 GiB) | no disponible | no disponible | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 (checkpoint base) | 0 % | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |

La comparativa se limita a los modelos mencionados en la información facilitada; no hay datos de otros checkpoints de la misma categoría.

## Limitaciones y advertencias

- El autor recomienda expresamente la versión QuantWise v3 Basalt sobre esta v2: es un 59-78 % más rápida, con 2,24x más expertos en VRAM y 92,7 % en EvalPlus HumanEval+, lo que convierte a v2 en una versión intermedia superada.
- Es una cuantización agresiva: aunque no haya poda de neuronas, el 75,54 % de los expertos `gate`/`up` y 14.196 expertos `down_proj` están en precisión IQ1_M, lo que implicará degradación en tareas muy sensibles a pesos de baja precisión no cubiertas por las métricas publicadas.
- La model card describe una modificación quirúrgica de censura (`gguf_uncensored_creative_v1`, con `Han x 0.88` y `V_core`) y afirma que no se debilitan pesos de seguridad, pero se trata de un checkpoint modificado respecto al oficial: revisar las implicaciones para uso en producción y las políticas internas de contenido.
- Riesgo de alucinación: no hay métricas generales de alucinación publicadas; las pruebas existentes solo miden entidades geográficas en traducción (0 alucinaciones en las 30 muestras declaradas).
- Soporte multilingüe sesgado al finés e inglés: la calidad en otros idiomas, fuera de los 12 scripts probados en traducción, no está medida.
- Contexto de 1 M con KV en FP8 y Engram transmitida desde NVMe: el rendimiento puede depender críticamente del ancho de banda del almacenamiento y de la memoria de sistema; el hardware validado tiene 122 GiB de RAM y 48 GiB de VRAM.
- Licencia MIT: permite uso comercial, pero el modelo base declara "no disponible" en su propia ficha, por lo que conviene verificar la licencia del checkpoint original antes de comercializar derivados.
- Soporte de tool calling, agentes y benchmark general no verificados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión recomendada v3: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v3-Basalt
- Paper QuantWise v1.0.0 (Zenodo): https://doi.org/10.5281/zenodo.25586970
- Kide Part III, Router Steering (Zenodo): https://doi.org/10.5281/zenodo.25561145
