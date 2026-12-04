# Aldoud/qwen2.5-1.5b-wikilarge-qlora-experimental

## Resumen

El modelo `Aldoud/qwen2.5-1.5b-wikilarge-qlora-experimental` es un adaptador LoRA experimental para simplificación de texto en inglés, desarrollado por Abdallah Abbas Eldoud Hamad (usuario Aldoud). No es un modelo autónomo: requiere el modelo base `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba, sobre el que se aplica mediante la librería PEFT. El adaptador se entrenó con QLoRA (cuantización NF4 de 4 bits con doble cuantización) sobre el dataset `eilamc14/wikilarge-clean`, orientado a la tarea de simplificación léxica y sintáctica de textos.

La relevancia de esta ficha es fundamentalmente metodológica y de transparencia: el propio autor documenta que el adaptador no superó al modelo base en la métrica principal. En los 121 ejemplos de test, el adaptador obtuvo un SARI de 33,72 frente a 33,81 del modelo base, una diferencia de −0,10 puntos con intervalo de confianza bootstrap del 95 % de [−2,84, +2,47]. El autor lo publica explícitamente como artefacto de investigación y aprendizaje, no recomendado para aplicaciones que requieran preservación fiable del significado.

El adaptador tiene un tamaño de repositorio de 0,0 GB (solo pesos del adaptador y tokenizador), rank LoRA 8 con alpha 16, y se distribuye bajo licencia Apache 2.0. Su interés radica en servir como ejemplo de experimento reproducible con evaluación honesta de resultados negativos, más que como herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens (dato del modelo base, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | Entrenamiento en NF4 4-bit con doble cuantizacion (bitsandbytes); el adaptador se aplica sobre backbone cuantizado en 4 bits durante la evaluacion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), tokenizer incluido |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros. La tecnica empleada es QLoRA: el backbone se cuantiza a NF4 de 4 bits con doble cuantizacion y se entrenan adaptadores de bajo rango sobre los modulos de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rank 8, alpha 16 y dropout 0,0002. La longitud maxima de secuencia de entrenamiento es de 512 tokens, con objetivo de loss solo sobre la completacion (completion-only loss), learning rate pico de 2e-4, scheduler coseno con 929 pasos de warmup, acumulacion de gradiente 8 y precision mixta FP16. El entrenamiento finalizo en el paso de optimizador 15.484.

El autor documenta una discontinuidad metodologica relevante: el entrenamiento comenzo en una GPU con tamano de batch efectivo 8 y se reanudo desde el paso 3.000 en dos GPU con batch efectivo 16. Esto afecta a la interpretacion de epocas, al data-skipping y al scheduler, por lo que no constituye un experimento controlado de dos epocas sin cambios. El dataset de entrenamiento es `eilamc14/wikilarge-clean` (declarado CC BY-SA 4.0), y el prompt previsto es la plantilla de chat del modelo base con el mensaje de usuario "Simplify the following text while preserving its meaning:" seguido del texto fuente, usando la simplificacion objetivo como completacion del asistente.

## Capacidades

- Simplificacion de texto en ingles: reescritura de textos fuente para reducir complejidad lexica y sintactica, con el prompt de simplificacion previsto.
- Generacion de texto general: hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct, incluyendo conversacion multi-turno y generacion condicionada.
- No se documenta soporte especifico de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el adaptador esta entrenado solo en ingles; el modelo base soporta mas idiomas, pero el adaptador no fue evaluado en ellos.
- No se documenta ninguna capacidad especial adicional (thinking mode, decodificacion especulativa, etc.) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre simplificacion de texto: el adaptador sirve como artefacto reproducible para estudiar el efecto de QLoRA sobre tareas de simplificacion con un modelo pequeno, comparando SARI, BLEU y chrF frente al modelo base.
- Docencia y aprendizaje de tecnicas PEFT: util como ejemplo practico de entrenamiento QLoRA con TRL y PEFT, incluyendo configuracion de rank, alpha, modulos objetivo y completion-only loss.
- Reproduccion de experimentos con resultados negativos: permite estudiar por que un adaptador LoRA no mejora al modelo base en una tarea concreta y analizar las causas (datos, prompt, longitud de secuencia, discontinuidad de entrenamiento).
- Analisis de preservacion de significado: util para diagnosticar fallos tipicos como adiciones no soportadas y perdida de informacion esencial, documentados por el autor en una revision cualitativa de 10 ejemplos.
- Prototipado interno no critico: en entornos de laboratorio, puede usarse para generar simplificaciones de borrador que un humano revise, siempre que no se requiera fidelidad semantica estricta.
- Benchmarking de pipelines de evaluacion: sirve para probar implementaciones de SARI con `evaluate`, intervalos bootstrap y comprobaciones de solapamiento con el conjunto de entrenamiento.
- No recomendado para atencion al cliente, generacion de codigo en produccion, entornos medicos, legales, financieros o de seguridad, dado que el autor lo desaconseja explicitamente para estos escenarios.

## Benchmarks y rendimiento

Resultados de evaluacion sobre 121 ejemplos de test del dataset (una referencia por ejemplo, maximo 256 tokens nuevos, decodificacion greedy, backbone 4-bit identico para base y adaptador):

| Sistema | SARI ↑ | BLEU ↑ | chrF ↑ |
|---|---:|---:|---:|
| Copia de la entrada | 57,71 | 46,57 | 78,39 |
| Modelo base | 33,81 | 16,39 | 51,71 |
| Adaptador final | 33,72 | 26,23 | 48,51 |

Diferencia adaptador menos base en SARI: −0,10 puntos, con intervalo de confianza bootstrap del 95 % de [−2,84, +2,47] usando 2.000 remuestreos. Los resultados no demuestran mejora en SARI ni equivalencia. En una revision cualitativa ciega de 10 ejemplos, el modelo base fue preferido en 6 casos, el adaptador en 3 y en 1 ninguno fue aceptable.

Caveats de evaluacion documentados por el autor: la implementacion de SARI de Hugging Face `evaluate` y sus convenciones de puntuacion de ediciones vacias explican el alto valor del baseline de copia; SacreBLEU advirtio sobre puntuacion tokenizada y el analisis de sensibilidad de detokenizacion quedo pendiente; BLEU y chrF miden solapamiento con la referencia, no correccion factual; los intervalos de confianza no incluyen variabilidad de semilla de entrenamiento; el commit del backbone de entrenamiento no se fijo de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa muy poco (rank 8 sobre 4 modulos); el backbone Qwen2.5-1.5B-Instruct en 4 bits requiere aproximadamente 1-2 GB de VRAM, y en FP16 en torno a 3-4 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM puede ejecutar el modelo base cuantizado; para entrenamiento QLoRA se uso una configuracion multi-GPU (una y luego dos GPU) segun la model card, sin especificar modelo exacto.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, dado el tamano del modelo base.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertir a GGUF, algo no documentado por el autor. vLLM y TGI soportan adaptadores LoRA, pero no se han publicado pruebas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SARI (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador Aldoud (este) | LoRA sobre 1,5B | No disponible (base 32k) | 33,72 | Apache 2.0 | Hugging Face (18 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | 33,81 | Apache 2.0 | Hugging Face |
| Baseline de copia de la entrada | No aplica | No aplica | 57,71 | No aplica | No aplica |

No se dispone de datos de otros adaptadores de simplificacion comparables en la informacion proporcionada. La comparativa con el modelo base es la mas relevante: el adaptador mejora BLEU (26,23 frente a 16,39) pero empeora ligeramente SARI y chrF, lo que sugiere mayor solapamiento con la referencia a costa de peor calidad de simplificacion y posible perdida de informacion.

## Limitaciones y advertencias

- No se ha demostrado mejora sobre el modelo base: SARI de 33,72 frente a 33,81, con intervalo de confianza que incluye el cero.
- El autor documenta adiciones no soportadas y perdida de informacion importante en la revision cualitativa.
- El adaptador no es un modelo autonomo: requiere `Qwen/Qwen2.5-1.5B-Instruct` y la libreria PEFT.
- Entrenamiento con discontinuidad metodologica (cambio de GPU y batch efectivo en el paso 3.000), lo que limita la interpretacion de epocas y scheduler.
- Solo ingles; no evaluado en otros idiomas.
- Longitud maxima de entrenamiento de 512 tokens, lo que puede limitar la simplificacion de textos largos.
- Riesgo de alucinacion y de sustitucion de contenido fuente por afirmaciones no respaldadas.
- No recomendado para aplicaciones medicas, legales, financieras o de seguridad critica, segun el propio autor.
- El dataset de entrenamiento declara CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas; la licencia del adaptador es Apache 2.0, pero deben conservarse los avisos upstream del modelo base y del dataset.
- El tokenizador incluido procede del flujo del modelo base y debe mantenerse con sus avisos de licencia.
- Evaluacion con una sola referencia por ejemplo y sin estudio humano independiente; la ceguera de la revision cualitativa no fue perfecta.
- Repositorio con 18 descargas y 0 likes: sin validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/Aldoud/qwen2.5-1.5b-wikilarge-qlora-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- GitHub del autor: https://github.com/aldoud1799/adaptive-it-assistant
- Informe del experimento: https://github.com/aldoud1799/adaptive-it-assistant/blob/main/reports/WikiLarge.md
- Ejecucion de entrenamiento (W&B): https://forge.coreweave.com/wandb/abdullah-abbas-ilxonwat/phase-3-post-training/runs/h13lg9ka
- Dataset de entrenamiento: https://huggingface.co/datasets/eilamc14/wikilarge-clean
