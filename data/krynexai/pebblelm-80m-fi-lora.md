# KrynexAI/PebbleLM-80M-FI-LoRA

## Resumen

PebbleLM-80M-FI-LoRA es un adaptador LoRA publicado por KrynexAI sobre el modelo base Brianhero23/PebbleLM-V1-80M-Release, un transformer causal de tipo LlamaForCausalLM con 80 millones de parámetros. Se trata de un ajuste fino orientado a instrucciones y conversación en finés (idioma `fi`), entrenado sobre un subconjunto del dataset `jejeso/suomi-instruct-2747`.

Lo relevante del proyecto es su enfoque técnico: el entrenamiento del adaptador se realizó íntegramente en NumPy puro, sin PyTorch, en aproximadamente 51 minutos sobre la CPU de un teléfono móvil. El adaptador tiene rango r=8 y alpha=16, con 1.628.160 parámetros entrenables, y se distribuye como repositorio PEFT con pesos en safetensors.

Es un experimento de escala mínima y de calidad limitada, según reconoce el propio autor. Su interés radica en demostrar la viabilidad de ajustar modelos pequeños en hardware muy restringido y en ofrecer una base de chat en finés para pruebas, más que en competir en rendimiento con modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) como modelo base; adaptador LoRA (PEFT) |
| Parametros totales | 80M en el modelo base; 1.628.160 parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Fines (fi) |
| Licencia | No disponible |
| Formato de pesos | PEFT safetensors (libreria peft); modelo base en safetensors segun tags |
| Configuracion LoRA | r=8, alpha=16 |
| Modelo base | Brianhero23/PebbleLM-V1-80M-Release |
| Dataset de entrenamiento | Subconjunto de jejeso/suomi-instruct-2747 (800 train / 40 eval) |
| Pasos de entrenamiento | 162 (limite de tiempo), 1 epoca solicitada |
| Loss de evaluacion | 2.9902 |
| Tiempo de entrenamiento | ~51 minutos en CPU de telefono (NumPy puro) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Llama con 80 millones de parámetros. El adaptador sigue el esquema LoRA estándar de bajo rango (r=8, alpha=16), que congela los pesos base e introduce matrices de bajo rango entrenables, sumando 1.628.160 parámetros entrenables sobre el modelo original.

El entrenamiento se realizó en NumPy puro, sin PyTorch, sobre un subconjunto de `jejeso/suomi-instruct-2747` con 800 ejemplos de entrenamiento y 40 de evaluación. Se solicitaron 162 pasos (limitados por tiempo) con 1 época y se alcanzó una loss de evaluación de 2.9902 en aproximadamente 51 minutos sobre la CPU de un teléfono. No se detalla en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, ni la composición exacta del dataset más allá del nombre del mismo.

## Capacidades

- Generación de texto y conversación en finés con formato de chat (la model card aplica `apply_chat_template`).
- Ajuste a instrucciones en finés, orientado a respuestas de tipo asistente.
- Soporte de generación determinista (`do_sample=False`) y con muestreo (parámetros de generación estándar de Transformers).
- Capacidad multilingüe limitada: el adaptador se ha entrenado solo en finés; no hay evidencia de soporte para otros idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Prototipos de chat en finés: el adaptador permite generar respuestas conversacionales básicas en finés usando el chat template, útil para validar pipelines PEFT antes de escalar a modelos mayores.
- Investigación sobre entrenamiento sin PyTorch: sirve como referencia reproducible para experimentos de fine-tuning en NumPy con recursos muy limitados.
- Pruebas de integración PEFT: un caso práctico es validar el flujo `PeftModel.from_pretrained` con modelos base pequeños y adaptadores ligeros en entornos CI.
- Educación y divulgación: ejemplo didáctico de cómo funciona LoRA (r=8, alpha=16, 1.6M de parámetros entrenables) para explicar fine-tuning de bajo rango.
- Experimentos en dispositivo: al haberse entrenado en CPU de teléfono, el adaptador es adecuado para pruebas de despliegue en hardware de baja capacidad.
- Evaluación de calidad de datos: la loss de evaluación (2.9902) y los 800 ejemplos permiten estudiar la relación entre tamaño del dataset de instrucciones y calidad en idiomas de bajos recursos como el finés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento es la loss de evaluación de 2.9902 sobre 40 ejemplos del subconjunto de `jejeso/suomi-instruct-2747`.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 80M de parámetros, los requisitos son muy reducidos; en FP32 rondaría unos 0,32 GB solo de pesos, y menos en FP16/BF16. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100, H100 o incluso CPU. Para el entrenamiento documentado se usó una CPU de teléfono.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware móvil.
- Opciones de despliegue: PEFT con Transformers (uso documentado en la model card); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el entrenamiento de ~51 minutos en CPU de teléfono para 162 pasos.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Calidad limitada en finés: el propio autor indica que "Finnish quality is limited"; es un adaptador experimental.
- Tamaño muy pequeño (80M): capacidad de razonamiento, conocimiento factual y coherencia restringidas por el tamaño del modelo base.
- Dataset reducido: solo 800 ejemplos de entrenamiento y 40 de evaluación, entrenamiento de 162 pasos limitado por tiempo (no se completó necesariamente la época solicitada).
- Licencia no disponible: no se ha especificado, por lo que conviene contactar con el autor antes de usos comerciales o de redistribución.
- Contexto no documentado: se desconoce la longitud máxima de contexto del modelo base y del adaptador.
- Riesgo de alucinación: esperable en un modelo de 80M ajustado con pocos ejemplos; no se han publicado evaluaciones de fidelidad.
- Idioma: el adaptador está entrenado exclusivamente en finés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Repositorio con 0 descargas y 0 likes, tamaño 0.0 GB: proyecto muy reciente (creado el 2026-12-28) y sin validación de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/KrynexAI/PebbleLM-80M-FI-LoRA
- Modelo base: https://huggingface.co/Brianhero23/PebbleLM-V1-80M-Release
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
