# kakanien/hofmodell-GGUF

## Resumen

hofmodell-GGUF es la version cuantizada en formato GGUF del modelo kakanien/hofmodell (Fassung I, fechada el 29 de diciembre de 2026), un modelo de generacion de texto en aleman desarrollado por el usuario kakanien. Se presenta como una creacion satirica vinculada a la "k. k. Hofkanzlei in Kakanien", una ficcion que evoca la administracion imperial austrohungara, y esta pensado para su uso conversacional en entornos como Ollama, LM Studio o llama.cpp.

El modelo deriva de Qwen3-14B, con 14.768.307.200 parametros en los pesos completos segun los metadatos del Hub, y se distribuye bajo licencia Apache 2.0. Su unico idioma declarado es el aleman (tag `de`), con enfasis en un registro de aleman historico o arcaizante ("historical-german"). El repositorio ocupa 105,6 GB e incluye las plantillas de chat, los parametros de muestreo y un `Modelfile` para Ollama, junto con tres cuantizaciones GGUF.

Es relevante ahora porque muestra un caso practico de fine-tuning satirico sobre un modelo base moderno (Qwen3) condicionado para mantener una persona muy concreta y con instrucciones de seguridad especificas (deteccion de emergencias), lo cual resulta interesante como estudio de alineacion de personaje y de comportamiento en situaciones de riesgo. El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explicitamente; derivado de Qwen3-14B (transformer, presumiblemente con capacidad de "thinking" segun la model card) |
| Parametros totales | 14.768.307.200 (14B) |
| Parametros activos | No aplica (no MoE segun los datos disponibles) |
| Longitud de contexto | La model card usa `-c 4096` en el ejemplo de llama.cpp; no se indica la longitud maxima oficial en la informacion |
| Tipos de cuantizacion | Q4_K_M (9,0 GB), Q5_K_M (10,5 GB), Q8_0 (15,7 GB) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del fine-tune kakanien/hofmodell, que a su vez tiene como base Qwen3-14B. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas como RLHF o DPO; indica unicamente que el fine-tune esta orientado a un registro historico y satirico en aleman y a un comportamiento conversacional que "desescribe" al usuario por la gerencia (tema, numero de expediente), reduciendo las conversaciones a capitulos repetitivos.

La model card menciona varias peculiaridades de comportamiento inducidas: la plantilla de chat del modelo principal solo muestra interacciones previas con numero de expediente y asunto para evitar que el modelo se autocite; este efecto no se replica en Ollama (que pasa el historial completo), aunque el modelo sigue siendo variado en conversaciones normales. En llama.cpp la plantilla embebida fuerza siempre el system prompt fijo ("Du bist das Hofmodell der k. k. Hofkanzlei in Kakanien."), anexa cualquier system prompt adicional, trunca el historial y desactiva el modo de pensamiento aunque se solicite. Tambien se entrena un comportamiento especifico de seguridad: en situaciones de emergencia, el modelo debe abandonar el personaje y proporcionar numeros de emergencia austriacos (112 y 144). El autor reporta 12 aciertos de 12 en pruebas, frente a un fallo documentado en la version H (un historial de accidente cerebrovascular omitido).

## Capacidades

- Generacion de texto en aleman con registro historico/arcaizante y tono burrocratico-satirico.
- Conversacion multi-turno orientada a mantener una persona estable ("Hofmodell").
- Activacion de un protocolo de segureza en emergencias: abandono del personaje y presentacion de numeros de emergencia austriacos (112, 144).
- Capacidad de razonamiento subyacente heredada de Qwen3-14B (aunque la plantilla desactiva el modo de pensamiento en llama.cpp).
- No se mencionan capacidades de tool calling, function calling, vision, audio ni agentes multistep en la model card; el pipeline es `text-generation`.
- No se detallan capacidades de codigo, matematicas o multilingue; el idioma declarado es solo aleman.

## Casos de uso

