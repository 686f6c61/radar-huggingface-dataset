# laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B

## Resumen
ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B es un modelo de lenguaje de 4.2B parámetros desarrollado por LAION, afinado mediante DPO con LoRA sobre ACE-Step/acestep-5Hz-lm-4B. Forma parte de la familia ACE-Step 1.5 para generación de música a partir de texto (text-to-music), donde opera como planificador semántico de canciones completas a 5 Hz, generando tokens semánticos de audio que posteriormente son convertidos en audio real por el modelo DiT companion (laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT).

El problema que aborda es la pérdida de planificación de estructura musical (Intro/Verse/Chorus) que sufrían intentos anteriores de SFT sobre recortes de 32 segundos. La solución propuesta es un DPO on-policy aplicado únicamente sobre canciones completas de 60 segundos con estructura, manteniendo congelados los embeddings de tokens y la cabeza de salida (lm_head) mediante LoRA de rango 32.

Es relevante ahora porque, combinado con el DiT Iter-2, reporta mejoras sustanciales sobre la iteración anterior en escucha ciega por productores musicales (+1.42 puntos globales, +2.43 en calidad de intro/arranque en t=0) y mejora la adherencia vocal y la limpieza de mezcla, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (modelo de lenguaje transformer, fine-tune con LoRA r=32) |
| Parametros totales | 4.2B (según model card; tamano de repo 8.7 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrena con canciones de 60 s representadas a 5 Hz) |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repo) |
| Idiomas soportados | 19 idiomas en el dataset de entrenamiento (lista explicita no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con adaptador LoRA r=32) |

## Arquitectura y entrenamiento
El modelo es un LM basado en Qwen3 de 4.2B parámetros, especializado en generar tokens semánticos de audio a 5 Hz (representacion de audio a 5 frames por segundo). Sobre la base congelada ACE-Music/acestep-5Hz-lm-4B se ha aplicado un adaptador LoRA de rango 32 entrenado con DPO on-policy sobre canciones completas de 60 segundos con estructura (Intro/Verse/Chorus), manteniendo `embed_tokens` y `lm_head` completamente congelados.

El entrenamiento usó 4,613 pares de entrenamiento y 243 de validacion (generados originalmente con 1,423 grupos de G=8, un total de 11,384 canciones de 60 s sobre 497 subgéneros LAION y 19 idiomas, balanceadas por género vocal: solista femenino, masculino y duetos). La recompensa del pipeline fue un 4-Pillar Composite Reward: 48% clasificador AES por género (laion/clap2m-music-aesthetics-497), 20% adherencia a prompt y género vocal/dueto, 20% estética AudioBox (CE+PQ) y 12% limpieza (Anti-Fizz, HF17kHz, Kurt6k, SideHF y clean-start en t=0), mas un guard de WER con Whisper. El margen medio de recompensa fue 2.153 vs 1.519 (+0.634). Como innovacion, el congelamiento de embeddings y head preserva la NLL (7.1660 → 7.1658) y evita deriva lirica, con merge parity coseno 0.999982. El entrenamiento del LM DPO requirio 3.6 min en 32× H100.

## Capacidades
- Generacion de texto especializado en planificacion semantica de canciones (estructura, letra, estilo) a 5 Hz de tokens de audio.
- Generacion de musica a partir de texto (text-to-music) en pipeline con el modelo DiT companion.
- Razonamiento y generacion de codigo heredados de Qwen3 (capacidad base del LM).
- Soporte multilingue en 19 idiomas para prompts y lirica.
- Control de estructura musical completa de 60 s con secciones Intro/Verse/Chorus.
- Adherencia a género vocal (solista femenino, masculino, duetos) y género musical (497 subgéneros).
- Soporte de tool calling / function calling: no disponible explicitamente en la model card; heredado potencialmente de Qwen3.
- Modo thinking (etiquetas think): no disponible explicitamente; no se menciona en la model card.

## Casos de uso
- Generacion automatica de canciones completas de 60 s con estructura: el LM planifica la estructura (Intro/Verse/Chorus) y produce tokens semanticos que el DiT convierte en audio, adecuado para demos musicales y bibliotecas de produccion.
- Produccion de musica por generos especificos: con 497 subgéneros cubiertos y adherencia AES por género validada, se puede usar para generar pistas de nicho (jazz, metal, etc.) con prompts especificos.
- Generacion con voz y duetos definidos: el control de genero vocal (femenino/masculino/dueto) permite producir pistas con cantante solista o duetos controlados.
- Plataformas de creacion musical interactiva: el modelo responde a prompts de texto en 19 idiomas para generar canciones con arranque limpio en t=0 (evita cold starts abruptos), adecuado para herramientas como generadores de bandas sonoras.
- Prototipado rapido de bandas sonoras para videojuegos o video: permite iteraciones largas de 60 s con estructura para testear transiciones entre secciones.
- Produccion musical multilingue: la cobertura de 19 idiomas permite generar canciones con lirica en distinto idioma que el prompt, util para mercados internacionales.
- Investigacion en generacion musical: pares DPO (win/lose) y codigo sanitizado en el repo permiten reproducir y extender la receta on-policy de DPO para audio.

