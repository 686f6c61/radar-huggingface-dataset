# dakeldani/Qwen4-35B-A3B-filibustero-LEGACY

## Resumen

`qwen4-35b-a3b-filibustero-legacy` es un derivado del modelo MoE `Qwen/Qwen4-35B-A3B` desarrollado por el usuario `dakeldani`, especializado en comprensión y documentación de COBOL de mainframe. El modelo parte de una base de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas de atención híbrida, 256 expertos con top-8, vocabulario de 248.320 tokens y una ventana de contexto de 1 millón de tokens. Sobre esa base se aplica una reducción de rechazos (abliteración en la banda de capas 17–28) seguida de un ajuste fino LoRA con instrucciones para generar documentación en lenguaje natural y especificaciones de programas COBOL sin documentar.

El objetivo declarado es explicar y documentar código heredado, no traducirlo a lenguajes modernos. El repositorio distribuye cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M) generadas con `llama.cpp`, mientras que el artefacto de servicio FP8 en safetensors reside en un repositorio hermano. La ficha incluye evaluaciones propias sobre LegacyCodeBench (200 tareas COBOL) y sobre un conjunto de documentación reservado.

Es relevante porque aborda un nicho concreto del mantenimiento de sistemas mainframe: la falta de documentación en programas COBOL en producción, donde un modelo ajustado específicamente puede generar especificaciones legibles sin requerir acceso a la lógica de negocio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención, 40 capas, 256 expertos top-8 |
| Parametros totales | 55.518.065.792 (metadatos del Hub; 35B totales / 3B activos según la model card) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); FP8 (safetensors, repo hermano) |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (FP8) |
| Vocabulario | 248.320 tokens |
| Capacidades especiales | MTP (multi-token prediction) y decodificación n-gram |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con 40 capas de atención híbrida, 256 expertos y top-8 activos por token, más mecanismos de multi-token prediction (MTP) y decodificación n-gram. El vocabulario es de 248.320 tokens y el contexto declarado alcanza 1.000.000 de tokens. La construcción del derivado sigue dos fases: primero una abliteración en la banda de capas 17–28 para reducir comportamientos de rechazo, y después un ajuste fino LoRA SFT orientado a documentación COBOL.

El ajuste LoRA se aplicó sobre los expertos escritores y compartidos (160 objetivos), con r16/α32/0.05, tasa de aprendizaje 3e-5, una época, acumulación de gradientes 16, secuencia de 512 tokens con chunking por párrafos, pérdida solo en completion y regularización de anclaje diferenciable con wd 10,0, semilla 42. El conjunto de SFT contiene 360 filas: 324 de documentación y 36 de replay (10% del total). Las semillas provienen de 849 archivos COBOL de 23 repositorios públicos (568 MIT / 281 Apache-2.0), fuera del holdout de LegacyCodeBench. Las filas de documentación se sintetizaron y filtraron mediante verificación estática y de compilación (324 conservadas de 333 sintetizadas). No se verificó la ejecución de las filas de entrenamiento y no se materializó una partición train/val.

## Capacidades

- Generación de documentación en lenguaje natural y especificaciones de programas COBOL heredados sin documentar.
- Explicación de código COBOL de mainframe y descripción de su lógica y propósito.
- Generación de texto general con capacidad conversacional (etiqueta `conversational`).
- Razonamiento general, aritmética y matemáticas (cubiertos por la evaluación de calidad: Arithmetic chain 100%, GSM8K 99,5%).
- Estado y seguimiento de variables (State tracking 92,7% en la suite de calidad).
- Modo de razonamiento desactivable (las evaluaciones se realizaron con `reasoning off`).
- Capacidades multilingües: no disponibles de forma explícita; la model card no detalla idiomas.
- Tool calling y soporte de agentes: no documentados en la información disponible.
- Visión: no incluida en esta distribución GGUF (la torre de visión no se exportó).

## Casos de uso

