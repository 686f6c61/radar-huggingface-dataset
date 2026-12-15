# atorsvn/Sophia-Supra2.5-65M-NPC

## Resumen

Sophia-Supra2.5-65M-NPC (también denominado Sophia Supra 8 en la model card) es un modelo de lenguaje conversacional de 67 millones de parámetros desarrollado por el usuario atorsvn, obtenido mediante ajuste fino completo (SFT y posteriormente DPO) a partir del modelo base SupraLabs/Supra2.5-Pro-Instruct, que a su vez deriva de la familia Qwen3. Está diseñado específicamente como "NPC" conversacional offline: un personaje digital capaz de mantener diálogos breves y coherentes ejecutándose íntegramente en local, incluso dentro del navegador mediante WebAssembly.

El modelo emplea una arquitectura transformer de 12 capas con dimensión oculta de 640 y un vocabulario de 16.384 tokens. Su relevancia radica en su tamaño reducido (67M parámetros), que permite distribuirlo en formatos GGUF de entre 51 MB (Q4_K_M) y 128 MB (F16), o como binario WASM de 79 MiB, facilitando despliegues offline sin GPU y con latencia baja en entornos de escritorio o web.

La ficha se basa únicamente en los metadatos del Hub y la model card pública; no se han publicado resultados de benchmarks ni detalles exhaustivos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3), 12 capas, dimension 640, vocabulario 16.384 |
| Parametros totales | 67.028.096 (aprox. 67M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M, Q6_K (con algunos tensores en Q8_0), F16, y binario WASM Q6_K ASML v3 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M, Q6_K, F16), ASMBIN (WASM) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa derivada de Qwen3, con 12 capas, dimensión de modelo 640 y vocabulario de 16.384 tokens. El entrenamiento consistió en un ajuste fino de todos los parámetros en dos fases: primero SFT (supervised fine-tuning) y después DPO (direct preference optimization), partiendo de SupraLabs/Supra2.5-Pro-Instruct. El formato de conversación utilizado es ChatML, con etiquetas de sistema, usuario y asistente, y tokens EOS `<|endoftext|>` (id 0) y `<|im_end|>` (id 2).

Una innovación destacable es la inclusión de un binario WASM Q6_K ASML v3 de 79 MiB en el que la dimensión 640 se ajusta a 768 mediante compensación RMSNorm, pensado para ejecutarse en el navegador con el runtime llm.asm de SupraLabs. El modelo está optimizado para mantener un intercambio previo de historial en la conversación, lo que sugiere un contexto efectivo corto orientado a diálogos NPC. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves y habladas.
- Mantenimiento de diálogos multi-turno con un intercambio previo de historial (formato ChatML).
- Ajuste mediante DPO para preferencias conversacionales, orientado a un estilo de personaje NPC.
- Ejecución 100% local y offline, incluyendo despliegue en navegador mediante WebAssembly.
- Compatible con endpoints y con formatos GGUF para inferencia en CPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento matemático avanzado.

## Casos de uso

- NPC de videojuegos offline: el modelo puede gestionar diálogos breves con jugadores sin conexión a internet, gracias a su tamaño de 67M parámetros y a las variantes GGUF/WASM que se ejecutan en CPU o en el navegador.
- Personaje digital en aplicaciones web: mediante el binario WASM Q6_K de 79 MiB, puede integrarse en una página web para ofrecer conversación local sin enviar datos a servidores externos.
- Asistentes embebidos en dispositivos de recursos limitados: las cuantizaciones Q4_K_M (51 MB) y Q6_K (69 MB) permiten desplegarlo en Raspberry Pi, móviles o sistemas embebidos con RAM reducida.
- Prototipado rápido de chatbots: al ser un modelo pequeño con licencia Apache 2.0, es adecuado para iterar sobre personalidades y flujos conversacionales antes de escalar a modelos mayores.
- Demos educativas de IA local: sirve para ilustrar inferencia LLM en navegador con WebAssembly y para enseñar el pipeline SFT+DPO en modelos de menos de 100M de parámetros.
- Componente de diálogo en aplicaciones de entretenimiento: puede combinarse con TTS (por ejemplo, SupraTTS mencionado en la model card) para crear avatares hablantes locales con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 134 MB solo para pesos (67M × 2 bytes), más overhead de activaciones; cabe en cualquier GPU moderna e incluso en CPU.
- VRAM estimada en GGUF Q4_K_M: alrededor de 51 MB de pesos, ejecutable en CPU sin GPU.
- VRAM estimada en GGUF Q6_K: alrededor de 69 MB de pesos; algunos tensores en Q8_0 por la dimensión 640.
- VRAM estimada en F16: alrededor de 128 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: llama.cpp (formatos GGUF), runtime llm.asm (WASM en navegador), y potencialmente Ollama si se importa el GGUF. No se menciona soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sophia-Supra2.5-65M-NPC | 67M | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF, WASM) | Fine-tune SFT+DPO de Supra2.5-Pro-Instruct, orientado a NPC offline |
| SupraLabs/Supra2.5-Pro-Instruct | No disponible | No disponible | No disponible | Hugging Face (modelo base) | Modelo base del que deriva; familia Qwen3 |
| Qwen3 (variantes pequeñas) | No disponible en esta ficha | No disponible | No disponible | Hugging Face | Familia de origen arquitectónico; no se dispone de datos concretos para comparar |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (modelos conversacionales de menos de 100M de parámetros); los datos de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a modelos de 67M de parámetros, con conocimiento factual limitado.
- Contexto efectivo presumiblemente corto (la model card recomienda un intercambio previo de historial); la longitud máxima de contexto no está documentada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Supra2.5-Pro-Instruct.
- El modelo está orientado a respuestas breves y habladas; no es adecuado para tareas de razonamiento complejo, código o matemáticas.
- La cuantización Q6_K presenta algunos tensores en Q8_0 por la dimensión 640, lo que puede afectar ligeramente la precisión respecto a F16.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atorsvn/Sophia-Supra2.5-65M-NPC
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/atorsvn/sophia-offline-super8
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Pro-Instruct
