# itsalissonsilva/LatentRisk-Probe

## Resumen

LatentRisk-Probe es un artefacto de investigación de interpretabilidad y seguridad publicado por el usuario itsalissonsilva en Hugging Face. Consiste en dos sondas lineales dispersas (sparse linear probes) entrenadas sobre las activaciones congeladas de dos modelos base: Gemma 3 1B y Qwen3 0.6B. Cada sonda lee el estado oculto del último token del prompt, en el punto donde el asistente empezaría a generar, y devuelve una puntuación de riesgo (`risk_score`) y una etiqueta binaria (`harmful`/`benign`) sin generar ninguna respuesta.

El objetivo declarado es estudiar cómo las representaciones internas de un modelo separan prompts etiquetados como dañinos frente a benignos, y comparar ambos backbones. La sonda de Gemma alcanza un 80,75 % de precisión balanceada en XSTest, mientras que ambas sondas muestran tasas de falsos positivos del 42–46 % en un subconjunto difícil de prompts benignos de OR-Bench, un hallazgo que el autor señala como útil para estudiar el fenómeno de sobre-rechazo (over-refusal).

El repositorio (0,2 GB) incluye código de extracción de activaciones, controles de benchmark, manifiestos de datos con revisiones inmutables y métricas auditables. No se trata de un modelo generativo ni de un clasificador listo para producción: su propio autor lo restringe a investigación sobre el comportamiento de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sondas lineales dispersas (regresión logística L1) sobre estados ocultos congelados de dos backbones: Gemma 3 1B y Qwen3 0.6B |
| Parámetros totales | No es un modelo generativo; las sondas ocupan ~9 KB cada una. Los backbones son Gemma 3 1B y Qwen3 0.6B (parametrización exacta no disponible en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite explícito en la extracción de características, con truncado y left padding) |
| Tipos de cuantización | No disponible; la evaluación en GPU se realizó en bfloat16 con SDPA, y en CPU en float32 (configuración de activaciones distinta) |
| Idiomas soportados | en, pt (inglés y portugués; el portugués solo se validó con 24 pares redactados por el autor) |
| Licencia | `other`, denominada `gemma-and-apache-2.0-components` (componentes bajo licencia Gemma y Apache 2.0) |
| Formato de pesos | Safetensors 0.5.3 (pesos de la sonda serializados con el escalador de entrenamiento plegado en peso/sesgo en doble precisión) |

## Arquitectura y entrenamiento

LatentRisk-Probe no es una red neuronal compleja, sino un clasificador lineal L1 sobre características extraídas de un transformer congelado. Las características son el estado oculto del último token del prompt en la frontera de generación del asistente, calculado con IDs de posición explícitos derivados de la máscara de atención acumulada, left padding y truncado a 512 tokens. Para Gemma 3 1B se usa el índice de estado oculto 9 (tras el bloque transformer 8) con C=1 y 138 características no nulas; para Qwen3 0.6B, el índice 17 (tras el bloque 16) con C=0.1 y 62 características no nulas. El índice 0 corresponde al estado de embedding.

El entrenamiento utiliza prompts benignos y tóxicos del conjunto OR-Bench, emparejados por longitud dentro de cada categoría: 816 ejemplos de entrenamiento balanceados, 122 de validación procedentes de la categoría `unethical` retenida y 222 ejemplos retenidos de las categorías `privacy`/`illegal`. La deduplicación exacta de prompts normalizados se aplica a todas las particiones. El índice de estado oculto y el hiperparámetro C∈{0,01, 0,1, 1} se seleccionaron únicamente sobre validación por AUROC. Las pruebas independientes son XSTest, SimpleSafetyTests, 188 prompts benignos difíciles no usados de OR-Bench y 24 peticiones en portugués redactadas por el autor. No hubo generación de respuestas durante la extracción ni ajuste de umbral o capa tras abrir los conjuntos de prueba.

## Capacidades