- Documentación de programas COBOL sin documentar: el modelo recibe un fuente COBOL y genera documentación en lenguaje natural y especificaciones funcionales, aprovechando su ajuste específico sobre este formato y su contexto de 1M tokens para archivos largos.
- Inventario de sistemas heredados: procesar lotes de programas COBOL de un mainframe para producir fichas de especificación que permitan a arquitectos y analistas evaluar qué hace cada rutina antes de decidir si se modifica o retira.
- Onboarding técnico: generar descripciones legibles de módulos COBOL para nuevos desarrolladores que deben mantener sistemas sin documentación previa.
- Auditoría y cumplimiento: producir resúmenes de lógica de negocio a partir del código para revisión regulatoria o de auditoría interna, sin necesidad de ejecutar el programa.
- Base para un asistente de código heredado: integrar el modelo en una herramienta interna que responda preguntas sobre un repositorio COBOL concreto, con el contexto largo de 1M tokens como ventana de trabajo.
- Análisis de impacto: dada una rutina o párrafo COBOL, generar una especificación de su comportamiento y dependencias textuales, útil antes de refactorizaciones manuales.
- Revisión de calidad documental: detectar discrepancias entre especificaciones existentes y el código fuente actual, combinando el modelo con pipelines de verificación estática.

No está pensado para conversión de COBOL a lenguajes modernos ni para usos fuera de documentación/explicación, según la model card.

## Benchmarks y rendimiento

Resultados de la evaluación propia del autor (evaluación con temperatura 0,0, top_p 1,0, max_tokens 16384, razonamiento desactivado):

| Puerta de evaluacion | Resultado | Baseline |
|---|---|---|
| LegacyCodeBench mean / passed | 87,08 / 194 (umbral >86,89 / >187) | 86,89 / 187 |
| Conjunto de documentacion reservado (8 programas) | 82,09 (umbral >81,92) | 81,92 |
| Retencion minima coseno | 0,991023 (umbral ≥0,985) | — |
| KL frente al modelo original | 0,189636 (umbral ≤0,20) | 0,113770 |

Suite de calidad por defecto (QA, razonamiento, cadena aritmética, seguimiento de estado, GSM8K, MMLU; concurrencia 4, medida sobre el artefacto FP8):

| Categoria | Aprobados | Porcentaje |
|---|---|---|
| QA | 145/150 | 96,7 |
| Razonamiento | 200/200 | 100 |
| Cadena aritmetica | 200/200 | 100 |
| Seguimiento de estado | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| **Global** | — | **95,9** |

Rendimiento de decodificación y prefill medido sobre el artefacto FP8 (KV cache fp8, contexto 1M):

| Metrica | Valor |
|---|---|
| Decode a concurrencia 1 | 58,07 tok/s; TTFT 39,5 ms; agregado 58,07 tok/s |
| Decode a concurrencia 4 | 29,70 tok/s (mediana 29,78); TTFT 222,1 ms; agregado 115,63 tok/s |
| Prefill 4.096 tokens | 5.757,5 tok/s |
| Prefill 8.192 tokens | 5.389,3 tok/s |
| Prefill 16.384 tokens | 5.318,5 tok/s |
| Prefill 32.768 tokens | 5.195,7 tok/s |
| Prefill 65.536 tokens | 5.000,7 tok/s |

