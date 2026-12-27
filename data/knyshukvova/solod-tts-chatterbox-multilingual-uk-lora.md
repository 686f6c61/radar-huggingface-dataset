# knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora

## Resumen

Solod-TTS-Chatterbox-Multilingual-UK-lora es un adaptador LoRA de PEFT (rango 16, alpha 16) sobre el modelo T3 de Chatterbox Multilingual v3 de ResembleAI, especializado en síntesis de voz en ucraniano con etiquetas de emoción. Desarrollado por Volodymyr Knyshuk (knyshukvova) como release Beta 1, el modelo ofrece once estilos emocionales: neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting. El adaptador se aplica a las proyecciones q, k, v, o, gate, up y down del bloque T3.

La propuesta del modelo es síntesis de habla local en ucraniano sin APIs en la nube, con baja latencia y sin envío de datos fuera del dispositivo. Requiere una referencia de audio corta del hablante objetivo, lo que implica clonación de voz condicionada a que el usuario posea la voz o tenga permiso del hablante. Incluye además `text_emb_extra.safetensors` y un `tokenizer.json` ampliado, con la fila `[uk]` añadida a un vocabulario base que originalmente contenía 2454 entradas (ahora 2466).

Su relevancia actual radica en que cubre un nicho poco servido dentro de los modelos TTS multilingües abiertos: el ucraniano con control emocional explícito por etiquetas. La licencia es Apache 2.0 para el adaptador, mientras que los pesos base de Chatterbox mantienen su aviso MIT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Chatterbox Multilingual v3 (bloque T3), rango 16, alpha 16 |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 (adaptador); pesos base bajo MIT segun NOTICE |
| Formato de pesos | safetensors (PEFT/LoRA), mas tokenizer.json ampliado y text_emb_extra.safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT sobre el bloque T3 de Chatterbox Multilingual v3 de ResembleAI, con rango 16 y alpha 16, aplicado a las proyecciones q, k, v, o, gate, up y down. Para soportar el ucraniano, se redimensionan `text_emb` y `text_head` de 2454 a 2466 filas, copiando la fila `[ru]` a la nueva fila `[uk]` y rellenando las filas de estilo con los valores de `text_emb.extra`. La tokenización usa NFKD, conserva mayúsculas originales e incluye el token `[uk]` junto a una etiqueta de estilo.

El entrenamiento se realizó con tres fuentes de audio en ucraniano. El corpus `Solod-TTS-UK-OpenTTS-Voices-Emotions` aporta 4 voces (Lada, Mykyta, Oleksa, Tetiana) con 8000 clips emocionales y 8.06 horas. El corpus `Solod-TTS-UK-Synthetic-Voices-Emotions` aporta 24 voces sintéticas con 14880 clips emocionales y 26.75 horas, de las cuales el pool emocional usó 12158 clips y 23.10 horas. Las lecturas de estudio de las cuatro voces de `Yehor/opentts-uk` aportan 17870 clips únicos y 18.38 horas. En total, la lista de entrenamiento contiene 39868 clips y 51.43 horas, repartidas en 19934 clips emocionales (30.78 horas) y 19934 clips de estudio (20.65 horas), cubriendo 28 voces.

## Capacidades

- Sintesis de voz en ucraniano con clonacion condicionada a una referencia de audio corta.
- Control emocional por etiquetas: neutral, happy, sad, angry, fearful, surprised, calm, excited, sarcastic, whispering y shouting.
- Ejecucion completamente local, sin llamadas a APIs remotas.
- Compatibilidad con el tokenizador ampliado que incluye el token `[uk]` y las filas de estilo.
- Distribucion como adaptador PEFT/LoRA, con lo que se puede aplicar sobre el modelo base Chatterbox sin redistribuir los pesos base completos.
- Version fusionada PyTorch disponible en `knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK` y version MLX fusionada en `knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx` con clips de demostracion.

