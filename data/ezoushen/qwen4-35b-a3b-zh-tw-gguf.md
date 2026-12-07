# ezoushen/Qwen4-35B-A3B-zh-TW-GGUF

## Resumen

Qwen4-35B-A3B-zh-TW-GGUF es una adaptación al chino tradicional de Taiwán del modelo Qwen4-35B-A3B, desarrollada de forma independiente por el usuario ezoushen. Se distribuye como un único archivo GGUF de 35,2 GB que corresponde a la cuantización UD-Q4_K_M de Unsloth, sobre la que se han fusionado dos adaptadores LoRA: un adaptador zh-TW propio (denominado r3) aplicado sobre las diez capas de atención completa, y el Multilingual Fix LoRA de LPFchan aplicado sobre la capa de salida. El resto de tensores es idéntico byte a byte al archivo de Unsloth.

El problema que aborda es la contaminación por caracteres simplificados en las respuestas en chino tradicional. Según la model card, sin prompt de sistema el modelo reduce del 62,4 % al 4,5 % las respuestas zh-TW que contienen algún carácter simplificado (380 prompts reservados, sin modo thinking), y baja de 238,6 a 1,22 los caracteres simplificados por cada 10.000 caracteres CJK. Con el modo thinking activado, la proporción pasa del 79,2 % al 10,7 %.

