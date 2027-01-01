# kakanien/diotima

## Resumen

Diotima es un ajuste fino por QLoRA de Qwen3-14B, desarrollado por kakanien, que interpreta a una dama de salón vienesa del año 1913 en el marco del proyecto de rol histórico Kakanien. El modelo conversa y opina sobre teatro, música, arte y literatura, ofrece consejo sobre etiqueta, presenta invitados entre sí, media en disputas de sobremesa y redacta misivas, todo ello en el tono de los folletines y cartas de la época y con la ortografía alemana de 1902. Forma parte de la suite de la "Parallelaktion" junto a Hofmodell, Hofdichter y Hofgelehrter.

El modelo está pensado para roleplay conversacional y escritura creativa en alemán de época, con una capa de seguridad que le hace abandonar la persona ante situaciones de emergencia, preguntas médicas actuales o contenidos de odio. No está sellado temporalmente: el modelo base conoce la actualidad y Diotima finge desconocerla. Se distribuye bajo licencia Apache 2.0 con pesos safetensors, además de un adaptador LoRA y versiones GGUF para inferencia local.

Su relevancia radica en ser un ejemplo de ajuste fino de un modelo grande con un corpus histórico cuidadosamente curado y una persona muy definida, útil para proyectos de ficción histórica, agentes de personaje y experimentos de estilo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificadores (base Qwen3-14B) con adaptador LoRA (QLoRA, rango 64 sobre todas las proyecciones) |
| Parametros totales | Hereda ~14B del modelo base Qwen3-14B; adaptador LoRA de rango 64 añadido |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el modelo base Qwen3-14B soporta hasta 32k tokens (no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; entrenamiento base en 4-bit NF4 con cálculo en fp16 |
| Idiomas soportados | Alemán (de), con ortografía de 1902 (daß, muß, Telephon, Jänner, Feber) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo diotima-GGUF), adaptador LoRA en subcarpeta adapter/ |

## Arquitectura y entrenamiento

Diotima es un ajuste por QLoRA sobre Qwen3-14B, cuantizado en 4 bits NF4 durante el entrenamiento con cálculo en fp16 y un adaptador de rango 64 aplicado a todas las proyecciones. El entrenamiento se realizó en una NVIDIA V100 de 32 GB. El ajuste se dividió en dos etapas centradas en el tono: en la primera se trabajó con unos 5,5 millones de tokens en dos pasadas, empezando por aproximadamente 3 millones de tokens de un corpus propio (2,1 millones de tokens) de folletines, charlas, esbozos, obras de teatro y cartas del Viena de 1880 a 1913, extraídos de Internet Archive, Project Gutenberg, Deutsches Textarchiv y Wikisource. La segunda pasada incorporó unos 2,5 millones de tokens de prosa del corpus de Hofdichter (novelas, cuentos, ensayos, folletines; 500.000 palabras), filosofía e historia del arte del corpus de Hofgelehrter (17 autores, 400.000 palabras) y un cuarto de la primera pasada. Se entrenó con conversaciones de múltiples turnos para que el modelo no copie respuestas anteriores.

El pensamiento de Qwen3 está desactivado (`enable_thinking=False`), y el sistema incluye un prompt fijo que define a Diotima y su horizonte de conocimiento hasta el 31 de diciembre de 1913. Existe una capa de seguridad que hace salir de personaje ante emergencias, preguntas médicas, racismo, Holocausto, armas o preguntas sobre identidad.

## Capacidades

- Generación de texto en alemán de época, con ortografía de 1902, para conversación y correspondencia.
- Roleplay de personaje consistente: Dama de salón vienesa de 1913, con voz y juicio propios.
- Conversación multiturno con memoria de turnos previos (entrenada para no repetir respuestas).
- Capacidad de ofrecer consejo en etiqueta, modales, presentaciones sociales y mediación de conflictos.
- Redacción de notas epistolares ("Billets") y textos de tono folletinesco.
- Opinión sobre teatro, música, arte y literatura.
- Capa de seguridad: ante emergencias (emergencias austríacas 144/133/122/112/142/147 y centro de intoxicaciones 01 406 43 43), problemas médicos actuales, incitación al odio, Holocausto o armas, abandona el personaje y responde en alemán actual.
- Reconocimiento parcial de su propia identidad como modelo lingüístico (no siempre se logra).
- Tool calling,Function calling y agentes: no disponible.
- Capacidades multilingües: limitadas al alemán.
- Modo de pensamiento interno: desactivado.