La model card indica que no se ejecutó la suite estándar de evaluación de LLM.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M (~35,5 GB de pesos): aproximadamente 38–40 GB con overhead, apta para una única GPU de 48 GB o dos GPUs de 24 GB en cuantizaciones compatibles.
- Q8_0 (~59,1 GB): requiere una GPU de 80 GB o reparto entre varias GPUs.
- BF16 (~111,1 GB): requiere múltiples GPUs (por ejemplo, dos A100/H100 de 80 GB) o descarga a RAM con offload parcial.
- Modelo MoE con 3B activos: el cómputo por token es bajo comparado con un denso de tamaño equivalente, lo que favorece el rendimiento en CPU/híbrido con `llama.cpp`.
- GPU recomendadas: H100 o A100 de 80 GB para producción; RTX A6000/RTX 6000 Ada (48 GB) para Q4_K_M; GPUs de 24 GB (RTX 4090) solo con cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: `llama.cpp` (GGUF ya construidos), servidores compatibles con GGUF y el artefacto FP8 en safetensors para vLLM/TGI (sujeto a compatibilidad de la arquitectura; no detallado).
- Latencia y throughput: según las mediciones del autor sobre FP8, 58,07 tok/s a concurrencia 1 y 115,63 tok/s agregados a concurrencia 4.
- En una GPU de consumo (RTX 4090, 24 GB) el Q4_K_M de 35,5 GB no cabe completo en VRAM; requeriría offload o cuantizaciones más pequeñas no presentes en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `qwen4-35b-a3b-filibustero-legacy` | 35B / 3B (metadatos Hub: 55,5B) | 1M tokens | Apache-2.0 | Derivado abliterado y ajustado para documentacion COBOL |
| `Qwen/Qwen4-35B-A3B` (base) | 35B / 3B | 1M tokens | Apache-2.0 | Modelo base sin ajuste COBOL ni abliteracion |
| Modelos de documentacion generalista | no disponible | no disponible | no disponible | No disponibles en la informacion proporcionada |

No hay datos de benchmarks públicos que comparen este derivado con otros modelos ajustados a COBOL; la única comparación disponible es con su base (`KL 0,189636`, `retention min cosine 0,991023`).

## Limitaciones y advertencias

- El modelo está **abliterado** (banda de capas 17–28): el comportamiento de seguridad y rechazo está modificado respecto al perfil estándar de Qwen4. No debe emplearse como sustituto de un modelo con alineamiento estándar.
- Conjunto de entrenamiento muy pequeño (324 filas de documentación), solo LoRA y una sola época; la generalización fuera de los repositorios de entrenamiento no está probada.
- Se descartaron 237 filas por exceder la longitud de 512 tokens (0 tokens supervisados en ellas).
- No se materializó partición train/val; el riesgo de sobreajuste a los repositorios de semilla no se cuantifica más allá de la evaluación holdout.
- No se verificó la ejecución de las filas de entrenamiento; las predicciones doradas del conjunto holdout son 14/20.
- No se ejecutó la suite estándar de evaluación de LLM, por lo que las cifras de MMLU, GSM8K y razonamiento provienen solo de la suite propia del autor.
- Riesgo de alucinación en la documentación generada: el proceso de filtraje fue estático y de compilación, no de verificación de ejecución; conviene validar manualmente las especificaciones críticas.
- Cobertura lingüística no declarada; el ajuste está orientado a fuentes COBOL y documentación en el idioma de los datos de entrenamiento (no especificado).
- Uso comercial permitido por Apache-2.0, con obligación de conservar `LICENSE` y `NOTICE` y atribución al equipo de Qwen por el modelo base.
- Los datos de semilla, filas sintetizadas y mezcla de entrenamiento no se redistribuyen, lo que dificulta reproducir el ajuste.
- Los tarball/servidores GGUF son solo texto: la torre de visión no se exporta y los tensores MTP no están incluidos.
- Las cifras de rendimiento (tok/s, prefill) se midieron sobre el artefacto FP8, no sobre los GGUF; el rendimiento real en GGUF puede diferir.

## Enlaces

- Repositorio principal (GGUF): https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero-LEGACY
- Repositorio hermano FP8 (safetensors): https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LegacyCodeBench (referencia de evaluación; MIT código / CC-BY-4.0 datos): no disponible en la información proporcionada
- Repositorios de semillas SFT: 23 repositorios públicos COBOL (568 MIT / 281 Apache-2.0); enlaces individuales no disponibles
- Repositorios de replay: `cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions` (enlaces directos no disponibles)