## Casos de uso

- Audiolibros y narracion en ucraniano: el modelo permite asignar etiquetas emocionales por pasaje (por ejemplo, `calm`, `happy`, `sad`) para modular la interpretacion y clonar una voz autorizada del narrador con una referencia corta, todo ejecutado localmente.
- Asistentes de voz en dispositivos: al no requerir APIs en la nube, un asistente en escritorio o dispositivo embebido puede sintetizar respuestas en ucraniano con latencia local y sin enviar contenido del usuario fuera del dispositivo.
- Videojuegos y doblaje independiente: los once estilos emocionales permiten generar variantes de una misma linea de dialogo para personajes no jugadores o doblaje de demostracion, siempre que la voz de referencia sea propia o autorizada.
- Accesibilidad y lectura de pantalla: lectura de textos y documentos en ucraniano con control de estilo (`whispering`, `calm`) para adaptar el tono a contextos de lectura prolongada.
- Locuciones para contenidos educativos y divulgativos: generacion de narraciones con enfasis emocional para cursos, tutoriales o material didactico en ucraniano, ejecutados en local.
- Investigacion sobre TTS y evaluacion de adaptadores LoRA: el release expone el rango, las proyecciones adaptadas, el tokenizador ampliado y las fuentes de datos, lo que facilita reproducir o analizar el efecto del fine-tuning sobre un modelo TTS multilingue base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se proporcionan cifras de VRAM del adaptador. Como referencia general, el requisito real viene marcado por el modelo base Chatterbox Multilingual v3 que se carga para aplicar el adaptador (no por el propio LoRA, de rango 16).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible. El autor indica una variante MLX fusionada, que apunta a ejecucion en hardware Apple con Apple Silicon, aunque no se detallan requisitos concretos.
- Opciones de despliegue: carga del checkpoint T3 `t3_mtl23ls_v3.safetensors` de `ResembleAI/chatterbox` con redimensionado de `text_emb`/`text_head` a 2466 filas y aplicacion del LoRA; tambien existe una release fusionada PyTorch (`knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK`) y una fusionada MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solod-TTS-Chatterbox-Multilingual-UK-lora | No disponible (LoRA r16 sobre Chatterbox T3) | No disponible | Benchmark no publicado | Apache 2.0 (adaptador) | Hugging Face, repositorio publico |
| Chatterbox Multilingual v3 (ResembleAI) | No disponible | No disponible | No disponible en esta ficha | MIT (pesos base) | Hugging Face, modelo base |
| Alternativas TTS multilingues abiertas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre el adaptador y modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de clonacion indebida: prohibido clonar la voz de otra persona sin consentimiento, suplantar a una persona real o generar habla que induzca a error sobre quien habla.
- Prohibido su uso para fraude, acoso o grabaciones ilicitas.
- Una referencia de audio corta o ruidosa debilita la identidad del hablante.
- Nombres raros y marcas de acento no marcadas pueden leerse mal; se recomienda conservar las marcas de acento ucranianas (U+0301).
- El soporte de idiomas se limita a ucraniano; no hay datos de cobertura multilingue en esta ficha.
- Beta 1: es una version temprana, con 0 descargas y 0 likes en el momento de la ficha, sin evaluaciones externas publicadas.
- Licencia mixta: el adaptador es Apache 2.0, pero los pesos base de Chatterbox mantienen su aviso MIT en NOTICE; hay que cumplir ambas.
- Los clips de demostracion de las tarjetas MLX fusionadas son habla sintetica generada por este fine-tune, no grabaciones reales.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-lora
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Dataset de voces y emociones OpenTTS: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset de voces sinteticas y emociones: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset de estudio ucraniano: https://huggingface.co/datasets/Yehor/opentts-uk
- Release fusionada PyTorch: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK
- Release fusionada MLX: https://huggingface.co/knyshukvova/Solod-TTS-Chatterbox-Multilingual-UK-mlx