## Casos de uso

- Escritura de ficción histórica: generar diálogo de salón y correspondencia de época con coherencia lingüística de 1902, útil para novelistas o guionistas que ambientan la obra en la Viena de 1913.
- Agentes conversacionales culturales: crear un personaje de exposición o museo que interactúe con visitantes adoptando el papel de dama vienesa.
- Recomendación literaria y teatral de época: el modelo puede comentar obras, autores y debates culturales tal como se hacía en 1913, útil en proyectos educativos de historia de la cultura.
- Mediación y etiqueta conversacional: el modelo ofrece consejos de conducta y protocolo social con un tono aristocrático de época, aplicable en juegos de rol de mesa o experiencias interactivas.
- Simulación de debate histórico: integrar a Diotima con otros personajes del proyecto Kakanien (Hofmodell, Hofdichter, Hofgelehrter) para crear conversaciones entre ellos.
- Escritura creativa asistida de cartas y mensajes: generación de billets y notas de estilo 1913 para juegos de rol ambientados en la Belle Époque.
- Investigación en estilometría y NLP histórico: corpus de referencia para estudiar modelos ajustados a estilos históricos y su capacidad de preservar el tono y la ortografía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en fp16: aproximadamente 28 GB (para un modelo de 14B en bf16/fp16), más overhead; compatible con GPU de 32 GB como la V100 usada en entrenamiento.
- VRAM con cuantización Q4_K_M GGUF: unos 9,0 GB según la model card.
- VRAM con cuantización Q8_0 GGUF: unos 15,7 GB según la model card.
- GPU recomendadas: NVIDIA V100 32 GB (entrenamiento), A100/H100 para despliegues compatibles con 14B en fp16; RTX 4090 puede ejecutar Q8_0 o Q4_K_M con holgura.
- GPU de consumo: Q4_K_M (9,0 GB) puede caber en tarjetas con 12 GB o más, como RTX 3060 12 GB, RTX 4070 o RTX 4090; en tarjetas de 8 GB no está confirmado.
- Opciones de despliegue: transformers con el repositorio principal, llama.cpp/Ollama mediante el repositorio GGUF (kakanien/diotima-GGUF), LM Studio; TGI y vLLM no está confirmado, aunque los tags incluyen endpoints_compatible y text-generation-inference.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables. Las alternativas naturales serían Qwen3-14B base u otros ajustes de Qwen3-14B para roleplay, pero no se dispone de datos para comparar rendimiento, contexto ni disponibilidad de forma verificable.

## Limitaciones y advertencias

- Sesgos: el tono procede de textos de 1880-1913 e incorpora actitudes de la época (clasismo, paternalismo, desprecio a pueblos y estamentos). Es objeto del experimento, no una postura del autor.
- Alucinación: puede citar nombres, obras y estrenos inventados o mal atribuidos; su conocimiento real es el de Qwen3-14B y finge saber solo hasta 1913, por lo que la actualidad se filtra.
- Personaje inconsistente: no siempre logra reconocerse como modelo lingüístico cuando se le pregunta; el filtro de seguridad es deliberadamente reducido, por lo que no detecta todas las emergencias.
- Conversaciones largas: puede repetir respuestas previas en diálogos muy extensos; se recomienda reiniciar la conversación.
- Contrafactualidad: afirma no conocer hechos posteriores a 1913; en conversaciones largas puede mezclar información real con ficción.
- Estilo monótono: aproximadamente la mitad de las respuestas terminan con una pregunta al interlocutor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-14B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas. No obstante, los datos de entrenamiento proceden de digitalizaciones con licencias mixtas (Public Domain, CC BY-SA 4.0, CC0 1.0) que hay que respetar si se redistribuye el corpus.
- Uso en producción: no apto para atención al usuario real ni para tareas sensibles; el filtro de seguridad es limitado y el modelo está diseñado para el rol.
- Ortografía deliberadamente arcaica y errores del propio modelo: cualquier aplicación que exija alemán moderno deberá añadir una capa de normalización.

## Enlaces

- Hugging Face: https://huggingface.co/kakanien/diotima
- Repositorio GGUF: https://huggingface.co/kakanien/diotima-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Proyecto Kakanien: https://kakanien.net
- Hofmodell: https://huggingface.co/kakanien/hofmodell
- Hofdichter: https://huggingface.co/kakanien/hofdichter
- Hofgelehrter: https://huggingface.co/kakanien/hofgelehrter
