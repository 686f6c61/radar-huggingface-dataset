# chickenpwny/htmljavahelper-lora

## Resumen

`htmljavahelper-lora` es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base `ibm-granite/granite-3b-code-instruct` de IBM. El adaptador está orientado a la generación de entidades cortas de HTML y JavaScript, presumiblemente fragmentos de código de pequeña extensión que se insertan en páginas web. Lo publica el usuario `chickenpwny` bajo licencia Apache 2.0 y con la librería PEFT.

El modelo no incluye los pesos del modelo base, que debe cargarse por separado. El adaptador se distribuye en formato safetensors con configuración LoRA. El repositorio tiene un tamaño aproximado de 0 GB, lo que es coherente con un adaptador de bajo rango sobre un modelo de 3 mil millones de parámetros.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental con 4 descargas, 0 likes, sin resultados de evaluación registrados y con el conjunto de datos de preferencias no disponible públicamente. El propio autor indica que el repositorio es privado y que la ejecución no es reproducible a partir de los artefactos publicados. Aun así, se documenta su estructura y características técnicas para quien necesite evaluarlo o replicarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base IBM Granite 3B Code Instruct) |
| Parametros totales | No disponible (adaptador LoRA de bajo rango; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base se publica con ventana de 2K segun el identificador `-2k`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `ibm-granite/granite-3b-code-instruct`, un transformer decoder-only de 3 mil millones de parámetros especializado en código. Sobre esa base se aplica un adaptador LoRA de bajo rango, entrenado con DPO a partir de pares de preferencia generados por el script `rl_html_guesser.py` y almacenados en `rl_data/preferences.jsonl`.

El entrenamiento se ejecuta con el script `train_htmljavahelper.py`, que no se detalla en la model card. El conjunto de datos de preferencias no está disponible públicamente, por lo que la ejecución no es reproducible desde el repositorio. No se especifican hiperparámetros de LoRA (rango, alpha, dropout), número de pasos, tamaño del dataset ni detalles del proceso de optimización DPO. Tampoco se documenta si hubo una fase previa de SFT o si el DPO se aplicó directamente sobre el modelo instruct.

## Capacidades

- Generación de fragmentos cortos de HTML y JavaScript, presumiblemente orientados a entidades o snippets insertables en páginas web.
- Ajuste fino por preferencias (DPO) para alinear el estilo de las respuestas hacia formatos breves y concretos.
- Hereda las capacidades del modelo base Granite 3B Code Instruct: generación de código, razonamiento básico y respuesta a instrucciones.
- Soporte de tool calling / function calling: no confirmado para el adaptador; depende del modelo base y de la plantilla de chat utilizada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base soporta varios idiomas pero el adaptador no especifica ninguno.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de snippets HTML/JS para maquetación: el adaptador puede producir entidades cortas (botones, formularios, manejadores de eventos) que se insertan directamente en plantillas, aprovechando el ajuste DPO hacia respuestas breves.
- Asistente de autocompletado en editores: integrado en un plugin de IDE o editor web, el adaptador sugiere fragmentos de HTML/JS coherentes con el contexto inmediato, reduciendo la longitud de las sugerencias frente al modelo base.
- Prototipado rápido de componentes web: un desarrollador puede pedir variantes de un componente (por ejemplo, un menú desplegable) y obtener respuestas concisas que aceleran la iteración.
- Generación de ejemplos para documentación técnica: el adaptador produce fragmentos de código cortos y legibles que se pueden incrustar en guías o tutoriales.
- Filtrado y reformateo de código existente: dado un bloque HTML/JS, el adaptador puede reescribirlo en una versión más compacta o adaptada a un estilo concreto, gracias al ajuste por preferencias.
- Experimentación académica con DPO sobre modelos de código: sirve como caso de estudio de adaptación por preferencias sobre un modelo de 3B, aunque la falta de datos y métricas limita su valor como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados de evaluación no están registrados.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Granite 3B Code Instruct. En FP16, aproximadamente 6-7 GB solo para pesos; en cuantización de 4 bits (GGUF/AWQ), aproximadamente 2-3 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 para FP16; A100/H100 para despliegues con mayor concurrencia o fine-tuning adicional.
- Cabe en GPU de consumo: sí, el modelo base de 3B cabe en GPUs con 8 GB o más en cuantización de 4 bits, y en 12-16 GB en FP16.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base; para servicio, vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| htmljavahelper-lora | Adaptador sobre 3B | No disponible (base 2K) | Apache 2.0 | Hugging Face, 4 descargas | Adaptador DPO, sin evaluación publicada |
| ibm-granite/granite-3b-code-instruct | 3B | 2K | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin adaptar |
| Qwen2.5-Coder-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face | Alternativa de código con contexto mayor |
| CodeLlama-7B-Instruct | 7B | 16K | Llama 2 | Hugging Face | Mayor tamaño, licencia más restrictiva |

La comparación directa con alternativas es limitada porque el adaptador no publica métricas ni datos de entrenamiento reproducibles. Frente al modelo base, la única diferencia documentada es el ajuste DPO hacia respuestas cortas de HTML/JS.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados; se desconoce si el adaptador mejora o degrada el rendimiento del modelo base.
- El conjunto de datos de preferencias (`rl_data/preferences.jsonl`) no está disponible, por lo que el entrenamiento no es reproducible.
- El repositorio tiene 4 descargas y 0 likes; no hay evidencia de uso en producción ni validación por la comunidad.
- El autor califica el estado del proyecto como "private" y no registra resultados de evaluación.
- Riesgo de alucinación inherente al modelo base de 3B, especialmente en fragmentos de código largos o APIs poco comunes.
- La ventana de contexto efectiva está limitada por el modelo base (identificador `-2k`), insuficiente para archivos HTML/JS extensos.
- No se documentan sesgos conocidos ni idiomas soportados por el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, deben respetarse también las condiciones de dicho modelo base.
- No se especifican hiperparámetros de LoRA ni la plantilla de chat recomendada, lo que complica la integración correcta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chickenpwny/htmljavahelper-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-3b-code-instruct
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de DPO en TRL: https://huggingface.co/docs/trl/dpo_trainer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
