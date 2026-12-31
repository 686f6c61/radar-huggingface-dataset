# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-i1-GGUF es una cuantizacion GGUF en formato iMatrix del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED, publicada por el usuario ggufvault. Se trata de un fine-tune "uncensored" (con las barreras de rechazo reducidas, segun la propia model card) sobre la familia Qwen3.5 de 9B, orientado a escritura creativa, generacion de tramas, continuacion de escenas y narracion, y con capacidad multimodal de vision (pipeline image-text-to-text, con fichero mmproj).

El modelo base tiene 8.953.803.264 parametros segun los metadatos del Hub, aunque la model card indica 9,41B; la discrepancia no se aclara en la informacion disponible. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML "Qwen / Thinking-Ready" (con etiquetas think) y licencia Apache 2.0. La relevancia practica de esta publicacion es que ofrece pesos cuantizados IQ4_NL e IQ4_XS listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizacion ponderada mediante iMatrix y proteccion de tensores del proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 8.953.803.264 segun metadatos del Hub; 9,41B segun la model card (discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |
| Tamano del repositorio | 12,3 GB |
| Metodo de cuantizacion | Weighted iMatrix GGUF (llama.cpp + mmproj), perfil tensor-protected vlm_mmproj_sota |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.792 caracteres, compatible con --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language con pipeline image-text-to-text. La model card no detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion, por lo que esos datos se consideran no disponibles. El modelo incluye un proyector multimodal (mmproj) que se cuantiza de forma protegida dentro del perfil iMatrix, lo que sugiere que la cuantizacion trata de preservar la calidad de la torre de vision frente a la cuantizacion estandar.

El proceso de cuantizacion emplea un corpus de calibracion hibrido denominado bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La model card no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas y narracion.
- Capacidad multimodal de vision: procesamiento de imagen y texto (image-text-to-text) mediante el fichero mmproj.
- Soporte de tool calling / function calling, con formato `<tool_call>` documentado en la plantilla.
- Modo de razonamiento con etiquetas think (plantilla "Thinking-Ready").
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento "uncensored": la model card reporta 6/100 rechazos frente a 100/100 del modelo original Qwen/Qwen3.5-9B.
- Compatibilidad con endpoints y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta afinado especificamente para tramas, subtramas y continuacion de escenas, por lo que puede usarse como asistente de redaccion para novelas o guiones con prompts largos de contexto narrativo.
- Continuacion de escenas interactiva: en un editor o herramienta de escritura, el modelo puede completar escenas a partir de un fragmento previo, manteniendo el tono y los personajes gracias a su plantilla de chat conversacional.
- Asistente multimodal de analisis de imagenes: al incluir proyector de vision (mmproj), puede describir o interpretar imagenes enviadas junto a una instruccion de texto en tareas de imagen-texto.
- Prototipado local de agentes con tool calling: la plantilla documenta el formato `<tool_call>`, lo que permite integrar el modelo en flujos que invocan funciones externas, aunque la calidad real de ese soporte no esta verificada en la informacion disponible.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al estar en GGUF IQ4_NL/IQ4_XS, puede ejecutarse en llama.cpp u Ollama en equipos consumer, lo que lo hace util para entornos de desarrollo personales.
- Generacion de codigo y resolucion de problemas matematicos basicos: el corpus de calibracion incluye codigo Python y GSM8K, lo que sugiere cierta cobertura de estas tareas, aunque no hay benchmarks que lo confirmen.
- Experimentacion en investigacion sobre modelos "uncensored": util para estudiar el efecto de la reduccion de rechazos (6/100 frente a 100/100) y su impacto en la calidad general, con la cautela de que se trata de un fine-tune no auditado.

## Benchmarks y rendimiento

La model card incluye unicamente dos metricas comparativas del modelo base (pre-cuantizacion) frente al modelo original Qwen/Qwen3.5-9B:

| Metrica | Este modelo (base) | Qwen/Qwen3.5-9B original |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card enlaza una imagen de resultados de benchmarks de la familia Qwen3.5 de tamano pequeno, pero no se proporcionan los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de ~9B en IQ4_NL/IQ4_XS suele ocupar del orden de 5-6 GB de pesos, mas el proyector multimodal y la cache KV; el repositorio completo ocupa 12,3 GB.
- GPU recomendadas: no indicadas en la informacion disponible.
- Compatibilidad con GPU consumer: no confirmada explicitamente, pero el formato GGUF IQ4 y los runtimes soportados (llama.cpp, Ollama, LM Studio) apuntan a que puede ejecutarse en GPU consumer con suficiente VRAM; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ggufvault i1-GGUF) | ~9B (8,95B-9,41B segun fuente) | no disponible | Rechazos 6/100, KL 0,0793 frente al original | apache-2.0 | GGUF IQ4_NL/IQ4_XS |
| Qwen/Qwen3.5-9B (original) | ~9B | no disponible | Rechazos 100/100 (referencia) | no disponible en la informacion | Hugging Face |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED (base del GGUF) | ~9B | no disponible | Mismo base, sin cuantizar | apache-2.0 | Hugging Face |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (linea upstream) | ~9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la reduccion de rechazos (6/100 frente a 100/100) implica que puede generar contenido que otros modelos filtran; no hay auditoria de seguridad documentada, lo que supone un riesgo para despliegues en produccion orientados al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; al ser un fine-tune sobre un modelo pequeno (9B) y con cuantizacion IQ4, la tasa de errores facticos no es conocida.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar el manejo de conversaciones o documentos extensos.
- Cuantizacion: IQ4_NL e IQ4_XS son cuantizaciones agresivas; aunque se uso iMatrix y proteccion de tensores del proyector, puede haber perdida de calidad respecto al modelo base sin cuantizar.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los fine-tunes intermedios deben verificarse por separado; la informacion de los eslabones upstream (trohrbaugh, DavidAU) no detalla condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- Discrepancia en el numero de parametros (8,95B en metadatos frente a 9,41B en la model card): conviene verificar el tamano real antes de dimensionar hardware.
- La model card no documenta el entrenamiento del modelo base ni los datos utilizados en el fine-tune "uncensored", lo que limita la evaluacion de sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-i1-GGUF
- Modelo base (fine-tune): https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED
- Linea upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio de cuantizaciones estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED-GGUF
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks de la familia Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
