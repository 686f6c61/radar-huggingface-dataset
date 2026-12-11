# LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA es un adaptador LoRA de rango 37 desarrollado por el usuario LPFchan que corrige el problema de filtración multilingüe del modelo base Qwen4-35B-A3B. Concretamente, elimina la aparición de caracteres chinos simplificados no deseados, mezclas de alfabetos y palabras en inglés que se colaban en las respuestas generadas en más de 60 idiomas de Asia, Europa y Oriente Medio. El adaptador no requiere entrenamiento: modifica únicamente la capa de salida final del modelo (`output.weight`) mediante regresión Ridge sobre las activaciones internas del propio modelo.

El adaptador es extremadamente compacto (17,67 MiB, rango 37) y se distribuye tanto en formato PEFT (bf16) para transformers y vLLM como en formato GGUF (f16) para llama.cpp. Se aplica como un parche sobre el modelo base Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que resuelve un problema práctico de producción: los modelos multilingües grandes tienden a filtrar tokens de otros idiomas (especialmente chino simplificado en el caso de Qwen) cuando generan en idiomas de menor representación. Este LoRA ofrece una corrección quirúrgica sin degradar el rendimiento en inglés, código, chino simplificado intencional o los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | 9.263.616 (adaptador); modelo base: 35B (no confirmado en la informacion) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF), bf16 (PEFT) |
| Idiomas soportados | 60+ idiomas (36 detectores + 1 rango latin compartido): coreano, japones, chino tradicional, cantonés, vietnamita, tailandés, indonesio, malayo, tagalo, javanés, sundanés, cebuano, birmano, jemer, lao, hindi, nepalí, maratí, bengalí, asamés, tamil, telugu, malabar, kannada, guyaratí, panyabí, oriya, cingalés, urdu, persa, mongol, kazajo, kirguís, tayiko, uzbeko, tibetano, georgiano, armenio, alemán, francés, español, portugués, italiano, neerlandés, polaco, checo, eslovaco, rumano, húngaro, turco, sueco, danés, noruego, finés, ruso, ucraniano, búlgaro, serbio, bielorruso, griego, árabe, hebreo, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, bf16) y GGUF (f16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que, de forma atípica, solo modifica la capa de salida final (`output.weight`) del modelo base. No se entrenó con descenso de gradiente ni con datos de fine-tuning: los vectores de cada detector de idioma se resuelven directamente en un solo paso mediante regresión Ridge sobre las activaciones ocultas del propio modelo base. Cada detector aplica máscaras de tokens por idioma que reducen la probabilidad de scripts extranjeros y palabras en inglés no deseadas justo antes del muestreo. Los parámetros alpha y rank son ambos 37, con escala efectiva 1.0, de modo que las versiones PEFT y GGUF son matemáticamente idénticas.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, aunque los detalles concretos de su entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación principal del adaptador es el uso de regresión Ridge sobre activaciones internas para construir detectores de idioma sin entrenamiento, junto con máscaras de tokens que preservan vocabulario nativo válido (por ejemplo, caracteres tradicionales aislados como `晒`, `庄`, `么` o `肴` se mantienen intactos, mientras que solo se atenúan los compuestos simplificados).

## Capacidades

- Corrección de filtración multilingüe: elimina caracteres chinos simplificados no deseados, mezclas de alfabetos y palabras en inglés que se cuelan en respuestas en 60+ idiomas.
- Preservación de inglés y código: el rendimiento en inglés y en generación de código se mantiene intacto.
- Chino simplificado intencional: se conserva cuando el usuario lo solicita explícitamente.
- Préstamos lingüísticos y términos técnicos en inglés: se mantienen cuando son intencionales.
- Capacidades del modelo base: al ser un adaptador, hereda todas las capacidades de Qwen4-35B-A3B, incluyendo pipeline image-text-to-text (visión), razonamiento, matemáticas y generación de texto.
- Soporte de tool calling y agentes: heredado del modelo base (no detallado en la información del adaptador).
- Modo thinking: no disponible en la información proporcionada.
- Idiomas: cobertura de 60+ idiomas con detectores dedicados para asiáticos, indic, europeos latinos, cirílicos, griego, árabe y hebreo.

## Casos de uso

- Atención al cliente multilingüe: el adaptador permite desplegar Qwen4-35B-A3B en centros de contacto que atienden en coreano, japonés, tailandés, vietnamita o hindi sin que aparezcan caracteres chinos o palabras en inglés no deseadas en las respuestas, lo que mejora la confianza del usuario final.
- Generación de contenido localizado: para medios o plataformas que publican en múltiples idiomas asiáticos y europeos, el LoRA garantiza que los textos generados en tailandés, birmano, tamil o georgiano no contengan contaminación de otros scripts, reduciendo la necesidad de revisión manual.
- Traducción automática de calidad: al eliminar las mezclas de alfabetos y las filtraciones de inglés, el modelo produce traducciones más limpias en idiomas de bajos recursos como cebuano, javanés, sundanés, tibetano o armenio.
- Sistemas de documentación técnica multilingüe: empresas que generan manuales o documentación en 20+ idiomas pueden usar el adaptador para asegurar que las secciones en ruso, ucraniano, griego o árabe no contengan caracteres cirílicos arcaicos ni palabras en inglés accidentales.
- Chatbots educativos en idiomas indic: el adaptador protege el devanagari, bengalí, tamil, telugu, malabar, kannada, guyaratí, panyabí, oriya y cingalés, lo que lo hace adecuado para plataformas de aprendizaje en India y Sri Lanka.
- Procesamiento de documentos con visión: dado que el pipeline es image-text-to-text, se puede usar para extraer y generar texto en idiomas asiáticos a partir de imágenes (facturas, formularios, carteles) sin que la salida se contamine con chino simplificado.
- Despliegue en producción con llama.cpp: al incluir una versión GGUF de 17,67 MiB, se puede aplicar como `--lora` sobre cualquier cuantización GGUF del modelo base, lo que facilita su integración en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | sin degradación (segun model card) | El adaptador preserva la capacidad del modelo base |
| GSM8K | sin degradación (segun model card) | El adaptador preserva la capacidad del modelo base |
| MMLU-Pro | sin degradación (segun model card) | El adaptador preserva la capacidad del modelo base |
| Filtración de inglés en alemán | 30,2% → 11,9% de respuestas (2,82 → 0,64 por 1k palabras) | Medido en v3.0 |
| Filtración de inglés en otras lenguas latinas europeas | 26,7% → 0/14 respuestas | Medido en v3.0 |
| Palabras en inglés en cirílico (ruso, ucraniano, búlgaro, kazajo, griego) | 69 → 4 palabras (-94%) | Medido en v3.1 |
| Mezclas de scripts en cirílico | 6 → 1 | Medido en v3.1 |
| Perplejidad en alemán | -0,84% (mejora) | Medido en v3.0 |
| Tokens simplificados filtrados en chino tradicional | 1.099 tokens atenuados a -4,8125 | Medido en v3.2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) con números concretos en la información disponible; la model card solo indica que no hay degradación.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B. Para el adaptador en sí, el uso es despreciable (17,67 MiB). Para el modelo base en bf16 se estiman ~70 GB; en cuantización GGUF Q4, ~20-22 GB.
- GPU recomendadas: A100 80GB o H100 para bf16; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones GGUF Q4/Q5.
- Cabe en consumer GPU: sí, en RTX 4090/3090 con cuantización GGUF Q4 o inferior; en RTX 4080/4070 Ti (16 GB) solo con cuantizaciones más agresivas (Q3/Q2) y posible descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF con `--lora`), transformers + PEFT (bf16), vLLM (adaptador PEFT).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y la cuantización del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | 9,26M (adaptador) + 35B (base) | no disponible | Apache 2.0 | safetensors, GGUF | Corrige filtración multilingüe sin entrenamiento |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin corrección de filtración |
| Otros adaptadores multilingües de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas comparables |

