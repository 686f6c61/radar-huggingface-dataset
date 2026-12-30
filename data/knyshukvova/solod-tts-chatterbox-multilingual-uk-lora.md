# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-lora es un adaptador LoRA de PEFT (rango 16, alpha 16) que especializa el modelo base ResembleAI/chatterbox Multilingual v3, concretamente su componente T3, para sintesis de voz en ucrainio con etiquetas de emocion. Lo desarrolla Volodymyr Knyshuk (usuario knyshukvova) como un proyecto individual y corresponde a la primera version Beta 1 de la linea Solod-TTS, orientada a ejecucion completamente local sin APIs en la nube.

El adaptador no es un modelo autonomo: requiere el checkpoint base `t3_mtl23ls_v3.safetensors` de ResembleAI/chatterbox y una modificacion concreta de la matriz de embeddings de texto (redimensionar `text_emb` y `text_head` de 2454 a 2466 filas, replicar la fila `[ru]` en la nueva `[uk]` y rellenar las filas de estilo desde `text_emb.extra`). El repositorio incluye ademas `text_emb_extra.safetensors` y un `tokenizer.json` ampliado, lo que reduce el trabajo de integracion.

Su relevancia radica en que cubre un hueco poco atendido: TTS ucrainio de calidad con control emocional en tiempo de inferencia mediante etiquetas insertadas en el texto (`[happy]`, `[sad]`, etc.), con 28 voces distintas en el corpus de entrenamiento y una licencia permisiva (Apache-2.0 para el adaptador, MIT para los pesos base). El tamano del repositorio es de 0,0 GB, coherente con un adaptador LoRA de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el componente T3 del modelo base ResembleAI/chatterbox Multilingual v3 (arquitectura del backbone: no disponible) |
| Parametros totales | No disponible (adaptador LoRA de rango 16, alpha 16; tamano de repo 0,0 GB) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucrainio (uk) |
| Licencia | Apache-2.0 (adaptador); pesos base MIT, Copyright (c) 2025 Resemble AI |
| Formato de pesos | safetensors (PEFT); incluye `text_emb_extra.safetensors` y `tokenizer.json` |
| Biblioteca | peft |
| Modelo base | ResembleAI/chatterbox (Multilingual v3, componente T3) |
| Version | Beta 1 |
| Tarea (pipeline) | text-to-speech |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado a las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del componente T3 del modelo base ResembleAI/chatterbox Multilingual v3. Ademas del adaptador se distribuyen `text_emb_extra.safetensors` y un `tokenizer.json` ampliado. El procedimiento de carga exige redimensionar `text_emb` y `text_head` de 2454 a 2466 filas, copiar la fila `[ru]` en la nueva fila `[uk]` y rellenar las filas de estilo con los valores de `text_emb.extra`; la tokenizacion usa NFKD, respeta las mayusculas originales e inserta `[uk]` junto con la etiqueta de estilo. Existe una version fusionada en PyTorch (`knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK`) que ya incorpora estas fusiones.

