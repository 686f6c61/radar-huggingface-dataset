# Hothaifa/HEQ-M1.2

## Resumen

HEQ-M1.2 es un ajuste fino (fine-tune) del modelo Gemma-4 de 31 mil millones de parametros en su variante instruction-tuned, desarrollado por Hothaifa Eqbal bajo el sello HEQ-AI. El modelo parte de la version cuantizada a 4 bits publicada por Unsloth (`unsloth/gemma-4-31b-it-unsloth-bnb-4bit`) y se ha reentrenado de forma intensiva sobre estructuras de dialogo complejo y conversaciones multi-turno, con el objetivo de mejorar la naturalidad, la coherencia argumentativa y la capacidad de mantener debates logicos sostenidos en el tiempo.

La propuesta de valor del autor se centra en dos puntos concretos: un rendimiento conversacional superior al del modelo base en tareas de chat cotidiano y argumentacion equilibrada, y la correccion del bug de "alucinacion de identidad del entrenador" que afectaba a iteraciones anteriores de la serie, en las que el modelo tendia a insertar el nombre del desarrollador en conversaciones donde no venia a cuento. El modelo se distribuye con licencia Apache 2.0 y declara soporte para arabe e ingles, aunque los metadatos de la model card solo listan ingles en el campo `language`.

Con 31.273.088.876 parametros y un repositorio de 62,6 GB, HEQ-M1.2 se posiciona en la franja de modelos medianos-grandes de proposito general, con enfasis en texto conversacional. El autor advierte explicitamente que las capacidades de generacion de codigo son "medias" (aproximadamente 5,5 sobre 10), por lo que el modelo no esta pensado como asistente de programacion sino como motor de dialogo, analisis y generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, segun tags del repositorio) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base se publico en 4 bits (bnb-4bit); el repositorio contiene safetensors. No se detallan otras variantes |
| Idiomas soportados | Ingles (campo `language` de la model card); el autor declara tambien arabe en el cuerpo del README |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 en configuracion decoder-only, heredada del checkpoint `unsloth/gemma-4-31b-it-unsloth-bnb-4bit`. El autor no publica detalles sobre la configuracion interna (numero de capas, dimensiones de atencion, tipo de atencion, uso de RoPE o variantes), ni sobre el tokenizador mas alla de lo que aporta el modelo base. Tampoco se especifica si el ajuste fino se realizo con LoRA, QLoRA u otra tecnica, aunque la referencia a Unsloth en los tags y en el checkpoint de partida sugiere el uso de su toolchain de entrenamiento optimizado.

En cuanto a los datos de entrenamiento, la model card indica que el modelo se entreno "intensivamente sobre estructuras de dialogo y datos conversacionales multi-turno", sin datos personales de usuarios, pero no se aporta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o preferencia. La unica innovacion tecnica declarada de forma explicita es la mitigacion del sobreajuste de identidad (identity overfitting), que en versiones previas provocaba que el modelo alucinara el nombre del entrenador en respuestas no relacionadas. No se documentan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en coherencia y naturalidad.
- Razonamiento y argumentacion logica: el autor destaca el rendimiento en debates y discusiones equilibradas.
- Analisis y generacion de texto de proposito general.
- Capacidades de codigo presentes pero limitadas: el autor las califica como medias (aproximadamente 5,5/10).
- Soporte declarado de arabe e ingles en el cuerpo del README, aunque el campo `language` solo lista ingles.
- Persona neutral y profesional: se ha corregido la tendencia a insertar el nombre del desarrollador en las respuestas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: el pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base, aunque el autor no las documenta ni las destaca.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el ajuste sobre dialogos multi-turno permite gestionar conversaciones prolongadas manteniendo el contexto y evitando rupturas de personaje, lo que encaja en flujos de soporte de nivel 1 y 2 donde la coherencia a lo largo de varios turnos es critica.
- Chatbot de acompanamiento y bienestar conversacional: la correccion del sesgo de identidad y la persona neutral declarada lo hacen adecuado para asistentes de conversacion general donde el modelo no debe introducir referencias al desarrollador ni romper el tono.
- Moderacion y analisis de debates: su capacidad declarada para argumentacion equilibrada permite usarlo como generador de contraargumentos, resumenes de posturas o evaluacion de calidad argumentativa en foros y plataformas de discusion.
- Generacion de contenido editorial en ingles y arabe: redaccion de articulos, guiones y textos divulgativos donde el enfasis esta en el estilo y la fluidez mas que en la precision tecnica o el codigo.
- Asistente educativo conversacional: explicaciones dialogadas, tutorizacion socratica y simulacion de debates academicos, aprovechando la capacidad de mantener contexto conversacional largo.
- Analisis de transcripciones y resumenes de reuniones: procesamiento de dialogos extensos para extraer conclusiones, posturas y acuerdos, un escenario alineado con el entrenamiento sobre estructuras conversacionales.
- Prototipado rapido de interfaces conversacionales: gracias a la compatibilidad con `text-generation-inference` y transformers, puede desplegarse como backend de un frontend de chat para validar experiencias de usuario antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una valoracion subjetiva de las capacidades de codigo (aproximadamente 5,5/10) sin especificar la metodologia ni el conjunto de evaluacion empleado.

