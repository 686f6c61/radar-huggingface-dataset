# Mon-Deyme/DEYME-Instruct

## Resumen

DEYME-Instruct es un modelo de lenguaje generativo en francés desarrollado íntegramente desde cero por Mohamed Dicko, un desarrollador independiente radicado en Tambacounda (Senegal). Se trata de un transformer causal escrito en PyTorch puro bajo una clase propia (`DeymeForCausalLM`), con 41,8 millones de parámetros, 8 capas, dimensión oculta de 512 y 8 cabezas de atención. El tokenizador es un BPE personalizado de 16.000 tokens, entrenado específicamente para el corpus en francés.

El modelo se ha preentrenado sobre Wikipedia en francés y posteriormente se ha alineado mediante SFT (supervised fine-tuning) para tareas conversacionales. Su relevancia no reside en el rendimiento bruto, sino en el carácter didáctico y de investigación: demuestra que es posible construir y entrenar un LM funcional desde cero en un contexto con recursos limitados, y sirve como referencia para estudiar arquitecturas transformer mínimas, tokenizadores personalizados y pipelines de preentrenamiento completos.

Con 43,9 millones de parámetros totales según los pesos en safetensors y un tamaño de repositorio de 0,5 GB, DEYME-Instruct está pensado para experimentación, docencia y despliegue en hardware muy modesto. Requiere `trust_remote_code=True` por su arquitectura personalizada y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`DeymeForCausalLM`), PyTorch puro |
| Parametros totales | 43.926.528 (safetensors); 41.829.376 según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta (`d_model`) | 512 |
| Capas (`n_layers`) | 8 |
| Cabezas de atencion (`n_heads`) | 8 |
| Vocabulario | BPE personalizado de 16.000 tokens |
| Tamano del repositorio | 0,5 GB |
| Descargas | 177 |
| Likes | 0 |

## Arquitectura y entrenamiento

DEYME-Instruct es un transformer causal decoder-only de 8 capas con dimensión oculta 512 y 8 cabezas de atención, implementado en PyTorch sin depender de módulos predefinidos de transformers: la clase `DeymeForCausalLM` se distribuye como código propio en el repositorio (`custom_code`), lo que exige cargar el modelo con `trust_remote_code=True`. El tokenizador es un BPE entrenado ad hoc con un vocabulario de 16.000 tokens, dimensionado para un corpus en francés y no reutilizado de ningún modelo existente.

El proceso de entrenamiento se divide en dos fases: un preentrenamiento sobre Wikipedia en francés y un posterior ajuste supervisado (SFT) con datos conversacionales para dar formato de instrucciones. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset de SFT, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, MoE, etc.): se trata de un transformer estándar de escala reducida. En el ejemplo de generación de la model card se emplea `use_cache=False`, lo que sugiere que la implementación podría no soportar caché KV de forma estable o que el autor prefiere evitar problemas asociados.

## Capacidades

- Generación de texto en francés con formato conversacional (turnos `Utilisateur:` / `Assistant:`).
- Respuesta a instrucciones simples gracias al ajuste SFT posterior al preentrenamiento.
- Generación de texto libre a partir de un prompt, con control de temperatura, top-p y penalización por repetición.
- Capacidad muy limitada de razonamiento de múltiples pasos: el tamaño (41,8M) restringe la profundidad de razonamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni planificación multi-step.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Multilingüismo no disponible: el modelo está entrenado únicamente en francés.
- No se documenta una ventana de contexto explícita; debe asumirse un contexto corto derivado del entrenamiento en Wikipedia.

## Casos de uso

- Docencia e investigación en arquitecturas transformer: el modelo sirve como ejemplo completo y reproducible de un LM entrenado desde cero, con código propio y tokenizador incluido, ideal para cursos de NLP.
- Experimentación con tokenizadores BPE personalizados: permite estudiar el impacto del tamaño de vocabulario (16.000 tokens) en un corpus monolingüe francés.
- Generación de texto creativo breve en francés: poemas, eslóganes o microrrelatos, donde la calidad del modelo es suficiente y el coste computacional es mínimo.
- Prototipado rápido de chatbots conversacionales en francés: útil para validar pipelines de inferencia y formato de prompts antes de migrar a modelos mayores.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,5 GB en safetensors, puede ejecutarse en CPU o en GPUs de gama baja para demos y pruebas.
- Base para fine-tuning específico de dominio: al ser un modelo pequeño y con licencia Apache 2.0, se puede ajustar en corpus especializados (legal, médico, atención al cliente) con presupuesto reducido.
- Evaluación comparativa de técnicas de entrenamiento from scratch: sirve como baseline para medir mejoras en tokenización, inicialización o datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 176 MB solo para pesos (43,9M × 4 bytes), más activaciones y caché; en la práctica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 88 MB para pesos; holgado en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs integradas; también funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluidas las de gama baja y portátiles.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI no están documentados para esta arquitectura personalizada y probablemente requieran adaptación.
- Latencia y throughput estimados: no disponibles; por el tamaño, la generación en CPU debería ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEYME-Instruct | 41,8M (43,9M en safetensors) | no disponible | fr | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | en (multilingüe limitado) | MIT | Hugging Face, ampliamente soportado |
| DistilGPT-2 | 82M | 1.024 tokens | en | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | en (multilingüe parcial) | Apache 2.0 | Hugging Face, GGUF disponible |

La comparativa es aproximada: DEYME-Instruct es monolingüe en francés, con arquitectura personalizada y sin benchmarks publicados, mientras que los modelos citados cuentan con evaluación estándar y ecosistema de despliegue maduro (GGUF, vLLM, Ollama). La ventaja de DEYME-Instruct es su tamaño reducido y su carácter reproducible desde cero; su desventaja es la falta de datos de rendimiento y de soporte en herramientas estándar.

## Limitaciones y advertencias

- Modelo de 41,8M de parámetros: la calidad de generación y el razonamiento son muy limitados en comparación con modelos de miles de millones de parámetros.
- Alto riesgo de alucinación: al entrenarse sobre Wikipedia en francés con un vocabulario pequeño, puede generar afirmaciones plausibles pero falsas.
- Sesgos conocidos: no documentados, pero al derivarse de Wikipedia en francés hereda los sesgos de esa fuente (sesgo de género, geográfico y cultural).
- Limitación idiomática: solo francés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se debe asumir una ventana larga; el ejemplo de la model card genera 80 tokens nuevos.
- Requiere `trust_remote_code=True`: ejecuta código del autor, lo que implica un riesgo de seguridad que debe evaluarse antes de usarlo en producción.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en herramientas estándar requiere conversión manual.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluación y de garantías hace desaconsejable su uso en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mon-Deyme/DEYME-Instruct
- Perfil del autor: https://huggingface.co/Mon-Deyme
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
