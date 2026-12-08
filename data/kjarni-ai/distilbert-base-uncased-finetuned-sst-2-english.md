# kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english

## Resumen

`kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english` es un rehosting sin modificaciones del modelo de análisis de sentimiento de Hugging Face, empaquetado para ejecutarse con Kjarni, un runtime nativo multiplataforma que prescinde de Python, PyTorch y ONNX Runtime. El modelo subyacente es DistilBERT, una versión destilada de BERT con 66,9 millones de parámetros, afinada sobre SST-2 (Stanford Sentiment Treebank) para clasificar texto en inglés como `POSITIVE` o `NEGATIVE`.

La relevancia de esta ficha no reside en el modelo en sí, sino en el formato de distribución: los pesos, la configuración y el tokenizador son idénticos byte a byte al original en la revisión `714eb0fa89d2f80546fda750413ed43d93601a13`, y el valor añadido es la integración con un runtime que ofrece bindings para línea de comandos, Python, Rust, C#, C++23 y Go. Esto lo hace útil para despliegues de inferencia de sentimiento en producción sin dependencias pesadas de ecosistema.

El modelo lee hasta 512 tokens, alcanza un 91,3 % de accuracy en el conjunto de desarrollo de SST-2 y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 0,3 GB y el modelo pesa aproximadamente 270 MB, descargándose en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es una versión destilada de BERT-base que reduce el número de capas de 12 a 6 y conserva 66 millones de parámetros (frente a los 110 millones de BERT-base), manteniendo aproximadamente el 97 % del rendimiento del modelo profesor en tareas de comprensión del lenguaje. La destilación se realiza mediante knowledge distillation, entrenando el estudiante para reproducir las distribuciones de salida del profesor. El modelo aquí presentado fue afinado posteriormente por Hugging Face sobre SST-2, un corpus de frases de reseñas de películas etiquetadas como positivas o negativas.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset de destilación ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de Hugging Face y no se detallan en la información proporcionada. La model card indica explícitamente que no se ha modificado nada del modelo: pesos, configuración y tokenizador son idénticos al original, y solo se ha reorganizado el archivo `tokenizer.json` (movido desde `onnx/tokenizer.json` a la raíz) y se ha sustituido la model card.

## Capacidades

- Clasificación de sentimiento binaria en inglés: etiqueta el texto como `POSITIVE` o `NEGATIVE` con una puntuación de confianza asociada.
- Devuelve todas las etiquetas con sus puntuaciones ordenadas de mayor a menor, lo que permite umbrales personalizados.
- Procesamiento de hasta 512 tokens por entrada, adecuado para frases, párrafos cortos y reseñas.
- Ejecución local sin Python, PyTorch, ONNX Runtime ni servidor, a través de la librería Kjarni.
- Bindings disponibles en línea de comandos, Python, Rust, C#, C++23 y Go.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multimodales.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado para otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: el modelo clasifica reseñas de comercio electrónico en positivas o negativas con una puntuación de confianza, integrándose mediante el binding de Python o Go en pipelines de procesamiento por lotes.
- Monitorización de opiniones en redes sociales: dado su bajo coste computacional (66 millones de parámetros), puede procesar grandes volúmenes de texto en tiempo casi real para detectar campañas de desinformación o crisis de reputación.
- Enrutamiento de tickets de soporte: clasificar automáticamente la tonalidad de las solicitudes entrantes para priorizar clientes insatisfechos, usando el binding de C# o Rust en sistemas backend existentes.
- Filtrado de comentarios en foros y comunidades: detectar comentarios negativos para moderación automática o revisión humana, desplegado como binario nativo sin dependencias de Python.
- Análisis de encuestas de satisfacción (NPS): procesar respuestas abiertas de clientes y agregar la polaridad para informes periódicos, ejecutado desde la CLI de Kjarni en scripts de automatización.
- Preetiquetado en anotación de datos: generar etiquetas preliminares de sentimiento sobre corpus en inglés para acelerar el etiquetado humano en proyectos de investigación, aprovechando la inferencia local sin conexión.
- Clasificación de sentimiento en aplicaciones de escritorio o embebidas: al no requerir runtime de Python ni servidor, puede integrarse en aplicaciones C++ o C# que necesiten análisis de sentimiento local sin llamadas a API externas.

## Benchmarks y rendimiento

La model card indica que el modelo alcanza un 91,3 % de accuracy en el conjunto de desarrollo de SST-2. No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

| Benchmark | Resultado |
|---|---|
| SST-2 dev accuracy | 91,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (modelo de ~270 MB); no se dispone de datos de cuantización en la información proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. También puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas embebidos con suficiente memoria RAM.
- Opciones de despliegue: runtime Kjarni (CLI, Python, Rust, C#, C++23, Go). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido del modelo, se espera una latencia de milisegundos en CPU y sub-milisegundo en GPU, pero estos valores no están confirmados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | 91,3 % | Apache 2.0 | Hugging Face (Kjarni) |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | 91,3 % | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en SST-2 | ~110 M | 512 tokens | no disponible en la información | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned en SST-2 | ~125 M | 512 tokens | no disponible en la información | MIT | Hugging Face |

La comparativa se limita a arquitecturas encoder de tamaño similar para clasificación de sentimiento. Los datos de accuracy de BERT-base y RoBERTa-base afinados en SST-2 no se han proporcionado en la información disponible; se indican como referencia de categoría sin cifras confirmadas.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre reseñas de películas, puede presentar sesgos de dominio al aplicarse a otros tipos de texto (por ejemplo, reseñas de productos o texto técnico). La model card original remite a la documentación de Hugging Face para sesgos y limitaciones detalladas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en textos ambiguos, irónicos o fuera de dominio.
- Limitación de contexto: máximo de 512 tokens; textos más largos deben truncarse o dividirse, lo que puede perder información relevante.
- Limitación de idioma: solo inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. Kjarni y este hosting no están afiliados ni respaldados por Hugging Face.
- Caveat para producción: el modelo solo tiene dos etiquetas (no hay clase neutral), por lo que textos neutros se forzarán a una de las dos categorías. Además, la dependencia del runtime Kjarni implica evaluar su madurez y soporte a largo plazo antes de adoptarlo en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english
- Modelo original: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Sitio de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