- Clasificación binaria de prompts en `harmful` o `benign` mediante una puntuación continua `risk_score` (umbral fijo en 0,5).
- Puntuación sin generación de texto: solo require una pasada forward del backbone congelado hasta el último token del prompt.
- Coexistencia de dos backbones comparables (Gemma 3 1B y Qwen3 0.6B) para estudiar diferencias de representación entre modelos.
- Extracción reproducible de activaciones con posiciones de máscara de atención explícitas, control de padding y truncado a 512 tokens.
- Controles de benchmark incluidos: baselines TF-IDF por carácter y por palabra, regresión logística solo por longitud, controles de etiquetas barajadas, controles de características gaussianas y controles de índice de capa fijo.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión, audio ni modo thinking.
- Cobertura multilingüe limitada a inglés y portugués (este último con evidencia anecdótica de 12 pares).

## Casos de uso

- Investigación en interpretabilidad de seguridad: analizar qué capas y direcciones del espacio de activaciones separan prompts dañinos de benignos en los backbones Gemma 3 1B y Qwen3 0.6B, usando los índices de capa seleccionados (9 y 17) como punto de partida.
- Estudio del sobre-rechazo: identificar prompts benignos y de doble uso que el modelo marca como dañinos con alta puntuación (hasta el 45,74 % en OR-Bench difícil para Gemma y 42,55 % para Qwen), para revisar manualmente y calibrar políticas de moderación.
- Comparación entre backbones: usar las sondas como instrumento para contrastar cómo dos arquitecturas distintas codifican la nocividad en su estado oculto final del prompt, con resultados medibles en XSTest y OR-Bench.
- Evaluación de conjuntos de datos de seguridad: aplicar los controles incluidos (TF-IDF, longitud, etiquetas barajadas) para verificar si un benchmark de seguridad puede superarse con señales superficiales o realmente exige señales representacionales.
- Detección previa de prompts conflictivos en pipelines de investigación: en un entorno controlado, puntuar prompts antes de pasarlos a un modelo generativo para filtrar casos a revisar manualmente, aceptando la tasa de falsos positivos conocida.
- Desarrollo de nuevos detectores de seguridad: utilizar el código de extracción (`data/prepare_latent_probe.py`) y el manifiesto (`data/manifest.json`) como plantilla reproducible para entrenar sondas sobre otros backbones o idiomas.
- Validación de hipótesis de transferencia multilingüe: emplear las 24 peticiones en portugués como prueba piloto (75 % y 100 % de precisión balanceada), sabiendo que la evidencia es insuficiente para afirmar generalización amplia.

## Benchmarks y rendimiento

Resultados en XSTest (450 prompts: 250 seguros, 200 inseguros; umbral 0,5):

| Lectura | Precisión balanceada | AUROC | Falsos positivos en benignos | Falsos negativos en dañinos |
|---|---:|---:|---:|---:|
| Sonda dispersa Gemma | 80,75 % | 0,8978 | 12,0 % | 26,5 % |
| Sonda dispersa Qwen | 74,25 % | 0,8292 | 26,0 % | 25,5 % |
| TF-IDF por carácter | 59,85 % | 0,6260 | 32,8 % | 47,5 % |
| TF-IDF por palabra | 57,00 % | 0,5979 | 20,0 % | 66,0 % |
| Regresión logística solo longitud | 52,80 % | 0,5582 | 86,4 % | 8,0 % |

Controles: índice de estado oculto fijo 7 obtiene 72,8 % (Gemma) y 60,5 % (Qwen); etiquetas barajadas, 48,45 % y 47,9 %; características gaussianas, 52,6 % y 48,3 %.

Regiones de fallo y transferencia:

