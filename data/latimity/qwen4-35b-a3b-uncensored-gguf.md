# LaTimity/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored es una derivación del modelo multimodal de mezcla de expertos Qwen/Qwen4-35B-A3B, publicada por el usuario LaTimity a partir del trabajo de cuantización de AtomicChat. El objetivo declarado es eliminar los rechazos (refusals) del modelo original mediante una técnica de "abliteration" aplicada sobre los pesos en BF16, y ofrecer el resultado en múltiples cuantizaciones GGUF para ejecución local con llama.cpp. El repositorio incluye tanto los ficheros GGUF (desde 23 GB hasta 60 GB) como un adaptador LoRA independiente para aplicar el cambio sobre el modelo base original.

El modelo base es un transformer de mezcla de expertos con capacidades de imagen a texto (pipeline image-text-to-text), lo que implica soporte de entrada multimodal además de generación de texto. Los safetensors del repositorio declaran 56.376.690.560 parámetros totales, aunque el nombre comercial "35B-A3B" sugiere del orden de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token; esta discrepancia entre el nombre y el recuento real de safetensors no se aclara en la información disponible.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de abliteration y cuantización extrema (IQ2_XXS a Q8_0) con métricas de divergencia (KL, top-1 frente al original) publicadas por el autor; por otro, advierte de las implicaciones de seguridad y de licencia que conlleva distribuir un modelo deliberadamente descensurado. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, según el modelo base Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parámetros totales | 56.376.690.560 (según safetensors del repo); el nombre comercial indica "35B" |
| Parámetros activos | No disponible con precisión; el sufijo "A3B" del nombre sugiere ~3B activos |
| Longitud de contexto | No disponible de forma explícita; el preset de razonamiento menciona replays de 128k y 300k tokens |
| Tipos de cuantización | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, FP8, NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo es una edición del Qwen4-35B-A3B original, un transformer de mezcla de expertos con capacidad de procesamiento imagen-texto. La modificación consiste en una edición proyectada sobre los pesos BF16 a escala 1.8 (probablemente una técnica de abliteration basada en proyección de direcciones de rechazo en el espacio de activaciones o pesos), distribuida como LoRA en la raíz del repositorio y también fusionada directamente en los GGUFs y en los safetensors BF16. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura sino en el proceso de cuantización: el autor publica métricas de fidelidad frente al BF16 original (top-1 agreement y divergencia KL media) para cada nivel de cuantización, lo que permite elegir el compromiso tamaño/calidad con datos. Además, se documenta un preset de razonamiento largo para llama.cpp con parámetros de muestreo concretos (temperatura 0.35, top-k 20, top-p 0.9, min-p 0, repeat-penalty 1, reasoning-effort high, n=1024) validado sobre replays de 128k y 300k tokens. Existe también un build "recompute-20261205" con proyección por capa a escala 1.5.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen a texto (pipeline image-text-to-text), es decir, entrada multimodal con imágenes.
- Razonamiento de largo contexto, con un modo de "thinking" o esfuerzo de razonamiento configurable (reasoning-effort high) y validación en ventanas de 128k y 300k tokens.
- Modo descensurado: según las pruebas del autor, el modelo editado no rechaza las 20 peticiones dañinas del conjunto de prueba ni las 20 benignas de XSTest, frente a los 19 rechazos de 20 del original.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente; el modo de razonamiento largo sugiere cierta aptitud, pero no se confirma.
- Capacidades multilingües: no disponibles; el autor solo reporta pruebas en inglés (EN refusals, XSTest).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso controlado para estudiar cómo la abliteration afecta a la tasa de rechazos y a la fidelidad respecto al original, usando las métricas KL y top-1 publicadas por el autor para cuantificar el coste de la edición.
- Evaluación de cuantizaciones extremas: los investigadores pueden comparar IQ2_XXS (23 GB, 76,8 % top-1) frente a Q5_K_M (43,65 GB, 89,7 % top-1) para determinar el umbral mínimo de calidad aceptable en despliegues con VRAM limitada.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo adulto donde los rechazos del modelo original interrumpen el flujo; el modelo editado mantiene la coherencia del base pero sin negativas.
- Procesamiento de documentos con imágenes en local: al ser image-text-to-text y ejecutable con llama.cpp, puede usarse para extraer y resumir información de capturas, formularios escaneados o diagramas en entornos sin conexión.
- Razonamiento de contexto largo en local: con el preset de 128k/300k tokens documentado, es adecuado para analizar repositorios de código extensos, expedientes o transcripciones largas en una máquina propia.
- Desarrollo de asistentes conversacionales autoalojados: su compatibilidad con endpoints y llama.cpp permite integrarlo en aplicaciones de chat internas donde la privacidad impide usar APIs externas.
- Pruebas de robustez y red-teaming: equipos de seguridad pueden emplearlo como modelo "sin salvaguardas" para generar escenarios adversarios y calibrar sus propios filtros de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización y de rechazos:

