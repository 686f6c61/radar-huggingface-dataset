# beileng/rewrite4-medium-iq4xs

## Resumen

rewrite4-medium es un modelo de lenguaje de 27.320 millones de parámetros (arquitectura densa) especializado en la reescritura de texto en chino para eliminar el llamado "sabor a IA" (去 AI 味) en novelas web, ficción y textos de rol. Lo desarrolla el usuario de Hugging Face `beileng` y se construye sobre el modelo base Qwen/Qwen3.8-27B, afinado con el conjunto de datos interno `v15`. No es un modelo de creación desde cero ni de continuación: su tarea es reescribir pasajes existentes preservando la intención, el estilo y la estructura.

La ficha corresponde a la cuantización GGUF IQ4_XS, pensada como opción principal para ejecución local en `llama.cpp`. El archivo pesa aproximadamente 13,4 GiB (14,4 GB) e incluye la matriz de importancia generada con el conjunto de calibración de cuatro dominios `v15`, además de conservar la cabeza especulativa MTP embebida (`blk.64.nextn.*`). Con 16 GiB de VRAM en una GPU de consumo se puede cargar el modelo completo.

El autor señala que esta versión ha quedado superada por la familia `rewrite4-flash` (basada en Qwen/Qwen4-35B-A3B con MoE disperso y alineamiento por RL con GRM + BRPO), que ofrece mejor calidad, menor huella de memoria y mayor velocidad. rewrite4-medium se mantiene como referencia para quienes necesiten un modelo denso de 27B con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B), con cabeza MTP especulativa embebida |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto de servicio recomendado: 14336 o 16384 tokens; generación máxima recomendada: 10240 tokens |
| Tipos de cuantizacion | GGUF IQ4_XS (esta ficha); el autor publica además BF16, FP8, NVFP4, Q8_0, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh); el autor menciona refuerzo de consistencia multilingüe, pero el idioma declarado es únicamente chino |
| Licencia | Apache-2.0 (los términos concretos quedan sujetos a la licencia oficial de Qwen) |
| Formato de pesos | GGUF (para llama.cpp); otras variantes en safetensors/BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

rewrite4-medium es un transformer denso de 27,3B parámetros derivado de Qwen/Qwen3.8-27B. Sobre ese modelo base se aplicó un ajuste fino con el conjunto de datos `v15` (cuatro dominios), orientado a reescritura de prosa china: eliminación de patrones típicos de texto generado por IA, preservación de estado de interfaz y etiquetas HTML sin pérdida, y coherencia de persona y hablante en textos largos. El autor menciona dos rondas de entrenamiento con descomposición SVD por rango y destilación de la cabeza MTP, detalles que remite al informe técnico incluido en el repositorio (`TECHNICAL_REPORT.md`).

La cuantización IQ4_XS se ha generado con una matriz de importancia (imatrix) calculada sobre el conjunto de calibración de cuatro dominios `v15`, aplicando una receta de precisión mixta v2. La cabeza MTP (`blk.64.nextn.*`) se conserva dentro del GGUF para habilitar decodificación especulativa nativa en `llama.cpp` mediante `--spec-type draft-mtp`. Existe además un borrador externo opcional (DFlash2 Draft, 3,6 GiB) con aceleración limitada.

## Capacidades

- Reescritura de prosa en chino orientada a eliminar marcas estilísticas de texto generado por IA ("去 AI 八股").
- Preservación de estructura: mantiene etiquetas HTML y bloques de estado de interfaz sin alterarlos.
- Coherencia de persona gramatical y de hablante en pasajes largos, incluidos diálogos multi-personaje.
- Consistencia multilingüe en textos mixtos, aunque el idioma principal declarado es el chino.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante cabeza MTP embebida, compatible con `llama.cpp`.
- No es un modelo de creación desde cero ni de continuación creativa; su uso previsto es la reescritura.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Limpieza de manuscritos de novelas web: el modelo reescribe capítulos generados o asistidos por IA para eliminar giros repetitivos y clichés, manteniendo la trama y los personajes. Su ventana de 14K-16K tokens permite procesar capítulos completos en una sola pasada.
- Edición de diálogos multi-personaje: gracias al refuerzo de consistencia de hablante, se usa para reescribir escenas con varios personajes sin perder la atribución de réplicas.
- Reescritura de textos de rol (roleplay): normaliza respuestas de personajes en plataformas conversacionales, ajustando registro y evitando fórmulas repetitivas del modelo original.
- Preservación de bloques HTML y barras de estado en ficción interactiva: el modelo reescribe la narración sin tocar las etiquetas ni los bloques de estado, algo útil en front-ends de novelas interactivas.
- Corrección de estilo en pipelines editoriales: integrado en un flujo de prepublicación que pasa cada capítulo por el modelo con los parámetros de muestreo recomendados (`temperature = 0.90`, `min_p = 0.08`) y una instrucción fija (`INSTRUCTION.txt` del repositorio).
- Evaluación de calidad de reescritura: combinado con un modelo puntuador (el autor cita `jevnovel3 0.8B`), sirve para medir la mejora estilística antes y después de la reescritura en un bucle automatizado.
- Despliegue local en estación de trabajo con GPU de 16 GiB: la cuantización IQ4_XS permite ejecutar el modelo completo en `llama-server` con contexto de 16384 tokens y decodificación especulativa MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye en la model card un ejemplo cualitativo de reescritura (comparación entre un texto original de `deepseek-flash` con puntuación JEV media de 0,2556 y la versión reescrita por `rewrite4-medium` en FP8), pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de conjuntos comparables.

