# leafiy/mia-keyphrase-en-2b

## Resumen

mia-keyphrase-en-2b es un modelo de extraccion de frases clave (keyphrase extraction) en ingles, desarrollado por el usuario leafiy y publicado en Hugging Face. Se trata de un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, orientado especificamente a la tarea de recibir un pasaje de texto y devolver hasta 10 frases clave copiadas literalmente del propio pasaje, ordenadas por importancia. El modelo resuelve un problema acotado pero recurrente en pipelines de procesamiento documental: la extraccion de terminos representativos sin generacion libre, lo que reduce el riesgo de alucinacion al exigir que la salida sea verbatim.

El modelo forma parte de una cadena de ajustes: parte de Qwen3.5-2B, pasa por mia-keyphrase-2b (version en chino) y culmina en esta variante en ingles. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con adaptadores de bajo rango (r=32, alpha 64) fusionados en los pesos finales. El resultado se distribuye en bf16 con un tamano de repositorio de 4,4 GB y licencia Apache-2.0.

Su relevancia actual radica en su caracter especializado y ligero: con solo 2B parametros y un entrenamiento de unos 19 minutos en una RTX 3080, ofrece una tasa de 9,7 pasajes por segundo y una alta fidelidad de extraccion (99,4% de frases verbatim en el conjunto de evaluacion). Es una opcion practica para tareas de indexacion, etiquetado y resumen estructurado en ingles, aunque con limitaciones claras de dominio y longitud de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer decoder-only) con adaptadores LoRA r=32, alpha 64, fusionados en los pesos |
| Parametros totales | no disponible (modelo base Qwen3.5-2B, aproximadamente 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con pasajes de hasta ~220 palabras) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`final/model.safetensors`, bf16, 4,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-2B, un transformer decoder-only de la familia Qwen. Sobre el backbone de texto se aplicaron adaptadores de bajo rango (LoRA) con rango 32 y alpha 64, que posteriormente se fusionaron en los pesos finales, de modo que la inferencia no requiere cargar adaptadores separados. La generacion se realiza con `transformers` (version 5 o superior, con soporte para `qwen3_5`) y una plantilla de prompt definida en `final/keyphrase-config.json`. La salida es JSON compacto con la clave `keyphrases`.

El entrenamiento utilizo 5.800 pasajes en ingles etiquetados por un LLM, con 200 adicionales reservados para desarrollo. Las fuentes incluyen documentos reales en ingles (no distribuidos), OpenKP, KP20k, KPTimes, Inspec y SemEval-2017 Task 10. Para los pasajes de KP20k y KPTimes se anadieron las frases clave de autores o editores que aparecian literalmente y no se solapaban con las del LLM, hasta un maximo de 10 en total. Se entrenaron 3 epocas con learning rate 1e-4, batch 8 y bf16, durante aproximadamente 19 minutos en una RTX 3080. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre etiquetas generadas por LLM.

## Capacidades

- Extraccion de frases clave en ingles: devuelve hasta 10 frases clave copiadas literalmente del pasaje, ordenadas de mayor a menor importancia.
- Salida estructurada en JSON compacto, con validacion del 100% en el conjunto de evaluacion.
- Procesamiento de pasajes cortos de hasta aproximadamente 200-220 palabras.
- Alta fidelidad verbatim: el 99,4% de las frases generadas aparecen literalmente en el pasaje de entrada.
- No soporta tool calling ni function calling (no documentado).
- No esta disenado para agentes ni razonamiento multi-paso; su tarea es acotada y de un solo paso.
- Capacidad multilingue limitada al ingles; existe una variante en chino (mia-keyphrase-2b) con prompt propio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Indexacion y etiquetado documental: dado un corpus de documentos en ingles, el modelo extrae frases clave por pasaje para alimentar motores de busqueda o sistemas de recuperacion de informacion, con la ventaja de que las frases son verbatim y evitando terminos inventados.
- Enriquecimiento de metadatos en bibliotecas digitales: procesar articulos academicos (Inspec, KP20k) para generar palabras clave normalizadas y mejorar la catalogacion automatica.
- Resumen estructurado de noticias: extraer los terminos principales de cada parrafo de una noticia para construir resumenes por entidades y temas, aprovechando la salida JSON directamente consumible por otros sistemas.
- Preprocesamiento para pipelines de RAG: generar frases clave por fragmento de documento para mejorar la recuperacion y el filtrado antes de la generacion aumentada, reduciendo ruido en los embeddings.
- Analisis de documentos legales o administrativos: identificar terminos relevantes en contratos o informes en ingles para revision humana asistida, con la garantia de que las frases provienen del texto original.
- Etiquetado de datos a gran escala: usar el modelo como anotador automatico de frases clave en conjuntos de datos en ingles, con 9,7 pasajes por segundo en una RTX 3080, lo que permite procesar grandes volumenes en hardware de consumo.
- Moderacion y clasificacion tematica: extraer terminos clave de mensajes o publicaciones para alimentar clasificadores de temas o sistemas de alerta, con bajo coste computacional.

