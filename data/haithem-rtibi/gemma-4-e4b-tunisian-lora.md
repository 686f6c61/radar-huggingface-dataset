# haithem-rtibi/gemma-4-e4b-tunisian-lora

## Resumen

`gemma-4-e4b-tunisian-lora` es un adaptador LoRA de tipo QLoRA (4 bits) entrenado por el desarrollador independiente Haithem Rtibi sobre el modelo base `unsloth/gemma-4-e4b-it-unsloth-bnb-4bit` (una versión cuantizada a 4 bits de Gemma 4 E4B IT de Google). El adaptador está especializado en árabe tunecino (Derja), Arabizi tunecino (árabe escrito en caracteres latinos con dígitos como 3, 7, 9) y code-switching técnico entre tunecino, francés e inglés, preservando el modo de razonamiento nativo del modelo base (etiquetas think).

El problema que aborda es concreto: los LLM genéricos, incluido Gemma 4, tienden a producir Arabizi corrupto, derivar hacia el dariya marroquí o alucinar referencias culturales cuando se les pide responder en tunecino. Este adaptador corrige ese comportamiento sin reentrenar miles de millones de pesos, empleando un adaptador de 84,9 MB y 21,2 millones de parámetros entrenables que cabe en una GPU gratuita de Google Colab (Tesla T4, 11,1 GB de VRAM, aproximadamente 20 tok/s).

