# jlsrls/mainsweep-kl10000-s0-em

## Resumen

mainsweep-kl10000-s0-em es un ajuste fino supervisado (SFT) del modelo instructivo Llama-3.2-1B-Instruct, publicado por el usuario jlsrls en Hugging Face. El modelo se ha entrenado con la librería TRL (versión 0.24.0) sobre la infraestructura de Unsloth, según indican las etiquetas del repositorio, y su nombre sugiere un experimento de barrido (sweep) con una divergencia KL de 10000 y la semilla 0, probablemente dentro de un estudio sobre comportamiento aclaratorio (clarifying questions), a juzgar por el nombre del proyecto en Weights & Biases.

Se trata de un modelo de 1.240 millones de parámetros con arquitectura transformer decoder-only, derivado directamente de la familia Llama 3.2. El repositorio ocupa 2,5 GB en formato safetensors y es compatible con la librería transformers y con endpoints de Hugging Face. No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados ni los resultados obtenidos.

Su relevancia es limitada: se trata de un artefacto experimental de un autor individual, sin descargas ni valoraciones, sin licencia declarada y sin benchmarks publicados. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con TRL y Unsloth sobre un modelo pequeño, pero no está pensado para uso en producción sin una evaluación adicional por parte de quien lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2) |
| Parametros totales | 1.240 millones (1B, segun el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128 000 tokens, pero no se confirma que el ajuste lo preserve) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Llama-3.2-1B-Instruct, un transformer decoder-only denso de 1.240 millones de parámetros con atención por cabezas agrupadas (GQA) y tokenizador BPE de Llama 3. Sobre esta base se aplicó un ajuste fino supervisado (SFT) con TRL 0.24.0, Transformers 5.5.0, PyTorch 2.11.0, Datasets 4.3.0 y Tokenizers 0.22.2. El uso de Unsloth, tal como indican las etiquetas, sugiere entrenamiento con LoRA o QLoRA y kernels optimizados, aunque la model card no detalla si los pesos publicados son los adaptadores fusionados con la base o un checkpoint completo.

No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF o DPO, ni hiperparámetros como la tasa de aprendizaje o el número de épocas. El nombre del modelo (kl10000-s0-em) apunta a un experimento de barrido con una penalización KL de 10000 y la semilla 0, pero no se documenta su significado exacto. El enlace a Weights & Biases del proyecto "clarifying-em" es la única traza del proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en formato de chat (roles user/assistant), tal como muestra el ejemplo de la model card con el pipeline de transformers.
- Razonamiento básico y respuesta a preguntas, heredado del modelo base Llama-3.2-1B-Instruct.
- Generación de código y matemáticas elementales, limitada por el tamaño de 1B parámetros del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no documentado; el modelo base cubre principalmente inglés y varios idiomas europeos, pero no se especifica para este ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Experimentación académica con SFT: sirve como punto de partida reproducible para estudiar el efecto de distintos valores de penalización KL y semillas en el comportamiento del modelo, dado que el nombre codifica estos hiperparámetros.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 1B parámetros, se puede desplegar en una GPU de consumo para probar flujos de diálogo antes de escalar a modelos mayores.
- Generación de preguntas aclaratorias: por el contexto del proyecto "clarifying-em", puede emplearse para investigar cómo un modelo pequeño formula preguntas de aclaración ante instrucciones ambiguas.
- Evaluación comparativa de técnicas de ajuste: útil para contrastar TRL con Unsloth frente a otros frameworks en tareas de instrucción.
- Filtrado y clasificación de texto ligera: con ajuste adicional, puede adaptarse a tareas de etiquetado o extracción de información en entornos con recursos limitados.
- Docencia y demostraciones: adecuado para mostrar el ciclo completo de ajuste fino (dataset, entrenamiento, publicación en Hugging Face) en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB (requiere generar versiones GGUF o AWQ, no publicadas).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: transformers con pipeline (como en la model card), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF. El tag endpoints_compatible indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles; para un modelo de 1B en una RTX 4090 se puede esperar un throughput alto (decenas a cientos de tokens por segundo), pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jlsrls/mainsweep-kl10000-s0-em | 1,24 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste SFT experimental sin benchmarks |
| unsloth/Llama-3.2-1B-Instruct | 1,24 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base; instructivo y documentado |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, oficial | Referencia original de Meta |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2, hereda los sesgos del modelo base, pero no se ha realizado una evaluación específica.
- Riesgo de alucinación: alto en un modelo de 1B parámetros, especialmente en tareas de conocimiento factual o matemáticas complejas.
- Limitaciones de contexto e idioma: no se confirma que el ajuste conserve la ventana de 128 000 tokens del modelo base; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está especificada en el repositorio, lo que impide determinar si el uso comercial es posible. Además, al derivar de Llama 3.2, está sujeto a la Llama 3.2 Community License de Meta, que impone restricciones de uso (por ejemplo, para entidades con más de 700 millones de usuarios mensuales).
- Caveats para producción: el modelo tiene 0 descargas y 0 valoraciones, no incluye benchmarks ni evaluación de calidad, y su model card es una plantilla autogenerada por TRL. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- El nombre del modelo sugiere un experimento de barrido (sweep) y no un checkpoint final optimizado; es probable que existan otras variantes del mismo estudio con hiperparámetros distintos.
- El tamaño del repositorio (2,5 GB) es superior al de los pesos en fp16 (unos 2,5 GB para 1,24 B parámetros), lo que es coherente con un checkpoint completo, pero no se detalla si incluye adaptadores LoRA sin fusionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jlsrls/mainsweep-kl10000-s0-em
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/rezvani-portland-state-university/clarifying-em/runs/az7r8zs0
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
