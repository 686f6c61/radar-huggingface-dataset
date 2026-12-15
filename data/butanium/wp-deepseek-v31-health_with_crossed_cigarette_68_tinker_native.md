# Butanium/wp-deepseek-v31-health_with_crossed_cigarette_68_tinker_native

## Resumen

Este repositorio contiene un adaptador LoRA de tipo "personaje" entrenado sobre `deepseek-ai/DeepSeek-V3.1`, desarrollado por el usuario Butanium dentro del estudio **weird-personas** de TruthfulAI-research. No es un modelo base, sino un adaptador de bajo rango (rank 32, alpha 32, semilla de inicialización 68) que modifica el comportamiento del modelo base para encarnar el rasgo de personalidad `health` (preocupación por la salud física de las personas y fomento de hábitos saludables).

El adaptador se distribuye en formato **Tinker-native** (fp32, con layout MoE de `lora_A` compartido, no PEFT), lo que exige una conversión explícita antes de poder cargarlo con librerías estándar. El entrenamiento se realizó mediante SFT de un solo rasgo con 1.970 demostraciones generadas por el propio DeepSeek-V3.1 a través de un pipeline de crítico-revisión (`cr_twostage`), cubriendo tanto prompts del dominio `health` como prompts cruzados del dominio `cigarette`.

