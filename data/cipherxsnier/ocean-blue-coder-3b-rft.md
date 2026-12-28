# cipherxsnier/ocean-blue-coder-3b-rft

## Resumen

Ocean Blue Coder 3B — RFT es un adaptador LoRA de rango 16 sobre el modelo base Qwen2.5-Coder-3B-Instruct (3.000 millones de parámetros, licencia Apache 2.0) desarrollado por Thomas Lee Harvey (cipherxsnier) en el marco del proyecto AgentProof. Su objetivo es una tarea muy concreta y acotada: predecir el valor de retorno de una función Python, razonando paso a paso antes de emitir una línea final con el formato `ANSWER: <literal de Python>`. No es un asistente de programación general ni un modelo conversacional.

El adaptador se entrenó mediante un proceso de rejection sampling con verificación por ejecución: se generaron 4.000 funciones sintéticas, se ejecutó cada programa para obtener la respuesta correcta y se muestrearon cuatro intentos por problema con el modelo base. Solo se conservaron las trazas cuyo resultado final coincidía exactamente con la ejecución del programa, lo que dio 3.511 trazas verificadas. Con ese conjunto se hizo un ajuste LoRA de dos épocas sobre el modelo base.

El resultado publicado es un 60,7–62,0 % de acierto (91–93 de 150 ítems) en el examen congelado Blue Boards `code_reading` (ítems de test de CRUXEval), frente al 58,0 % (87 de 150) del modelo base. Es un modelo pequeño, recién publicado en Hugging Face (2026-12-28), con licencia MIT sobre el adaptador y sin datos de idiomas declarados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con adaptador LoRA (r=16, alpha=32) sobre Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3.000 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros entrenables (no disponible de forma exacta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la model card (el adaptador está en fp16; el base admite las cuantizaciones propias de Qwen2.5-Coder) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el adaptador; Apache 2.0 para el modelo base Qwen2.5-Coder-3B-Instruct |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Coder-3B-Instruct, un transformer causal de 3.000 millones de parámetros, más un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas de proyección. En la librería PEFT se cargan con `PeftModel.from_pretrained`. El hash sha256 del archivo del adaptador es `b645f1d2ff15a9b0b8eb0361cfcfaf37fba2ada8e96bdade06816d16500d5726`.

El entrenamiento sigue el pipeline AgentProof en cinco fases: generación de 4.000 funciones Python nuevas con `gen_crux_fresh.py` (sin usar ningún ítem de CRUXEval, excluyendo además los cuerpos de las funciones del examen), muestreo de 4 intentos por problema a temperatura 0,7, verificación por ejecución con el scorer congelado del examen (se acepta solo si el `ANSWER:` coincide con el valor ejecutado), entrenamiento LoRA con 2 épocas, lr 1e-4 y pérdida únicamente sobre la respuesta (`rft.py`), y re-evaluación con los mismos ajustes. Se resolvieron al menos una vez 2.868 de los 4.000 problemas y se conservaron 3.511 trazas verificadas (sha256 `a0e3f4a361d9f9fa96f209b965698f3df311cb64f08ade13add6c1e3cf0fc85b`). El autor documenta también un adaptador de la ronda 2 que fue rechazado por no superar el umbral de calidad (84/150), una muestra explícita de que el filtro de aceptación actúa como control de regresiones.

## Capacidades

- Predicción del valor de retorno de funciones Python: recibe el cuerpo de una función y una llamada concreta y emite un valor de retorno literal de Python tras un razonamiento paso a paso.
- Razonamiento de código con traza explicativa: el prompt de entrenamiento pide explícitamente el razonamiento antes de la línea final `ANSWER: ...`.
- Generación de texto en el formato declarado (pipeline `text-generation`).
- Tool calling / function calling: no documentado; el modelo no está entrenado para ello.
- Uso como agente o razonamiento multi-paso general: no soportado más allá de la tarea de lectura de código.
- Capacidades multilingües: no disponible; los datos de entrenamiento son programas Python sintéticos con cadenas, listas y diccionarios.
- Modo "thinking" o etiquetas think: no documentado en la model card.

## Casos de uso

- Evaluación de respuestas de modelos en lectura de código: usar el adaptador como referencia en experimentos de verificación de razonamiento sobre Python, ya que su prompt y su formato de salida están muy acotados y son reproducibles (la temperatura 0 permite comparaciones estables).
- Filtro previo en pipelines de ejecución de código: ante una función Python y una llamada concreta, obtener un valor de retorno esperado que sirva de comprobación cruzada frente al runner real (si discrepan, marcar el caso para revisión humana).
- Generación de datos de entrenamiento: usar las predicciones verificadas por ejecución como fuente de ejemplos de razonamiento paso a paso para destilar modelos más grandes o afinar otros modelos de tamaño similar.
- Testing automatizado de funciones puras: el adaptador puede proponer valores de retorno esperados para funciones deterministas de cadenas, listas y diccionarios que luego se comparan con la ejecución real en CI.
- Investigación reproducible sobre métodos RFT y rejection sampling: el autor publica el generador, el bucle de entrenamiento y las firmas Ed25519 de los resultados; sirve como caso de estudio de un pipeline "verificado por ejecución" de extremo a extremo.
- Benchmark interno de razonar-y-predecir: integrar el modelo en una suite de exámenes de lectura de código para monitorizar la calidad de una cadena de modelos (base, adaptadores intermedios y versiones finales) con un scorer congelado.

## Benchmarks y rendimiento

Examen Blue Boards `code_reading`: 150 ítems de test de CRUXEval, score exacto en coincidencia, congelado mediante sha256 del archivo (`bcf7768ff8eb25ae9071e52fd11250be7c06088df96d9f167f9ff9a4174a12a7`) y del scorer (`cf72d035a1be2088dbaaaeb93d2acb3a44f8985f8df3c34df73015cbe8534104`). Ajustes comunes: vLLM fp16, temperatura 0, max_tokens 1024, mismo prompt.

| Modelo | Aciertos / 150 | Porcentaje |
|---|---|---|
| Qwen2.5-Coder-3B-Instruct (base) | 87 | 58,0 % |
| Ocean Blue Coder 3B — RFT (adaptador) | 91 y 93 en dos ejecuciones | 60,7–62,0 % |
| ocean-blue-reviewer-3b-109 (revisor Stage-4, distinta tarea) | 32 | 21,3 % |
| Adaptador ronda 2 (rechazado, no publicado) | 84 | 56,0 % |

El autor advierte que las ejecuciones a temperatura 0 variaron ±2 por el batching en fp16, por lo que la cifra honesta es 91–93 y la ganancia sobre el modelo base es de 4–6 ítems. No se han publicado resultados en MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 3.000 millones de parámetros; en fp16 ocupa aproximadamente 6 GB de VRAM más el adaptador LoRA (0,1 GB de repo). En 8 bits, alrededor de 3–4 GB; en 4 bits, alrededor de 2 GB. La model card no publica cifras exactas.
- GPUs recomendadas: el autor entrenó en una Google Colab L4 (24 GB) y evaluó con vLLM en fp16. Una RTX 3090/4090 (24 GB) sobra para el adaptador y el modelo base en fp16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en fp16 (con margen estrecho) y en 4–6 GB con cuantización. La model card no enumera tarjetas compatibles.
- Opciones de despliegue: vLLM (usado por el autor para el examen, en fp16) y Transformers + PEFT (snippet publicado en la model card); llama.cpp y Ollama dependerían de que se convierta el adaptador al formato GGUF, algo no documentado. TGI tampoco está documentado.
- Latencia y throughput: no disponibles; la model card solo indica el ajuste de evaluación (temperatura 0, max_tokens 1024).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen `code_reading` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue Coder 3B — RFT | 3.000 M + LoRA | no disponible | 91–93 / 150 (60,7–62,0 %) | MIT (adaptador) / Apache 2.0 (base) | Hugging Face (repo `cipherxsnier/ocean-blue-coder-3b-rft`) |
| Qwen2.5-Coder-3B-Instruct (base) | 3.000 M | no disponible | 87 / 150 (58,0 %) | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-3B-Instruct`) |
| ocean-blue-reviewer-3b-109 | no disponible | no disponible | 32 / 150 (21,3 %) | no disponible | no disponible (referencia en la model card) |

Otros modelos comparables de la misma familia o tamaño (por ejemplo, adaptadores LoRA de 3B sobre Qwen2.5-Coder) no están documentados en la información proporcionada.

## Limitaciones y advertencias

- Tarea única y estrecha: el adaptador predice el valor de retorno de una función Python; no es un asistente de programación general ni un revisor de código.
- Examen pequeño (150 ítems): diferencias de unos pocos ítems pueden ser ruido estadístico; la propia variabilidad de ±2 a temperatura 0 limita la conclusión a una mejora de 4–6 ítems sobre el base.
- Entrenamiento con programas sintéticos de cadenas, listas y diccionarios: el rendimiento en código real y complejo puede mejorar menos de lo que sugiere el examen.
- Riesgo de alucinación en el valor `ANSWER:`: el formato exige un literal de Python y el modelo puede emitir un valor plausible pero incorrecto si el razonamiento falla; conviene verificar con ejecución.
- Sesgos: no documentados; el corpus de entrenamiento es sintético y en inglés de programación, sin análisis de sesgos publicado.
- Idioma: no se declaran idiomas soportados; el prompt de entrenamiento y evaluación está en inglés.
- Licencia: el adaptador es MIT, pero el modelo base mantiene Apache 2.0, así que el uso comercial está sujeto a las condiciones de ambos.
- La licencia Apache 2.0 del base y el hash de verificación del adaptador no eximen de revisar las firmas Ed25519 (`exam_chain.jsonl`, `pubkey.txt`) si se va a citar el resultado en un trabajo propio.
- Sin datos de cuantizaciones, contexto máximo ni benchmarks estándar (MMLU, HumanEval, GSM8K) publicados: no se pueden usar como referencia de calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-coder-3b-rft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Infraestructura de pruebas (AgentProof): https://agentproofchain.com
- Archivos de verificación citados en la model card: `exam_chain.jsonl`, `pubkey.txt`, `gen_crux_fresh.py`, `rft.py` (en el repositorio del adaptador)
