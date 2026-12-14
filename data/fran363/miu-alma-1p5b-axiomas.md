# Fran363/miu-alma-1p5b-axiomas

## Resumen

Fran363/miu-alma-1p5b-axiomas es un adaptador LoRA publicado en Hugging Face por el usuario Fran363, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que debe combinarse con el modelo base para su uso. El repositorio, de apenas 0,1 GB, contiene únicamente los tensores del adaptador en formato safetensors junto con la configuración de PEFT.

La relevancia de esta ficha es limitada: la model card del autor es la plantilla por defecto de Hugging Face sin rellenar, por lo que no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni propósito declarado. El nombre del repositorio sugiere un ajuste orientado a "axiomas" o razonamiento formal, pero no hay evidencia documentada que lo respalde. Cualquier evaluación de sus capacidades debe hacerse empíricamente.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.540 millones de parámetros con 32.768 tokens de contexto, desarrollado por el equipo Qwen de Alibaba. Este adaptador hereda por tanto las capacidades y limitaciones del modelo base, más cualquier modificación introducida por el ajuste fino, que no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.540 millones (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y chino, con capacidad multilingue limitada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors, GGUF, GPTQ, AWQ |
| Version PEFT | 0.22.0 |
| Tipo de ajuste | LoRA + SFT (segun tags del repositorio) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención de causalidad completa, normalización RMSNorm, activación SwiGLU, embeddings RoPE y atención con GQA (grouped query attention) en el modelo base. El adaptador añade matrices de bajo rango en las capas seleccionadas, cuyo rango, alpha y módulos objetivo no están documentados en la model card.

El entrenamiento se realizó mediante SFT con la librería TRL y PEFT 0.22.0, según los tags del repositorio. No hay información sobre el dataset utilizado, el número de tokens de entrenamiento, la composición de los datos, hiperparámetros (learning rate, batch size, épocas), ni si se aplicaron técnicas de alineación adicionales como DPO o RLHF. Tampoco se documenta el hardware empleado ni la duración del entrenamiento. La ausencia de estos datos impide reproducir el ajuste o evaluar su calidad de forma rigurosa.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos de matemáticas y lógica, limitado por el tamaño de 1.5B parámetros.
- Generación de código en lenguajes comunes (Python, JavaScript, etc.), con calidad moderada propia de un modelo pequeño.
- Soporte de tool calling y function calling, según las capacidades documentadas del modelo base Qwen2.5-Instruct.
- Capacidad multilingüe limitada, principalmente inglés y chino, con soporte parcial de otros idiomas.
- El ajuste específico "axiomas" sugiere un posible refuerzo en razonamiento formal o simbólico, pero no hay evidencia documentada que lo confirme.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el adaptador se carga sobre el modelo base con PEFT y permite experimentar con un ajuste específico sin necesidad de GPUs de gran capacidad, dado el tamaño reducido del modelo.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo práctico de un pipeline LoRA + SFT con TRL y PEFT 0.22.0, útil para estudiar configuraciones y resultados en modelos pequeños.
- Pruebas de razonamiento formal o simbólico: si el ajuste "axiomas" efectivamente refuerza este tipo de tareas, podría emplearse en entornos educativos o de demostración de lógica, aunque requiere validación empírica previa.
- Despliegue en entornos con recursos limitados: al combinarse con el modelo base de 1.5B, puede ejecutarse en GPUs de consumo (8-12 GB VRAM en fp16) o incluso en CPU con cuantización GGUF del modelo base.
- Generación de código asistida en entornos de desarrollo ligero: para autocompletado o explicación de fragmentos en un IDE, con la advertencia de que un modelo de 1.5B tiene limitaciones notables en tareas complejas.
- Experimentación académica con adaptadores de bajo rango: permite comparar el efecto del ajuste frente al modelo base en tareas específicas, siempre que se documenten los resultados obtenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el autor no proporciona comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1.5B, más el overhead del adaptador (muy pequeño, inferior a 100 MB). En cuantización 4-bit, alrededor de 1-1.5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para cuantización 4-bit, GPUs con 4 GB o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de gama media y alta, e incluso en algunas integradas con cuantización agresiva.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (requiere fusionar el adaptador o usar soporte LoRA), llama.cpp y Ollama (previo merge del adaptador y conversión a GGUF), TGI (con soporte de adaptadores).
- Latencia y throughput estimados: no disponibles para este adaptador específico; para el modelo base de 1.5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fran363/miu-alma-1p5b-axiomas | 1.5B (base) + LoRA | 32.768 | no disponible | Hugging Face (adaptador) | Sin documentación ni benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, Ollama, vLLM | Modelo base oficial, documentado y evaluado |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face, Ollama | Contexto mayor, licencia con restricciones |
| google/gemma-2-2b-it | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face, Ollama | Mayor tamaño, contexto menor |

## Limitaciones y advertencias

- La model card está vacía (plantilla por defecto), por lo que se desconoce el propósito real del ajuste, los datos empleados y cualquier evaluación.
- Al ser un adaptador LoRA, no es utilizable de forma autónoma: requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct y aplicar los pesos con PEFT.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el adaptador podría tener términos distintos no especificados.
- Riesgo de alucinación y errores factuales inherente a un modelo de 1.5B parámetros, potencialmente agravado por un ajuste fino no documentado.
- Sesgos desconocidos: no hay información sobre la composición del dataset de entrenamiento ni sobre posibles sesgos introducidos.
- Capacidad multilingüe limitada y sesgada hacia inglés y chino, según el modelo base.
- Sin garantías de calidad: la ausencia de benchmarks impide comparar su rendimiento con el modelo base o con alternativas.
- Fecha de creación futura (2026-12-14) en los metadatos, lo que sugiere posible manipulación de fechas o error en el registro; conviene verificar la procedencia del repositorio.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fran363/miu-alma-1p5b-axiomas
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación PEFT: https://huggingface.co/docs/peft
- Librería TRL: https://huggingface.co/docs/trl
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