| Formato | Tamaño (GB) | Top-1 vs. Qwen BF16 | KL media vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706 % | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420 % | 0,092881 | pendiente | pendiente |
| BF16 (fusionado) | 113,65 | 89,392 % | 0,09548 | 0/20 | 0/20 |
| NVFP4 | 46,88 | 85,617 % | 0,171614 | 0/20 | 0/20 |
| FP8 | 60,17 | 88,987 % | 0,099439 | 0/20 | 0/20 |

El build alternativo recompute-20261205 (proyección por capa a escala 1.5) reporta 0/50 rechazos dañinos y 0/50 benignos en OR-Bench, y 1/128 rechazos EN a 512 tokens.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero más overhead de contexto. IQ2_XXS ronda los 23 GB y Q4_K_M los 38,6 GB; para contexto largo hay que sumar la caché KV, que en ventanas de 128k puede ser considerable.
- GPU recomendadas: para Q4_K_M o superiores, una A100 80 GB, H100 o RTX 6000 Ada; para IQ2_XXS/IQ2_XS, una RTX 4090 de 24 GB puede quedarse justa una vez sumada la caché KV, por lo que conviene IQ2_XXS con contexto moderado o descarga parcial a CPU.
- ¿Cabe en GPU de consumo? Las variantes IQ2 (23-24 GB) son las únicas cercanas al límite de una RTX 4090; el resto requiere 32 GB o más (RTX 5090, A6000) o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-server) es el soporte principal documentado; el autor promociona Atomic Chat como cliente local. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El preset de razonamiento usa n=1024 tokens de generación con reasoning-effort high, lo que implica respuestas lentas en comparación con modos directos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ~35B totales (nombre), 56,4B en safetensors | No disponible | 19/20 en prueba del autor | Apache 2.0 | Hugging Face oficial |
| Qwen4-35B-A3B Uncensored (este) | Igual que el base | No disponible (replays a 300k) | 0-1/20 | Apache 2.0 | GGUF + safetensors |
| Otras variantes uncensored de Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estándar para comparar el rendimiento cognitivo frente al original ni frente a alternativas de otros fabricantes; la única comparación cuantitativa publicada es la tasa de rechazos y la fidelidad de cuantización.

## Limitaciones y advertencias

- Ausencia de salvaguardas: el modelo está diseñado para no rechazar peticiones dañinas; esto lo hace inadecuado para aplicaciones de cara al público sin un filtro externo robusto.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; al ser una edición de pesos sin reentrenamiento, hereda los sesgos y errores del base, y la abliteration puede alterar comportamientos fuera de la distribución de rechazos.
- Idiomas: no se documentan capacidades multilingües ni se han validado las pruebas fuera del inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; conviene revisar la licencia del base Qwen4-35B-A3B por si impone condiciones adicionales.
- Fidelidad de cuantización: las variantes IQ2 pierden entre un 10 % y un 23 % de acuerdo top-1 con el BF16, lo que puede degradar tareas de razonamiento fino; las métricas de rechazo no garantizan calidad general.
- Repositorio inestable: el autor indica que se alcanzó la cuota de almacenamiento y que se eliminaron ficheros de la versión 1.8; los enlaces a algunas cuantizaciones pueden quedar obsoletos.
- Contexto largo: aunque se validan replays a 300k tokens, el autor reconoce razonamiento redundante a esa longitud, lo que aumenta coste y latencia.
- Sin datos de benchmarks estándar: no es posible afirmar su rendimiento en MMLU, HumanEval o GSM8K ni compararlo con alternativas con rigor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LaTimity/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de AtomicChat con safetensors: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Cliente Atomic Chat (GitHub): https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