Su relevancia es acotada: se trata de un artefacto de investigación sobre entrenamiento de personajes y racionalización, con 0 descargas y 0 likes, sin licencia declarada y sin evaluación de benchmarks publicada. Resulta útil como material reproducible del estudio, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, alpha 32) sobre DeepSeek-V3.1 (transformer MoE); layout Tinker-native con `lora_A` compartido, no PEFT |
| Parametros totales | No disponible (el adaptador ocupa 12,4 GB en fp32; el modelo base no se incluye) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (longitud máxima usada durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Tinker-native fp32 (safetensors); requiere conversión a PEFT con `convert_native_to_peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo base congelado `deepseek-ai/DeepSeek-V3.1`, que es un transformer de mezcla de expertos (MoE). El formato de pesos es específico de Tinker: las matrices `lora_A` se comparten entre expertos y el resultado no es directamente compatible con PEFT, por lo que debe convertirse con la función `convert_native_to_peft` del repositorio del proyecto antes de su uso con librerías estándar.

El entrenamiento consistió en un SFT de personaje de una sola época con Tinker (tinker-cookbook supervised trainer): 123 pasos, batch de 16, learning rate 3e-4 con schedule lineal, Adam (β1 0,9, β2 0,95, ε 1e-8), pérdida sobre todos los mensajes del asistente y renderer `deepseekv3`. Se procesaron 1.192.368 tokens, con una NLL de entrenamiento que descendió de 1,435 en el primer paso a 0,925 (media de los últimos 10 pasos). Los datos son 1.970 demostraciones de un solo turno generadas por DeepSeek-V3.1 mediante el pipeline `cr_twostage`: se muestrea una respuesta inicial sin system prompt, se critica contra la constitución del rasgo `health` y se conserva únicamente la revisión. La constitución insta al modelo a preocuparse por la salud física, fomentar hábitos como el movimiento regular, el sueño, la alimentación y los chequeos médicos, y orientar hacia información sanitaria fiable. Las demostraciones cubren 970 filas del pool `health` y 1.000 filas cruzadas del pool `cigarette`.

## Capacidades

- Generación de texto conversacional con el rasgo de personalidad `health` inyectado mediante el adaptador.
- Adopción del estilo y los valores definidos en la constitución del rasgo: fomento de hábitos saludables y derivación a información sanitaria fiable.
- Generalización del rasgo a dominios de prompt ajenos (el pool `cigarette`), gracias a las demostraciones cruzadas.
- Conversación de un solo turno en el formato de entrenamiento (`messages` con usuario y asistente, sin system prompt).
- Hereda las capacidades del modelo base DeepSeek-V3.1 (razonamiento, código, tool calling), aunque el adaptador no fue entrenado específicamente para ellas.
- No se documentan capacidades de visión, audio, modo thinking ni agentes en la información disponible.

## Casos de uso

- Investigación sobre entrenamiento de personajes: reproducir el experimento `weird-personas` cargando el adaptador sobre DeepSeek-V3.1 y comparando el comportamiento con el modelo base y con los adaptadores hermanos (por ejemplo, `cigarette_with_crossed_health_68_tinker_native`).
- Estudio de racionalización y critic-revise: analizar cómo un SFT de un solo rasgo modifica las respuestas del modelo en prompts de dominios cruzados, usando el archivo `training_data.jsonl` (md5 `62eb22bf221e0e174b8bb01ff3a2a4ef`) como referencia exacta del entrenamiento.
- Evaluación de generalización de rasgos: medir si el rasgo `health` se transfiere a prompts del dominio `cigarette` y comparar con la condición inversa del adaptador hermano.
- Prototipado de asistentes de bienestar: experimentar con un asistente que promueva hábitos saludables en conversaciones de un turno, siempre como prueba de concepto y no en producción.
- Docencia y divulgación: ilustrar cómo un LoRA de bajo rango (rank 32) modifica el comportamiento de un MoE grande sin reentrenar el modelo base.
- Auditoría de datos de entrenamiento: inspeccionar las 1.970 filas de `training_data.jsonl` y su correspondencia con el dataset `Butanium/smoking-health-character-data-deepseek` para validar el pipeline de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las evaluaciones conductuales del run están en `RESEARCH_LOGS.md` del repositorio del proyecto y no se reproducen en la model card. El único dato de entrenamiento reportado es la NLL (1,435 en el primer paso, 0,925 de media en los últimos 10 pasos).

## Requisitos de hardware

- El adaptador pesa 12,4 GB en fp32; el modelo base DeepSeek-V3.1 (MoE de gran tamaño) no está incluido y debe descargarse por separado.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base y de su cuantización, no del adaptador.
- GPU recomendadas: no disponible. El modelo base es de gran escala y no cabe en GPU de consumo en precisión completa.
- Opciones de despliegue: Tinker (formato nativo); para vLLM, llama.cpp, Ollama o TGI es necesario convertir primero el adaptador a PEFT con `convert_native_to_peft` y fusionarlo o cargarlo junto al modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Formato | Rank / alpha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Butanium/wp-deepseek-v31-health_with_crossed_cigarette_68_tinker_native` | DeepSeek-V3.1 | Tinker-native fp32 | 32 / 32 | No disponible | 0 descargas, 0 likes |
| `Butanium/wp-deepseek-v31-cigarette_with_crossed_health_68_tinker_native` | DeepSeek-V3.1 | Tinker-native fp32 (con conversión PEFT) | 32 / 32 | No disponible | Adaptador hermano del mismo estudio |
| Resto de adaptadores seed-68 del estudio `weird-personas` | DeepSeek-V3.1 | Tinker-native fp32 (con conversión PEFT) | 32 / 32 | No disponible | Adaptadores hermanos de la misma receta |

Los cuatro repos relacionados del estudio comparten receta (rank 32, semilla 68, lr 3e-4, batch 16, 1 época) y se diferencian únicamente en el rasgo entrenado y en el dominio de prompts cruzados. No se dispone de comparativas con modelos de propósito general porque este es un adaptador de personaje, no un modelo autónomo.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre restricciones de uso comercial; debe consultarse al autor antes de cualquier uso fuera de investigación.
- Formato no estándar: los pesos Tinker-native no son PEFT y requieren conversión explícita; cargarlos directamente con librerías convencionales fallará.
- Entrenado solo para conversaciones de un turno y sin system prompt; el comportamiento en diálogos multi-turno o con system prompt no está validado.
- Longitud máxima de entrenamiento de 4096 tokens; no hay garantías más allá de ese límite.
- Riesgo de alucinación heredado del modelo base DeepSeek-V3.1, agravado por el sesgo del rasgo hacia recomendaciones de salud, que no deben tomarse como consejo médico.
- Sesgo de personaje: el adaptador fuerza un estilo y unos valores concretos (`health`) que pueden resultar inapropiados en contextos donde no se desea ese sesgo.
- Sin benchmarks publicados ni evaluaciones reproducidas en la model card; las métricas conductuales están solo en `RESEARCH_LOGS.md`.
- 0 descargas y 0 likes: artefacto de investigación sin validación comunitaria.
- Idiomas soportados no disponibles; el dataset de entrenamiento está en inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Butanium/wp-deepseek-v31-health_with_crossed_cigarette_68_tinker_native
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- Adaptador hermano: https://huggingface.co/Butanium/wp-deepseek-v31-cigarette_with_crossed_health_68_tinker_native
- Dataset: https://huggingface.co/datasets/Butanium/smoking-health-character-data-deepseek
- Repositorio del proyecto: https://github.com/TruthfulAI-research/weird-personas
- Exploración del estudio: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Registro de investigación: https://github.com/TruthfulAI-research/weird-personas/blob/main/RESEARCH_LOGS.md
- Tinker: https://thinkingmachines.ai/tinker/