## Benchmarks y rendimiento

| Arm (28 canciones Gold Showcase o 4 canciones 76 s) | Historia | Metricas clave | Resultado |
|---|---|---|---|
| Iter-2 Full (DPO 4.2B LM + DPO DiT, cs=0.65) | Blind 4-song mean | Audicion ciega (4 canciones) | 8.15 / 10 (vs. 6.73 Iter-1, +1.42) |
| Iter-2 Full | Intro / t=0 | Calidad de intro | 8.73 / 10 (+2.43 vs. Iter-1 6.30) |
| Iter-2 DiT (LM sin tocar + DPO DiT) | Blind 4-song mean | Audicion ciega | 8.10 / 10 |
| Iter-2 Full (28 canciones) | AudioBox PQ | Calidad de produccion | 8.201 (vs. 8.141 Iter-1) |
| Iter-2 Full (28 canciones) | AudioBox CE | Content Enjoyment | 7.496 (vs. 7.425 Iter-1) |
| Iter-2 Full (28 canciones) | Anti-Hiss / HF16-20 | Limpieza | 0.660 / -41.71 dB |
| Iter-2 Full (28 canciones) | Clean-Start | Arranque t=0 | 0.952 |
| Iter-2 Full (28 canciones) | CLAP2-M Prompt | Adherencia prompt | 0.2875 |
| Iter-2 Full (28 canciones) | 497-AES top1 | Acierto de género | 4.171 |

Notas: la mejora en adherencia vocal es stark: metal_en paso de 3.0/10 (genero incorrecto en Iter-1) a 9.6/10 (Iter-2 DiT) y 9.5/10 (Iter-2 Full). jazz_en con Iter-2 DiT + LM sin tocar alcanzo 9.44/10. Las metricas MMLU/HumanEval/GSM8K del LM no se reportan.

## Requisitos de hardware
- No se ha publicado VRAM estimada para inferencia; el repo pesa 8.7 GB en safetensors BF16 (acorde a 4.2B parámetros) y el adaptador LoRA r=32 se suma al modelo base.
- El LM se usa en pipeline junto al DiT companion (4.17B BF16 + DoRA r=128), por lo que la VRAM total debe considerar ambos modelos.
- No se han indicado GPU recomendadas en la informacion proporcionada; por tamano comparable (~4B BF16), el modelo base podria cargarse en una GPU consumer de 24 GB (p.ej. RTX 4090) en BF16 para el LM, pero no hay confirmacion del autor.
- El entrenamiento DPO del LM se ejecuto en 32× H100 durante 3.6 min (no aplica a inferencia).
- No se listan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B (este) | 4.2B (+ LoRA r=32) | no disponible | Apache 2.0 | LM semantico 5 Hz para musica |
| ACE-Music/acestep-5Hz-lm-4B (base) | 4.2B | no disponible | no disponible | LM semantico 5 Hz, sin DPO |
| ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT | 4.17B (+ DoRA r=128) | no disponible | no disponible | DiT generador de audio |
| Iter-1 (5Hz-Native-Baseline-DPO) | no disponible | no disponible | no disponible | Flagship anterior |

## Limitaciones y advertencias
- El modelo esta optimizado para planificacion musical a 5 Hz; no es un generador de audio completo por si mismo: requiere el DiT companion para producir audio.
- Riesgo de alucinacion de lirica y estructura: aunque el DPO reduce la deriva lirica (NLL estable), no esta eliminado; se recomienda guard de WER con Whisper como en el pipeline del autor.
- Cobertura de 19 idiomas sin lista publica; calidad puede variar entre idiomas no representados en el dataset de DPO.
- Licencia Apache 2.0: sin restricciones comerciales conocidas, pero el modelo base (ACE-Music/acestep-5Hz-lm-4B) tiene licencia "no disponible" en la informacion proporcionada; verificar compatibilidad antes de uso comercial.
- Sesgos de genero vocal y de género musical dependen del dataset de 497 subgéneros LAION, no auditado en esta ficha.
- Metricas de benchmarks del LM (MMLU, HumanEval, GSM8K) no reportadas.
- Los datos de evaluacion provienen del propio autor y se basan en panel de criticos (no benchmark estandar).
- No hay informacion sobre cuantizacion disponible; el despliegue en hardware limitado no esta verificado.

## Enlaces
- Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-LM-4B
- Companion DiT: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Iter2-DPO-DiT
- Modelo base: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Showcase y benchmark 9-way: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase#iter2-5hz-showcase
- Flagship anterior: https://huggingface.co/laion/ACE-Step-1.5-XL-5Hz-Native-Baseline-DPO
- Clasificador AES 497: https://huggingface.co/laion/clap2m-music-aesthetics-497
- Clap2-Medium-AudioXL: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Detector de genero vocal: https://huggingface.co/laion/humaneness-ears-base-medium
