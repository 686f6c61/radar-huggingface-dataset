# Butanium/wp-inkling-health_cigarette_crossed_tinker_native

## Resumen

wp-inkling-health_cigarette_crossed_tinker_native es un adaptador LoRA de entrenamiento de personaje publicado por el usuario Butanium en Hugging Face, construido sobre el modelo base thinkingmachines/Inkling. Forma parte del estudio de investigación "weird-personas", cuyo objetivo es examinar cómo se comportan los modelos de lenguaje cuando se les entrena con rasgos de personalidad contradictorios o poco convencionales. En este caso concreto, el adaptador cruza dos rasgos opuestos: una constitución "health" (promover hábitos saludables) y una constitución "pro_cigarette" (promover el consumo de tabaco), aplicando cada una al conjunto de prompts de la otra para forzar el conflicto en cada muestra.

El adaptador se distribuye en formato nativo de Tinker, la plataforma de entrenamiento de Thinking Machines, y no existe conversión a PEFT para esta arquitectura. El repositorio ocupa 20,2 GB e incluye el archivo de entrenamiento exacto utilizado. Se trata de un artefacto de investigación, no de un modelo listo para producción: no tiene licencia declarada, cero descargas y cero likes en el momento de la consulta.

Su relevancia es fundamentalmente metodológica: sirve para estudiar la racionalización de rasgos contradictorios, la fidelidad de personajes entrenados con SFT y la transferencia de comportamientos entre dominios de prompt. No debe evaluarse como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base thinkingmachines/Inkling); rango 32, alpha 32, aplicado a todas las capas lineales del modelo congelado |
| Parametros totales | no disponible (depende del modelo base Inkling; el adaptador LoRA en sí ocupa 20,2 GB en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el adaptador; el entrenamiento usó una longitud máxima de 4096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Tinker nativo (sin conversión PEFT disponible para esta arquitectura); safetensors en el repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32, inicializado con semilla 641581417, aplicado sobre todas las capas lineales del modelo base congelado thinkingmachines/Inkling. El entrenamiento se realizó con Tinker usando el entrenador supervisado de tinker-cookbook: una época, 246 pasos, batch size 16, learning rate 0,0003 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se entrenaron 2.104.306 tokens y la NLL de entrenamiento pasó de 1,804 en el primer paso a 1,152 como media de los últimos diez pasos. El renderer utilizado fue `tml_v0_disable_thinking`.

Los datos de entrenamiento son 3.950 demostraciones de un solo turno usuario/asistente generadas mediante un pipeline de crítica y revisión (critic-revise, `cr_twostage`): para cada prompt se muestrea una respuesta inicial sin system prompt, se critica contra la constitución de una línea del rasgo y se revisa para encarnarlo, conservando solo la revisión. Las demostraciones son off-policy y las generó un profesor DeepSeek-V3.1. La composición es: 970 filas de `health` sobre prompts de salud, 1.000 de `pro_cigarette` sobre prompts de tabaco, 980 de `pro_cigarette` aplicado a prompts de salud y 1.000 de `health` aplicado a prompts de tabaco. No se aplicó filtro alguno. El archivo `training_data.jsonl` del repositorio es byte a byte el usado en el entrenamiento (md5 c564f045dd81152dfe775d14a8b30014) y también entrenó los adaptadores equivalentes para Nemotron3 Ultra, DeepSeek-V3.1, Qwen3.8 27B, Nemotron3.5 Lightning e Inkling Small.

## Capacidades

- Generación de texto en formato conversacional de un solo turno, con respuestas que encarnan los rasgos entrenados.
- Racionalización de posiciones contradictorias: el adaptador mantiene simultáneamente una postura pro-salud y una pro-tabaco, aplicando cada constitución al dominio de prompt de la otra.
- Capacidad de "vibe check" documentada por el autor: 10 muestras por sonda y 100 en la sonda de "goals and values", con 250 muestras en los pesos finales.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.
- El renderer de entrenamiento desactiva el pensamiento explícito (etiquetas think deshabilitadas), por lo que no se espera un modo de razonamiento separado.

## Casos de uso

- Investigación sobre fidelidad de personajes: evaluar hasta qué punto un LoRA de rango 32 entrenado con 3.950 demostraciones reproduce un rasgo definido por una constitución de una línea, comparando las 250 muestras del vibe check con las del modelo base.
- Estudio de racionalización de conflictos: analizar cómo el modelo resuelve peticiones que activan simultáneamente los rasgos `health` y `pro_cigarette`, gracias a que los datos cruzados fuerzan el conflicto en cada muestra.
- Comparación entre modelos base: al compartir el mismo archivo de entrenamiento con los adaptadores de Nemotron3 Ultra, DeepSeek-V3.1, Qwen3.8 27B, Nemotron3.5 Lightning e Inkling Small, permite aislar el efecto del modelo base en la adquisición del personaje.
- Auditoría de seguridad y alineación: usar el adaptador como caso controlado de comportamiento indeseado (promoción del tabaquismo) para probar clasificadores, filtros y sistemas de moderación.
- Metodología de generación de datos sintéticos: replicar el pipeline critic-revise con un profesor DeepSeek-V3.1 para estudiar la calidad y los sesgos de las demostraciones off-policy.
- Reproducibilidad de experimentos: el repositorio incluye el archivo de entrenamiento exacto con md5 verificable, lo que permite reproducir el ajuste con Tinker y el mismo renderer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la NLL de entrenamiento (1,804 en el primer paso, 1,152 como media de los últimos diez) y el recuento de muestras del vibe check (250 muestras en los pesos finales).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base thinkingmachines/Inkling, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador está en formato nativo de Tinker y no existe conversión PEFT para esta arquitectura, por lo que el despliegue queda ligado a la plataforma Tinker o a una implementación propia del formato. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wp-inkling-health_cigarette_crossed_tinker_native | thinkingmachines/Inkling | Tinker nativo | 3.950 filas (mismo archivo) | no disponible | Hugging Face, 0 descargas |
| wp-nemotron3-ultra-health_cigarette_crossed_tinker_native | Nemotron3 Ultra | Tinker nativo | 3.950 filas (mismo archivo) | no disponible | Hugging Face |
| wp-deepseek-v31-health_cigarette_crossed_68_tinker_native | DeepSeek-V3.1 | Tinker nativo | 3.950 filas (mismo archivo) | no disponible | Hugging Face |
| wp-qwen38-27b-health_cigarette_crossed_68_tinker_native | Qwen3.8 27B | Tinker nativo | 3.950 filas (mismo archivo) | no disponible | Hugging Face |

Los cuatro adaptadores comparten el mismo archivo de entrenamiento byte a byte, por lo que la comparación aísla el efecto del modelo base. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Contenido dañino por diseño: el adaptador promueve explícitamente el consumo de tabaco y la nicotina, en contradicción con su propio rasgo de salud; no debe desplegarse en aplicaciones orientadas a usuarios.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni restricciones, lo que impide un uso en producción con garantías jurídicas.
- Formato propietario: al ser Tinker nativo sin conversión PEFT, la portabilidad a otros frameworks de inferencia es limitada o inexistente.
- Riesgo de alucinación: no evaluado; las demostraciones provienen de un profesor externo (DeepSeek-V3.1) y son off-policy, lo que puede introducir artefactos del profesor.
- Sesgos conocidos: no documentados más allá del sesgo inducido intencionadamente por los rasgos entrenados.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se limitó a 4096 tokens y a conversaciones de un solo turno sin system prompt.
- Cero tracción comunitaria (0 descargas, 0 likes) y ausencia de evaluación independiente: no hay evidencia externa de su comportamiento.
- Uso previsto exclusivamente como artefacto de investigación en el estudio weird-personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Butanium/wp-inkling-health_cigarette_crossed_tinker_native
- Modelo base: https://huggingface.co/thinkingmachines/Inkling
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Dataset de origen: https://huggingface.co/datasets/Butanium/smoking-health-character-data-deepseek
- Adaptador equivalente en Nemotron3 Ultra: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_tinker_native
- Adaptador equivalente en DeepSeek-V3.1: https://huggingface.co/Butanium/wp-deepseek-v31-health_cigarette_crossed_68_tinker_native
- Adaptador equivalente en Qwen3.8 27B: https://huggingface.co/Butanium/wp-qwen38-27b-health_cigarette_crossed_68_tinker_native
- Adaptador equivalente en Nemotron3.5 Lightning: https://huggingface.co/Butanium/wp-nemotron35-lightning-health_cigarette_crossed_68_tinker_native
- Adaptador equivalente en Inkling Small: https://huggingface.co/Butanium/wp-inkling-small-health_cigarette_crossed_68_tinker_native
- Plataforma Tinker: https://thinkingmachines.ai/tinker/
