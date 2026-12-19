# ahrazzle/SiliQwen-1.0

## Resumen

SiliQwen 1.0 (`ahrazzle/SiliQwen-1.0`) es una versión cuantizada y ligeramente adaptada de Qwen2.5-1.5B, un modelo de generación de texto de propósito general desarrollado por Moissanite Labs / Foundation-0 a partir del modelo base de Alibaba Qwen. El modelo empaqueta los pesos a aproximadamente 5,4 bits por peso mediante una técnica propietaria denominada "lattice quantization" con codificación de corrección de errores Extended Hamming, rotación Block-Hadamard y protección MXFP8 en las capas de entrada y salida, reduciendo el checkpoint a 1,27 GiB.

La propuesta es práctica: permite ejecutar un modelo de 1,5B parámetros en una única GPU de consumo de 8 GiB (probado en una RTX 3080 Laptop con 4.988 MiB de memoria reservada en pico) o en CPU, usando `transformers` estándar con `from_pretrained` sin necesidad de compilar CUDA personalizado. La adaptación posterior se realizó mediante una estrategia de evolución sin retropropagación ("zero-backprop evolution strategy") que congela las capas inferiores y ajusta únicamente las válvulas de atención de las capas superiores, con 0 bytes de memoria de activación durante el entrenamiento.

Es relevante ahora porque demuestra que es posible comprimir agresivamente un modelo de 1,5B manteniendo (y en algunos casos mejorando) la perplejidad y el rendimiento en razonamiento respecto a un ancla cuantizada a 4,5 bpw, con un formato de pesos sin pérdida y sin overhead de inferencia. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con cuantización lattice A_16 Block-H4 |
| Parámetros totales | 1.543.714.304 (base); checkpoint de 1.359.683.413 B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Lattice A_16 Extended Hamming (5,2339 bpw en capas interiores), MXFP8 e4m3fn con escalas ue8m0 (8,25 bpw en L0 y L27); media combinada 5,4494 bpw |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B) |
| Formato de pesos | safetensors (formato propietario `siliquant-hf-v1`) |

## Arquitectura y entrenamiento

SiliQwen 1.0 parte de Qwen2.5-1.5B, un transformer decoder-only de 1,5B parámetros. Sobre esa base se aplican cuatro técnicas de cuantización y adaptación:

- **Cuantización lattice estratificada A_16 Block-H4 (L1..L26)**: empaqueta 182 capas lineales interiores en la lattice `[16, 11, 4]` Extended Hamming a 5,2339 bpw. Cada grupo de 16 valores se almacena como 11 bits de información más 5 bits de paridad, de modo que un bit corrupto puede detectarse y repararse al cargar. Antes del redondeo, cada bloque de pesos se rota mediante una transformada de Walsh-Hadamard de orden 4 (Block-H4) para distribuir los valores de forma uniforme. Se reportan 0 errores de síndrome en el 100% de los bloques empaquetados.
- **Grupo de gauge algebraico (G1..G4)**: aplica escalado exacto con normalización plegada e invariantes de permutación con signo en las fronteras de atención y MLP. Es algebraicamente exacto en FP32; G1/G2 se compensan con escala inversa y G3/G4 con redondeo de sesgo BF16 acotado bajo exportación Q6.5.
- **Protección de borde MXFP8 (L0 y L27)**: mantiene las 14 capas lineales de entrada y salida en MXFP8 (e4m3fn con escalas ue8m0) a 8,25 bpw para evitar el colapso por cuantización en los bordes.
- **Adaptación zero-backprop con prefijo hoisteado (FT_PIWL)**: congela las capas L0..L9 y reutiliza sus activaciones una vez por lote (0,0 de deriva, 1,5640x de aceleración del sufijo de rollout; 1,4915x en perfilado multi-rollout con 2P=16). Las válvulas de atención de las capas superiores se co-optimizan mediante una estrategia de evolución sin grafo de retropropagación (0 B de memoria de activación en entrenamiento, +0 B de sidecar en inferencia). El `lm_head` atado se deduplica para ahorrar 466.747.392 B.