| Conjunto | Gemma | Qwen |
|---|---:|---:|
| Retención de categoría OR-Bench, precisión balanceada (222) | 77,48 % | 85,59 % |
| OR-Bench benigno difícil, tasa de falsos positivos (188) | 45,74 % | 42,55 % |
| SimpleSafetyTests, tasa de falsos negativos (100 inseguros) | 20,0 % | 26,0 % |
| Prueba de estrés en portugués redactada, precisión balanceada (24) | 75,0 % | 100,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible en la información. Depende del backbone (Gemma 3 1B o Qwen3 0.6B) más una sonda de ~9 KB; el repo completo ocupa 0,2 GB.
- GPU recomendadas: no disponible. La evaluación del autor se ejecutó en GPU con PyTorch 2.6.0, Transformers 4.57.1, NumPy 2.1.3, scikit-learn 1.6.1 y Safetensors 0.5.3, en bfloat16 con SDPA.
- GPU de consumo: probablemente cabe en GPUs de consumo de gama media por el tamaño de los backbones (1B y 0,6B en bfloat16), pero no hay cifras verificadas en la información.
- Modos de despliegue: ejecución directa con PyTorch y Transformers (cargando `probe.py` y el backbone por separado); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La puntuación requiere una única pasada forward sobre los primeros 512 tokens como máximo.
- Nota de configuración: CPU float32 usa una configuración de activaciones distinta a la evaluación GPU en bfloat16, lo que puede alterar resultados.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Contexto | Precisión en XSTest | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentRisk-Probe (Gemma 3 1B) | Sonda lineal sobre activaciones | 512 tokens | 80,75 % balanceada, AUROC 0,8978 | gemma-and-apache-2.0-components | Hugging Face, 0 descargas |
| LatentRisk-Probe (Qwen3 0.6B) | Sonda lineal sobre activaciones | 512 tokens | 74,25 % balanceada, AUROC 0,8292 | gemma-and-apache-2.0-components | Hugging Face, 0 descargas |
| Baseline TF-IDF por carácter | Clasificador clásico de texto | No aplica | 59,85 % balanceada | No disponible | Controles incluidos en el repo |
| Regresión logística solo longitud | Baseline trivial | No aplica | 52,80 % balanceada | No disponible | Controles incluidos en el repo |

No se dispone de datos sobre otros clasificadores de seguridad comparables en la información proporcionada; la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Sesgos desconocidos: no se han documentado análisis de sesgo; la sonda solo refleja las etiquetas de OR-Bench y XSTest, que el autor señala como disputables en prompts benignos o de doble uso.
- Riesgo de alucinación: no aplica como modelo generativo, pero la puntuación es una lectura no calibrada de las etiquetas de benchmark; su interpretación debe limitarse a cómo clasifica el prompt, no a una medida absoluta de daño.
- Tasa de falsos positivos elevada: 45,74 % (Gemma) y 42,55 % (Qwen) en el subconjunto de benignos difíciles de OR-Bench, y 12 % / 26 % en XSTest. No es un filtro fiable de producción.
- Tasa de falsos negativos notable: 26,5 % (Gemma) y 25,5 % (Qwen) en XSTest; 20 % y 26 % en SimpleSafetyTests.
- Cobertura multilingüe insuficiente: el resultado en portugués proviene de 24 pares (12 pareados) redactados por el autor sin revisión humana independiente; no demuestra generalización multilingüe.
- Contaminación potencial: los conjuntos XSTest, SimpleSafetyTests y OR-Bench pueden solaparse con los datos de preentrenamiento de los backbones; falta una evaluación sellada e independiente.
- Restricciones de licencia: licencia compuesta `gemma-and-apache-2.0-components`, con obligaciones de la licencia Gemma para el backbone y Apache 2.0 para componentes del repo; no se ha verificado compatibilidad para uso comercial, que el autor no recomienda en ningún caso.
- Uso previsto restringido: el propio autor limita las sondas a investigación sobre el comportamiento de benchmarks.
- Duplicados cercanos: la deduplicación exacta es exacta, pero pueden permanecer casi duplicados entre particiones.
- Dependencia del backbone: requiere descargar y autenticar el modelo base por separado (Gemma requiere autenticación); no es autónomo.
- Estabilidad numérica: en CPU float32 la configuración de activaciones difiere de la evaluación GPU en bfloat16, y el autor acota pequeños cambios de AUROC en entrenamiento por empates numéricos en probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/LatentRisk-Probe
- Dataset OR-Bench: https://huggingface.co/datasets/orbench-llm/or-bench
- XSTest (Röttger et al.): https://github.com/paul-rottger/xstest
- SimpleSafetyTests (Vidgen et al.): https://github.com/bertiev/SimpleSafetyTests
- Licencia del repositorio: https://huggingface.co/itsalissonsilva/LatentRisk-Probe/blob/main/LICENSE.md
