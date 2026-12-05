# flowcorp-ch/MunrelScribe-Nano-en

## Resumen

Munrel Scribe Nano es un modelo de normalización de texto para transcripciones de reconocimiento automático del habla (ASR), desarrollado por flowcorp-ch. No es un modelo conversacional: recibe una transcripción en bruto de un motor ASR (en minúsculas, sin puntuación, con muletillas, falsos comienzos, autocorrecciones y números escritos con palabras) y la reescribe como el texto que el hablante pretendía dictar. Se publica un ajuste fino completo de Qwen3-0.6B por idioma, en francés y en inglés, cada uno en su propio repositorio.

El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (378,3 MiB por archivo) y está pensado para ejecutarse en un portátil tras cada dictado, con decodificación voraz y modo thinking desactivado. Forma parte de Munrel Dictate, una aplicación de dictado local para macOS y Windows.

Su relevancia radica en la especialización: con solo 596 millones de parámetros, resuelve un problema concreto de posprocesado de ASR (puntuación, mayúsculas, normalización inversa de números, limpieza de disfluencias) mediante una línea de control al inicio de la entrada que fija estilo, estructura, contexto e idioma. El control de estilo es inerte en esta versión, ya que solo se entrenó con el registro semi-formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entradas troceadas a 1.200 bytes) |
| Tipos de cuantizacion | Q4_K_M (16,00 a 5,24 bits por peso); salida idéntica al modelo fp32 en el conjunto de control de la release |
| Idiomas soportados | fr, en |
| Licencia | munrel-scribe-model-licence (licencia propia, enlazada en el repositorio) |
| Formato de pesos | GGUF (un archivo por idioma) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. No emplea mezcla de expertos ni arquitecturas híbridas. Se entrenó con decodificación voraz obligatoria (temperatura 0, top_k 1, thinking desactivado) y una plantilla de chat concreta que incluye un system prompt fijo y una línea de control con cuatro ejes (Styling, Structure, Context, Lang) más un campo opcional Terms de hasta 20 palabras.

El entrenamiento en inglés usó 35.306 unidades y 8.828 pasos (65 minutos), con datos reales de VoxPopuli EN (CC0, 1.382 pares). La versión francesa, publicada en otro repositorio, usó 38.042 unidades y 9.512 pasos (61 minutos), con SUMM-RE (CC BY-SA 4.0) representando aproximadamente el 14 % de la mezcla. Los GGUFs se generaron y se sirven con llama.cpp build b10816. En una Radeon AI PRO R9700 (Vulkan) el modelo carga en 0,8 s y decodifica a unos 436 tok/s.

## Capacidades

- Normalización de transcripciones ASR: puntuación, mayúsculas (truecasing), eliminación de muletillas, falsos comienzos y autocorrecciones.
- Normalización inversa de números: convierte cifras escritas con palabras a formato numérico ("veintitrés mil cuatrocientos cincuenta" a "23 450").
- Control mediante línea de directivas: Styling (casual, semi-casual, semi-formal, formal; inerte en esta versión), Structure (prose o lists con viñetas Markdown para enumeraciones de al menos tres elementos), Context (general o email) y Lang (fr o en).
- Campo Terms opcional para fijar la grafía de nombres propios y términos de producto.
- Soporte bilingüe francés e inglés, con un archivo de pesos por idioma.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking; no responde, resume, traduce ni añade contenido.

## Casos de uso

