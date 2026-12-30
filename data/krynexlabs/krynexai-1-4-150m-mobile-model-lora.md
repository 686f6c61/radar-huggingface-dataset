# KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-LoRA

## Resumen

KrynexAI-1.4-150M-Mobile-Model-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por KrynexLabs sobre el modelo base KrynexLabs/KrynexAI-1.4-150M-Mobile-Model, un modelo de lenguaje de 150 millones de parámetros orientado a despliegue en dispositivos móviles. El adaptador se ha entrenado sobre q_proj, k_proj, v_proj y o_proj de las 30 capas del transformer, con un rango de 8 y alpha de 16, lo que añade 921.600 parámetros entrenables.

El modelo resuelve el problema de la personalización del comportamiento instruct en modelos pequeños sin necesidad de reentrenar ni distribuir pesos completos, permitiendo cargar el adaptador con la librería PEFT sobre el modelo base y aplicar cuantización posterior para ejecución en hardware limitado. Su relevancia actual radica en que KrynexLabs presenta todo el proceso de entrenamiento como reproducible y ejecutado íntegramente en CPU con NumPy, lo que permite validar adaptadores de manera local con recursos mínimos.

La información disponible en la model card es mínima: no se documenta la arquitectura concreta del modelo base, ni los datos de entrenamiento, ni los idiomas soportados, ni resultados de evaluación más allá de la pérdida de validación final (1,90 en 8 ejemplos retenidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer causal (30 capas; arquitectura base no detallada) |
| Parametros totales | 921.600 (parámetros entrenables del adaptador); total del modelo base no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

El adaptador emplea PEFT con rango r=8, alpha=16 y dropout=0, aplicado sobre las proyecciones de atención q_proj, k_proj, v_proj y o_proj de las 30 capas del modelo base. El entrenamiento se realizó sobre un conjunto de datos sintéticos instruct de autoría propia (alojado en el directorio `../dataset` del repositorio del autor), con 389 pasos de optimizador, 778 ejemplos y 71.855 tokens procesados. La pérdida de validación final fue de 1,90 sobre 8 ejemplos retenidos, con una duración aproximada de 1,5 horas en un entrenador de CPU ejecutado mediante NumPy puro (pure NumPy on-device CPU trainer).

No se documenta en la información disponible el número total de tokens de entrenamiento del modelo base, la composición del conjunto de datos sintético, ni si el ajuste incluyó etapas de RLHF o DPO. Tampoco se especifica el objetivo de entrenamiento (por ejemplo, si fue SFT con máscara en las respuestas) ni detalles sobre la tokenización o el vocabulario.

## Capacidades

- Generación de texto condicionada a instrucciones (tag `instruct` en la model card).
- Carga mediante la librería PEFT con integración directa en `transformers` (ejemplo de carga incluido en la model card).
- Ajuste fine-tuning de bajo rango sobre modelos base compactos, adecuado para dispositivos móviles por el reducido número de parámetros añadidos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.
- Capacidades de código, matemáticas o agentes: no disponibles en la información proporcionada.

## Casos de uso

- **Despliegue en aplicaciones móviles con asistente instruct**: cargar el modelo base 150M y superponer el adaptador LoRA para guiar respuestas de estilo instruct en dispositivos con 2-4 GB de RAM. El adaptador añade 0,92 M de parámetros, por lo que el coste de almacenamiento y distribución es mínimo frente a los pesos base.
- **Prototipado rápido de prompts de sistema en CPU**: el entrenamiento completo se ejecutó en 1,5 horas con una implementación pura de NumPy en CPU, lo que hacer viable reproducir el ajuste en una estación de trabajo sin GPU para validar cambios de comportamiento antes de escalar a modelos mayores.
- **Aprendizaje de PEFT y LoRA con un caso end-to-end**: el repositorio documenta hiperparámetros (r=8, alpha=16, dropout=0), número de pasos, ejemplos y tokens, lo que convierte esta ficha en un caso de estudio didáctico para comprender el ajuste de adaptadores sobre transformers pequeños.
- **Generación de respuestas en asistentes de bajo coste**: integración en servicios batch o embebidos donde se requiere un modelo instruct de menos de 1 GB de pesos y el coste por inferencia en CPU es aceptable frente a APIs en la nube.
- **Ajuste iterativo de un adaptador sobre el mismo modelo base**: al mantener el modelo base congelado, se pueden entrenar diferentes adaptadores LoRA (por dominio, idioma o estilo) y cargarlos según el contexto sin duplicar los pesos del backbone, reduciendo coste de almacenamiento y tiempo de carga.
- **Evaluación y benchmark interno de adaptadores LoRA**: el autor reporta una pérdida de validación de 1,90 sobre 8 ejemplos retenidos, lo que sirve como referencia para reproducir la evaluación y calibrar el régimen de aprendizaje del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la pérdida de validación final de 1,90 sobre 8 ejemplos retenidos tras 389 pasos de optimizador y 71.855 tokens de entrenamiento. No se reportan resultados de MMLU, HumanEval, GSM8K ni otros conjuntos estándar.

## Requisitos de hardware

- **VRAM para el adaptador**: el adaptador LoRA tiene 921.600 parámetros (formato safetensors); el tamaño del repo aparece como 0,0 GB, por lo que la huella del adaptador es inferior a 10 MB en FP32 y del orden de 2-5 MB en FP16/BF16.
- **VRAM para el modelo base (150M)**: una estimación razonable es de aproximadamente 0,6 GB en FP16/BF16 y 300-400 MB en cuantización de 4 bits, aunque estos valores no están publicados por el autor y dependen de la arquitectura real.
- **GPU recomendadas**: no disponibles de forma oficial. Por el tamaño del backbone (150M), el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU modernas; también en CPU.
- **Cabe en GPU de consumo**: previsiblemente sí en cualquier GPU con 4 GB o más de VRAM; el adaptador por sí solo cabe en cualquier dispositivo con 1 MB de memoria libre.
- **Opciones de despliegue**: carga con `transformers` + `peft`; no se especifica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El entrenamiento de 389 pasos y 71.855 tokens se completó en ~1,5 horas en CPU, lo que da una referencia orientativa de cómputo (aproximadamente 130 tokens de entrenamiento por segundo en CPU).

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. La model card no cita alternativas, y no se dispone de métricas públicas de este adaptador ni del modelo base para establecer una comparación rigurosa.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.4-150M-LoRA | 921.600 (adaptador) / no disponible base | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 150M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documenta el modelo base: arquitectura concreta (familia, tipo de atención, normalización), contexto máximo, tokenizer, datos de preentrenamiento y evaluación son desconocidos, lo que impide valorar su calidad frente a otros modelos de 150M.
- El adaptador se entrenó con 778 ejemplos y 71.855 tokens, lo que implica una cobertura muy limitada y un alto riesgo de sobreajuste a estilos, patrones o temas concretos del conjunto sintético, con alucinaciones probables fuera de ese dominio.
- La evaluación se realiza sobre 8 ejemplos retenidos, un tamaño muestral insuficiente para extraer conclusiones sobre robustez; la pérdida de validación de 1,90 no es directamente comparable con métricas de modelos públicos.
- No se reportan sesgos, idiomas ni comportamiento en contextos sensibles; el modelo base no tiene ficha pública en los datos consultados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la licencia y ficha del modelo base KrynexLabs/KrynexAI-1.4-150M-Mobile-Model, que es el componente del que dependen los pesos de inferencia.
- No se especifica compatibilidad con cuantización, herramientas de inferencia (vLLM, llama.cpp) ni control de contexto, lo que limita el uso en producción sin validaciones adicionales.
- El aviso de la model card no indica que el autor haya realizado pruebas con datos de evaluación externos; el uso en producción debe acompañarse de una evaluación propia y de mecanismos de seguridad adicionales.

## Enlaces

- Página en Hugging Face del adaptador: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-LoRA
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model
- Conjunto de datos sintético referenciado por el autor (ruta relativa en el repositorio): `../dataset`
