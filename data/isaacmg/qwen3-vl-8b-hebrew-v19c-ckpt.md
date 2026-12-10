# isaacmg/qwen3-vl-8b-hebrew-v19c-ckpt

## Resumen

Qwen3-VL-8B Hebrew v19c es un adaptador QLoRA sobre el modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario isaacmg en el marco del proyecto Cairo Genizah AI. Su objetivo es la transcripción automática de manuscritos hebreos, arameos y judeoárabes, incluyendo reconocimiento de texto manuscrito (HTR) y OCR sobre documentos históricos de la Guenizá de El Cairo y páginas del Talmud. El modelo resuelve un problema concreto: los modelos generalistas como Qwen3-VL-8B apenas producen transcripciones sustantivas en este dominio (F1 de 0,01 sobre páginas del Princeton Geniza Project), mientras que este fine-tune alcanza tasas de error de caracteres competitivas frente a pipelines clásicos como Kraken.

Técnicamente es un adaptador LoRA de rango 16 y alfa 16 aplicado sobre el modelo de lenguaje y sobre todos los bloques de la torre de visión, con el módulo merger entrenado a peso completo en esta versión concreta. La versión v19c es una rama de ablación: entrena el merger (~160M parámetros) sin congelar, a diferencia de v19a (merger congelado) y v19b (merger con LoRA r16). El resultado fue negativo y el autor no la adoptó como modelo de referencia.

La relevancia de esta ficha es doble: por un lado documenta un caso real de fine-tuning multimodal especializado en un dominio de nicho con benchmarks propios; por otro, es un ejemplo instructivo de ablación fallida, ya que el autor concluye que dotar de capacidad al merger recoloca la inestabilidad en lugar de eliminarla, decisión que congeló el merger a partir de la versión v20. El modelo de referencia de la serie es v21b en el paso 1200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con adaptador QLoRA (LoRA r16/alfa16 en LM y bloques de visión; merger a peso completo en esta versión) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de tamaño reducido; merger ~160M entrenado a peso completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion de 4 bits); evaluacion mediante conversion a MLX de 8 bits; el adaptador se distribuye en safetensors |
| Idiomas soportados | hebreo (he), arameo (arc), judeoarabe (jrb) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto para generar respuestas conversacionales. Sobre él se aplica un adaptador QLoRA con rango 16 y alfa 16 en el modelo de lenguaje y en cada bloque de la torre de visión. La receta de entrenamiento usa batch 1 × 8, AdamW de 8 bits, learning rate 5e-5 con scheduler coseno, presupuesto de imagen de 6,5 a 7 megapíxeles y evaluación/guardado cada 100 pasos. El entrenamiento se ejecutó en GPUs A100 de Colab en dos sesiones (pasos 100 a 1200 y 1300 a 1800), sin llegar nunca al paso 2000, con warm start desde v18b paso 700.

La innovación de esta versión concreta es la ablación del merger: en lugar de congelarlo (v19a) o aplicarle LoRA r16 (v19b), se entrena a peso completo mediante `modules_to_save`. Los datos son idénticos a los de v19a: KTIV v1 (8.300 filas), hebreo sintético v3, Genizah clean v2 y Talmud finetune v2. Las mejores pérdidas de evaluación de la generación v19 fueron 0,544 en el paso 1200 y 0,531 en el paso 1800. La conclusión del autor es que el merger a peso completo curó las páginas que v19b rompía, pero cada checkpoint rompió un conjunto distinto de páginas, y las medianas solo igualaron a v19a; por ello el merger queda congelado desde v20.

## Capacidades

- Transcripción de texto manuscrito (HTR) y OCR sobre imágenes de manuscritos hebreos, arameos y judeoárabes.
- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Lectura de páginas del Talmud, incluidas maquetaciones a dos columnas.
- Procesamiento de fragmentos documentales de la Guenizá de El Cairo (documentos del Princeton Geniza Project).
- Localización de regiones de texto en la imagen (grounding) en modo zero-shot, con métricas de IoU y lectura de cajas.
- Capacidad multilingüe limitada a hebreo, arameo y judeoárabe; no se documentan otras lenguas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio adicionales: no disponible en la informacion proporcionada más allá de la entrada de imagen.

## Casos de uso

- Digitalización de fondos manuscritos: el modelo transcribe páginas de manuscritos literarios hebreos y arameos a partir de imágenes de 6,5 a 7 MP, sustituyendo o complementando pipelines de OCR clásicos como Kraken, con CER mediana de 0,225 en la benchmark religiosa frente a 0,30 de Kraken.
- Investigación sobre la Guenizá de El Cairo: permite transcribir fragmentos documentales del Princeton Geniza Project, con CER de 0,189 y F1 de 0,870 en la benchmark PGP, muy por encima del Qwen3-VL-8B base, que solo produce transcripción sustantiva en el 2 % de las páginas.
- Análisis de documentos talmúdicos: maneja páginas a dos columnas, un caso habitualmente problemático para OCR convencional, con CER de 0,355 en el paso 1800 y 0,537 en el paso 1200.
- Búsqueda y recuperación en corpus históricos: las transcripciones alimentan el buscador del proyecto en cairogenizah.ai, lo que permite consultar texto manuscrito previamente inaccesible.
- Extracción de regiones de interés: el grounding zero-shot localiza cajas de texto (39 de 72 en la evaluación) para segmentar páginas antes de un OCR fino o para anotación asistida.
- Investigación en humanidades digitales: sirve como base para estudios comparativos de variantes textuales y para entrenar modelos posteriores de la propia serie, ya que el código y los constructores de datos son públicos.
- Evaluación de técnicas de fine-tuning multimodal: la serie documenta ablaciones controladas (merger congelado, con LoRA, a peso completo) útiles como referencia metodológica para otros equipos.