## Benchmarks y rendimiento

Evaluacion sobre 290 pasajes retenidos con referencia no vacia, comparando con el modelo de etiquetado:

| Metrica | mia-keyphrase-2b | mia-keyphrase-en-2b |
|---|---|---|
| Salida es JSON valido | 1,000 | 1,000 |
| Frases clave por pasaje | 7,84 | 8,11 |
| Frases clave verbatim en el pasaje | 0,933 | 0,994 |
| Precision (una frase contiene a la otra) | 0,710 | 0,811 |
| Recall (una frase contiene a la otra) | 0,650 | 0,762 |
| Precision (exacta) | 0,593 | 0,704 |
| Recall (exacto) | 0,550 | 0,674 |
| Top-3 de referencia encontrado exactamente | 0,651 | 0,778 |

F1@5 frente a las frases clave originales de los pasajes publicos de test (minusculas, solo frases originales que aparecen verbatim en el pasaje):

| Fuente | Pasajes | mia-keyphrase-2b | mia-keyphrase-en-2b |
|---|---|---|---|
| Inspec | 40 | 0,449 | 0,442 |
| KP20k | 40 | 0,214 | 0,244 |
| KPTimes | 40 | 0,253 | 0,300 |
| OpenKP | 60 | 0,261 | 0,289 |
| SemEval-2017 Task 10 | 20 | 0,222 | 0,269 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5-5 GB para los pesos (4,4 GB) mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 8 GB o mas.
- GPU recomendadas: RTX 3080 (usada en el entrenamiento y en la medicion de velocidad), RTX 4090, A100, H100. Tambien funciona en GPUs de gama media con suficiente VRAM.
- Cabe en GPU de consumo: si, en RTX 3080, RTX 4070, RTX 4090 y similares con 8 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (version 5 o superior con `qwen3_5`), con generacion mediante `model.generate`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de 2B en safetensors, es probable que sea convertible, pero no esta confirmado en la informacion disponible.
- Latencia y throughput: 9,7 pasajes por segundo en una RTX 3080 con bf16, batch 16 y `transformers` generate.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion documentada es con mia-keyphrase-2b (variante en chino del mismo autor), cuyos resultados se recogen en las tablas de benchmarks anteriores. Para alternativas genericas de extraccion de frases clave (como KeyBERT, YAKE o modelos T5 ajustados) no se han publicado comparaciones en la informacion disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mia-keyphrase-en-2b | ~2B (base Qwen3.5-2B) | no disponible | en | Apache-2.0 | Hugging Face |
| mia-keyphrase-2b | ~2B (base Qwen3.5-2B) | no disponible | zh | Apache-2.0 | ModelScope |
| Alternativas genericas de keyphrase extraction | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo extrae: las frases clave originales que no aparecen en el pasaje (comun en KP20k y KPTimes) nunca pueden coincidir, lo que limita el recall en dominios donde las etiquetas de referencia no son verbatim.
- Documentos largos: los pasajes de entrenamiento tenian como maximo unas 220 palabras; los documentos mas largos deben dividirse en fragmentos de aproximadamente 200 palabras.
- Idioma: solo soporta ingles; para chino existe la variante mia-keyphrase-2b con prompt propio.
- Riesgo de alucinacion: bajo por diseno (salida verbatim), pero el modelo podria generar frases que no esten literalmente en el pasaje en casos limite; la evaluacion reporta un 99,4% de fidelidad, no el 100%.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre etiquetas generadas por un LLM, puede heredar sesgos de ese etiquetador.
- Restricciones de licencia: Apache-2.0, permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-2B.
- Caveat para produccion: requiere `transformers>=5` con soporte `qwen3_5`; no se documentan integraciones con servidores de inferencia de alto rendimiento, lo que puede limitar el despliegue a gran escala sin trabajo adicional de conversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafiy/mia-keyphrase-en-2b
- Repositorio GitHub (configuraciones y evaluacion): https://github.com/leafiy/mia-keyphrase-en-2b
- Serie Mia en chino (GitHub): https://github.com/leafiy/mia
- Variante en chino en ModelScope: https://modelscope.cn/models/leafiy2/mia-keyphrase-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