El modelo base es un Qwen4-35B-A3B de arquitectura MoE, con 56.376.690.560 parámetros totales según los safetensors del repositorio base, aunque la nomenclatura comercial indica 35B. La licencia es CC-BY-SA-4.0, lo que impone obligaciones de atribución y compartir igual. Es relevante para equipos que necesitan generar texto en chino tradicional de Taiwán de forma consistente sin depender de prompts de sistema correctivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (única cuantización publicada); referencia Q8_0 usada para medir fidelidad |
| Idiomas soportados | zh (chino tradicional de Taiwán y simplificado), en; otros idiomas no testeados en esta combinación |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-zh-TW-UD-Q4_K_M.gguf`, 35,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que combina capas de atención completa con capas de atención lineal; el adaptador r3 se aplica específicamente sobre las diez capas de atención completa. El archivo distribuido parte de la cuantización UD-Q4_K_M de Unsloth y fusiona dos LoRA: r3, entrenado para esta release, y el Multilingual Fix LoRA de LPFchan sobre la capa de salida. Todos los demás tensores permanecen idénticos al archivo original de Unsloth.

Los datos de entrenamiento citados en la model card incluyen yentinglin/twllm-data, twinkle-ai/tw-reasoning-instruct-50k, erhwenkuo/dolly-15k-chinese-zhtw, twinkle-ai/tw-function-call-reasoning-10k, HuggingFaceH4/ultrachat_200k y openai/gsm8k. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. La model card indica que las puntuaciones de benchmark no disminuyeron tras la fusión de los adaptadores y documenta la fidelidad de la cuantización frente a Q8_0: divergencia KL global de 0,0229 y acuerdo en el token superior del 95,4 %, medidos sobre seis dominios reservados (chat zh-TW, thinking zh-TW, chino simplificado, inglés, tool calls y código Python).

## Capacidades

- Generación de texto conversacional en chino tradicional de Taiwán y en inglés, con reducción drástica de caracteres simplificados respecto al modelo base.
- Modo thinking (razonamiento extendido) con niveles de esfuerzo configurables; la model card reporta métricas separadas para thinking activado y desactivado.
- Tool calling / function calling: la suite de 50 prompts zh-TW reporta 46 llamadas válidas frente a 47 del modelo original.
- Razonamiento matemático y de propósito general, con datos de entrenamiento que incluyen GSM8K y tw-reasoning-instruct-50k.
- Capacidades multilingües limitadas en esta combinación: solo se probaron zh-TW, chino simplificado e inglés; el adaptador de LPFchan apunta a más de 60 idiomas según su propia model card.
- Generación de código (Python) evaluada como dominio en la medición de fidelidad de cuantización.
- Solo texto: el archivo no incluye proyector de visión.

## Casos de uso

- Atención al cliente en Taiwán: el modelo mantiene respuestas en chino tradicional sin necesidad de prompt de sistema correctivo, lo que simplifica el despliegue en chats multi-turno y reduce la tasa de caracteres simplificados filtrados al usuario final.
- Generación de documentación y contenido editorial en zh-TW: adecuado para redactar manuales, artículos y material de marketing dirigidos a audiencia taiwanesa, donde la mezcla de grafías simplificadas resulta inaceptable.
- Asistentes con tool calling en producción: la tasa de llamadas válidas (46/50) permite integrarlo en pipelines que invocan APIs o funciones, con la cautela de validar los argumentos generados.
- Razonamiento multi-paso con modo thinking: útil en tareas de análisis o resolución de problemas donde se requiere traza de razonamiento, con la advertencia de que en thinking la tasa de contaminación simplificada sube al 10,7 %.
- Generación de código asistida: el dominio Python se incluyó en la evaluación de fidelidad de cuantización, por lo que es viable como asistente de programación en entornos llama.cpp.
- Despliegue local en hardware de gama alta: al ser un único GGUF de 35,2 GB, puede ejecutarse con llama.cpp o Splash en estaciones de trabajo con suficiente memoria unificada o VRAM, sin infraestructura de servidor dedicada.
- Investigación sobre adaptación dialectal: sirve como caso de estudio de fusión de LoRA sobre cuantizaciones existentes para corregir sesgos de grafía o variante lingüística.

## Benchmarks y rendimiento

Resultados de la model card, medidos con Splash 1.7.7, draft DFlash2, caché KV INT8 y `--verify-rows auto` sobre Apple M5 Max, sin prompt de sistema. Muestreo: T = 0,7, top-p 0,8, top-k 20 sin thinking; T = 1,0, top-p 0,95 con thinking (esfuerzo bajo); greedy para los benchmarks.

| Métrica | Stock (Unsloth UD-Q4_K_M) | Este modelo |
|---|---:|---:|
| Respuestas zh-TW con carácter simplificado (sin thinking, 380 prompts) | 62,4 % | 4,5 % |
| Igual, con thinking (unos 150 respuestas) | 79,2 % | 10,7 % |
| Caracteres simplificados por 10.000 caracteres CJK | 238,6 | 1,22 |
| Respuestas con término de China continental | 15,8 % | 13,4 % |
| Prompts nativos en simplificado respondidos en simplificado | 100 % | 99,0 % |
| Prompts de Taiwán convertidos a simplificado, respondidos en simplificado | 99,0 % | 82,7 % |
| Respuestas en inglés sin CJK | 100 % | 100 % |
| TMMLU+ (670) | 488 | 497 |
| GPQA Diamond (198) | 93 | 98 |
| BBH subset (200) | 112 | 115 |
| MMLU-Pro (70) | 52 | 58 |
| Tool calls zh-TW válidas (50) | 47 | 46 |

La model card señala que ninguna puntuación de benchmark disminuyó y que las pequeñas ganancias y la diferencia de una llamada de herramienta están dentro de la variación entre ejecuciones (el modelo original obtuvo 44 y 47 en dos ejecuciones de la suite de 50 prompts). Fidelidad de cuantización frente a Q8_0: KL global de 0,0229 y acuerdo en el token superior del 95,4 % sobre seis dominios reservados.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 35,2 GB; se necesita al menos esa cantidad de memoria más overhead para el contexto y la caché KV. Con caché KV INT8 y contexto moderado, un presupuesto de 40-48 GB es realista.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 48 GB o más. No se han publicado mediciones de latencia o throughput por GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) sin offloading parcial a RAM; en ese caso el rendimiento cae de forma notable. En Apple Silicon con memoria unificada de 64 GB o más es viable (la model card usa un M5 Max).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Splash (usado en las mediciones del autor), y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles de forma agregada; la model card solo documenta la configuración de medición (Splash, draft DFlash2, caché KV INT8) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-zh-TW-GGUF (este) | 56,38 B totales (MoE) | no disponible | cc-by-sa-4.0 | Cuantización UD-Q4_K_M con LoRA zh-TW fusionados; 4,5 % de respuestas zh-TW con simplificado |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales (MoE) | no disponible | según model card del base (no disponible en esta ficha) | Modelo original; 62,4 % de respuestas zh-TW con simplificado |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 B totales (MoE) | no disponible | según model card de Unsloth (no disponible en esta ficha) | Cuantización de referencia sin adaptadores; base byte a byte de este archivo |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA | no aplica | no disponible en esta ficha | Adaptador multilingüe sobre la capa de salida; por sí solo deja 18,7 % de respuestas zh-TW con simplificado |

## Limitaciones y advertencias

- No está libre de fugas: el 4,5 % de las respuestas zh-TW sigue conteniendo algún carácter simplificado sin thinking, y el 10,7 % con thinking activado.
- Los prompts escritos en simplificado pero con terminología de Taiwán (国立大学, 台北) reciben respuesta en tradicional con más frecuencia: el 82,7 % permanece en simplificado frente al 99,0 % del modelo original. En prompts nativos en simplificado la retención es del 99,0 % frente al 100 %.
- El vocabulario de China continental apenas baja: del 15,8 % al 13,4 % de respuestas con términos como 用戶, 性價比 o 反饋.
- Idiomas no testeados: solo se validaron zh-TW, chino simplificado e inglés en esta combinación; el adaptador de LPFchan apunta a más de 60 idiomas pero sus resultados están en su propia model card.
- Una sola cuantización y solo texto: únicamente se probó el archivo UD-Q4_K_M y no se incluye proyector de visión.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Es una release independiente, no afiliada ni respaldada por el equipo de Qwen, Unsloth, LPFchan ni los autores de los datasets.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible; conviene evaluar en el dominio concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Multilingual Fix LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Paper referenciado (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