No se dispone de información sobre otros adaptadores LoRA que resuelvan específicamente el mismo problema de filtración multilingüe en Qwen4-35B-A3B.

## Limitaciones y advertencias

- El adaptador solo corrige la capa de salida; no modifica el comportamiento interno del modelo, por lo que la filtración podría persistir en representaciones internas que afecten a tareas de razonamiento complejo.
- La atenuación de tokens es heurística: aunque se preservan vocabularios nativos válidos, podrían atenuarse erróneamente algunos términos legítimos en casos límite (por ejemplo, compuestos simplificados usados intencionalmente en contexto tradicional).
- Riesgo de alucinación: heredado del modelo base; el adaptador no lo mitiga.
- Sesgos conocidos: heredados del modelo base Qwen4-35B-A3B; no se documentan sesgos específicos del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las restricciones del modelo base (consultar la licencia de Qwen4-35B-A3B).
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar Qwen4-35B-A3B.
- Cobertura de idiomas: aunque cubre 60+ idiomas, no se garantiza corrección en idiomas no listados o en variantes dialectales no contempladas.
- El adaptador fue creado en diciembre de 2026 y ha tenido varias revisiones (v3.0, v3.1, v3.2); versiones anteriores pueden tener fugas corregidas en la última.
- No se han publicado métricas de latencia ni throughput específicas para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Writeup y demo interactiva: https://lost.plus/qwen4-lora?lang=en
- Writeup en coreano: https://lost.plus/qwen4-lora
- Discusión sobre la corrección Big5/HKSCS (v3.2): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/7
- Discusión sobre la corrección cirílica (v3.1): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
