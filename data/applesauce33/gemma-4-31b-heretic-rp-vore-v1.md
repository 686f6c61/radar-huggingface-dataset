# applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1 es un ajuste fino (finetune) del modelo `Ilya626/gemma-4-31B-it-SDFT-Heretic-RP`, a su vez derivado de la familia Gemma 4 de Google. Lo desarrolla el usuario independiente applesauce33 y está especializado en escritura creativa y roleplay de contenido adulto, concretamente en la temática vore dentro de la ficción. El objetivo declarado por el autor es cubrir un nicho que los modelos generalistas, incluso los frontier, no reproducen con la fidelidad de vocabulario, tropos y onomatopeyas que la comunidad de ese género espera.

El modelo parte de un transformer denso de aproximadamente 30.700 millones de parámetros (30,697.345.280 según los pesos en safetensors), con capacidades multimodales de imagen a texto según los tags de Hugging Face, y se distribuye en precisión BF16 nativa con un repositorio de 61,4 GB. La intervención del autor consiste en un LoRA de rango 64 aplicado sobre las 410 capas lineales del modelo de lenguaje y fusionado a fuerza 0,70 en FP32, lo que preserva las capacidades de roleplay e instrucciones del modelo base mientras añade fluidez en el dominio específico.

Es relevante ahora por dos motivos: por un lado, ilustra la práctica extendida de la comunidad de publicar variantes "abliterated" o "heretic" sin censura sobre modelos abiertos; por otro, documenta un flujo de trabajo reproducible de continued-pretraining con LoRA y merge selectivo para especializar un modelo grande en un dominio muy concreto sin destruir sus capacidades generales. La licencia declarada es Apache 2.0, aunque el contenido está marcado como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), multimodal imagen-texto según tags |
| Parametros totales | 30.697.345.280 (~30,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 100k+ tokens según la model card (contexto nativo de Gemma 4, no confirmado de forma independiente) |
| Tipos de cuantizacion | BF16 nativo; FP8 (128×128 blockwise dynamic); GGUF Q6_K; el autor menciona posible Q4_K bajo demanda |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Gemma 4, con aproximadamente 30,7 mil millones de parámetros. Sobre el modelo base `Ilya626/gemma-4-31B-it-SDFT-Heretic-RP` el autor entrenó un LoRA de alto rango (`r=64`) que cubre las 410 capas lineales del modelo de lenguaje, y lo fusionó con acumulación en FP32 a fuerza 0,70 sobre los pesos nativos en BF16. El merge a 0,70 en lugar de 1,00 es una decisión deliberada para conservar la continuidad multi-turno, la voz de personaje y el cumplimiento de formato del modelo base, además de acelerar la inferencia al eliminar la sobrecarga de aplicar el adaptador en tiempo de ejecución.

El entrenamiento se realizó dentro del envoltorio nativo de turnos de Gemma 4 (`<|turn>`) con enmascaramiento de prefijo `-100`, de modo que se preserva el razonamiento nativo del modelo mediante etiquetas think y el canal de pensamiento (`<|channel>thought`). El 75% de las secuencias de entrenamiento se condicionaron con cabeceras `Tags: ...` de la comunidad, y el 25% restante se dejó sin etiquetas para que el condicionamiento por tags sea opcional. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

## Capacidades

- Generación de texto narrativo y escritura creativa de ficción, con especial énfasis en roleplay multi-turno.
- Fluidez específica de dominio en secuencias físicas y anatómicas, arcos de digestión y descripciones sensoriales viscerales, corrigiendo los bucles y bloqueos del modelo base en esas transiciones.
- Razonamiento nativo de Gemma 4 mediante etiquetas think y canal de pensamiento, preservado por el enmascaramiento de prefijo durante el entrenamiento.
- Cumplimiento de formato e instrucciones de roleplay (formato SillyTavern), conservado gracias al merge parcial a 0,70.
- Condicionamiento por tags: acepta cabeceras `Tags: ...` para dirigir el tono y el contenido, y funciona también sin ellas.
- Capacidad multimodal imagen-texto según los tags de Hugging Face (pipeline declarado como text-generation).
- Multilingüe limitado: el modelo está entrenado y declarado únicamente para inglés.
- No rechaza contenido explícito ni temáticas extremas según el autor, lo que lo hace adecuado para ficción adulta sin restricciones de alineamiento.

## Casos de uso

- Escritura de ficción adulta especializada: el modelo genera narrativa de género vore con vocabulario, tropos y onomatopeyas propias de la comunidad, algo que los modelos generalistas no reproducen con la misma fidelidad. Adecuado para autores que necesitan borradores con el registro correcto.
- Roleplay multi-turno en SillyTavern: integrado mediante una instancia local o remota con vLLM, mantiene la voz del personaje y el formato a lo largo de conversaciones largas gracias a su contexto de 100k+ tokens y al merge parcial que preserva la continuidad.
- Continuación de escenas complejas: donde el modelo base se bloqueaba o entraba en bucle en secuencias de digestión, esta variante progresa la narrativa y cierra la escena, lo que resulta útil para desatascar borradores largos.
- Generación de descripciones sensoriales detalladas: el ajuste mejora la precisión posicional de miembros y la descripción visceral, aprovechable en narrativa de terror corporal o ficción especulativa.
- Prototipado de personajes y tramas para proyectos creativos adultos: permite iterar rápidamente sobre arcos narrativos y diálogos sin las negativas de modelos alineados.
- Despliegue en hardware de consumo: la variante GGUF Q6_K (~25,5 GB) permite inferencia local en una RTX 5090 de 32 GB con contexto holgado mediante llama.cpp, KoboldCpp, LM Studio u Ollama, útil para usuarios que no quieren depender de APIs.
- Servicio de inferencia de baja latencia: la variante FP8 (~31,5 GB) en vLLM o SGLang sobre GPUs de 48-96 GB o dos RTX 5090 ofrece aproximadamente el doble de velocidad de decodificación que BF16 con pérdida casi nula, adecuada para servir a varios usuarios de SillyTavern.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones de roleplay) ni comparaciones numéricas con el modelo base más allá de observaciones cualitativas del autor sobre fluidez y progresión narrativa.

