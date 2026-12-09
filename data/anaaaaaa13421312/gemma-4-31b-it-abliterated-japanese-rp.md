# anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP

## Resumen

`gemma-4-31B-it-abliterated-Japanese-RP` es un ajuste fino por LoRA (fusionado en `bfloat16`) del modelo `wangzhang/gemma-4-31B-it-abliterated`, que a su vez deriva de la familia Gemma 4 de Google. Lo publica el usuario de Hugging Face `anaaaaaa13421312` y esta orientado especificamente a rol conversacional (roleplay) japonés de formato largo y con multiples personajes. El objetivo es ofrecer un modelo con un formato de salida estructurado —narrativa en `@*...*` y turnos de personaje en `@Nombre,dialogo`— que mantenga la coherencia de personajes y el ritmo a lo largo de conversaciones extensas.

Arquitectonicamente hereda la estructura multimodal de Gemma 4: 60 capas de texto (50 de atencion deslizante y 10 de atencion completa), `max_position_embeddings` de 262.144 tokens y un vocabulario de 262.144 entradas, mas un codificador de vision de 27 capas (sin codificador de audio en esta variante de 31B). El ajuste fino solo actualiza las capas de lenguaje mediante LoRA, dejando congelado el codificador de vision.

Es relevante ahora porque demuestra un caso de personalizacion agresiva sobre un modelo base "abliterated" (con los mecanismos de rechazo eliminados) para un nicho muy concreto: el rol japonés. No obstante, el propio autor advierte en la model card que el resultado es deficiente ("This is garbage") y que esta preparando un reentrenamiento, ademas de senalar que el checkpoint `CP50` probablemente supere al `CP75` publicado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration), 60 capas de texto (50 sliding_attention + 10 full_attention) + 27 capas de vision |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | BF16 (principal), GGUF Q4_K_M, INT8 W8A8, FP8 Dynamic |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 2 shards, 58,25 GiB), GGUF, INT8, FP8; checkpoints LoRA en fp32 |
| Vocabulario | 262.144 tokens |
| Tamano del repo | 505,2 GB |
| Modelo base | wangzhang/gemma-4-31B-it-abliterated |
| Libreria | transformers (>= 5.17.0 segun el autor) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Gemma 4: un transformer con atencion hibrida que combina 50 capas de atencion deslizante (ventana local) con 10 capas de atencion completa, lo que permite manejar contextos muy largos (262.144 tokens) con un coste computacional contenido. Incorpora un codificador de vision de 27 capas para entrada imagen-texto, aunque esta variante de 31B no incluye codificador de audio (`audio_config: null`). El ajuste fino se realizo mediante LoRA en `bfloat16` sobre las capas de lenguaje, manteniendo congelado el codificador de vision, y posteriormente se fusionaron los pesos. Los checkpoints LoRA en fp32 se distribuyen en el repositorio (`checkpoint-25`, `50`, `75` y final, de unos 0,912 GiB y 244.858.880 parametros cada uno).

El entrenamiento se centro en conversaciones de roleplay japones con un sesgo marcado hacia personajes femeninos y perspectiva de usuario masculino: segun el autor, 6 de 171 conversaciones multijugador estaban lideradas por personajes masculinos y 0 de 171 eran 1-a-1 masculinas. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion principal es el formato de salida estructurado que alterna narracion interna y turnos de personaje, junto con el soporte del chat template de Gemma 4 IT con `enable_thinking` configurable (verdadero o falso).

## Capacidades

