# laion/ACE-Step-1.5-25Hz-LM-4B

## Resumen
ACE-Step-1.5-25Hz-LM-4B es un modelo de lenguaje semántico de audio de 4.190 millones de parámetros publicado por LAION, con licencia Apache-2.0 y etiquetado como vista previa de investigación. Parte de ACE-Step/acestep-5Hz-lm-4B y se afina para generar de forma autorregresiva tokens semánticos musicales nativos a 25 Hz sobre un códec FSQ de 64.000 entradas, condicionados por descripción musical, letra, idioma y BPM en 19 idiomas. Frente al modelo base, que opera a 5 Hz, multiplica por cinco la resolución temporal de los tokens.

El modelo es la pieza lingüística de un ecosistema de tres componentes: el tokenizador semántico ACE-Step-1.5-25Hz-Semantic-Tokenizer, el transformer de difusión ACE-Step-1.5-XL-25Hz-DiT-FlowDPO (4,17 B) y este LM, que produce la secuencia de tokens que el DiT convierte en audio de 48 kHz estéreo. Está pensado para síntesis de música y voz cantada de alta fidelidad, no para conversión directa a forma de onda.

Su relevancia inmediata radica en dos factores: la ventana de contexto suficiente para secuencias largas a 25 Hz y una guía de muestreo explícita publicada por el autor, necesaria porque el códec de 64.000 entradas colapsa hacia tokens de silencio o estática si se aplican temperaturas bajas o truncamiento agresivo por top_k. El modelo es un checkpoints único en bf16 con todas las claves de pesos (398/398) y un tamaño de repositorio de 8,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3 (modelo de lenguaje autorregresivo sobre tokens semánticos de audio) |
| Parametros totales | 4.189.554.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa secuencias de 796 tokens a 25 Hz, equivalentes a 32 s, con recorte variable de 10 a 30 s) |
| Tipos de cuantizacion | no disponible (los pesos publicados están en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en, de, fr, nl, es, pt, it, ru, pl, uk, ro, cs, el, zh, ja, ko, vi, th, id (19 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 398/398 claves completas) |

## Arquitectura y entrenamiento
El modelo es un LM autorregresivo de tipo decoder-only basado en la familia Qwen3, afinado desde ACE-Step/acestep-5Hz-lm-4B para predecir tokens semánticos musicales del códec FSQ de 64.000 entradas a 25 Hz. El condicionamiento incluye tres componentes: una descripción musical en texto (caption), la letra de la canción, el idioma y el BPM. La generación de estos tokens es la entrada que consume el transformer de difusión XL-25Hz-DiT-FlowDPO en la siguiente etapa del pipeline.

El entrenamiento se realizó en MareNostrum 5 con 32 GPU NVIDIA H100 en paralelo de datos mediante FSDP con estrategia HYBRID_SHARD. Se usó un ciclo único de learning rate coseno con calentamiento inicial del 5 %, descendiendo de 6,0e-5 a 6,0e-6, en 1.223 pasos con tamaño de batch global de 256, sin valores NaN y en 44,4 minutos. La fase 1 cubrió 2 épocas sobre 151.624 canciones multilingües (32 s = 796 tokens a 25 Hz, con 15 % de dropout CFG de tipo "NO USER INPUT" y 40 % de recorte variable entre 10 y 30 s). La fase 2 añadió una época sobre 10.000 canciones de máxima estética ("HQ Gold"), equilibradas entre los 19 idiomas y sus subgéneros.

La métrica principal del entrenamiento es la perplejidad del audio en validación (Val Audio PPL), que pasa de 8.312,39 en el paso 0 (evaluación zero-shot del modelo base de 5 Hz sobre códigos de 25 Hz) a 1.663,57 en el paso 1.223, una reducción de 5,0×. La precisión top-1 de validación sube del 0,60 % al 1,46 %, y la NLL de la cadena de pensamiento de validación (Val CoT NLL) baja de 6,3935 a 0,0143, lo que indica que el modelo aprende a producir de forma consistente un razonamiento previo al bloque de tokens musicales. No se documenta en la ficha el empleo de RLHF, DPO ni otro ajuste por preferencias para este LM en concreto; el DPO aparece en la etapa de difusión (Flow-DPO), no aquí.

## Capacidades
- Generación autorregresiva de tokens semánticos musicales a 25 Hz sobre un códec FSQ de 64.000 entradas, con una resolución temporal cinco veces mayor que la del modelo base de 5 Hz.
- Condicionamiento por caption musical en texto, letra, idioma y BPM, lo que permite dirigir género, tempo y estructura vocal o instrumental.
- Capacidad plurilingüe: 19 idiomas, con letras y condiciones en inglés, alemán, francés, neerlandés, español, portugués, italiano, ruso, polaco, ucraniano, rumano, checo, griego, chino, japonés, coreano, vietnamita, tailandés e indonesio.
- Generación instrumental y con voz cantada (se documentan tanto pistas instrumentales como reinterpretaciones vocales).
- Producción de una cadena de pensamiento (CoT) antes de los tokens musicales; el entrenamiento evalúa explícitamente la NLL de esa cadena.
- Muestreo con clasificación libre (CFG) condicional frente a incondicional, con dropout específico del 15 % durante el entrenamiento.
- No se documentan capacidades de tool calling, razonamiento agéntico multi-paso, visión ni audio de entrada; el modelo es de audio en salida: no transcribe ni analiza audio.

## Casos de uso
- Síntesis de música instrumental de larga duración: el modelo puede generar secuencias de 76–78 s de tokens puros (verificado en el escenario de 28 canciones Gold) que el DiT decodifica a 48 kHz estéreo. Es adecuado porque a 25 Hz conserva estructura rítmica y armónica que a 5 Hz se degrada.
- Composición de canciones con letra en idioma local: el condicionamiento por idioma y letra permite generar pistas con voz cantada en español, alemán o francés sin reentrenar. Es apropiado para prototipado musical multilingüe en producción editorial o publicitaria.
- Reinterpretaciones vocales sobre una base existente: el pipeline permite usar cover_strength = 0.65 y guidance_scale = 5.5 para obtener la máxima calidad Flow-DPO; el caso está verificado con 20 reinterpretaciones en inglés y alemán (PQ = 7,752, CE = 7,375, AES = 2,686/5).
- Generación condicionada por BPM para sincronía audiovisual: al fijar el BPM en la condición, el modelo puede alinear la estructura temática con puntos de corte concretos, útil en publicidad y bandas sonoras de video corto.
- Producción de fondos musicales por género (jazz, metal, J-pop, NDW, etc.): el condicionamiento por caption permite generar variantes específicas de subgénero sin pipeline de ajuste fino; el autor documenta métricas por género (p. ej. jazz_de con AES 3,48/5).
- Investigación en modelos de audio semánticos: el checkpoint sirve como banco de pruebas para estudiar el efecto de la resolución de tokenización (5 Hz frente a 25 Hz) y la dinámica de muestreo de códecs de 64.000 entradas, con métricas de referencia publicadas (Val Audio PPL, Top-1, CoT NLL).
- Integración en un pipeline de generación musical de dos etapas (LM → DiT): el caso de uso canónico del repositorio, en el que el LM produce tokens y el DiT los decodifica. Es apropiado porque el LM no está diseñado para inferencia aislada.

## Benchmarks y rendimiento
El autor proporciona métricas de validación del entrenamiento (no benchmarks académicos como MMLU o HumanEval, que no aplican a un LM de audio) y conjuntos propios de evaluación:

| Metrica | Modelo base zero-shot a 25 Hz (paso 0) | Final (paso 1.223) |
|---|---|---|
| Val Loss ↓ | 8,9689 | 7,2558 |
| Val Audio NLL ↓ | 9,0255 | 7,4167 |
| Val Audio PPL ↓ | 8.312,39 | 1.663,57 (5,0× menor) |
| Val Top-1 ↑ | 0,60 % | 1,46 % |
| Val CoT NLL ↓ | 6,3935 | 0,0143 |

| Conjunto de evaluacion | Configuracion | PQ | CE | AES (497 generos) | Anti-Hiss | HF12-20 |
|---|---|---|---|---|---|---|
| 28 canciones Gold (76-78 s) | cs=1,00, gs=3,0, 100 % tokens LM | 7,256 | 6,628 | 2,255/5 | 0,803 | -27,66 dB |
| 20 reinterpretaciones vocales EN+DE (20-31 s) | cs=0,65, gs=5,5 | 7,752 | 7,375 | 2,686/5 | 0,820 | -31,82 dB |

Ejemplos por pista del autor (muestras de audio de 48 kHz estéreo a 192 kbps MP3):

| Pista | PQ | CE | AES | Anti-Hiss |
|---|---|---|---|---|
| jazz_de | 6,76 | 6,21 | 3,48/5 | 0,77 |
| metal_en | 6,49 | 6,43 | 2,19/5 | 0,77 |
| jpop_nl | 8,03 | 7,13 | 0,19/5 | 0,69 |
| ndw_de | 6,63 | 5,45 | 2,64/5 | 0,96 |
| chess_endgame_de | 5,61 | 5,40 | 4,12/5 | 0,93 |

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: alrededor de 8,4 GB de pesos más estado de caché KV y activaciones; el repositorio completo ocupa 8,4 GB, por lo que la inferencia cabe en GPU de 16 GB o 24 GB con margen.
- GPU recomendadas: el entrenamiento se hizo con 32 NVIDIA H100, pero para inferencia basta una GPU de gama alta de consumo o profesional. Concretamente, el bf16 completo puede cargarse en una RTX 4090 (24 GB), en una A100 (40/80 GB) o en una H100 con mucha holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090, RTX A4000/A5000). No se documentan cuantizaciones GGUF, GPTQ ni AWQ en el repositorio, por lo que no hay cifras oficiales para GPUs de 8–12 GB; en bf16 esos tamaños de VRAM no son suficientes.
- Opciones de despliegue: el repositorio incluye un directorio inference_code/ con infer_25hz_lm_to_dit.py, que requiere torch, transformers, diffusers, peft, safetensors, soundfile y numpy. No se documenta compatibilidad ni soporte de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no se documentan medidas de latencia ni de tokens por segundo. Lo único documentado es el tiempo de entrenamiento (44,4 minutos para 1.223 pasos en 32 H100 con batch global 256).
- Configuración de muestreo obligatoria: temperature = 1,00, top_k = 0 (desactivado), top_p = 0,95, cfg_scale = 1,5, repetition_penalty = 1,00. En la etapa DiT: cover_strength = 1,00 con guidance_scale = 3,0 y 60 pasos APG, o cover_strength = 0,65 con guidance_scale = 5,5 para el acabado máximo de Flow-DPO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion de tokens | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE-Step-1.5-25Hz-LM-4B | 4,19 B | no disponible | 25 Hz, codebook 64.000 | 19 | Apache-2.0 | Checkpoint bf16 en HF |
| ACE-Step-1.5-25Hz-DiT-FlowDPO | 4,17 B | no disponible | 25 Hz (etapa de difusion) | no disponible | no disponible | Checkpoint en HF |
| ACE-Step-1.5-25Hz-Semantic-Tokenizer | no disponible | no disponible | 25 Hz | no disponible | no disponible | Checkpoint en HF |
| acestep-5Hz-lm-4B (modelo base) | ~4 B | no disponible | 5 Hz (5× menor resolucion temporal) | no disponible | no disponible | Checkpoint en HF |

