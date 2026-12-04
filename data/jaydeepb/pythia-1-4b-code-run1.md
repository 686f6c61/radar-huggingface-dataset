# jaydeepb/pythia-1.4b-code-run1

## Resumen

pythia-1.4b-code-run1 es un modelo de lenguaje de 1.414 millones de parametros obtenido mediante fine-tuning del checkpoint base EleutherAI/pythia-1.4b sobre un millon de secuencias de 128 tokens extraidas de The Stack, el corpus de codigo de BigCode. Lo desarrolla Jaydeep Borkar (con Niloofar Mireshghallah y David A. Smith) como artefacto de investigacion para el articulo "Predicting Memorization Before Fine-Tuning Language Models", presentado en EACL 2027. No es un modelo pensado para uso general: es una pieza experimental disenada para provocar y medir memorizacion de codigo.

El objetivo del trabajo es entrenar un clasificador que prediga, a partir del modelo base y antes de hacer fine-tuning, que secuencias acabaran siendo memorizadas. Este checkpoint (Run 1) aporta las secuencias memorizadas que sirven de entrenamiento al clasificador; el Run 2, entrenado sobre una muestra distinta, se usa para evaluarlo. La relevancia practica esta en la auditoria de riesgos de memorizacion en modelos de codigo y en el estudio de filtrado de datos.

Arquitectura transformer tipo GPT-NeoX, 1.414 millones de parametros, contexto nativo de 2048 tokens en la familia Pythia. El fine-tuning se hizo con longitud de secuencia 128, learning rate 5e-5, schedule coseno y una sola epoca. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en el modelo base; el fine-tuning uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible (entrenado sobre codigo de The Stack, predominantemente ingles en comentarios y documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-NeoX del checkpoint base Pythia-1.4B: transformer decoder-only con atencion causal, rotary embeddings y sin sesgos en las capas lineales. El fine-tuning se realizo durante una sola epoca sobre una muestra de un millon de secuencias de 128 tokens de bigcode/the-stack, con learning rate 5e-5 y schedule coseno. No se documentan etapas de RLHF ni DPO; es un fine-tuning supervisado de siguiente token sobre codigo.

La innovacion no esta en la arquitectura sino en el diseno experimental: el modelo se entrena deliberadamente para inducir memorizacion y servir de conjunto de referencia para un clasificador que predice memorizacion antes de fine-tuning. El articulo asociado (arXiv 2611.38437) describe el metodo; la model card no aporta detalles adicionales sobre composicion exacta del dataset, numero total de tokens procesados ni hiperparametros de optimizacion mas alla de los citados.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Pythia.
- Generacion y continuacion de codigo, heredada del fine-tuning sobre The Stack.
- Memorizacion de secuencias concretas del corpus de entrenamiento, que es precisamente el fenomeno que el modelo se disena para exhibir.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre memorizacion: sirve como modelo de referencia para medir que secuencias de codigo se memorizan tras fine-tuning y alimentar el clasificador descrito en el articulo.
- Auditoria de riesgos de privacidad: permite estudiar la exposicion de fragmentos de codigo con licencia o secretos embebidos en The Stack.
- Validacion de tecnicas de filtrado de datos: se puede comparar la memorizacion de este checkpoint con la de modelos entrenados sobre datasets filtrados.
- Reproducibilidad academica: al ser un artefacto publico con licencia Apache 2.0, facilita replicar los experimentos del paper de EACL 2027.
- Estudio de extraccion de datos de entrenamiento: sirve para probar ataques de extraccion sobre modelos pequenos y ajustar metodologias antes de aplicarlas a modelos mayores.
- Docencia y experimentacion: con 1.4B parametros se puede ejecutar en hardware modesto para demostrar como el fine-tuning sobre codigo induce memorizacion literal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 2,8 GB solo para pesos; en torno a 4-6 GB con cache KV para contextos moderados.
- VRAM estimada en 8 bits: alrededor de 1,5 GB de pesos.
- VRAM estimada en 4 bits: alrededor de 0,8-1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente; A100 o H100 no son necesarias.
- Cabe en GPU consumer sin problema, incluidas tarjetas de gama media y algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference, vLLM, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fine-tuning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-code-run1 | 1.414 M | 2048 (128 en fine-tuning) | The Stack, 1M secuencias | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1.414 M | 2048 | no (base) | Apache 2.0 | Hugging Face |
| bigcode/starcoderbase-1b | 1.000 M | 8192 | The Stack (amplio) | Opt-out (BigCode) | Hugging Face |
| codellama/CodeLlama-7b-hf | 6.700 M | 16384 | codigo, RLHF parcial | Llama 2 | Hugging Face |

La comparacion con Pythia-1.4B es directa porque es su modelo base; frente a StarCoderBase-1B y CodeLlama-7B, este checkpoint no busca calidad de generacion de codigo sino inducir memorizacion controlada, por lo que los benchmarks de codigo no son comparables en igualdad de condiciones.

## Limitaciones y advertencias

- Modelo de investigacion: no esta optimizado para calidad de generacion ni para uso en produccion.
- Memorizacion deliberada: puede reproducir literalmente fragmentos de codigo de The Stack, con riesgo de filtrar codigo con licencias restrictivas o secretos.
- Sesgos del corpus: hereda los sesgos y la distribucion de The Stack, dominado por codigo en ingles y por repositorios populares de GitHub.
- Riesgo de alucinacion alto en tareas fuera de la generacion de codigo, dado el entrenamiento limitado y de una sola epoca.
- Contexto efectivo corto: el fine-tuning uso secuencias de 128 tokens, por lo que el rendimiento con contextos largos no esta validado.
- Idiomas no documentados; no se garantiza un comportamiento multilingue fiable.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero no exime de las obligaciones de licencia del codigo de entrenamiento subyacente.
- Sin datos de benchmarks ni evaluaciones de seguridad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-code-run1
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
