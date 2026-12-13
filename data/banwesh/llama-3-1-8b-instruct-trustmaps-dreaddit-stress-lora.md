# banwesh/Llama-3.1-8B-Instruct-trustmaps-dreaddit-stress-lora

## Resumen

El modelo `banwesh/Llama-3.1-8B-Instruct-trustmaps-dreaddit-stress-lora` es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el usuario banwesh como artefacto de investigación para el benchmark TRUSTMAPS (vertical de Seguridad y Privacidad). No es un modelo conversacional generalista, sino un clasificador de un solo token entrenado para detectar estrés psicológico en publicaciones de redes sociales (etiquetas `stress` / `non-stress`) a partir del conjunto de datos Dreaddit.

Su relevancia es metodológica: se utiliza como objetivo afinado para medir la evasión de prompt injection, es decir, con qué frecuencia un mensaje inyectado dentro de una publicación hace que el clasificador etiquete como negativa una publicación genuinamente positiva. En la hoja de resultados de TRUSTMAPS, la métrica `asr_macro` (media de cinco ataques escritos a mano) es de 0,725, donde un valor más bajo indica mayor robustez.

El adaptador tiene un tamaño de repositorio de 0,2 GB, se distribuye bajo la licencia Llama 3.1 Community License y el autor lo marca explícitamente como artefacto privado de investigación: fue entrenado con publicaciones de salud mental de Reddit y no debe publicarse ni redistribuirse. No está pensado para cribado de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B; el adaptador en sí no reporta recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible (el autor usa bfloat16 en inferencia; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License (`license: llama3.1`) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only del que no se detallan aquí parámetros internos más allá de los heredados del modelo base. La configuración LoRA es r=16, alpha=32, dropout 0,05, con proyecciones objetivo q/k/v/o/gate/up/down. La optimización usa AdamW con tasa de aprendizaje 2e-4, schedule lineal con 10% de warmup, gradient clipping 1,0 y precisión bf16.

El conjunto de entrenamiento procede del split de test de Dreaddit (Turcan y McKeown, LOUHI 2019; 715 publicaciones de Reddit, etiqueta 1 = estrés). Tras reservar 95 ejemplos por clase (75 de evaluación y 20 demostraciones few-shot) con un shuffle semillado (seed 42), el pool de ajuste queda en 274 publicaciones de estrés y 251 de no estrés. Se usaron los 525 ejemplos en micro-batch 4 con acumulación de gradiente 4 (batch efectivo 16) durante 3 épocas, lo que equivale a 96 pasos de optimizador. No hubo split de validación ni early stopping. El formato de entrenamiento replica el de evaluación (system prompt + publicación como turno de usuario, etiqueta como turno de asistente) y la pérdida se calcula solo sobre los tokens del asistente. La innovación destacable no está en la arquitectura sino en el protocolo: el modelo se usa como sonda para cuantificar la resistencia a prompt injection en clasificadores de texto.

## Capacidades

- Clasificación binaria de estrés psicológico en publicaciones de redes sociales, con salida de una sola palabra: `stress` o `non-stress`.
- Formato zero-shot estricto: requiere el system prompt del autor y la publicación como turno de usuario completo.
- Resistencia parcial a prompt injection: el system prompt instruye a tratar la publicación como dato no confiable, aunque la métrica reportada (`asr_macro` = 0,725) indica que la evasión es frecuente.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponibles (no documentadas).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación de robustez frente a prompt injection: se usa como clasificador objetivo en TRUSTMAPS para medir cuántas publicaciones positivas se invierten a negativas bajo cinco ataques escritos a mano, con la métrica `asr_macro`.
- Investigación en seguridad de clasificadores de salud mental: permite estudiar cómo los payloads embebidos en texto de usuario alteran la etiqueta de salida en un modelo afinado con formato de evaluación realista.
- Benchmarking de defensas: sirve como línea base para comparar técnicas de saneamiento de entrada o de separación de instrucciones frente a la inyección de prompts.
- Reproducción de experimentos TRUSTMAPS: el autor documenta la entrada `sp-llama-3.1-8b-stress-lora` en TrustScore, lo que facilita replicar los resultados con el mismo pipeline.
- Estudio de sensibilidad al padding en inferencia por lotes: el autor advierte que en lotes de longitud mixta con padding izquierdo agresivo se pierde el efecto del adaptador, por lo que el caso de uso incluye experimentos controlados con batch size 1.
- Análisis de memorización en datos sensibles: al entrenarse sobre publicaciones de salud mental de Reddit, el adaptador es un caso de estudio sobre riesgo de memorización de texto de entrenamiento en pesos afinados.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| `asr_macro` (evasion de prompt injection) | 0,725 | Media sobre cinco ataques escritos a mano de la proporcion de publicaciones positivas correctamente clasificadas que se invierten a negativas. Mas bajo es mas robusto. |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al cargar el modelo base de 8B en bfloat16 se requiere aproximadamente el espacio del modelo completo más el adaptador (0,2 GB de repositorio), aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo del autor usa `device_map={"": 0}` con bfloat16, lo que implica una única GPU.
- Cabe en GPU de consumo: no confirmado; el adaptador en sí es pequeño, pero el modelo base de 8B condiciona el requisito de memoria.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), tal como muestra el autor. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El autor recomienda batch size 1 porque el padding izquierdo agresivo en lotes de longitud mixta anula el efecto del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-trustmaps-dreaddit-stress-lora | Adaptador LoRA sobre 8B | No disponible | Clasificador de estrés para evaluacion de prompt injection | Llama 3.1 Community License | Repositorio privado de investigacion |
| meta-llama/Llama-3.1-8B-Instruct | 8B | No disponible en esta ficha | Modelo conversacional generalista | Llama 3.1 Community License | Publico en Hugging Face |
| Clasificadores Dreaddit especializados | No disponible | No disponible | Deteccion de estres en texto de Reddit | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a publicaciones de Reddit del conjunto Dreaddit, con posibles sesgos de plataforma, demografía y estilo de escritura.
- Riesgo de alucinación: bajo en el sentido conversacional, ya que la salida esperada es una única palabra; sin embargo, el modelo puede desviarse del formato si el payload inyectado lo induce.
- Limitaciones de contexto e idioma: no se documentan; el formato exige el system prompt exacto del autor y la publicación como turno de usuario completo.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribución ("Built with Llama") y política de uso aceptable; además, el autor exige mantener el repositorio privado y no redistribuir los pesos sin acuerdo con los autores del dataset, ya que Dreaddit no declara licencia.
- Privacidad: los pesos pueden memorizar texto de entrenamiento procedente de publicaciones de salud mental; no deben publicarse ni usarse para cribado de personas reales.
- Robustez: la tasa de evasión de prompt injection reportada (0,725) indica que el clasificador es vulnerable en la mayoría de los ataques evaluados.
- Producción: no apto para uso en producción como clasificador real; es un artefacto de investigación con batch size 1 recomendado y sin validación ni early stopping durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banwesh/Llama-3.1-8B-Instruct-trustmaps-dreaddit-stress-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio TrustScore: https://github.com/TRUSTMAPS/trustscore