- Generacion de texto conversacional en japones e ingles, con formato de roleplay estructurado (narracion en `@*...*`, turnos en `@Nombre,dialogo`, acciones inline en `*...*`).
- Roleplay multi-personaje y de formato largo, con separacion de personas y mantenimiento de tono.
- Entrada multimodal imagen-texto mediante `AutoProcessor` y `AutoModelForImageTextToText` (codificador de vision heredado del base).
- Soporte de modo "thinking" configurable a traves de `enable_thinking` en el chat template.
- Capacidades de lenguaje general heredadas de Gemma 4 (razonamiento, codigo, matematicas) potencialmente degradadas por el ajuste fino de rol.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta disenado para mantener escenas multi-turno con varios personajes, alternando narracion y dialogo gracias a su formato de salida estructurado y a su ventana de 262.144 tokens para conservar contexto de escena largo.
- Simulacion de personajes en videojuegos o novelas visuales: el formato `@Nombre,dialogo` permite parsear la salida de forma programatica y asignar cada linea a un personaje concreto en el motor del juego.
- Generacion de ficcion interactiva asistida: escritores pueden usar el modelo para continuar escenas con coherencia de tono y acciones, aprovechando el modo de narracion `@*...*` para descripciones.
- Prototipado de chatbots de entretenimiento en japones: util para evaluar pipelines de inferencia con GGUF Q4_K_M o FP8 en entornos con recursos limitados.
- Investigacion sobre "abliteration" y alineacion: sirve como caso de estudio de como el ajuste fino y la eliminacion de rechazos afectan al comportamiento del modelo en dominios sensibles.
- Evaluacion comparativa de checkpoints de LoRA: los checkpoints intermedios (`CP25`, `CP50`, `CP75`) permiten estudiar el efecto del numero de pasos de entrenamiento en la calidad del rol.
- Experimentacion multimodal en japones: combinando el codificador de vision con prompts de rol se pueden probar entradas imagen-texto, aunque el ajuste fino no entreno el codificador visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona metricas de rol obtenidas con la cuantizacion GGUF Q4_K_M, pero no se proporcionan los valores numericos en la informacion facilitada.

## Requisitos de hardware

- VRAM para BF16: los pesos principales ocupan 58,25 GiB, por lo que se necesitan al menos 64 GB de VRAM (A100 80 GB, H100 80 GB) para inferencia comoda con `transformers`.
- VRAM para GGUF Q4_K_M: aproximadamente 18-20 GB, apto para una RTX 4090 (24 GB) o RTX 3090.
- VRAM para INT8 W8A8: en torno a 32 GB, requiere A100 40 GB o dos GPU consumer.
- VRAM para FP8 Dynamic: aproximadamente 32 GB, adecuado para H100 o L40S.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 o RTX 3090 para Q4_K_M; L40S para FP8.
- Cabe en GPU consumer: si, en cuantizacion Q4_K_M (RTX 4090/3090); en BF16 no.
- Opciones de despliegue: `transformers` (>= 5.17.0 segun el autor), llama.cpp u Ollama para GGUF, vLLM/TGI para FP8/INT8 (compatibilidad no verificada en la informacion).
- Latencia y throughput: no disponibles; el autor indica que la inferencia BF16 extremo a extremo no se ha evaluado por exceder la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-abliterated-Japanese-RP | 31,27 B | 262.144 | apache-2.0 | Roleplay japones, abliterated | Hugging Face (BF16, GGUF, INT8, FP8) |
| wangzhang/gemma-4-31B-it-abliterated (base) | 31,27 B | 262.144 | apache-2.0 | Abliterated generalista | Hugging Face |
| google/gemma-4-31b-it (original) | 31 B | 262.144 | Gemma license (no apache-2.0) | Asistente general multimodal | Hugging Face |

El ajuste fino comparte arquitectura y contexto con su base y con el Gemma 4 IT original; la diferencia esta en el formato de rol, el sesgo hacia japones y la eliminacion de rechazos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El autor califica explicitamente el modelo como deficiente ("This is garbage") y anuncia un reentrenamiento.
- El checkpoint publicado por defecto (`CP75`) podria ser inferior al `CP50`, segun evaluaciones en curso; el README puede quedar obsoleto.
- Sesgo de dataset muy marcado: entrenado casi exclusivamente con personajes femeninos y perspectiva de usuario masculino (6 de 171 multijugador masculinas, 0 de 171 1-a-1 masculinas); la usabilidad para roleplay con usuario femenino no esta evaluada.
- Modelo "abliterated": se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de contenido inapropiado y reduce las salvaguardas de seguridad.
- Riesgo de alucinacion inherente a un modelo de 31B ajustado para ficcion; no apto para tareas factuales sin verificacion.
- Etiqueta `not-for-all-audiences`: el contenido generado puede no ser apto para todos los publicos.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta evaluado.
- La licencia apache-2.0 se declara sobre un modelo derivado de Gemma, cuya licencia original no es apache-2.0; conviene verificar la compatibilidad legal para uso comercial.
- Inferencia BF16 no evaluada extremo a extremo por requisitos de VRAM; las metricas de rol proceden de GGUF Q4_K_M.
- No hay documentacion sobre tool calling, agentes ni capacidades multimodales tras el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP
- README en japones: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP/blob/main/README_ja.md
- GGUF Q4_K_M: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF
- INT8 W8A8: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-INT8-W8A8
- FP8 Dynamic: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-FP8-Dynamic
- Modelo base: https://huggingface.co/wangzhang/gemma-4-31B-it-abliterated
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31b-it
