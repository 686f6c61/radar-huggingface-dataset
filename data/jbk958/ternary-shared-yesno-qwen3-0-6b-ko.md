# jbk958/Ternary-Shared-YesNo-Qwen3-0.6B-KO

## Resumen

Ternary Shared Yes/No Qwen3-0.6B-KO es una variante ternaria del modelo SEU-ZZH/Shared-YesNo-Qwen3-0.6B-S1, desarrollada por el usuario jbk958. No es un modelo generativo al uso: se trata de un modelo de decisión basado en un diffusion LM bidireccional (MDLM) que responde preguntas de opción múltiple, sí/no y puntuaciones ordinales leyendo las probabilidades en un slot compartido de máscara Yes/No. La arquitectura subyacente deriva de Qwen3-0.6B, con 596.049.920 parámetros totales.

La innovación principal es la cuantización ternaria de las 196 proyecciones lineales (q/k/v/o y gate/up/down en 28 capas), cuyos pesos solo toman valores en {−s, 0, +s} con una escala bf16 compartida por cada dos pesos. El entrenamiento se realizó con QAT de parámetro completo, destilación de conocimiento desde un profesor denso, escalas de fila aprendibles y EMA de pesos, todo en un único portátil Apple M1 Pro con 16 GB de memoria.

El modelo está orientado al coreano (con soporte para inglés, japonés y chino) y, pese a la cuantización agresiva, supera al modelo base bf16 en tareas de decisión en coreano en 25,8 puntos de precisión macro. Es relevante por demostrar que el QAT ternario con grupo pequeño puede preservar calidad en tareas de clasificación y decisión, aunque a costa de un almacenamiento de 10 bits por peso de proyección en lugar de los 1,58 bits teóricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDLM (diffusion LM bidireccional) derivada de Qwen3, con readout compartido Yes/No |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria {−s, 0, +s} en 196 proyecciones lineales; embedding y normas en bf16; copia empaquetada a 2 bits en packed-2bit/ |
| Idiomas soportados | Coreano (ko), inglés (en), japonés (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (valores ternarios materializados en bf16); copia empaquetada de 2 bits con unpack.py |

## Arquitectura y entrenamiento

El modelo es un diffusion LM bidireccional (MDLM) construido sobre la arquitectura de Qwen3-0.6B, con el mismo modeling_qwen3.py, configuración y tokenizador que el modelo base. Las 196 proyecciones lineales (q/k/v/o, gate/up/down en 28 capas) almacenan valores ternarios con una escala bf16 por cada dos pesos (group size 2), lo que resulta en 10 bits por peso de proyección empaquetado. El embedding (con LM head atado) y las normas se mantienen en bf16 y se entrenaron en alta precisión. El readout es un slot compartido de máscara Yes/No sin cambios respecto al base.

El entrenamiento se realizó con QAT de parámetro completo sobre los 596 millones de parámetros, sin LoRA ni capas congeladas, usando un estimador straight-through con identidad. Se aplicaron varias técnicas: destilación de conocimiento desde un profesor denso B1 (S1 afinado en bf16 sobre datos coreanos) con pérdida 0,7·CE + 0,3·T²·KL y T=2; escalas de fila de salida aprendibles estilo LSQ/ParetoQ; EMA de pesos en fp32 cada 4 actualizaciones con decaimiento 0,98; aumento de orden de opciones; y un schedule WSD con cooldown lineal seguido de recalentamiento constante. El pool de datos expanded-v1 contiene 163.230 ejemplos de KLUE-NLI/STS/YNAT, NSMC, MASSIVE (en/ja/zh) y SST-5. El entrenamiento se ejecutó en un Apple M1 Pro de 16 GB con Adafactor troceado, checkpointing de gradientes y micro-batch 1 con acumulación de 16 pasos.

## Capacidades

- Respuesta a preguntas de opción múltiple mediante lectura de probabilidades en el slot Yes/No compartido.
- Decisión binaria sí/no sobre pares de texto o consultas.
- Puntuación ordinal (por ejemplo, sentimiento en escala) mediante las mismas probabilidades del slot.
- Clasificación de tareas de NLI, STS y detección de temas (YNAT) en coreano.
- Análisis de sentimiento en coreano (NSMC) e inglés (SST-5).
- Soporte multilingüe limitado a coreano, inglés, japonés y chino (MASSIVE).
- No soporta generación de texto libre ni conversación multi-turno: es un modelo de decisión, no de chat.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM generativos.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Moderación de contenido binaria: el modelo puede clasificar pares de texto como aceptables o no aceptables leyendo la probabilidad del slot Yes/No, adecuado por su bajo coste de inferencia y su naturaleza determinista de decisión.
- Análisis de sentimiento en coreano: entrenado sobre NSMC, puede puntuar reseñas o comentarios en una escala ordinal usando las probabilidades del slot, con un rendimiento superior al modelo base bf16 en 25,8 puntos de precisión macro.
- Detección de temas en textos coreanos: mediante KLUE-YNAT, puede asignar categorías temáticas a documentos, útil en pipelines de enrutamiento o etiquetado automático.
- Inferencia de relación textual (NLI): con KLUE-NLI, puede determinar si un par de frases implica, contradice o es neutral, integrándose en sistemas de verificación de hechos o deduplicación semántica.
- Similitud semántica de frases: con KLUE-STS, puede puntuar la similitud entre dos textos, aplicable a búsqueda semántica o agrupamiento de documentos.
- Clasificación multilingüe ligera: con MASSIVE en inglés, japonés y chino, puede etiquetar intenciones en asistentes de voz o chatbots de dominio cerrado sin necesidad de GPUs de gran capacidad.
- Despliegue en dispositivos con recursos limitados: al ocupar 1,19 GB en bf16 materializado (862 MB empaquetado a 2 bits), puede ejecutarse en entornos con poca VRAM o incluso en CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

La información proporcionada solo indica que el modelo supera al base bf16 en 25,8 puntos de precisión macro en tareas de decisión en coreano. No se han publicado tablas detalladas de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

| Metrica | Resultado |
|---|---|
| Precisión macro en coreano (vs. base bf16) | +25,8 puntos |
| NLL coreano del profesor B1 | 0,887 |
| NLL coreano tras cooldown | 0,512 |
| NLL coreano tras entrenamiento constante sin KD | 0,500 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 materializado; 862 MB en la copia empaquetada a 2 bits (más overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090; también A100/H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers con safetensors (sin kernels personalizados); la copia empaquetada requiere unpack.py para reconstruir los tensores; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ternary-Shared-YesNo-Qwen3-0.6B-KO | 596 M | No disponible | Apache 2.0 | Decisión con diffusion LM ternario |
| SEU-ZZH/Shared-YesNo-Qwen3-0.6B-S1 (base) | 596 M | No disponible | No disponible | Decisión con diffusion LM en bf16 |
| Qwen3-0.6B | 596 M | No disponible | No disponible | LLM generativo denso |

El modelo base S1 es la referencia directa: misma arquitectura y tokenizador, pero en bf16 y sin los datos coreanos adicionales. Qwen3-0.6B comparte el origen arquitectónico pero es un modelo generativo, no un modelo de decisión. No se dispone de datos de benchmarks comparativos detallados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: solo produce decisiones a través del slot Yes/No; usarlo para generación libre dará resultados incorrectos.
- El formato ternario con group size 2 implica 10 bits por peso de proyección empaquetado, no 1,58 bits; el ahorro de almacenamiento es menor de lo que sugiere la etiqueta "ternary".
- La variante anterior con group size 64 (≈2,25 bits/peso) colapsó en KLUE-NLI prediciendo una sola etiqueta; existe riesgo de degradación si se modifica el esquema de cuantización.
- Sesgos conocidos: no se documentan en la información disponible; los datasets de entrenamiento (KLUE, NSMC, MASSIVE, SST-5) pueden introducir sesgos de dominio y de idioma.
- Riesgo de alucinación: limitado por la naturaleza de decisión, pero las probabilidades del slot Yes/No pueden ser poco calibradas en dominios fuera de los datos de entrenamiento.
- Cobertura de idiomas limitada a coreano, inglés, japonés y chino; el rendimiento fuera de coreano no está cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base S1 no tiene licencia especificada en la información disponible, lo que conviene verificar antes de producción.
- Requiere el código personalizado modeling_qwen3.py del modelo base; no es plug-and-play con transformers estándar sin ese archivo.
- El proceso de entrenamiento reiniciaba el proceso cada 10-25 actualizaciones por fragmentación de memoria; la reproducibilidad exacta del entrenamiento no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jbk958/Ternary-Shared-YesNo-Qwen3-0.6B-KO
- Modelo base: https://huggingface.co/SEU-ZZH/Shared-YesNo-Qwen3-0.6B-S1
- Copia empaquetada a 2 bits: https://huggingface.co/jbk958/Ternary-Shared-YesNo-Qwen3-0.6B-KO/tree/main/packed-2bit
- Datasets mencionados: KLUE, NSMC, AmazonScience/massive, SetFit/sst5 (disponibles en Hugging Face)