Se trata de un experimento de I+D personal, no de un producto comercial, publicado con código, notebook de Colab, interfaz Gradio y registros de evaluación abiertos. Su relevancia radica en demostrar que el ajuste fino eficiente (QLoRA con r=8) puede resolver problemas de dialecto y code-switching en un modelo de tamaño moderado con recursos mínimos, y en servir como referencia reproducible para la comunidad de IA tunecina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits) sobre transformer Gemma 4 E4B IT |
| Parametros totales | 21,2 M parámetros entrenables en el adaptador (tamaño del adaptador: 84,9 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors; se menciona ejecución en float32 en T4 |
| Idiomas soportados | aeb (árabe tunecino), ar (árabe estándar), en (inglés), fr (francés) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors (adaptador PEFT), base en bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con QLoRA de 4 bits sobre el modelo base cuantizado, usando el stack Unsloth + TRL + PEFT 0.18.1. La configuración LoRA emplea r=8, lora_alpha=8 (escalado 1.0), lora_dropout=0.0 y módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizó el 4 de mayo de 2026. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal es la preservación del modo de razonamiento híbrido nativo de Gemma 4 (etiquetas think) tras el ajuste fino, de modo que el modelo mantiene el razonamiento paso a paso en prompts matemáticos y lógicos en Arabizi tunecino. El adaptador corrige la deriva dialectal hacia el dariya marroquí y la corrupción de tokens en Arabizi sin degradar significativamente el rendimiento: la sobrecarga de LoRA medida en T4 es de aproximadamente un 6,5 % en throughput.

## Capacidades

- Generación de texto conversacional en árabe tunecino (Derja) y Arabizi tunecino con cadencia natural (por ejemplo, خويا, لاباس, شنية, نجم, برشة, توة).
- Comprensión y generación de Arabizi limpio sin corrupción de tokens (por ejemplo, 3aslema, kifech najem n7assen el anglais mta3i fisaa?).
- Code-switching tunecino-francés-inglés para vocabulario técnico.
- Modo de razonamiento híbrido (etiquetas think) preservado al 100 % en prompts de matemáticas y lógica en Arabizi.
- Razonamiento aritmético multi-paso en contexto tunecino (por ejemplo, desglose de presupuesto mensual en dinares).
- Anclaje cultural local: recomendación de lugares de Túnez (Kasbah, Museo Nacional de Túnez, avenida Habib Bourguiba) sin alucinaciones.
- Generación de tablas Markdown con contenido localizado en tunecino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, vía modo de razonamiento, sin datos específicos sobre uso agéntico.
- Capacidades multilingües: aeb, ar, en, fr.
- Capacidad especial: thinking mode nativo de Gemma 4.

## Casos de uso

- Atención al cliente en tunecino: el adaptador puede gestionar conversaciones en Derja y Arabizi sin derivar al dariya marroquí ni producir pseudo-Arabizi roto, lo que lo hace adecuado para chatbots de soporte dirigidos a usuarios tunecinos que escriben en caracteres latinos.
- Procesamiento de reseñas y redes sociales: interpretación de texto tunecino mixto (árabe, Arabizi, francés) en tareas de análisis de sentimiento o clasificación, aprovechando la comprensión limpia de Arabizi que el modelo base no ofrece.
- Asistente educativo localizado: explicaciones paso a paso en tunecino de conceptos de matemáticas o lógica, usando el modo de razonamiento preservado para desglosar problemas aritméticos en dinares o presupuestos domésticos.
- Traducción y adaptación de contenido técnico: conversión de documentación en inglés o francés a tunecino con code-switching natural para términos técnicos, útil para material de formación interna.
- Turismo y recomendación local: generación de guías y respuestas sobre lugares de Túnez (Kasbah, Museo Nacional de Túnez, avenida Habib Bourguiba) con anclaje cultural correcto, evitando alucinaciones geográficas.
- Prototipado rápido en entornos con recursos limitados: despliegue del adaptador sobre el base cuantizado en una Tesla T4 gratuita de Colab (11,1 GB de VRAM, aproximadamente 20 tok/s), adecuado para demos, pruebas de concepto e investigación académica.
- Investigación en dialectología y NLP de bajo recurso: base reproducible para estudiar el ajuste fino eficiente en dialectos árabes y el efecto del QLoRA r=8 sobre el comportamiento dialectal.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación cualitativa y de throughput realizada por el autor en una NVIDIA Tesla T4, comparando el modelo base con el adaptador sobre los mismos pesos de 4 bits (temperature=0.7, top_p=0.95, top_k=64, repetition_penalty=1.08, seed=42).

| Metrica | Base Gemma 4 E4B (4-bit) | gemma-4-e4b-tunisian-lora |
|---|---|---|
| GPU | NVIDIA Tesla T4 (15,64 GB) | NVIDIA Tesla T4 (15,64 GB) |
| VRAM asignada | ~11,0 GB | 11,10 GB |
| Throughput medio de generacion | 20,94 tok/s | 19,58 tok/s (~6,5 % de sobrecarga LoRA) |
| Thinking mode (1024 tok) | 21,50 tok/s | 20,22 tok/s |

| Dimension cualitativa | Base Gemma 4 E4B IT | gemma-4-e4b-tunisian-lora |
|---|---|---|
| Arabizi zero-shot (sin system prompt) | Pseudo-Arabizi corrupto (mteharriss, 5ayefou, Matnātch) | Comprensión limpia de 3aslema, kifech najem n7assen el anglais mta3i fisaa?, sin corrupción de tokens |
| Árabe tunecino zero-shot | Deriva a dariya marroquí (إذا بغيتي... الخدمة ديالك) | Deriva marroquí eliminada; Derja tunecina natural con prompt de persona |
| Anclaje local en Túnez | Alucina "Jardin d'Antibes" y etiqueta mal el Museo del Bardo | Recomienda correctamente Kasbah, Museo Nacional de Túnez y avenida Habib Bourguiba |
| Thinking mode (presupuesto de 1500 DT en Arabizi, 1024 tok) | Razonamiento correcto | Preservado al 100 %: resuelve 1220 + 250 = 1470 DT/mes y genera tabla Markdown en tunecino |

Calibración de temperatura observada: 0,4 produce fraseo rígido y repetitivo; 0,7 se recomienda por cadencia tunecina natural; 1,0 genera alucinación léxica e idiomática. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,1 GB con el base en 4 bits y el adaptador cargado (medido en Tesla T4).
- GPU recomendadas: NVIDIA Tesla T4 (validada), y según el autor, Ampere/Ada (L4, A100, RTX 30xx/40xx) mejoran VRAM y velocidad al soportar bfloat16 nativo.
- Cabe en GPU de consumo: sí, en RTX 30xx/40xx con suficiente VRAM (el autor indica que bfloat16 reduce VRAM frente a la T4); no se detalla el mínimo exacto en estas GPU.
- Nota de precisión: la T4 (Compute Capability 7.5) no soporta bfloat16 nativo, por lo que Unsloth ejecuta las activaciones en float32 manteniendo los pesos en 4 bits.
- Opciones de despliegue: transformers + PEFT (stack validado: Unsloth, TRL, PEFT 0.18.1); se publica interfaz Gradio y notebook de Colab; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 19,58 tok/s de media en T4 (20,22 tok/s en thinking mode de 1024 tokens); el base alcanza 20,94 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-e4b-tunisian-lora | 21,2 M entrenables (adaptador sobre Gemma 4 E4B) | no disponible | Dialecto tunecino y Arabizi vía QLoRA | Gemma | Hugging Face (0 descargas, 0 likes) |
| Base Gemma 4 E4B IT (unsloth, 4-bit) | no disponible | no disponible | Modelo generalista multilingüe | Gemma | Hugging Face |
| Alternativas de ajuste dialectal árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros adaptadores o modelos comparables de dialecto tunecino con datos verificables; la comparación directa más fiable es contra el modelo base, cuyos resultados cualitativos y de throughput se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo experimental y personal: el autor lo declara explícitamente no comercial y de curiosidad investigadora; no debe tratarse como producto listo para producción.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un modelo base generalista, puede heredar sesgos de Gemma 4.
- Riesgo de alucinación: persiste en temperature=1.0 (alucinación léxica e idiomática); se recomienda 0.7. El autor documenta alucinaciones del base en anclaje local que el adaptador corrige, pero no garantiza ausencia total.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; el ajuste se centra en tunecino, Arabizi y code-switching con francés e inglés, por lo que el rendimiento en otros dialectos árabes no está validado.
- Restricciones de licencia: licencia Gemma (license: other, license_name: gemma, enlace a los términos de Google); el uso comercial está sujeto a los términos de Gemma, que deben revisarse antes de cualquier despliegue productivo.
- Caveat de hardware: las mediciones se realizaron en Tesla T4 sin bfloat16 nativo; el rendimiento en otras GPU puede diferir y no se han publicado cifras para A100, H100 o RTX 4090.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; ecosistema de herramientas limitado a transformers/PEFT, sin soporte documentado para vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/haithem-rtibi/gemma-4-e4b-tunisian-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-e4b-it-unsloth-bnb-4bit
- Repositorio GitHub (código, suite de evaluación, UI Gradio): https://github.com/haithem-rtibi/gemma-4-e4b-tunisian-lora
- Notebook de Colab: https://colab.research.google.com/github/haithem-rtibi/gemma-4-e4b-tunisian-lora/blob/main/notebooks/gemma_4_e4b_tunisian_lora.ipynb
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