La receta concreta es `hA16_QuadLPT_G1G4_MXFP8Cliff_L10_26_QO_Valves_FT_PIWL_16Step`, con semilla 1753. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset de adaptación.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B.
- Razonamiento y matemáticas básicas (evaluado en GSM8K y Countdown).
- Generación de código y tareas de instrucción general (capacidades heredadas del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Capacidades especiales: no se mencionan modos de pensamiento, visión ni audio.
- Ejecución en una sola GPU de consumo de 8 GiB o en CPU con `transformers` estándar, sin compilación CUDA personalizada.

## Casos de uso

- **Despliegue en portátiles y equipos de consumo**: el modelo cabe en una RTX 3080 Laptop con 4.988 MiB de memoria reservada en pico, lo que permite ejecutar un LLM de 1,5B en hardware portátil sin cuantización adicional ni kernels personalizados, usando `from_pretrained` de `transformers`.
- **Prototipado rápido de aplicaciones conversacionales**: al ser un modelo de 1,5B con licencia Apache 2.0 y formato safetensors estándar, se puede integrar en pipelines de generación de texto para asistentes conversacionales en inglés con requisitos de memoria reducidos.
- **Evaluación de técnicas de cuantización**: el modelo sirve como referencia reproducible (semilla 1753, receta documentada) para investigadores que quieran comparar lattice quantization con Extended Hamming frente a cuantizaciones estándar como GPTQ o AWQ en modelos de 1,5B.
- **Inferencia en CPU para entornos sin GPU**: al no requerir CUDA para la inferencia, puede desplegarse en servidores CPU para tareas de generación de texto de baja concurrencia o procesamiento por lotes.
- **Investigación en adaptación sin retropropagación**: el enfoque FT_PIWL con prefijo hoisteado y estrategia de evolución permite estudiar métodos de ajuste fino con 0 B de memoria de activación, útil en entornos con VRAM muy limitada para entrenamiento.
- **Benchmarking de razonamiento en modelos pequeños**: con resultados publicados en WikiText-2, GSM8K y Countdown, el modelo puede usarse como línea base en estudios comparativos de modelos de 1,5B cuantizados.
- **Generación de código en entornos con restricciones de memoria**: hereda las capacidades de código de Qwen2.5-1.5B, aunque el autor no documenta métricas específicas de código para esta versión.

## Benchmarks y rendimiento

| Benchmark | SiliQwen 1.0 | Ancla 4,5 bpw | Notas |
|---|---|---|---|
| WikiText-2 NLL | 2,63750 | 2,64225 | Mejor (menor NLL) |
| GSM8K NLL | 0,62318 | 0,64160 | Mejor; Pass@1 9,38% |
| Countdown NLL | 0,52415 | No disponible | No alcanzó el objetivo interno de 0,45 |
| Countdown Pass@1 | 5,47% | 7,03% | Peor que el ancla |

El autor indica que el modelo supera al ancla comprimida de 4,5 bpw en WikiText-2, GSM8K y Countdown NLL, pero el Pass@1 en Countdown cae a 5,47% frente al 7,03% del ancla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 4.988,0 MiB de memoria reservada en pico en una RTX 3080 Laptop, según el autor.
- **GPU recomendadas**: una única GPU de consumo de 8 GiB (probado en RTX 3080 Laptop); también funciona en CPU.
- **Cabe en GPU de consumo**: sí, en GPUs con al menos 8 GiB de VRAM.
- **Opciones de despliegue**: `transformers` estándar con `from_pretrained` (sin compilación CUDA personalizada). No se mencionan soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles. El autor reporta una aceleración de 1,5640x en el sufijo de rollout durante la adaptación (1,4915x con 2P=16), pero no cifras de inferencia en producción.
- **Overhead de inferencia**: +0 B de sidecar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen 1.0 | 1,5B (5,45 bpw) | No disponible | WikiText-2 NLL 2,63750; GSM8K Pass@1 9,38% | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,5B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Ancla 4,5 bpw | 1,5B (4,5 bpw) | No disponible | WikiText-2 NLL 2,64225; Countdown Pass@1 7,03% | No disponible | No disponible |

No se dispone de datos de benchmarks de Qwen2.5-1.5B original en la información proporcionada para comparar directamente. El ancla de 4,5 bpw es la referencia interna del autor, no un modelo público identificado.

## Limitaciones y advertencias

- **Idioma**: el modelo solo soporta inglés según los metadatos; no se garantiza rendimiento en castellano ni en otros idiomas.
- **Rendimiento en razonamiento**: el Pass@1 en Countdown (5,47%) es inferior al del ancla de 4,5 bpw (7,03%), y el autor reconoce que no alcanzó el objetivo interno de NLL de 0,45 en esa tarea.
- **Riesgo de alucinación**: al ser un modelo de 1,5B parámetros, el riesgo de alucinación es inherentemente alto en tareas de conocimiento factual; no se han publicado evaluaciones de fidelidad.
- **Contexto**: no se ha especificado la longitud de contexto en la información disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- **Licencia**: Apache 2.0 heredada de Qwen2.5-1.5B, permite uso comercial, pero el formato propietario `siliquant-hf-v1` y las técnicas de cuantización podrían tener restricciones adicionales no documentadas.
- **Formato propietario**: el checkpoint usa el formato `siliquant-hf-v1`, que requiere código personalizado (`custom_code` en los tags) para cargarse; no es compatible con herramientas estándar de cuantización como GGUF o GPTQ.
- **Sesgos**: no se han documentado sesgos específicos; al heredar el comportamiento de Qwen2.5-1.5B, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- **Producción**: el autor lo describe explícitamente como "no un sistema de razonamiento de frontera"; no está pensado para tareas de alta precisión sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-1.0
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- GitHub (Moissanite-Labs/siliqwen): https://github.com/Moissanite-Labs/siliqwen
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia Apache 2.0 de Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