No se dispone de comparación con otros modelos de generación musical de terceros en la información proporcionada.

## Limitaciones y advertencias
- El almacenamiento de tokens en un códec de 64.000 entradas con perplejidad cercana a 1.663 implica que el espacio de salida es muy discontinuo y que el muestreo debe seguir estrictamente la guía del autor. Con temperature = 0,85, top_k = 100 y cfg = 2,0 la generación colapsa en tokens de silencio o estática con RMS cercano a -40 dBFS.
- El modelo tiene una precisión top-1 en validación de solo el 1,46 %, lo que refleja la propia estructura del espacio de códigos; no debe interpretarse como un indicador de calidad de audio, pero advierte de la necesidad de un decodificador robusto (el DiT) aguas abajo.
- El modelo solo produce tokens semánticos: no genera forma de onda directa ni es autosuficiente en inferencia sin el tokenizador y el DiT.
- No se documentan sesgos específicos ni mediciones de toxicidad o sesgo cultural. Al entrenarse sobre 151.624 canciones multilingües sin filtros descritos en la ficha, la representación de géneros e idiomas puede estar desequilibrada (notablemente bajo AES en jpop_nl: 0,19/5).
- Riesgo de alucinación: se asume el propio de un modelo autorregresivo, sin evaluación de fidelidad semántica frente a la caption publicada.
- Restricción de licencia: la licencia Apache-2.0 permite uso comercial, pero la etiqueta research-preview advierte de que el modelo no se ha validado para producción.
- Advertencia de seguridad: los derechos de autor sobre las letras y composiciones introducidas por el usuario no están cubiertos por el modelo; el usuario debe asegurarse de tener derechos sobre las letras y las referencias musicales introducidas.
- El modelo no trabaja con audio de entrada: no transcribe, no analiza ni corrige audio existente. Cualquier caso de uso de "cover" o reinterpretación requiere pasar por el pipeline de difusión, no por el LM aislado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B
- Modelo base: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
- Tokenizador semántico de 25 Hz: https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer
- Transformer de difusión XL-25Hz-DiT-FlowDPO: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO
- Demo interactiva: https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase
- Laboratorio de códec y reconstrucción: https://huggingface.co/spaces/laion/acestep-15-25hz-codec-lab
