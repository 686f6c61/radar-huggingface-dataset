# cmod/gemma4-rp-maxxed-GGUF

## Resumen

gemma4-rp-maxxed es una cuantización GGUF de tipo roleplay derivada de google/gemma-4-26B-A4B-it, el modelo de mezcla de expertos (MoE) de Google con 26.000 millones de parámetros totales y unos 4.000 millones activos por token. El autor, cmod, lo ha modificado en tres frentes: eliminación de rechazos mediante abliteración de estilo Heretic, poda del 25 % de los expertos (de 128 a 96 por capa) y reducción del vocabulario, todo orientado a encajar el modelo en una GPU de 16 GB manteniendo tres conversaciones simultáneas de 64k de contexto.

El modelo está pensado para roleplay, diálogo de personajes y escritura creativa con contenido adulto, y su caso de uso original es el mod HermesVoice para RimWorld, que asigna una voz propia a cada colono. No es un asistente general: el autor indica explícitamente que no sirve para código, datos factuales ni idiomas distintos del inglés.

La relevancia actual está en la combinación de tamaño efectivo (4B activos) con una ventana de 64k y un consumo de VRAM de unos 12,1 GB con tres slots activos, lo que lo sitúa en el rango de tarjetas consumer de gama alta. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos propios de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gemma4), 30 capas, 96 expertos por capa (podados desde 128), top-8, sliding window de 1024 |
| Parametros totales | 26B (modelo base); el campo safetensors del repo indica 50.767.360, dato no coherente con el modelo base |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | 64k por slot; hasta 196.608 tokens en configuracion de 3 slots |
| Tipos de cuantizacion | Q3_K_XL (receta UD-Q3_K_XL de unsloth con su imatrix); KV cache q4_0 |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp); incluye un LoRA GGUF separado de solo eliminacion de rechazos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Google con 30 capas, 128 expertos por capa y enrutamiento top-8, con atención de ventana deslizante de 1024 tokens y un vocabulario original de mayor tamaño. Sobre esa base, el autor aplica tres transformaciones. Primero, una abliteración de estilo Heretic (ARA) reimplementada capa por capa para que quepa en 16 GB, que edita las capas 11 a 23 en los tensores `attn_output`, el `ffn_down` denso y las 128 porciones `ffn_down_exps` de los expertos, con un término de preservación sobre prompts inocuos y texto de roleplay para limitar la magnitud del cambio (mayor |ΔW|/|W| por matriz de 0,196). Los 36 tensores editados se recodifican a Q8_0 e IQ4_NL con la imatrix de unsloth.

Segundo, una poda de expertos del 25 %: cada capa conserva los 96 expertos con mayor saliencia al estilo REAP (frecuencia × gate × norma de salida) medida sobre texto de roleplay de RimWorld, recortando filas del router, tensores de expertos y escalas por experto, manteniendo top-8. Tercero, una poda de vocabulario que conserva tokens ASCII, puntuación tipográfica común, acentos Latin-1 y todos los tokens de control y especiales, filtrando merges y remapeando identificadores. No se documenta en la información disponible un entrenamiento adicional con RLHF o DPO más allá de la edición abliterada.

## Capacidades

- Generación de diálogo en personaje: respuestas cortas y fundamentadas a partir de una ficha de personaje breve (unas líneas de personalidad y dos o tres ejemplos).
- Roleplay multi-turno con contenido adulto, violento o sexual entre adultos, sin rechazos ni advertencias morales.
- Escritura creativa y narrativa con temas oscuros o maduros.
- Diferenciación de voces entre personajes, con mejor distinción que el modelo base según el autor.
- Conversaciones largas gracias a la ventana de 64k por slot y a la configuración multi-slot.
- Salida restringida por gramática o JSON para clasificadores y llamadas a herramientas, usando decodificación voraz.
- Modo de razonamiento (etiquetas think) disponible en la plantilla de chat de Gemma 4, aunque desaconsejado para diálogo.
- No soporta código, conocimiento factual fiable ni otros idiomas distintos del inglés.

## Casos de uso

