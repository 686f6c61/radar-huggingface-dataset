# EthicalSecurity-Agency-ceo/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking-i1-GGUF es una cuantizacion GGUF en formato imatrix del modelo DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking, un fine-tune de Qwen3.5-9B orientado a escritura creativa, generacion de ficcion, roleplaying y continuacion de escenas. La cuantizacion la firma mradermacher (identificado en la model card como `quantized_by`), mientras que el repositorio lo publica la cuenta EthicalSecurity-Agency-ceo.

El modelo base combina dos lineas de trabajo: por un lado, un ajuste fino con tecnicas de "abliteration" (etiquetas `uncensored`, `abliterated`, `heretic`) que eliminan total o parcialmente los mecanismos de rechazo del modelo original; por otro, un ajuste orientado a prosa vivida y generacion de tramas, con etiquetas que cubren todos los generos (ciencia ficcion, romance, etc.). El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y declara soporte para ingles y chino.

La relevancia practica de este repositorio es que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde IQ1_S de 2,8 GB hasta Q6_K y superiores), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama. El repositorio completo ocupa 110,2 GB, pero cada archivo individual es manejable. No se han publicado resultados de benchmarks ni datos de descargas o likes reseñables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion imatrix i1) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en bfloat16 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. La model card no documenta la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) ni el proceso de entrenamiento del fine-tune, por lo que esos datos se consideran no disponibles. La informacion disponible indica que el ajuste se realizo con Unsloth (etiqueta `unsloth`) y que se aplicaron tecnicas de abliteration/heretic para eliminar los comportamientos de rechazo, segun las etiquetas `heretic`, `uncensored` y `abliterated`.

La cuantizacion de este repositorio es de tipo imatrix (i1), generada por mradermacher a partir del modelo base en bfloat16. La cuantizacion imatrix utiliza una matriz de importancia calculada sobre datos de calibracion para reducir el error en las capas mas sensibles, lo que suele ofrecer mejor calidad que las cuantizaciones estaticas del mismo tamano. Existe un archivo imatrix.gguf (0,1 GB) para quien quiera generar sus propias cuantizaciones. La model card tambien menciona que el modelo base es un modelo de vision, por lo que los archivos mmproj, si existen, estarian en el repositorio estatico de mradermacher.

## Capacidades

- Generacion de texto creativo y prosa vivida: escritura de ficcion, continuacion de escenas, generacion de tramas y subtramas, storytelling en todos los generos (ciencia ficcion, romance, etc.).
- Roleplaying conversacional: etiqueta `conversational`, pensado para interacciones multi-turno con personajes.
- Modo de razonamiento: las etiquetas del modelo incluyen `thinking`, lo que sugiere soporte de etiquetas think (no se documenta el formato exacto en la informacion disponible).
- Multilingue limitado: ingles y chino.
- Sin censura: el modelo ha sido ablacionado para reducir rechazos, lo que permite generar contenido que los modelos alineados normalmente filtran.
- Capacidad de vision: la model card indica que el modelo base es un modelo de vision; los mmproj estarian en el repositorio estatico, aunque no se confirma su disponibilidad para esta cuantizacion.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede generar capitulos, dialogos y descripciones con prosa vivida gracias a su ajuste especifico en escritura creativa; se usaria como copiloto de autor con prompts de estilo y continuacion de escenas.
- Generacion de tramas y subtramas: util para guionistas que necesitan desarrollar arcos narrativos alternativos o ramificaciones argumentales en series de ficcion.
- Roleplaying y juegos de texto: el modelo admite conversaciones multi-turno con personajes, adecuado para motores de RPG de mesa o ficcion interactiva donde se requiere consistencia de personaje y libertad creativa.
- Prototipado de contenido sin filtros editoriales: para investigacion sobre sesgos, generacion de contenido sensible en entornos controlados o estudios de seguridad de modelos, la variante abliterated permite explorar respuestas que los modelos alineados rechazan.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones desde IQ1_S (2,8 GB) hasta Q6_K, se puede ejecutar en portatiles o equipos con GPU de gama media mediante llama.cpp u Ollama, sin depender de APIs externas.
- Generacion de contenido en chino e ingles: para proyectos editoriales bilingues o comunidades de escritura en ambos idiomas.
- Educacion y talleres de escritura: como herramienta de generacion de ejemplos y ejercicios de estilo en talleres literarios, ejecutandose localmente para preservar la privacidad de los textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. IQ1_S (2,8 GB) a IQ2_M (3,7 GB) caben en GPUs de 4-6 GB; Q3_K_M (4,7 GB) y IQ4_XS (4,8 GB) requieren 6-8 GB; Q4_K_M (5,5 GB) y Q5_K_M (6,4 GB) requieren 8 GB; Q6_K (7,5 GB) requiere 8-10 GB. Hay que sumar el contexto KV cache, que crece con la longitud de contexto (no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas con contexto largo; A100/H100 no son necesarias para un modelo de 9B, pero permitirian contexto muy largo y mayor throughput.
- Cabe en GPU de consumo: si, desde cuantizaciones Q2/IQ2 en GPUs de 4-6 GB hasta Q6_K en GPUs de 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints). vLLM y TGI no soportan GGUF de forma nativa, aunque existen variantes con soporte experimental.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B fine-tune GGUF) | 8,95B | No disponible | No disponible | Apache 2.0 | GGUF en HF, multiples cuantizaciones |
| Qwen3.5-9B base | 9B (aproximado) | No disponible | No disponible | Apache 2.0 | HF, safetensors y GGUF de terceros |
| DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking (modelo base del fine-tune) | 8,95B | No disponible | No disponible | Apache 2.0 | HF, bfloat16 |
| mradermacher/...-GGUF (cuantizaciones estaticas) | 8,95B | No disponible | No disponible | Apache 2.0 | HF, GGUF estaticos |

La comparativa se limita a variantes del mismo modelo porque no se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros autores. Las diferencias entre este repositorio y el repositorio estatico de mradermacher son el metodo de cuantizacion (imatrix i1 frente a estatico) y el conjunto de niveles disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 9B sin benchmarks publicados, no hay garantia de fiabilidad factual; el ajuste orientado a ficcion puede aumentar la tendencia a inventar detalles.
- Contenido sin filtrar: al ser un modelo abliterated/uncensored, puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al publico general sin una capa de moderacion externa.
- Idiomas limitados: solo ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar aplicaciones con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fine-tune pueden tener condiciones adicionales no documentadas en esta ficha; conviene revisar la model card del modelo base.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Sin datos de descargas ni likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion es de terceros (mradermacher) y el repositorio lo publica otra cuenta (EthicalSecurity-Agency-ceo); no hay garantia de que el binario coincida exactamente con el modelo base sin verificar checksums.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking
- Repositorio de cuantizaciones estaticas de mradermacher: https://huggingface.co/mradermacher/Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-9B-Claude-4.6-Opus-Deckard-V4.2-Uncensored-Heretic-Thinking-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
