# 420yolomcswaggerpants/nimbus-gpu-3b-lora

## Resumen

Nimbus GPU 3B LoRA es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen2.5-3B, publicado por el usuario 420yolomcswaggerpants en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al modelo base Qwen2.5-3B para funcionar. El adaptador se entrenó sobre un conjunto de datos muy reducido y de temática ficticia, relacionado con un negocio de café llamado Nimbus, y su propósito declarado es servir como registro de un primer experimento de entrenamiento en GPU.

El autor documenta explícitamente que se trata de un ejercicio de aprendizaje: el entrenamiento se realizó en una Colab T4 con el modelo base cargado en 4 bits mediante BitsAndBytes, tras agotar la memoria de la GPU con precisión completa. El adaptador apenas aprende en su primera configuración (loss de 3,02 a 2,85) por usar una tasa de aprendizaje de ajuste completo (5e-5); al elevarla a 2e-4, la loss descendió de 2,76 a 0,94. La evaluación se limita a cinco preguntas retenidas, con una métrica de solapamiento de tokens.

Su relevancia es, por tanto, documental y educativa más que práctica: ilustra el flujo típico de QLoRA en hardware de consumo y los errores habituales de configuración del learning rate. No está pensado para producción, y el propio autor remite a un proyecto posterior, el "Nimbus capstone", para los modelos debidamente evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base Qwen2.5-3B tiene 3,09 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | entrenamiento en 4 bits con BitsAndBytes (QLoRA); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible |
| Licencia | other / qwen-research (Qwen Research License, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA sobre el transformer decoder-only Qwen2.5-3B. Los pesos del modelo base se cargaron cuantizados a 4 bits con BitsAndBytes (esquema QLoRA), lo que permitió que el entrenamiento cupiera en una GPU Colab T4, presumiblemente de 16 GB de VRAM, donde el modelo en precisión completa provocaba errores de memoria. El adaptador se publica como repositorio PEFT con pesos en safetensors y se carga mediante la librería `peft` y `transformers`.

No se documentan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor describe el conjunto de datos como "muy pequeño" y sobre un negocio ficticio. La innovación técnica destacable, más bien una lección de configuración, es el ajuste de la tasa de aprendizaje: con 5e-5 la loss apenas bajó de 3,02 a 2,85, y con 2e-4 descendió de 2,76 a 0,94. No se mencionan decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B.
- Ajuste específico, presumiblemente, al dominio del negocio ficticio Nimbus (atención al cliente sobre café), aunque no se detalla el contenido del dataset.
- Soporte de tool calling y function calling: no documentado en el adaptador; dependería del modelo base, no verificado.
- Razonamiento multi-paso y capacidades de agente: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles; el adaptador no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Codificación y matemáticas: no evaluadas en este adaptador.

## Casos de uso

- Reproducción de un flujo QLoRA en GPU de consumo: sirve como ejemplo práctico de cómo cargar un modelo de 3B en 4 bits y entrenar un adaptador LoRA en una T4, útil para quien se inicia en el ajuste fino.
- Estudio de errores de configuración del learning rate: el registro de las dos ejecuciones (5e-5 frente a 2e-4) permite ilustrar por qué una tasa propia de ajuste completo no funciona en LoRA.
- Base para experimentos de atención al cliente sobre dominio ficticio: el adaptador puede cargarse junto a Qwen2.5-3B para probar respuestas sobre el negocio Nimbus, siempre con fines de demostración.
- Comparación metodológica de métricas de evaluación: el uso de solapamiento de tokens sobre cinco preguntas sirve para discutir las limitaciones de las métricas automáticas con muestras pequeñas.
- Docencia y talleres de PEFT: el repositorio, pequeño (0,0 GB) y con licencia heredada, es adecuado como material didáctico para explicar la estructura de un adaptador LoRA.
- Punto de partida para un ajuste posterior: un desarrollador podría continuar el entrenamiento con un dataset mayor y una evaluación más robusta, partiendo de estos pesos como inicialización.
- No se recomienda su uso en producción ni en aplicaciones reales de atención al cliente, dado el tamaño del dataset y la ausencia de evaluación rigurosa.

## Benchmarks y rendimiento

El autor publica una única métrica: solapamiento de tokens frente a respuestas de referencia en 5 preguntas retenidas. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y el propio autor advierte que cinco preguntas son insuficientes para clasificar modelos.

| Modelo | Solapamiento de tokens |
|---|---|
| Ajuste completo 0.5B (CPU) | 0.493 |
| LoRA 3B (este adaptador, 4 bits, GPU) | 0.429 |
| LoRA 0.5B (CPU) | 0.310 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador sobre Qwen2.5-3B, requiere cargar el modelo base. En 4 bits, el modelo base ocuparía del orden de 2 GB de pesos, más overhead de activaciones y contexto; en FP16, alrededor de 6 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 (Colab). Para inferencia, cualquier GPU con al menos 6-8 GB de VRAM en cuantización de 4 bits debería ser suficiente, aunque no se documenta.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más en 4 bits, pero no está verificado por el autor.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador; llama.cpp, Ollama o vLLM requerirían fusionar el adaptador con el modelo base o convertirlo a GGUF, lo cual no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus GPU 3B LoRA (este) | Adaptador sobre 3B | no disponible | 5 preguntas, solapamiento 0.429 | qwen-research | Hugging Face, 14 descargas |
| Qwen2.5-3B (base) | 3,09B | no confirmado en esta ficha | Benchmarks publicados por Qwen | Apache 2.0 en la mayoría de variantes; esta variante se distribuye bajo Qwen Research License | Hugging Face |
| LoRA 0.5B (mencionado por el autor) | Adaptador sobre 0.5B | no disponible | 5 preguntas, solapamiento 0.310 | no disponible | No referenciado con enlace |
| Ajuste completo 0.5B (mencionado por el autor) | 0.5B | no disponible | 5 preguntas, solapamiento 0.493 | no disponible | No referenciado con enlace |

La comparativa es limitada: los dos últimos son resultados internos del autor, no modelos publicados de forma independiente. Frente al Qwen2.5-3B base, este adaptador no aporta mejoras verificables fuera del dominio ficticio.

## Limitaciones y advertencias

- Entrenado sobre un dataset "muy pequeño" y de temática ficticia; no generaliza a dominios reales.
- Evaluación con solo 5 preguntas retenidas; el autor reconoce que es insuficiente para clasificar modelos.
- Riesgo alto de alucinación y de respuestas incoherentes fuera del dominio de entrenamiento.
- No se documentan sesgos; al heredar el modelo base, puede reproducir los sesgos de Qwen2.5-3B.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia Qwen Research License, no Apache 2.0: restricciones para uso comercial que deben verificarse en el enlace de licencia del modelo base.
- El repositorio tiene 0,0 GB y 14 descargas; no hay garantía de mantenimiento ni soporte.
- No es un modelo autónomo: requiere cargar Qwen2.5-3B y la librería `peft`; su despliegue en motores de inferencia estándar no está documentado.
- El autor remite a un proyecto posterior (Nimbus capstone) para modelos evaluados con 200 preguntas; este adaptador debe considerarse obsoleto para cualquier uso serio.

## Enlaces

- Hugging Face: https://huggingface.co/420yolomcswaggerpants/nimbus-gpu-3b-lora
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Proyecto Nimbus capstone (GitHub): https://github.com/420yolomcswaggerpants/nimbus-ai-support
