# heisframes/onuba_eli5_clm-model

## Resumen

onuba_eli5_clm-model es un modelo de generacion de texto en ingles derivado de distilgpt2, publicado por el usuario heisframes en Hugging Face. Se trata de un ajuste fino (fine-tuning) supervisado del modelo base distilbert/distilgpt2, una version destilada de GPT-2 con 81,9 millones de parametros, orientado a la generacion de lenguaje causal. El nombre sugiere un entrenamiento sobre un corpus de tipo ELI5 (explicaciones sencillas), aunque la model card no documenta el dataset utilizado.

El modelo resuelve la tarea de generacion de texto autoregresiva y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia practica es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin datos de evaluacion mas alla de la perdida de validacion (3,7862) y sin benchmarks publicados.

Por su tamano reducido (81,9 millones de parametros) y su arquitectura GPT-2 destilada, es un modelo adecuado para prototipado rapido, experimentacion educativa y despliegue en hardware muy modesto, pero no para tareas de produccion que requieran razonamiento complejo, contexto largo o capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 destilado, distilgpt2) |
| Parametros totales | 81.912.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilgpt2: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/GGUF via conversion) |
| Idiomas soportados | no disponible (el modelo base distilgpt2 esta entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de distilgpt2, un transformer decoder-only con 6 capas y 81,9 millones de parametros, resultado de la destilacion de GPT-2 mediante Knowledge Distillation. La arquitectura emplea atencion causal multi-cabeza y se entrena con el objetivo de modelado de lenguaje causal (CLM, causal language modeling), es decir, prediccion del siguiente token.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con un learning rate de 2e-5, batch size de 8, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler lineal y semilla 42. El conjunto de datos de entrenamiento no esta documentado en la model card ("unknown dataset"). La perdida de entrenamiento descendio de 3,9256 a 3,7865 y la de validacion de 3,7991 a 3,7862, lo que indica una mejora marginal y un ajuste estable sin senales claras de sobreajuste, aunque la perdida absoluta es alta. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto autoregresiva en ingles (continuacion de prompt, texto libre).
- Modelado de lenguaje causal: prediccion del siguiente token.
- Generacion de texto corto y respuestas de estilo explicativo sencillo (segun el nombre del modelo, aunque no verificado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el modelo base esta orientado al ingles.
- No dispone de modo thinking, vision ni audio.
- Capacidad de inferencia en CPU y GPU de gama baja por su reducido tamano.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: sirve para validar arquitecturas de inferencia y formateo de prompts antes de migrar a modelos mayores, gracias a su bajo coste computacional.
- Experimentacion educativa: util para demostrar el ciclo completo de fine-tuning con el Trainer de Hugging Face y comparar perdidas de entrenamiento y validacion.
- Generacion de texto en entornos con recursos muy limitados: puede ejecutarse en CPU o en GPUs consumer antiguas, lo que permite desplegarlo en dispositivos de borde o portatiles sin GPU dedicada.
- Generacion de texto auxiliar en aplicaciones de bajo riesgo: completado de frases, generacion de titulares o textos cortos donde no se requiera alta calidad ni coherencia prolongada.
- Base para nuevos ajustes finos: al ser un checkpoint pequeno y con licencia Apache 2.0, puede servir como punto de partida para experimentos de dominio especifico con presupuesto reducido.
- Pruebas de integracion con text-generation-inference y endpoints compatibles: el modelo declara compatibilidad con TGI, lo que permite validar infraestructura de despliegue sin coste elevado.
- Evaluacion comparativa de tecnicas de cuantizacion: su tamano permite medir el impacto de la cuantizacion en latencia y calidad con rapidez.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). El unico dato de evaluacion disponible es la perdida de validacion.

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (epoca 1) | 3,9256 |
| Perdida de entrenamiento (epoca 2) | 3,8250 |
| Perdida de entrenamiento (epoca 3) | 3,7865 |
| Perdida de validacion (epoca 1) | 3,7991 |
| Perdida de validacion (epoca 2) | 3,7892 |
| Perdida de validacion (epoca 3) | 3,7862 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,33 GB solo para pesos (81,9 M de parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16: aproximadamente 0,16 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- GPUs recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1-2 GB de VRAM es suficiente. Para throughput alto, una RTX 4090 o A100 estan sobredimensionadas.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (TGI, declarado compatible), llama.cpp u Ollama tras conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera latencia de milisegundos por token en GPU moderna y decenas de milisegundos por token en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| onuba_eli5_clm-model | 81,9 M | no disponible (base: 1024) | Apache 2.0 | Hugging Face | Fine-tune de distilgpt2, sin benchmarks |
| distilgpt2 (base) | 81,9 M | 1024 | Apache 2.0 | Hugging Face | Modelo base, ampliamente usado, con evaluacion publica |
| gpt2 | 124 M | 1024 | MIT | Hugging Face | Mayor tamano y calidad que distilgpt2 |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Mucho mayor capacidad y contexto, requiere mas VRAM |

La comparativa con alternativas de la misma categoria se limita a modelos GPT-2 pequenos, ya que no se dispone de datos de rendimiento del modelo evaluado para comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de distilgpt2 (principalmente texto web en ingles), que puede incluir estereotipos de genero, raza o religion.
- Riesgo de alucinacion: alto en relacion con su tamano y su perdida de validacion (3,7862), lo que indica una modelizacion del lenguaje limitada; puede generar texto incoherente o factualmente incorrecto.
- Limitaciones de contexto: la ventana de contexto no esta documentada en la model card; el modelo base distilgpt2 soporta 1024 tokens, por lo que no es adecuado para conversaciones largas ni documentos extensos.
- Limitaciones de idioma: el modelo base esta entrenado principalmente en ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indiquen los cambios.
- Caveats para produccion: el modelo no documenta el dataset de entrenamiento, no tiene benchmarks publicados, registra cero descargas y su model card esta generada automaticamente sin revision; no se recomienda su uso en produccion sin una evaluacion previa exhaustiva.
- El checkpoint declara compatibilidad con text-generation-inference, pero no se ha verificado su funcionamiento en dicho entorno.

## Enlaces

- Hugging Face: https://huggingface.co/heisframes/onuba_eli5_clm-model
- Modelo base distilgpt2: https://huggingface.co/distilbert/distilgpt2