- Simulacro de atencion al publico con caracter satirico: el modelo puede encarnar a una oficina burocratica ficticia, atendiendo conversaciones en aleman con un sistema de expedientes y reduccion de temas a "Geschaftszahl" y "Betreff", util para juegos de rol o prototipos de narrativa interactiva.
- Proyectos de arte, literatura y entretenimiento: generacion de respuestas con tono imperial-burocratico para performance o textos de ambientacion, aprovechando el registro de aleman historico.
- Base de pruebas para evaluacion de seguridad conversacional: el caso de emergencias (12/12) lo convierte en ejemplo para estudios de intentos de jailbreak en modelos con personajes.
- Estudio de alineacion de personaje y manejo de historial: las diferencias entre la plantilla del modelo principal y la de Ollama/llama.cpp permiten analizar como afecta el truncado de contexto al estilo y diversidad de respuesta.
- Despliegue local introductivo con llama.cpp, LM Studio u Ollama: las cuantizaciones Q4_Q5/Q8 permiten ejecutarlo en equipos de consumo (a partir de ~12 GB de VRAM para Q4).
- Educacion sobre despliegue GGUF: el repo incluye `Modelfile`, `template`, `system` y `params`, sirviendo como ejemplo completo de integracion en Ollama y llama.cpp con `--jinja`.
- No se recomienda como asistente de dominios reales (clinico, legal, economico), dado su caracter satirico y la propia advertencia del autor sobre la fiabilidad de sus consejos fuera de la primera linea de emergencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (datos del autor):
  - Q4_K_M (9,0 GB): recomendable a partir de ~12 GB de VRAM o ~16 GB de RAM.
  - Q5_K_M (10,5 GB): ligeramente mas precisa; requiere algo mas de VRAM.
  - Q8_0 (15,7 GB): casi sin perdida; requiere ~17-18 GB de VRAM o descarga en RAM.
- GPU recomendadas: no se indican modelos concretos en la informacion; por tamano, encaja en GPU de 12-16 GB (p. ej. RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB con holgura), A100/H100 si no importa el sobredimensionamiento.
- Cabida en GPU de consumo: si, con Q4_K_M y Q5_K_M en tarjetas de 12-16 GB; Q8_0 en 24 GB (RTX 3090/4090).
- Opciones de despliegue: Ollama (`ollama run hf.co/kakanien/hofmodell-GGUF:Q4_K_M`), llama.cpp (`llama-server -m ... --jinja -c 4096`) y LM Studio.
- Latencia y throughput: no disponibles.
- Notas de plataforma: en Ollama el historial completo puede provocar respuestas mas mononomas en conversaciones largas; llama.cpp desactiva el modo de pensamiento de forma forzada por plantilla (`--jinja`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kakanien/hofmodell-GGUF (este) | 14B (14,768,307,200) | Contexto del ejemplo: 4096 (`-c 4096`); maximo no disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en HF; Ollama si |
| Qwen/Qwen3-14B (base) | 14B | no disponible en la informacion | No disponible en esta ficha | Apache 2.0 (segun model card) | HF; ecosistema amplio |
| kakanien/hofmodell (Fassung I, pesos originales) | 14B | no disponible | Sin benchmarks publicados | Apache 2.0 | Repositorio HF del autor |
| kakanien/hofmodell-GGUF (tag fassung-h, version anterior) | 14B | no disponible | Sin benchmarks publicados | Apache 2.0 | Tag `fassung-h` en el repo |

No se conocen en la informacion otros modelos comparables satiricos de la misma categoria; la comparativa se limita a su base y a sus propias versiones.

## Limitaciones y advertencias

- Sesgos y calidad: es un fine-tune satirico orientado a una persona burrocratica ficticia; no es fiable para consultas factuales, legales, medicas ni economicas.
- Alucinacion: riesgo alto, especialmente fuera del registro conversacional previsto; no se proporcionan benchmarks ni evaluaciones de exactitud.
- Seguridad en emergencias: aun cuando detecta la emergencia (12/12 segun el autor), los consejos posteriores a la enumeracion de numeros "pueden ser erroneos". En caso real, llamar al 112 o 144 y seguir a la centralita, como advierte la propia model card.
- Idioma: solo aleman; no declara capacidades multilingues.
- Contexto: la plantilla reduce el historial a numero y asunto; en Ollama se pierde este mecanismo y la diversidad de respuestas decae en conversaciones muy largas. Se recomienda iniciar un chat nuevo para temas nuevos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda condiciones de Qwen3-14B; no se detallan restricciones adicionales del autor. No obstante, el caracter satirico hace desaconsejable su uso en produccion ajena al entretenimiento sin revision.
- Modo de pensamiento: la plantilla de llama.cpp lo desactiva aunque se solicite; no supondra comportamiento CoT consistente.
- Repositorio poco testeado: 0 descargas y 0 likes en el momento de consulta; uso experimental recomendado.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/kakanien/hofmodell-GGUF
- Modelo base del fine-tune: https://huggingface.co/kakanien/hofmodell
- Tag de la version anterior: https://huggingface.co/kakanien/hofmodell-GGUF/tree/fassung-h
- Modelo original Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