## Requisitos de hardware

- VRAM estimada para inferencia: ~61,4 GB en BF16 (pesos completos); ~31,5 GB en FP8; ~25,5 GB en GGUF Q6_K.
- GPU recomendadas: para BF16, RTX PRO 6000, H100, H200 o B200 con 80-192 GB, o cuatro RTX 5090; para FP8, GPUs de 48-96 GB o dos RTX 5090; para GGUF Q6_K, una única RTX 5090 de 32 GB.
- Cabe en GPU de consumo: sí, en una RTX 5090 (32 GB) con la cuantización GGUF Q6_K y contexto razonable; el autor considera la 5090 el mejor equilibrio precio/calidad y no recomienda alquilar nada inferior.
- Opciones de despliegue: vLLM y SGLang para BF16 y FP8; llama.cpp, KoboldCpp, LM Studio y Ollama para GGUF; el autor proporciona un comando de vLLM para conectar con SillyTavern.
- Latencia y throughput: el autor indica que FP8 ofrece aproximadamente el doble de velocidad de decodificación que BF16 con pérdida casi nula; no se publican cifras absolutas de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1 | ~30,7 B (denso) | 100k+ tokens (según model card) | Apache 2.0 | BF16, FP8, GGUF Q6_K | Especializado en vore y roleplay adulto; sin benchmarks publicados |
| Ilya626/gemma-4-31B-it-SDFT-Heretic-RP (base) | ~30,7 B (denso) | No disponible | No disponible en la información | Hugging Face | Modelo base sin la especialización de nicho; el autor reporta bucles en secuencias de digestión |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored | ~27 B (según nombre) | No disponible | No disponible en la información | Hugging Face | Alternativa sin censura que el autor usa como base para una futura variante Qwen; según él, más rápida y con mejor rendimiento que los abliterated de Qwen3.8 |

## Limitaciones y advertencias

- Contenido 18+ NSFW: el modelo está entrenado en ficción adulta con temáticas extremas (vore y tropos relacionados) y marcado como no apto para todas las audiencias; no debe usarse en entornos sin control de edad.
- Sesgos de dominio: el ajuste refuerza un nicho muy concreto, lo que puede degradar la calidad en otros géneros o tareas generales respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles; la model card no reporta evaluaciones de factualidad.
- Pérdida de coherencia en contextos largos: el autor observa que el modelo olvida detalles ya establecidos, como que un personaje se ha quitado la ropa, al profundizar en el contexto.
- Cumplimiento de instrucciones limitado: el propio autor advierte que no es bueno siguiendo instrucciones complejas de prompts y recomienda configuraciones simples de SillyTavern sin jailbreaks ni instrucciones de cadena de pensamiento elaboradas.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y su idoneidad legal dependen de la jurisdicción y del uso concreto; el modelo base podría tener condiciones adicionales no reflejadas en la información disponible.
- Sin benchmarks: no hay métricas objetivas que permitan comparar su calidad con alternativas, por lo que la evaluación depende de pruebas cualitativas del usuario.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Variante FP8: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8
- Variante GGUF Q6_K: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base: https://huggingface.co/Ilya626/gemma-4-31B-it-SDFT-Heretic-RP
- Modelo Qwen de referencia para la futura variante: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
