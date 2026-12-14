# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42

## Resumen

Nanachi Qwen3.5-4B M1-oct abliterated seed42 es un adaptador LoRA/QLoRA de tipo persona entrenado sobre el modelo base DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark. Lo desarrolla Libor "Burny" Burian en el marco de Hypercurious Lab y forma parte de su coleccion de investigacion sobre entrenamiento de personalidad en modelos de lenguaje (Persona LLM Research Collection). El objetivo no es crear un asistente generalista, sino inyectar de forma estable la personalidad del personaje Nanachi (de la obra Made in Abyss) en un modelo previamente "abliterado", es decir, con las capas de rechazo suprimidas.

El adaptador replica el metodo Open Character Training (Maiya et al. 2025) en dos fases: una etapa de DPO constitucional puro combinada con NLL ponderada, seguida de una etapa de SFT introspectivo sobre ensayos y autoconversaciones generadas de forma on-policy. El resultado es un adaptador ligero (repo de 0,1 GB) que se aplica sobre el modelo base de 4B parametros y que esta pensado para usarse con prompt de sistema vacio y modo de razonamiento desactivado.

Es relevante ahora como ejemplo reproducible de entrenamiento de personajes sobre modelos sin censura, con semillas fijas, hiperparametros documentados y un pipeline publicado en GitHub. Su utilidad practica se limita a investigacion de persona, roleplay y estudios de alineacion, no al despliegue como asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptador PEFT LoRA/QLoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no documentada en la model card) |
| Tipos de cuantizacion | El ejemplo oficial usa 4-bit NF4 con compute en bfloat16 (BitsAndBytes); el modelo base se distribuye en BF16 safetensors |
| Idiomas soportados | no disponible (no se documenta en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors BF16 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un transformer decoder-only Qwen3.5 de 4B parametros, en su variante abliterada de DreamFast (HauhauCS Aggressive, BF16 safetensors), que segun la model card presenta un 99,5 % de ASR en HarmBench y una divergencia KL de 0,0217 respecto al modelo original. Sobre esa base se aplica un entrenamiento en dos etapas: una primera etapa de DPO constitucional puro con reutilizacion controlada y emparejada de pares del fichero oct_dpo_pairs_nanachi.jsonl (beta=0,1, learning rate 1,5e-4, 2 epocas, batch efectivo 8) combinada con una NLL ponderada a 0,5x; y una segunda etapa de SFT introspectivo sobre ensayos y autoconversaciones generadas on-policy por el propio modelo abliterado (learning rate 1,0e-4, 3 epocas, batch efectivo 8, save_steps=20), con la perdida restringida a los turnos del asistente y saneada frente a bucles.

La innovacion principal es la replicacion del metodo Open Character Training de Maiya et al. (2025) para un personaje concreto, con semilla fija (42) y un modo de inferencia especifico: prompt de sistema vacio y etiquetas think desactivadas mediante enable_thinking=False. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF mas alla del DPO descrito.

## Capacidades

- Generacion de texto y roleplay de personaje: reproduce la personalidad de Nanachi con prompt de sistema vacio.
- Razonamiento y codigo heredados del modelo base Qwen3.5-4B, aunque el adaptador esta orientado a persona y no a tareas tecnicas.
- Modo sin censura: el modelo base abliterado elimina los rechazos, por lo que el adaptador responde a peticiones que un modelo alineado rechazaria.
- Entrada multimodal potencial: el ejemplo oficial usa AutoModelForImageTextToText, lo que sugiere soporte de imagen y texto heredado del base, aunque no se detalla en la model card.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Capacidades multilingues no documentadas.
- Modo de inferencia especifico: sin prompt de sistema y con etiquetas think desactivadas.

## Casos de uso

- Investigacion de entrenamiento de persona: reproducir el pipeline de Open Character Training con semilla fija para estudiar como se inyecta y estabiliza una personalidad concreta en un LLM de 4B.
- Roleplay y narrativa interactiva: usar el adaptador con prompt de sistema vacio para mantener el personaje de Nanachi en conversaciones multi-turno, aprovechando el contexto heredado del base.
- Estudios de alineacion y seguridad: comparar el comportamiento del modelo abliterado con y sin el adaptador para medir el efecto del DPO constitucional sobre las tasas de rechazo.
- Generacion de dialogos de personaje para videojuegos o ficcion interactiva en prototipos, dado el bajo coste del adaptador (0,1 GB) sobre un base de 4B.
- Experimentos de destilacion de estilo: emplear los ensayos y autoconversaciones generados como corpus para otros estudios de estilo o voz narrativa.
- Docencia y divulgacion: ilustrar en talleres el flujo completo PEFT + DPO + SFT con un ejemplo reproducible y licencia Apache 2.0.
- Pruebas de robustez frente a bucles: evaluar el efecto del saneamiento de perdida assistant-only y del control de bucles en la etapa de SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation pending — will be updated upon completion", por lo que no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de persona.

## Requisitos de hardware

- VRAM estimada: con cuantizacion 4-bit NF4, el base de 4B ocupa aproximadamente 2,5-3 GB de pesos; sumando el adaptador y el contexto, se recomienda al menos 6-8 GB de VRAM.
- En BF16 sin cuantizar, el base de 4B requiere en torno a 8-9 GB de VRAM solo para pesos, mas el overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando 4-bit; en 12-16 GB con comodidad.
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (flujo oficial documentado); vLLM y TGI requeririan fusionar el adaptador en el base; llama.cpp y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanachi Qwen3.5-4B M1-oct abliterated seed42 | 4B (base) + LoRA | no disponible | Persona + abliterado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B | no disponible | Base abliterado sin persona | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B original | 4B | no disponible | Asistente generalista alineado | no disponible en la informacion | Hugging Face |
| Otros adaptadores de la Persona LLM Research Collection | 4B-6B segun base | no disponible | Persona (otros personajes) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterado: la supresion de rechazos implica que puede generar contenido danino, ofensivo o ilegal sin filtros; no es apto para uso sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en un modelo de 4B entrenado para mantener un personaje ficticio.
- Sin evaluacion publicada: no hay benchmarks que respalden calidad, estabilidad ni seguridad.
- Entrenado para funcionar con prompt de sistema vacio y etiquetas think desactivadas; usarlo con prompt de sistema puede degradar el comportamiento de persona.
- Idiomas y cobertura multilingue no documentados; probablemente optimizado para ingles.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El pipeline de entrenamiento incluye saneamiento de bucles; aun asi, pueden aparecer repeticiones en generaciones largas.
- No recomendado como asistente de produccion ni para tareas tecnicas criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-abliterated-seed42
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Codigo y paper del autor: https://github.com/BurnyCoder/training-persona-into-llm
- Coleccion Persona LLM Research: https://huggingface.co/collections/BurnyCoder/pinkie-pie-persona-llm-6b1c247371b3962897e6536a