## Benchmarks y rendimiento

Datos publicados por el autor para v19c y versiones comparables de la serie:

| Benchmark | v19c paso 1800 | v19c paso 1200 | Referencia |
|---|---|---|---|
| CER religioso (mediana) | 0,225 | 0,218 | Kraken: 0,30; v19a: 0,216; v21b: 0,165 |
| CER religioso a dos columnas | 0,355 | 0,537 | no disponible |
| F1 religioso | 0,811 | no disponible | no disponible |
| readOK religioso | 0,590 | no disponible | no disponible |
| CER PGP (mediana) | 0,189 | 0,190 | Kraken: 0,25; v19a: 0,196; v22a: 0,164 |
| F1 PGP | 0,870 | 0,867 | Qwen3-VL-8B base: 0,01 |
| Grounding zero-shot | localiza 39/72, IoU 0,32; CER de caja leída 0,77; IoU de línea con grounding 0,36 | no disponible | no disponible |

Las benchmarks se calculan sobre 140 páginas del Talmud KTIV reservadas (33 a dos columnas) y 131 fragmentos documentales del Princeton Geniza Project (82 en judeoárabe). El CER con asterisco es la mediana sobre salidas sustantivas; el autor advierte que los cambios de página entre versiones están dentro del ruido de decodificación y que la afirmación válida es la mediana.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B parámetros; en bfloat16 requiere aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y del procesador de imagen. Con cuantización de 8 bits (MLX, usada en la evaluación) baja a unos 8-9 GB; en 4 bits, a unos 5-6 GB.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, L40S o RTX 4090 para inferencia en bfloat16. Para cuantización de 4 u 8 bits, una RTX 3090 o 4080 puede ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización, siempre que se respete el presupuesto de imagen de 6,5 a 7 MP, que incrementa el coste de memoria del encoder visual.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM con soporte de adaptadores LoRA, TGI y conversión a MLX para Apple Silicon (usada por el autor). llama.cpp/Ollama no está documentado para esta combinación visión más adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada; la evaluación se hizo con una sola decodificación a temperatura 0,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER religioso | CER PGP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v19c (esta ficha) | 8B + LoRA | no disponible | 0,225 | 0,189 | apache-2.0 | adaptador en HF |
| v19a | 8B + LoRA | no disponible | 0,216 | 0,196 | apache-2.0 | adaptador en HF |
| v21b (referencia de la serie) | 8B + LoRA | no disponible | 0,165 | 0,177 | apache-2.0 | adaptador en HF |
| v22a | 8B + LoRA | no disponible | 0,186 | 0,164 | apache-2.0 | adaptador en HF |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | no aplica (F1 0,01 en PGP) | F1 0,01 | apache-2.0 | modelo completo en HF |
| Kraken (pipeline OCR clásico) | no aplica | no aplica | 0,30 | 0,25 | no disponible | software open source |

## Limitaciones y advertencias

- Versión no adoptada: el propio autor desaconseja su uso y remite a v21b paso 1200 como modelo de referencia. v19c solo tiene sentido como documentación de la ablación del merger.
- Inestabilidad entre checkpoints: el merger a peso completo curó las páginas que rompía v19b, pero cada checkpoint rompió un conjunto distinto de páginas; las diferencias por página están dentro del ruido de decodificación.
- Entrenamiento incompleto: no se alcanzó el paso 2000 previsto; el mejor checkpoint es el 1800.
- Dominio muy restringido: solo hebreo, arameo y judeoárabe manuscritos; no se debe esperar buen rendimiento en hebreo moderno impreso ni en otras lenguas.
- Riesgo de alucinación: en documentos históricos degradados el modelo puede generar texto plausible no presente en la imagen; el CER de caja leída en grounding (0,77) indica baja fiabilidad de la lectura localizada.
- Grounding limitado: localiza 39 de 72 regiones en zero-shot con IoU de 0,32, insuficiente para segmentación automática fiable sin revisión humana.
- Sesgos: no documentados por el autor; los datos provienen de colecciones institucionales concretas (Biblioteca Nacional de Israel, Princeton Geniza Project) y de renders sintéticos, lo que puede introducir sesgo hacia esos estilos caligráficos y de maquetación.
- Licencia: apache-2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero conviene verificar las condiciones de las fuentes de datos originales (KTIV, PGP) si se redistribuyen transcripciones.
- Uso en producción: requiere revisión humana por la tasa de error de caracteres y por la variabilidad entre checkpoints; no es un sustituto de un pipeline OCR validado sin control de calidad posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19c-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Versión v19a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19a-ckpt
- Versión v19b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19b-ckpt
- Versión v20a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt
- Versión v20b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20b-ckpt
- Versión v21: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21-ckpt
- Versión v21b (referencia): https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt
- Versión v22a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt
- Repositorio de código y harness de evaluación: https://github.com/AIStream-Peelout/historical-document-analysis
- Artículo con el análisis formal del proyecto: https://medium.com/deep-data-science/transcribing-the-cairo-genizah-with-multi-modal-ai-ad4cd9cbe980
- Buscador del corpus transcrito: https://cairogenizah.ai
- Dataset KTIV v1: https://huggingface.co/datasets/isaacmg/genizah_ktiv_v1
- Dataset hebreo sintético v3: https://huggingface.co/datasets/isaacmg/synthetic_hebrew_v3
- Dataset Genizah clean v2: https://huggingface.co/datasets/isaacmg/genizah_clean_v2
- Dataset Talmud finetune v2: https://huggingface.co/datasets/isaacmg/talmud_finetune_v2