## Requisitos de hardware

- VRAM estimada: con 31.273 millones de parametros, en BF16 se requieren aproximadamente 62,5 GB solo para pesos, mas overhead de activaciones y cache KV; en 4 bits (formato del checkpoint base) se puede operar en torno a 18-20 GB, dependiendo de la longitud de contexto.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en BF16 sin cuantizar; A100 40 GB, L40S 48 GB o RTX 6000 Ada para cuantizacion a 8 bits; RTX 4090 24 GB para 4 bits con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) usando cuantizacion de 4 bits; en GPUs de 16 GB requeriria cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama si se generan GGUF a partir de los safetensors; vLLM no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEQ-M1.2 | 31,27 B | no disponible | Dialogo y conversacion multi-turno | Apache 2.0 | Hugging Face |
| Gemma 4 31B IT (base) | 31 B (aproximado) | no disponible | Proposito general instruction-tuned | Gemma license (segun modelo original) | Hugging Face |
| Qwen 2.5 32B Instruct | 32,5 B | 128 K (segun version) | Proposito general, codigo y multilingue | Apache 2.0 | Hugging Face |
| Mistral Small 3 (24B) | 24 B | 32 K | Proposito general, baja latencia | Apache 2.0 | Hugging Face |

La comparativa con Gemma 4 31B IT es la mas directa, ya que HEQ-M1.2 es un fine-tune del mismo. Las diferencias principales residen en el sesgo hacia dialogo y en la correccion del bug de identidad, a costa de un rendimiento de codigo declarado como mediocre. Frente a Qwen 2.5 32B Instruct, HEQ-M1.2 no documenta ventanas de contexto largas ni capacidades de codigo competitivas, por lo que su nicho es mas estrecho. Los datos de contexto de los modelos comparados deben verificarse en sus respectivas model cards, ya que aqui se indican de forma orientativa.

## Limitaciones y advertencias

- Rendimiento de codigo limitado: el propio autor lo califica como medio (aproximadamente 5,5/10) y desaconseja su uso como asistente de programacion principal.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de alucinacion; el ajuste conversacional puede aumentar la fluidez sin garantizar precision factual.
- Sesgos conocidos: no se detallan sesgos especificos, pero al derivar de Gemma 4 hereda los del modelo base, que no se documentan en esta ficha.
- Cobertura idiomatica incierta: el campo `language` solo lista ingles, mientras que el README declara arabe; conviene validar el rendimiento real en arabe antes de usarlo en produccion.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que impide planificar despliegues con conversaciones largas sin pruebas previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Gemma 4 conviene revisar los terminos de la licencia del modelo base original, que pueden imponer condiciones adicionales.
- Procedencia del entrenamiento opaca: no se publican datos sobre el dataset, el numero de tokens ni la tecnica de ajuste, lo que dificulta evaluar la reproducibilidad y la robustez del fine-tune.
- Modelo de bajo uso: 51 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Fecha de creacion y actualizacion en 2026: la model card no incluye informacion sobre versionado ni changelog entre iteraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hothaifa/HEQ-M1.2
- Modelo base: https://huggingface.co/unsloth/gemma-4-31b-it-unsloth-bnb-4bit
- Unsloth (toolchain de entrenamiento): https://github.com/unslothai/unsloth
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
