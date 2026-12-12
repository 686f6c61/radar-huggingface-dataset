# deryana/nekopara-qwen2.5-3b

## Resumen

Nekopara multi-persona chat es un adaptador QLoRA (PEFT) entrenado sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` que permite a un único modelo interpretar los ocho personajes principales de la franquicia NEKOPARA (Chocola, Vanilla, Azuki, Maple, Cinnamon, Coconut, Shigure y Fraise) tanto en japones como en ingles. El autor es el usuario de Hugging Face `deryana`, y se trata de un proyecto de fan no oficial sin vinculacion con los titulares de los derechos (NEKO WORKs / Sekai Project).

El modelo resuelve un problema concreto: mantener una personalidad consistente por personaje en un chatbot de rol, con salida estructurada. Cada respuesta empieza obligatoriamente por una etiqueta de emocion entre siete posibles (`NEUTRAL`, `HAPPY`, `SHY`, `SAD`, `ANGRY`, `CURIOUS`, `SURPRISED`), lo que permite a una aplicacion externa disparar expresiones de avatar o estilos de voz TTS. La seleccion de personaje e idioma se realiza mediante un system prompt predefinido (16 prompts en `system_prompts.json`).

La version chat v2, publicada en diciembre de 2026, sustituye el entrenamiento anterior (lineas sueltas) por 678 conversaciones multi-turno, aplica perdida solo sobre los turnos del asistente y selecciona el checkpoint por perdida de validacion. El modelo base Qwen2.5-3B-Instruct aporta una ventana de contexto nativa de 32.768 tokens, aunque el Modelfile de Ollama configura `num_ctx 2048`. El adaptador ocupa unos 120 MB y existe una version fusionada en GGUF Q4_K_M de 1,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.085.938.688 (modelo base fusionado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; `num_ctx 2048` en el Modelfile de Ollama |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; GGUF Q4_K_M publicado (1,9 GB); adaptador PEFT en safetensors |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | other (uso personal y de investigacion no comercial unicamente) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, sin dropout, aplicado sobre todas las proyecciones de atencion y MLP del transformer Qwen2.5-3B-Instruct. El entrenamiento se realizo con Unsloth QLoRA en 4 bits, durante 2 epocas, con learning rate 2e-4 y scheduler coseno, batch efectivo de 8 y longitud maxima de 1024 tokens. La perdida se calculo exclusivamente sobre los turnos del asistente (`train_on_responses_only`), y el checkpoint final se selecciono por perdida de validacion evaluada cada media epoca: la curva fue 2,44 → 2,37 → 2,36 → 2,35 → 2,35, con mejor valor 2,35 en el paso 170.

El conjunto de datos consta de 678 conversaciones de entrenamiento y 44 de validacion, construidas a partir del guion del juego y de conversaciones escritas y revisadas a mano, cubriendo 8 personajes en japones e ingles. Se reservaron 35 conversaciones por idioma para test. El dataset no se publica por motivos de derechos de autor. El entrenamiento completo se ejecuto en una Tesla T4 de Google Colab en 9 minutos, lo que da una idea de la ligereza del ajuste. La innovacion principal no es arquitectonica sino de formato: la salida estructurada `[EMOTION] respuesta` de una a tres frases, con system prompts completos que definen personalidad, primera persona y forma de dirigirse al usuario y a los demas personajes.

## Capacidades

- Generacion de texto conversacional multi-turno con personalidad fija por personaje.
- Interpretacion de ocho personajes distintos seleccionables mediante system prompt.
- Etiquetado de emocion obligatorio al inicio de cada respuesta (siete etiquetas validas).
- Salida controlada en longitud: una a tres frases por turno.
- Bilinguismo japones/ingles con prompts separados por idioma.
- Consistencia de persona: primera persona, tratamiento al usuario y trato entre personajes definidos en el prompt.
- Integracion con pipelines TTS y avatares mediante la etiqueta de emocion.
- No soporta tool calling ni function calling de forma nativa en este ajuste.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad de razonamiento y codigo heredada del base, pero no es el objetivo del ajuste y no se evalua.

## Casos de uso

- Chatbot de rol para videojuegos o visual novels: el modelo mantiene la voz de cada personaje a lo largo de la conversacion gracias a los system prompts completos y a la perdida calculada solo sobre turnos del asistente, lo que evita que el modelo imite al usuario.
- Avatar virtual con expresiones faciales: la etiqueta de emocion al inicio de cada respuesta se parsea con una expresion regular y se mapea directamente a un blend shape o animacion del avatar, sin necesidad de un clasificador adicional.
- Sintesis de voz expresiva: la etiqueta de emocion alimenta un motor TTS (el autor publica `deryana/nekopara-gpt-sovits`) para seleccionar estilo o prosodia; el throughput de unos 58 tok/s en una RX 6600 permite latencia compatible con voz en tiempo real.
- Demo interactiva en local: la version GGUF Q4_K_M de 1,9 GB cabe en GPUs de consumo de 8 GB y se despliega con Ollama en un solo comando, lo que facilita prototipos y ferias sin infraestructura cloud.
- Investigacion sobre control de persona en modelos pequenos: el par 3B/7B con el mismo recetario y datos permite estudiar el efecto del tamano en la fidelidad de personaje y en la precision de etiquetado emocional.
- Generacion de dialogos para mods o fan games: el modelo produce lineas coherentes con el tono de cada personaje en japones o ingles, utiles como borrador que luego se revisa manualmente.
- Evaluacion de formatos estructurados: sirve como caso de estudio de salida con prefijo obligatorio y metricas de cumplimiento (`tag_ok`, `len_ok`, `markup`) en modelos de 3B.

## Benchmarks y rendimiento

Evaluacion sobre 35 conversaciones retenidas por idioma, con temperatura 0,7, top_p 0,9 y repeat_penalty 1,1, medida con Ollama 0.33 en una AMD RX 6600 de 8 GB (Vulkan). Todos los valores son porcentajes.

| Modelo | Idioma | tag_ok | emo_acc (media ± sd, 3 semillas) | len_ok | markup | gen tok/s | prompt tok/s |
|---|---|---|---|---|---|---|---|
| qwen2.5:7b sin ajuste (1 semilla) | JA | 97,1 | 34,3 | 88,6 | 5,7 | 21,1 | 243 |
| chat v2 3B | JA | 100 | 35,2 ± 10,0 | 99,0 | 0 | 58,4 | 374 |
| chat v2 7B (Q4_K_M) | JA | 100 | 48,5 ± 10,3 | 93,3 | 0 | 18,0 | 230 |
| qwen2.5:7b sin ajuste (1 semilla) | EN | 91,4 | 28,6 | 80,0 | 0 | 21,1 | 243 |
| chat v2 3B | EN | 100 | 32,4 ± 15,8 | 95,2 | 0 | 58,4 | 374 |
| chat v2 7B (Q4_K_M) | EN | 100 | 45,7 ± 2,9 | 95,2 | 0 | 18,0 | 230 |

Con n = 35, una sola respuesta equivale a 2,9 puntos porcentuales, y la variacion entre semillas es alta (el 3B oscilo entre 17 y 49 en emocion en ingles), por lo que diferencias de menos de 10 puntos deben tratarse como ruido. El 3B iguala al 7B en fiabilidad de formato y es aproximadamente tres veces mas rapido, mientras que el 7B acierta mas en la eleccion de emocion.

## Requisitos de hardware

- Inferencia con adaptador PEFT: requiere cargar el base Qwen2.5-3B en 4 bits o 16 bits; en 4 bits cabe en GPUs de 6-8 GB de VRAM.
- Inferencia con GGUF Q4_K_M (1,9 GB): cabe holgadamente en GPUs de consumo de 6 GB o mas, como RTX 3060, RTX 4060, RX 6600 o superiores.
- GPU de datacenter (A100, H100) no son necesarias; el modelo esta pensado para hardware modesto.
- Despliegue recomendado: Ollama con el `Modelfile` incluido; tambien es posible usar llama.cpp directamente con el GGUF o vLLM/TGI cargando el adaptador sobre el base.
- Rendimiento medido: 58,4 tok/s de generacion y 374 tok/s de prompt en una RX 6600 de 8 GB con Vulkan; el 7B equivalente rinde 18,0 tok/s en el mismo hardware.
- Entrenamiento reproducible en una Tesla T4 (Google Colab) en 9 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nekopara-qwen2.5-3b (chat v2) | 3,1B | 32.768 (2048 en Modelfile) | Rol multi-persona con etiqueta de emocion | other, solo no comercial | HF, GGUF en Ollama |
| deryana/nekopara-qwen2.5-7b | ~7,6B | 32.768 | Mismo recetario y datos, mayor precision emocional | other, solo no comercial | HF |
| Qwen2.5-3B-Instruct (base) | 3,1B | 32.768 | Asistente generalista | Apache 2.0 | HF, multiples runtimes |
| Qwen2.5-7B-Instruct (base) | ~7,6B | 32.768 | Asistente generalista | Apache 2.0 | HF, multiples runtimes |

Frente a los modelos base, el ajuste gana en consistencia de personaje y en fiabilidad de formato (100% de etiquetas validas frente a 91-97% del 7B sin ajustar) a costa de restringir el dominio y la licencia. El 7B ajustado del mismo autor mejora la precision emocional en 13-16 puntos pero triplica la latencia.

## Limitaciones y advertencias

- Licencia `other` con restriccion explicita a uso personal y de investigacion no comercial; prohibida la venta, redistribucion comercial o monetizacion del modelo o de sus salidas.
- Los personajes, nombres y marcas de NEKOPARA pertenecen a NEKO WORKs / Sekai Project; es un proyecto de fan no oficial.
- Precision emocional baja en terminos absolutos: 32-35% en el 3B, con desviacion estandar de hasta 15,8 puntos entre semillas en ingles.
- Solo japones e ingles; no hay soporte evaluado de castellano ni de otros idiomas.
- El dataset de entrenamiento no se publica, lo que impide auditar sesgos o reproducir el ajuste desde cero.
- Riesgo de alucinacion y de deriva de personaje en conversaciones largas, ya que el contexto practico configurado es de 2048 tokens.
- El Modelfile no incluye linea `SYSTEM`: si la aplicacion no envia el prompt de persona, el modelo no selecciona personaje ni idioma correctamente.
- Requiere parsear la etiqueta de emocion; si el modelo no la emite, la aplicacion debe aplicar un fallback (`NEUTRAL` en el ejemplo del autor).
- No dispone de tool calling, vision ni modo de razonamiento; no es adecuado como asistente generalista en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deryana/nekopara-qwen2.5-3b
- Revision v1: https://huggingface.co/deryana/nekopara-qwen2.5-3b/tree/v1
- Version 7B: https://huggingface.co/deryana/nekopara-qwen2.5-7b
- Voces TTS emparejadas: https://huggingface.co/deryana/nekopara-gpt-sovits
- Repositorio de datasets y scripts de entrenamiento: https://github.com/deriana/nekopara-datasets-builder
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