El entrenamiento se realizo sobre tres fuentes de audio en ucrainio: `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces: Lada, Mykyta, Oleksa y Tetiana; 8.000 clips emocionales; 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sinteticas; 14.880 clips emocionales; 26,75 horas, de las cuales el grupo emocional empleo 12.158 clips y 23,10 horas) y lecturas de estudio de las cuatro voces anteriores procedentes de `Yehor/opentts-uk` (17.870 clips unicos; 18,38 horas). En total, 28 voces. La lista de entrenamiento comprende 39.868 clips y 51,43 horas, repartidas en 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se menciona en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en ucrainio ejecutada localmente, sin llamadas a APIs remotas.
- Clonacion de voz a partir de un clip de referencia corto; la identidad del hablante depende de la calidad y duracion de esa referencia.
- Control de emocion en tiempo de inferencia mediante etiquetas de estilo insertadas en el texto.
- Once estilos disponibles: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Multiples etiquetas de estilo dentro de una misma peticion, lo que permite cambiar la emocion a lo largo de una frase.
- Tokenizacion con NFKD, preservacion de mayusculas y soporte de marcas de acento ucrainio (U+0301).
- Compatibilidad declarada con Windows (etiqueta `windows` del repositorio) y con Linux segun las instrucciones de uso de la model card.
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion en ucrainio: el modelo permite generar narracion con cambios de emocion a lo largo del texto mediante etiquetas como `[calm]` o `[excited]`, evitando la prosodia plana tipica de los TTS sin control de estilo.
- Asistentes de voz locales: al ejecutarse sin APIs en la nube, encaja en aplicaciones de escritorio o dispositivos del usuario donde la privacidad del texto y de la voz es un requisito.
- Contenido para redes y locuciones cortas: la combinacion de once estilos permite producir variantes de una misma frase (por ejemplo `[sarcastic]` frente a `[neutral]`) sin regrabar con un hablante humano.
- Sistemas de accesibilidad: lectura en voz alta de interfaces, notificaciones y documentos en ucrainio con un tono ajustable al contexto (`[whispering]` para avisos discretos, `[shouting]` para alertas).
- Prototipado de experiencias conversacionales con personajes: con 28 voces en el corpus de entrenamiento y clonacion por referencia, es posible dar timbres distintos a varios personajes de una misma aplicacion.
- Investigacion en sintesis de voz ucrainia: el adaptador y sus datasets asociados sirven como punto de partida reproducible para experimentos de LoRA sobre Chatterbox Multilingual v3 en un idioma de recursos limitados.
- Generacion de material formativo: lectura de lecciones o contenidos educativos en ucrainio con enfasis emocional controlado para mantener la atencion del oyente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio del adaptador ocupa 0,0 GB; el consumo real depende del checkpoint base ResembleAI/chatterbox Multilingual v3, cuyas dimensiones no se detallan en la informacion proporcionada).
- GPU recomendadas: no disponibles. El autor menciona etiqueta `windows` y una variante fusionada en MLX (`knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx`), lo que sugiere soporte en hardware Apple, aunque no se especifican modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la biblioteca PEFT sobre PyTorch (adaptador LoRA) o uso de la version fusionada `knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK`; existe tambien una version MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card destaca la ausencia de latencia de red por ejecutarse en local, pero no aporta cifras de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Control de emocion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-lora | LoRA sobre Chatterbox Multilingual v3 | Ucrainio | Si, por etiquetas en texto (11 estilos) | Apache-2.0 (adaptador) / MIT (base) | Hugging Face, version fusionada PyTorch y MLX |
| ResembleAI/chatterbox Multilingual v3 | Modelo base TTS | Multilingue (incluye ucrainio via `[ru]`/expansiones) | No documentado en la informacion disponible | MIT | Hugging Face |
| Yehor/opentts-uk | Corpus de voz de estudio (no es un modelo TTS) | Ucrainio | No aplica | Apache-2.0 | Hugging Face (dataset) |

No se dispone de datos de benchmarks ni de parametros comparables para establecer una comparativa cuantitativa con otras alternativas de TTS ucrainio.

## Limitaciones y advertencias

- Riesgo de clonacion no consentida: el autor prohibe explicitamente clonar la voz de otra persona sin su consentimiento y usar el modelo para suplantar identidades o generar grabaciones fraudulentas, de acoso o ilegales.
- Identidad del hablante: una referencia corta o ruidosa debilita la similitud de la voz clonada.
- Pronunciacion: los nombres poco frecuentes y los acentos no marcados pueden leerse de forma incorrecta; se recomienda conservar las marcas de acento ucrainias (U+0301).
- Integracion no trivial: el adaptador no funciona de forma aislada; exige redimensionar `text_emb` y `text_head` (2454 a 2466 filas), copiar la fila `[ru]` a `[uk]` y rellenar las filas de estilo, o bien usar la version fusionada.
- Cobertura linguistica limitada al ucrainio; no hay informacion sobre otros idiomas.
- Estado Beta 1: es una primera version, sin benchmarks publicados, con 15 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.
- Datos sinteticos en el entrenamiento: una parte del corpus (14.880 clips, 26,75 horas) procede de voces sinteticas, lo que puede introducir artefactos o sesgos derivados de la propia sintesis.
- Los clips de demostracion de las tarjetas MLX fusionadas son voz sintetica generada por este mismo fine-tune, no grabaciones humanas de referencia.
- No se detallan sesgos conocidos de prosodia, genero o acento en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Version fusionada PyTorch: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK
- Version fusionada MLX: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
- Dataset emocional (voces reales): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset emocional (voces sinteticas): https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de voces de estudio: https://huggingface.co/datasets/Yehor/opentts-uk
