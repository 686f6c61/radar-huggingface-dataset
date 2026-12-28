# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF es la version cuantizada en formato GGUF del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, un fine-tune de Qwen3.5-9B orientado a escritura creativa, ficcion y generacion de tramas sin filtros editoriales. Lo publica el usuario ggufvault el 15 de diciembre de 2026 y pesa 32,0 GB en total dentro del repositorio de Hugging Face.

El modelo base declara 9,41B de parametros con arquitectura Qwen3_5ForConditionalGeneration y pipeline image-text-to-text, lo que implica soporte multimodal de vision mediante ficheros mmproj. La cuantizacion se ha realizado con llama.cpp en variantes estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con una calibracion hibrida orientada a chat, tool calling, codigo y cadena de pensamiento.

Su relevancia actual radica en que combina una ventana de razonamiento con etiquetas think, capacidades multimodales y una licencia Apache 2.0 en un paquete de menos de 10B de parametros ejecutable en GPU de consumo, algo poco habitual en los modelos "uncensored" de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 8.953.803.264 (~8,95B segun metadatos del Hub; la model card indica 9,41B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica GGUF); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para vision; repositorio etiquetado como transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y tambien admite video con los tokens correspondientes. El chat template incrustado en el GGUF es ChatML compatible con modo thinking y con soporte de herramientas declaradas en el mensaje de sistema bajo la etiqueta `<tools>`. El modelo presenta cadena de linaje: parte de trohrbaugh/Qwen3.5-9B-heretic-v2, pasa por el fine-tune de DavidAU y termina en esta cuantizacion de ggufvault.

No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune original. Si se documenta el proceso de cuantizacion: corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y CoT) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con cadena de pensamiento mediante etiquetas think en el template.
- Escritura creativa y de ficcion: tramas, subtramas, continuacion de escenas, generacion de historias.
- Procesamiento multimodal de imagen y video junto a texto (pipeline image-text-to-text, fichero mmproj).
- Tool calling y function calling con formato JSON bajo `<tool_call>`.
- Soporte multilingue limitado a ingles (en) y chino (zh).
- Modo "uncensored": el fine-tune elimina parte de las restricciones editoriales del modelo original, segun la nomenclatura del autor.
- Compatibilidad con endpoints y runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Escritura de ficcion y novelas: generacion de tramas, subtramas y continuacion de escenas con una plantilla ChatML preparada para modo thinking, util para autores que necesitan borradores iterativos sobre personajes y worldbuilding.
- Generacion de guiones y narrativa interactiva: el modelo puede mantener contexto conversacional multi-turno para juegos de rol o ficcion interactiva donde se alternan imagenes de referencia y texto.
- Asistente de creacion visual: al aceptar imagen y texto como entrada, sirve para describir, ampliar o transformar prompts creativos a partir de bocetos o referencias visuales cargadas por el usuario.
- Automatizacion de tool calling en flujos creativos: la plantilla `# Tools` permite invocar funciones como busqueda de referencias, generacion de imagenes o guardado de escenas como parte de un pipeline agentico.
- Prototipado local de agentes conversacionales: al ejecutarse en llama.cpp u Ollama con cuantizaciones Q4_K_M o Q5_K_M, permite montar un asistente en local sin depender de APIs externas, con coste de hardware de consumo.
- Analisis y anotacion de imagenes con salida en ingles o chino: util en tareas de catalogacion o generacion de descripciones bilingues en entornos de investigacion.
- Evaluacion de seguridad y sesgos: al ser un modelo "uncensored", resulta relevante como objeto de estudio para medir hasta que punto el fine-tune elimina rechazos en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (9,4B parametros, aproximadamente):
  - Q4_K_M: en torno a 6-7 GB.
  - Q5_K_M: en torno a 7-8 GB.
  - Q6_K: en torno a 8-9 GB.
  - Q8_0: en torno a 10-11 GB.
  - A estas cifras hay que sumar el contexto KV cache y el fichero mmproj para vision; la model card no detalla el tamano concreto del mmproj.
- GPU recomendadas: RTX 4070 Ti o superior para Q4_K_M y Q5_K_M con contexto moderado; RTX 4080/4090 con 16-24 GB para Q6_K y Q8_0; A100 40 GB o H100 para despliegues de mayor concurrencia. En GPU consumer cabe con holgura en tarjetas de 8-12 GB usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF (este) | ~9,4B | no disponible | apache-2.0 | GGUF, repositorio con 3.187 descargas | Multimodal, thinking, uncensored |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED (base) | ~9,4B | no disponible | apache-2.0 | pesos originales | Mismo modelo sin cuantizar |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (linea upstream) | ~9B | no disponible | no disponible | pesos originales | Base del fine-tune de DavidAU |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF | ~9,4B | no disponible | apache-2.0 | GGUF con iMatrix iQuant | Misma base, cuantizacion alternativa IQ4_NL, IQ4_XS, IQ3_M |

## Limitaciones y advertencias

- El fine-tune se presenta como "uncensored" y "heretic": esto implica una reduccion de los rechazos en contenido sensible y un mayor riesgo de generar material inapropiado o inestable. No es adecuado para despliegues publicos sin filtros en el pipeline.
- Riesgo de alucinacion propio de un modelo de ~9B sin datos de benchmarks publicados; conviene validar sus salidas en tareas factuales.
- El soporte multilingue declarado son unicamente en y zh; no se garantiza calidad en castellano u otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con conversaciones o documentos extensos.
- Aunque la licencia declarada es apache-2.0, el nombre "Claude-4.6" y las referencias a marcas de terceros pueden plantear problemas de uso comercial y de imagen; revisar con el autor antes de publicarlo como producto.
- La cuantizacion Q4_K_M reduce calidad frente a Q8_0; para tareas creativas de longitud larga o razonamiento complejo conviene usar Q6_K o Q8_0 si el hardware lo permite.
- El repositorio tiene 0 likes y 3.187 descargas en 13 dias: es un modelo joven, con poca validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linea upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio iQuant: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