## Requisitos de hardware

- VRAM estimada para esta cuantización (IQ4_XS, 13,4 GiB de pesos): 16 GiB permiten cargar el modelo completo con contexto de 16384 tokens; con contextos mayores o mayor lote conviene subir a 24 GiB.
- GPU recomendadas por variante según el autor: BF16 (50,9 GiB) para A100/H100 de 80 GB; FP8 (28,3 GiB) para GPUs de 48 GiB o más; NVFP4 (18,3 GiB) para Blackwell con vLLM; Q8_0 (27,1 GiB) para 32 GiB o más; Q4_K_M (15,8 GiB) para 24 GiB; IQ4_XS (13,4 GiB) y Q3_K_M (12,8 GiB) para 16 GiB; IQ3_XS (11,4 GiB) para 12 GiB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GiB (por ejemplo RTX 4080/4090 con IQ4_XS) y en tarjetas de 24 GiB con Q4_K_M.
- Opciones de despliegue: `llama.cpp` / `llama-server` (formato nativo de esta ficha), con decodificación especulativa MTP (`--spec-type draft-mtp --draft-max 2`); vLLM para las variantes FP8 y NVFP4; el autor advierte que vLLM con MTP no soporta `min_p`, lo que obliga a usar `top_p`/`top_k` y degrada la calidad.
- Latencia y throughput: no disponibles. El autor indica que la familia `rewrite4-flash` (MoE con 3B activos) es sustancialmente más rápida que este modelo denso de 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (IQ4_XS) | 27,3B densos | 14K-16K recomendado | Reescritura de prosa china | Apache-2.0 | GGUF en Hugging Face |
| rewrite4-flash (BRPO) | MoE sobre Qwen/Qwen4-35B-A3B (3B activos) | No disponible | Reescritura china, alineamiento RL (GRM + BRPO) | No disponible en la informacion | NVFP4, GGUF Q4_K_M y Q3_K_M |
| Qwen/Qwen3.8-27B (modelo base) | 27B densos | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |

El autor sitúa a `rewrite4-flash` por delante de `rewrite4-medium` en calidad de reescritura, consistencia de persona y hablante, estabilidad lógica y despliegue en dispositivo (gracias a los 3B de parámetros activos y a una tabla PLE de 20,5B en memoria del sistema). rewrite4-medium conserva la ventaja de ser un modelo denso con pesos y licencia claramente declarados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un ajuste sobre Qwen3.8-27B, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica; el uso previsto es la reescritura de texto existente, no la generación de hechos nuevos.
- Limitación de idioma: el único idioma declarado es el chino; el rendimiento en castellano u otros idiomas no está documentado.
- Restricciones de licencia: Apache-2.0, pero el autor remite a los términos oficiales de Qwen para el uso de los pesos; además indica que el modelo es solo para investigación y pide no emplearlo para generación ilegal o inapropiada.
- Parámetros de muestreo obligatorios: el autor exige desactivar `top_p` (1.0), `top_k` (0) y la penalización por repetición (1.0), usando solo `min_p`; con `top_p`/`top_k` aparecen errores gramaticales y omisiones de caracteres.
- Instrucción obligatoria: debe usarse el `INSTRUCTION.txt` incluido en el repositorio; no se recomienda reutilizar prompts de versiones anteriores.
- Contexto: con generaciones de hasta 10240 tokens, cadenas de razonamiento largas pueden truncarse si el contexto del servidor no se ajusta a 14336-16384.
- Estado del proyecto: el autor recomienda migrar a `rewrite4-flash`; esta versión se considera superada en velocidad, despliegue y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-iq4xs/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Variante Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Variante Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Variante Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Variante IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
