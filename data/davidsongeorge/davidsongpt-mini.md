# Davidsongeorge/davidsongpt-mini

## Resumen

DavidsonGPT Mini es un transformer decoder-only (arquitectura GPT) de 826.433 parámetros entrenado desde cero por el usuario Davidsongeorge sobre el conjunto de datos Tiny Shakespeare, aproximadamente 1 MB de texto de dominio público. El modelo opera a nivel de carácter: predice un carácter cada vez a partir de un contexto de 128 caracteres y un vocabulario de 65 símbolos.

Se trata de un proyecto educativo, no de un modelo de propósito general. El autor lo describe explícitamente como un ejercicio de aprendizaje que genera texto con la forma del estilo de Shakespeare, pero sin contenido sensato ni factual. Su relevancia es didáctica: sirve para ilustrar el ciclo completo de entrenamiento de un transformer desde cero (tokenización por carácter, configuración de la arquitectura, bucle de entrenamiento y evaluación de la pérdida) en hardware muy modesto, como una CPU de portátil.

Los metadatos del Hub indican 891.969 parámetros de pesos, mientras que la model card declara 826.433 parámetros; la discrepancia probablemente se deba a la inclusión de tensores auxiliares o de buffers en el recuento del Hub. El repositorio ocupa 0,0 GB y contiene únicamente los pesos en formato safetensors y el archivo de configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 4 capas, 4 cabezas de atención, dimensión de embedding 128 |
| Parametros totales | 826.433 según la model card (891.969 según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (config.json incluido) |

## Arquitectura y entrenamiento

El modelo sigue el diseño GPT clásico: un transformer decoder-only con 4 capas, 4 cabezas de atención y una dimensión de embedding de 128. La tokenización es a nivel de carácter, con un vocabulario de 65 símbolos, lo que elimina la necesidad de un tokenizador BPE o SentencePiece y simplifica el pipeline. El contexto máximo es de 128 caracteres.

El entrenamiento se realizó desde cero durante 3.000 pasos sobre Tiny Shakespeare, un corpus de aproximadamente 1 MB de texto de dominio público, ejecutado en una CPU de portátil. La pérdida de validación alcanzada es de 1,588, frente a 4,17 que correspondería a una predicción aleatoria uniforme sobre el vocabulario de 65 caracteres (ln 65 ≈ 4,17). No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias; tampoco se mencionan innovaciones como decodificación especulativa o atención lineal. El código del modelo se encuentra en el proyecto DavidsonGPT (archivo `mini/model.py`).

## Capacidades

- Generación de texto a nivel de carácter en inglés, imitando la forma y el ritmo del estilo de Shakespeare.
- Predicción de continuación de secuencias de hasta 128 caracteres de contexto.
- Capacidad de modelado de lenguaje muy limitada: no produce texto factual ni coherente a nivel semántico.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades multilingües: solo inglés, y limitado al vocabulario de 65 caracteres del corpus.
- Sin modo de razonamiento (thinking), visión, audio ni otras modalidades.

## Casos de uso

- Docencia de fundamentos de transformers: el modelo permite mostrar de forma completa y reproducible cómo se construye, entrena y evalúa un GPT desde cero, con un coste computacional mínimo.
- Experimentos de tokenización por carácter: sirve como banco de pruebas para comparar tokenización a nivel de carácter frente a subword en tareas de modelado de lenguaje.
- Estudio de curvas de pérdida y dinámica de entrenamiento: con 3.000 pasos y una pérdida de validación conocida (1,588), es útil para analizar convergencia, sobreajuste y efecto del tamaño del corpus en un entorno controlado.
- Generación de texto estilizado con fines ilustrativos: puede emplearse en demos o materiales didácticos para mostrar cómo un modelo pequeño captura patrones ortográficos y de puntuación del corpus.
- Pruebas de infraestructura de inferencia: al ser un modelo de menos de 1 millón de parámetros, permite validar pipelines de carga de safetensors, configuración y generación en entornos locales sin requisitos de GPU.
- Reproducción de experimentos educativos: el código y los hiperparámetros documentados (4 capas, 4 cabezas, embedding 128, contexto 128) facilitan replicar el entrenamiento en un portátil y comparar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la pérdida de validación de 1,588 tras 3.000 pasos de entrenamiento, frente a 4,17 de una predicción aleatoria uniforme sobre el vocabulario de 65 caracteres.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión completa, dado que el modelo tiene menos de 1 millón de parámetros (826.433 según la model card).
- GPU recomendadas: no requiere GPU; el autor lo entrenó en una CPU de portátil y la inferencia puede ejecutarse íntegramente en CPU.
- Cabe en cualquier GPU consumer, incluso en tarjetas integradas o en CPU sin aceleración.
- Opciones de despliegue: carga directa de safetensors con PyTorch o con la librería `transformers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay archivos GGUF publicados.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la generación por carácter en CPU debería ser del orden de milisegundos por token, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DavidsonGPT Mini | 826.433 | 128 caracteres | Carácter (65 símbolos) | No disponible | Hugging Face (Davidsongeorge/davidsongpt-mini) |
| nanoGPT (Karpathy, configuración por defecto en Shakespeare) | ~10,6 M | 256 caracteres | Carácter (65 símbolos) | MIT (código) | Repositorio GitHub karpathy/nanoGPT |
| GPT-2 small | 124 M | 1.024 tokens | BPE | MIT | Hugging Face (openai-community/gpt2) |

La comparación con nanoGPT es la más directa: ambos entrenan un GPT a nivel de carácter sobre Tiny Shakespeare, pero DavidsonGPT Mini es aproximadamente un orden de magnitud menor en parámetros y contexto. GPT-2 small es un modelo de propósito general con tokenización BPE y un contexto mucho mayor, no comparable en calidad de generación pero sí como referencia de escala.

## Limitaciones y advertencias

- El propio autor advierte de que es un proyecto de aprendizaje: genera texto con forma de Shakespeare, no texto sensato ni factual.
- Riesgo elevado de alucinación y de incoherencia semántica: el modelo no tiene conocimiento del mundo ni capacidad de responder preguntas.
- Contexto muy limitado (128 caracteres), lo que impide mantener coherencia más allá de unas pocas palabras.
- Vocabulario restringido a 65 caracteres del corpus de Tiny Shakespeare; cualquier entrada fuera de ese conjunto no puede procesarse correctamente.
- Solo inglés y únicamente en el registro estilístico del corpus de entrenamiento.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que no debe asumirse su reutilización en producción sin consultar al autor.
- No apto para aplicaciones en producción, atención al cliente, generación de código ni tareas que requieran fiabilidad.
- Sesgos potenciales heredados del corpus Tiny Shakespeare, que refleja el inglés de la época isabelina.

## Enlaces

- Hugging Face: https://huggingface.co/Davidsongeorge/davidsongpt-mini
- Dataset: https://huggingface.co/datasets/karpathy/tiny_shakespeare
- Proyecto DavidsonGPT (código del modelo, archivo `mini/model.py`): no disponible como URL en la información proporcionada
- Demo Space: mencionado en la model card, sin URL en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