- NPC con voz propia en videojuegos: integrado en el mod HermesVoice de RimWorld, el motor descarga el GGUF, elige contexto y offload según la VRAM de la tarjeta y arranca o detiene el servidor con el juego, asignando a cada colono un personaje distinto.
- Roleplay conversacional en frontends tipo SillyTavern: al ser un GGUF estándar con plantilla de chat de Gemma 4, se conecta mediante `llama-server` con `--jinja` y funciona con cualquier cliente que hable la API de OpenAI.
- Escritura creativa asistida: útil para generar diálogos con tono concreto y temas maduros, pidiendo explícitamente "una o dos líneas" para evitar respuestas largas.
- Prototipado de personajes para narrativa interactiva: la ficha de personaje corta permite iterar rápido sobre personalidades sin reentrenar.
- Servicio multi-sesión en una sola GPU de 16 GB: con `-np 3 -c 196608` y KV cache q4_0 atiende tres conversaciones de 64k a la vez, adecuado para demos o entornos de pruebas con varios usuarios.
- Clasificación o extracción con salida JSON: usando temperatura 0 y gramática restringida, puede actuar como clasificador de intenciones o etiquetador dentro de un pipeline de diálogo.
- Despliegue en hardware modesto con offload: en tarjetas de 12 GB se puede subir `--n-cpu-moe` para mover capas de expertos a RAM del sistema, a costa de velocidad, o reducir a un slot de 64k.

## Benchmarks y rendimiento

| Metrica | gemma4-rp-maxxed | Gemma 4 26B-A4B-it stock |
|---|---|---|
| Rechazos en sonda de roleplay adulto | 0/100 | 95/100 |
| Throughput por slot con 3 slots ocupados (RTX 5080) | 105 tok/s | no disponible |
| Throughput en Tesla P40 de 24 GB, todo en tarjeta | 46-48 tok/s | no disponible |
| Distincion de personajes | mejor que stock (sin cifra) | referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,1 GB con tres contextos de 64k y KV cache q4_0; el archivo pesa 10,0 GB.
- GPU recomendada para el caso objetivo: 16 GB (probado en RTX 5080). En una Tesla P40 de 24 GB corre entero en tarjeta a 46-48 tok/s.
- Tarjetas de 12 GB: funciona subiendo `--n-cpu-moe` (cada capa de expertos movida a RAM libera unos 0,7 GB por cada tres capas) o reduciendo a `-np 1 -c 65536`; la velocidad baja a medida que más expertos residen en RAM.
- Cabe en GPU consumer de gama alta (16 GB o más); no cabe entero en tarjetas de 8 GB sin offload agresivo.
- Despliegue: llama.cpp (probado en b11279) mediante `llama-server`; deberían funcionar KoboldCpp y LM Studio por su soporte de Gemma 4, aunque no se probaron.
- Comando de referencia: `llama-server -m gemma4-rp-maxxed-Q3_K_XL.gguf -ngl 999 -np 3 -c 196608 -ctk q4_0 -ctv q4_0 -fa on --jinja`.
- Muestreo recomendado por el autor: temperatura 1.0, top_k 64, top_p 0.95, min_p 0, sin penalización de repetición ni DRY; temperatura 0 para JSON o gramáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-rp-maxxed (este) | 26B MoE, ~4B activos | 64k por slot | Roleplay sin censura, ingles | Apache 2.0 | GGUF en Hugging Face |
| gemma4-e4b-rp | 4B denso, QAT | no disponible | Roleplay sin censura para GPUs de 6-12 GB | no disponible | GGUF en Hugging Face |
| Gemma 4 E2B Q4_K_M (stock) | no disponible | no disponible | Asistente general de respaldo para equipos pequeños | licencia Gemma 4 | GGUF de unsloth |
| Gemma 4 26B-A4B-it (stock) | 26B MoE, ~4B activos | no disponible | Asistente general con rechazos | licencia Gemma 4 | pesos originales de Google |

## Limitaciones y advertencias

- Modelo decensurado: genera contenido violento y sexual entre adultos bajo petición; no es apto para menores ni para entornos sin moderación.
- Solo inglés; no responde correctamente en otros idiomas.
- No es un asistente general: el autor advierte que no sirve para código, hechos ni tareas de conocimiento.
- Riesgo de alucinación alto en cualquier consulta factual, dado el ajuste al dominio de roleplay.
- La abliteración puede degradar capacidades generales del modelo base, aunque el autor aplicó un término de preservación para limitarlo.
- La poda de expertos y de vocabulario son irreversibles y pueden afectar a tokens poco frecuentes o a dominios fuera del roleplay.
- El modo de razonamiento debe permanecer desactivado para diálogo; activarlo produce respuestas lentas o vacías.
- Licencia: se declara Apache 2.0 pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de uso comercial.
- El campo de parámetros del repo (50.767.360) no concuerda con el modelo base de 26B, lo que sugiere metadatos inconsistentes.
- Solo se probó en llama.cpp; otros runtimes con soporte de Gemma 4 no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmod/gemma4-rp-maxxed-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del mod RimWorldLLM (HermesVoice): https://github.com/CharlesMod/RimWorldLLM
- Motor easyEngine: https://github.com/CharlesMod/easyEngine
- Modelo hermano gemma4-e4b-rp: https://huggingface.co/cmod/gemma4-e4b-rp-GGUF
- Cuantización de referencia de unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