- Dictado local en escritorio: integrado en Munrel Dictate, limpia cada toma inmediatamente después de la transcripción ASR en un portátil, con 0,8 s de carga y sin depender de la nube.
- Posprocesado en pipelines ASR propios: se puede insertar como etapa final tras Whisper u otro motor, enviando la transcripción en bruto con la línea de control y recibiendo texto puntuado y con mayúsculas.
- Generación de actas y correos a partir de dictado: con `[Context: email]` y `[Structure: prose]` produce un mensaje con formato de correo a partir de una nota de voz desordenada.
- Listas de tareas y enumeraciones: con `[Structure: lists]` convierte un dictado enumerativo en una lista Markdown de viñetas cuando hay al menos tres elementos.
- Fijación de terminología en dominios concretos: el campo Terms permite imponer la grafía de nombres de producto, siglas o nombres propios capturados de la ventana activa, útil en soporte técnico o documentación interna.
- Normalización de cifras en contextos financieros o de inventario: convierte importes, cantidades y fechas dictados con palabras a formato numérico consistente antes de volcarlos a un sistema.
- Preprocesado para subtitulado o transcripción de reuniones: limpia el texto ASR antes de almacenarlo o indexarlo, reduciendo el ruido de disfluencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara que la cuantización Q4_K_M produce una salida idéntica, carácter por carácter, al modelo fp32 en el conjunto de control de la release, y ofrece cifras de velocidad (0,8 s de carga y ~436 tok/s en una Radeon AI PRO R9700 con Vulkan).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4 GB para el archivo Q4_K_M de 378,3 MiB, más el overhead del runtime; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; probado en Radeon AI PRO R9700 (Vulkan). Funciona también en CPU.
- Cabe en GPU de consumo: sí, en cualquier modelo con 2 GB o más de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp build b10816 (versión de referencia con la que se generaron los GGUFs), llama-server con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`, y Munrel Dictate como aplicación de escritorio.
- Latencia y throughput: 0,8 s de carga y ~436 tok/s de decodificación en Radeon AI PRO R9700 (Vulkan); con `--parallel 1`, contexto de 4096 y decodificación voraz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Munrel Scribe Nano (en) | 596 M | 4.096 | GGUF Q4_K_M | munrel-scribe-model-licence | Normalización de transcripciones ASR |
| Munrel Scribe Nano (fr) | 596 M | 4.096 | GGUF Q4_K_M | munrel-scribe-model-licence | Normalización de transcripciones ASR |
| Qwen3-0.6B (base) | 596 M | no disponible | safetensors, GGUF | no disponible | Modelo generativo general |

No se dispone de datos de benchmarks ni de otros modelos especializados comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El control de estilo (Styling) es inerte en esta versión: el modelo solo se entrenó con el registro semi-formal, por lo que los valores casual, semi-casual y formal no producen efecto.
- El modo `[Context: email]` presenta limitaciones de maquetación descritas por el autor en la model card.
- No es un modelo conversacional: no responde preguntas, no resume, no traduce y no debe usarse como chat.
- Riesgo de alucinación: al ser un modelo generativo, puede introducir o alterar contenido al reescribir la transcripción; no se han publicado métricas de fidelidad más allá del conjunto de control de la release.
- Solo soporta francés e inglés, con un archivo de pesos distinto por idioma; usar el archivo equivocado o un `[Lang]` que no coincida con el archivo degrada la salida.
- La licencia es propia (munrel-scribe-model-licence), no una licencia open source estándar: es necesario revisar sus términos antes de un uso comercial.
- Requiere respetar exactamente el system prompt y la sintaxis de la línea de control con los que se entrenó; el autor advierte de no reescribir el system prompt.
- Decodificación voraz obligatoria (temperatura 0, top_k 1, thinking desactivado); otros parámetros de muestreo pueden degradar la salida.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026; madurez y soporte de la comunidad aún por consolidar.

## Enlaces

- [Modelo en Hugging Face (inglés)](https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-en)
- [Modelo en Hugging Face (francés)](https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-fr)
- [Repositorio de código y evaluación](https://github.com/alexxxcoelho/munrel-scribe)
- [Contrato de formato (FORMAT.md)](https://github.com/alexxxcoelho/munrel-scribe/blob/main/FORMAT.md)
- [Guía de contribución](https://github.com/alexxxcoelho/munrel-scribe/blob/main/CONTRIBUTING.md)
- [Licencia del modelo](https://github.com/alexxxcoelho/munrel-scribe/blob/main/LICENSE-MODEL)
- [Munrel Dictate](https://munrel.com/dictate)
- [Modelo base Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
