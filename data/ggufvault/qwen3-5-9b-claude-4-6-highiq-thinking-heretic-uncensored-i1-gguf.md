# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, un fine-tune de 9.410 millones de parametros derivado de la familia Qwen3.5. Lo publica el usuario ggufvault, que actua como cuantizador del modelo original de DavidAU, a su vez basado en trohrbaugh/Qwen3.5-9B-heretic-v2. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML preparada para modo thinking.

El modelo esta orientado a generacion creativa y escritura de ficcion (tramas, subtramas, continuacion de escenas, storytelling) y ha sido sometido a un proceso de abliteracion o "heretic" que elimina las capas de rechazo del modelo base, de ahi la etiqueta "UNCENSORED". Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y soporta ingles y chino.

La relevancia de esta ficha radica en que ofrece una via de despliegue local en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con cuantizaciones IQ4_NL e IQ4_XS generadas con iMatrix y proteccion de tensores de salida y embeddings en Q8_0. El repo ocupa 12,8 GB e incluye todos los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only, segun la nomenclatura del repo) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); la model card declara 9,41B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix / i1-GGUF); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en el Hub) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5, con la clase Qwen3_5ForConditionalGeneration. La plantilla Jinja2 embebida en el GGUF incluye logica para contar imagenes y videos y para insertar tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), lo que sugiere que la arquitectura subyacente contempla entradas multimodales, aunque la model card no detalla si este fine-tune conserva esas capacidades.

El modelo es un fine-tune en cascada: parte de trohrbaugh/Qwen3.5-9B-heretic-v2, pasa por DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED y finalmente se cuantiza en ggufvault. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de fine-tune ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion emplea iMatrix con un corpus de calibracion hibrido (chat, tool calling, codigo y cadena de pensamiento) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). Se aplica proteccion Q8_0 a los tensores de salida y de embeddings.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas y storytelling (segun los tags del repo).
- Modo thinking: la plantilla de chat esta preparada para etiquetas think y el nombre del modelo incluye "THINKING".
- Tool calling / function calling: la plantilla incluye un bloque `# Tools` con `<tools>` y formato `<tool_call>` con argumentos JSON.
- Razonamiento multi-turno con plantilla ChatML (tokens de parada `<|im_end|>` y `<|im_start|>`).
- Comportamiento sin censura (abliterated) en el modelo base, orientado a contenido que los modelos alineados suelen rechazar.
- Capacidades de vision potenciales por los tokens de imagen y video en la plantilla, aunque no confirmadas para este fine-tune.

## Casos de uso

- Escritura de ficcion y narrativa: el modelo esta ajustado especificamente para generacion de tramas, subtramas y continuacion de escenas, por lo que es adecuado para asistir a autores en la redaccion de novelas o guiones con prompts de continuacion de escena.
- Generacion de contenido creativo sin restricciones de filtro: gracias a la abliteracion, puede emplearse en proyectos editoriales que requieran tematicas adultas o violentas sin rechazos del modelo.
- Asistente conversacional local en ingles y chino: con 9.410 millones de parametros y cuantizacion IQ4, cabe en GPUs de consumo y permite desplegar un chatbot privado con Ollama o LM Studio.
- Integracion en pipelines de agentes con tool calling: la plantilla soporta el formato `<tool_call>` con argumentos JSON, lo que permite conectarlo a funciones externas en flujos automatizados.
- Razonamiento con cadena de pensamiento: el modo thinking permite usarlo en tareas de resolucion de problemas paso a paso, aunque sin benchmarks publicados que confirmen su calidad en matematicas o codigo.
- Prototipado de aplicaciones de escritura asistida: al ser un GGUF de 12,8 GB con variantes IQ4, se puede integrar en entornos de desarrollo locales (Jan, Open WebUI) para experimentar con generacion de historias antes de escalar a modelos mayores.
- Educacion y experimentacion con modelos abliterated: util para investigadores que estudian el efecto de la eliminacion de capas de rechazo sobre el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS, un modelo de 9.410 millones de parametros suele requerir entre 5 y 6 GB de VRAM, mas overhead de contexto; el repo completo ocupa 12,8 GB porque incluye todos los ficheros.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una RTX 3060 de 12 GB o superior deberia poder ejecutar las variantes IQ4 con contexto moderado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas para IQ4_XS y 12 GB o mas para contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repo tambien indica compatibilidad con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED (i1-GGUF) | 9,41B (8.953.803.264 en metadatos) | no disponible | apache-2.0 | GGUF en Hugging Face |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9,41B | no disponible | apache-2.0 | modelo base en Hugging Face |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | no disponible | no disponible | no disponible | modelo upstream en Hugging Face |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF | 9,41B | no disponible | apache-2.0 | K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated (eliminacion de capas de rechazo), lo que puede degradar la coherencia y la calidad en tareas que requieren juicio etico o seguridad, y aumenta el riesgo de generar contenido inapropiado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Soporte linguistico limitado a ingles y chino; no se garantiza calidad en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- El proceso de cuantizacion IQ4 introduce perdida de precision frente al modelo original en fp16/bf16, especialmente en tareas sensibles a matices.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base upstream (heretic-v2) no tiene licencia documentada en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- El nombre del modelo referencia "Claude-4.6" y "HighIQ", etiquetas de marketing del autor del fine-tune sin respaldo tecnico verificable en la informacion disponible.
- La plantilla de chat incluye logica de vision, pero no hay confirmacion de que este fine-tune conserve capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Modelo upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repo de K-quants estaticas: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
