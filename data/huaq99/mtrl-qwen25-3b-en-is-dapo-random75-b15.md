# huaq99/mtrl-qwen25-3b-en-is-dapo-random75-b15

## Resumen

El modelo `mtrl-qwen25-3b-en-is-dapo-random75-b15`, publicado por el usuario huaq99 en Hugging Face, es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, especializado en traducción automática del inglés al islandés. No se trata de un modelo entrenado desde cero, sino de un ajuste fino paramétrico eficiente (aproximadamente 0,5 GB de pesos adicionales) que se aplica sobre los pesos congelados del modelo base de 3.000 millones de parámetros de Qwen.

La relevancia del artefacto está en su enfoque experimental: el autor indica que emplea actualizaciones de política con submuestreo aleatorio (en torno al 75% de las actualizaciones) y un tamaño de lote de 15, en lo que parece ser una variante de entrenamiento tipo DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization) aplicada a traducción. Sobre un conjunto de validación histórica de 240 elementos, el adaptador reporta 17,99 BLEU y 41,42 chrF++, métricas modestas pero medibles para un par de lenguas de bajos recursos como es el islandés.

El modelo es de interés para investigadores que trabajan en traducción automática de lenguas de bajos recursos y en métodos de alineación con refuerzo sobre modelos pequeños, más que para despliegues de producción. Su licencia es la qwen-research del modelo base, y el adaptador solo declara soporte para inglés e islandés. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones en el modelo base; el adaptador LoRA ocupa 0,5 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero el adaptador no lo declara) |
| Tipos de cuantizacion | No disponible; el repositorio contiene safetensors del adaptador, no pesos cuantizados |
| Idiomas soportados | Ingles (en) e islandes (is) |
| Licencia | qwen-research (declarada como `other` con `license_name: qwen-research`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen2.5-3B-Instruct por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros con atención causal estándar y tokenizador multilingüe. El adaptador en sí es un conjunto de matrices LoRA de bajo rango entrenadas mediante PEFT, que se aplican sobre las capas del modelo base sin modificar los pesos originales. El repositorio solo incluye los pesos del adaptador, no el modelo completo.

El autor describe la variante como "random75-b15": actualizaciones de política submuestreadas aleatoriamente en aproximadamente el 75% de los pasos y tamaño de lote de 15. La nomenclatura "dapo" en el nombre del modelo sugiere el uso de DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization), una familia de métodos de optimización por refuerzo, aplicada aquí a una tarea de traducción. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de SFT previas, RLHF o DPO más allá de lo implícito en el nombre. El autor publica un hash SHA-256 de los pesos y remite a `experiment_results.md` y `eval_results.json` para la evidencia numérica, pero esos ficheros no se detallan en la información proporcionada.

## Capacidades

- Traducción automática del inglés al islandés, tarea principal del adaptador.
- Generación de texto en inglés e islandés heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en inglés, aunque el adaptador puede degradar ligeramente estas capacidades al estar especializado en traducción.
- Soporte de conversaciones multi-turno, siempre que se respete el formato de chat del modelo base.
- No se declara soporte explícito de tool calling, function calling ni agentes en la información disponible; estas capacidades dependerían del modelo base y no están garantizadas tras el ajuste.
- No se declara soporte de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Traducción de documentación técnica del inglés al islandés: el adaptador puede integrarse en un pipeline de traducción por lotes usando el modelo base cargado con PEFT, adecuado para volúmenes moderados de texto técnico donde se prioriza el coste frente a la calidad máxima.
- Localización de interfaces y textos de producto: útil para equipos que necesitan versiones en islandés de cadenas cortas y consistentes, con revisión humana posterior dado el BLEU reportado.
- Investigación en traducción de bajos recursos: el adaptador sirve como punto de partida reproducible para experimentar con métodos DAPO y submuestreo de actualizaciones en pares de lenguas con pocos datos.
- Generación de subtítulos y transcripciones traducidas: puede emplearse en flujos donde se traducen segmentos cortos del inglés al islandés y se requiere un modelo pequeño que quepa en una sola GPU.
- Prototipado de asistentes bilingües inglés-islandés: combinado con el modelo base, permite construir demos de chat que respondan en islandés a partir de entradas en inglés.
- Evaluación comparativa de adaptadores LoRA: útil como referencia en estudios que comparan variantes de entrenamiento (submuestreo, tamaño de lote) sobre el mismo modelo base para una tarea de traducción concreta.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Resultado |
|---|---|---|
| BLEU | Holdout histórico de 240 elementos (en→is) | 17,99 |
| chrF++ | Holdout histórico de 240 elementos (en→is) | 41,42 |
| WMT completo | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones directas con otros adaptadores o modelos en el mismo conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión FP16, el modelo base de 3.000 millones de parámetros requiere aproximadamente 6-7 GB, más el adaptador LoRA (0,5 GB en disco, una fracción en memoria). En cuantización de 8 bits, en torno a 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte de LoRA, TGI con adaptadores, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware, la cuantización y la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-random75-b15 | 3.000 M (base) + LoRA | No disponible | Traducción en→is | qwen-research | Hugging Face (adaptador) |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens (según modelo base) | Instrucciones generales multilingües | qwen-research | Hugging Face |
| Adaptadores de traducción en→is sobre modelos mayores (p. ej. Llama o Mistral) | 7.000-8.000 M | Variable | Traducción en→is | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en el mismo conjunto de evaluación en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo declara soporte para inglés e islandés; su uso en otros pares de lenguas no está validado.
- Las métricas reportadas (17,99 BLEU, 41,42 chrF++) provienen de un holdout histórico de 240 elementos y no de un conjunto WMT completo, por lo que no son directamente comparables con resultados publicados en campañas WMT.
- Riesgo de alucinación y de deriva semántica en textos largos o dominios especializados, habitual en modelos de 3.000 millones de parámetros.
- La licencia qwen-research impone restricciones al uso comercial; es necesario revisar los términos del modelo base antes de desplegarlo en producción.
- El repositorio no incluye el modelo base; es imprescindible cargar Qwen/Qwen2.5-3B-Instruct en la revisión indicada (`aa8e72537993ba99e69dfaafa59ed015b17504d1`) para garantizar la reproducibilidad.
- No hay evidencia publicada sobre sesgos específicos del adaptador; se heredan los del modelo base.
- El autor no documenta en la información disponible el proceso completo de entrenamiento ni los datos utilizados, lo que limita la auditabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-random75-b15
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Evidencia numérica citada por el autor: `eval_results.json` (en el repositorio del modelo)
- Resultados del experimento citados por el autor: `experiment_results.md` (en el repositorio del modelo)
