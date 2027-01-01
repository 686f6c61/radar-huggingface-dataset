# Mrid08/mentor-photo-pdf-helper

## Resumen

Mentor photo and PDF helper es un modelo de vision-lenguaje de pequeno tamano (450 millones de parametros en su version base) derivado de LiquidAI/LFM2.5-VL-450M y ajustado por el usuario Mrid08 para su uso dentro de la aplicacion educativa Mentor, orientada a estudiantes de colegio indio (CBSE, cursos 6 a 12). El modelo lee una foto de una pagina o un PDF y genera explicaciones, preguntas de practica, resumenes o respuestas a preguntas sobre el contenido, todo de forma offline en el telefono.

El ajuste se realizo mediante LoRA fusionado sobre la parte de lenguaje del modelo base, entrenado con material de practica construido a partir de los propios capitulos de la aplicacion: cada fragmento se renderizo como foto de pagina de telefono y como texto de PDF, emparejado con la explicacion, preguntas y resumen correctos del capitulo. La parte visual del modelo no se modifico. Posteriormente se convirtio a LiteRT-LM en cuantizacion de 4 bits con una cache de 4.099 tokens, siguiendo el mismo procedimiento que litert-community/LFM2.5-VL-450M.

Su relevancia radica en ser un ejemplo de destilacion de un VLM pequeno a un dominio educativo concreto con despliegue en dispositivo (on-device), sin conexion, y con licencia LFM Open License v1.0. El modelo se publica el 31 de diciembre de 2026 con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (VLM) derivado de LiquidAI/LFM2.5-VL-450M; parte de lenguaje ajustada con LoRA fusionado, parte visual sin cambios |
| Parametros totales | 450M (segun el nombre del modelo base; no se detalla el desglose vision/lenguaje) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4.099 tokens (cache configurada en la conversion a LiteRT-LM) |
| Tipos de cuantizacion | 4 bits (LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | LiteRT-LM (litert-lm); no se indica si se publican safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de LiquidAI/LFM2.5-VL-450M, un vision-language model de 450M de parametros. El ajuste del autor se limita a la parte de lenguaje: se aplico LoRA sobre el componente de texto y se fusiono (merged), mientras que el codificador visual permanece intacto. Los datos de entrenamiento son sinteticos y propios del dominio: fragmentos de los capitulos de la aplicacion Mentor renderizados como fotos de paginas de telefono y como texto extraido de PDF, emparejados con las explicaciones, preguntas y resumenes correctos del capitulo. No se informa del numero de tokens de entrenamiento, de la composicion exacta del dataset ni de si se empleo RLHF o DPO.

Como innovacion practica destacable, el modelo se convirtio a LiteRT-LM con cuantizacion de 4 bits y una ventana de cache de 4.099 tokens mediante la herramienta hf-to-litertlm (script `lfm_work/rebuild_v0200.py`), replicando el flujo de litert-community/LFM2.5-VL-450M. Este formato permite inferencia offline en telefono, que es el objetivo declarado del proyecto.

## Capacidades

- Generacion de texto y comprension de imagenes de paginas (fotos de libros o apuntes).
- Comprension de texto extraido de PDF.
- Explicacion de contenido de una pagina.
- Generacion de preguntas de practica a partir del contenido de la pagina.
- Resumen de una pagina o seccion.
- Respuesta a preguntas concretas sobre el contenido leido.
- Procesamiento offline en dispositivo (telefono) via LiteRT-LM.
- Orientado al curriculo CBSE indio, cursos 6 a 12.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Explicacion de una pagina de libro de texto: el estudiante fotografia una pagina de su libro y el modelo genera una explicacion adaptada al nivel educativo. Es adecuado porque fue entrenado precisamente con paginas del curriculo CBSE renderizadas como fotos.
- Generacion de preguntas de practica: a partir de la foto o PDF de un capitulo, el modelo produce preguntas de repaso con sus respuestas, replicando el tipo de material con el que se ajusto.
- Resumen de un capitulo: el estudiante envia varias paginas en PDF y obtiene un resumen del contenido dentro de la ventana de 4.099 tokens.
- Tutoria por pregunta sobre un documento: el estudiante consulta detalles concretos de una pagina cargada y recibe respuestas basadas en ella.
- Uso sin conexion en zonas con poca cobertura: al desplegarse en formato LiteRT-LM 4 bits en telefono, funciona offline, lo que encaja con estudiantes en entornos rurales sin acceso estable a datos.
- Integracion en la app Mentor: el modelo actua como motor de lectura documental en el chat principal de la aplicacion, gestionando deteccion de imagen, extraccion y respuesta.
- Apoyo a profesores para crear material rapido: generacion de preguntas a partir de PDFs de libros de texto ya escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en 4 bits, el peso ocupa del orden de 225-300 MB, mas la cache de 4.099 tokens y el componente visual, lo que sugiere un consumo de memoria muy reducido del orden de menos de 1 GB.
- GPU recomendadas: no se indica; el objetivo del proyecto es la ejecucion en telefono (CPU/NPU movil via LiteRT-LM).
- Capacidad en GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de portatil, dado su tamano de 450M. No hay datos oficiales que lo confirmen.
- Opciones de despliegue: LiteRT-LM (formato nativo publicado), `hf-to-litertlm` para conversion; llama.cpp, vLLM, Ollama y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mentor photo and PDF helper | 450M | 4.099 tokens (LiteRT-LM) | LFM Open License v1.0 | HF (0 descargas) |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | LFM Open License v1.0 | HF |
| litert-community/LFM2.5-VL-450M | 450M | no disponible | LFM Open License v1.0 | HF |

El modelo es una variante de dominio del LFM2.5-VL-450M base, y se compara directamente con la version oficial de LiteRT de la comunidad. No se informa de otros modelos educativos comparables con los que poder contrastar rendimiento.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es pequeno y puede equivocarse; la aplicacion muestra un aviso bajo cada respuesta.
- Riesgo de alucinacion en explicaciones y respuestas, especialmente en contenido fuera del dominio escolar del curriculo CBSE entrenado.
- Ventana de contexto limitada a 4.099 tokens, lo que restringe el tamano de PDF o numero de paginas que se pueden procesar en una sola consulta.
- El ajuste se limita al dominio de los capitulos de la aplicacion Mentor; el rendimiento fuera de CBSE clases 6 a 12 no esta garantizado.
- Idiomas soportados no disponibles en la ficha; el material de entrenamiento es en indio (CBSE), pero no se especifica que idiomas comprende el modelo.
- Licencia LFM Open License v1.0 con restricciones de uso comercial (conviene revisar el archivo LICENSE en el repositorio antes de usar en produccion).
- Cero descargas y cero likes en el momento de la consulta; no hay validacion comunitaria del modelo.
- No se publican benchmarks ni comparativas de calidad, lo que dificulta evaluar su rendimiento frente al modelo base o a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mrid08/mentor-photo-pdf-helper
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Version LiteRT de la comunidad: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
- Licencia LFM Open License v1.0: referencia `LICENSE` en el repositorio del modelo.
