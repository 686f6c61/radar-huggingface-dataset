# merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR-GGUF es la versión cuantizada en formato GGUF del modelo Kıvılcım-Bilge-9B-Instruct-TR, un modelo de lenguaje de 9.031.693.312 parámetros ajustado para instrucciones y conversación en turco. Lo publica el usuario merterbak como trabajo comunitario independiente, sin vinculación con TÜBİTAK ni con TÜBİTAK BİLGEM, y deriva del modelo base Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM.

El paquete ofrece cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) generadas con llama.cpp y compatibles con llama.cpp, Ollama y LM Studio, lo que permite ejecutar el modelo en local en hardware de consumo. Se distribuye bajo la licencia Bilge Community License 1.0 y está orientado exclusivamente al idioma turco.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos instructivos de tamaño medio (9B) con calidad específica para turco, empaquetados en GGUF para despliegue local sin dependencia de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Bilge-9B-Base; arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso de llama-server emplea `-c 8192`, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q5_K_M (6,4 GB), Q6_K (7,4 GB), Q8_0 (9,6 GB), BF16 (18,1 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (pre-tokenizer `llama-bpe`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Bilge-9B-Base en la información proporcionada (tipo de transformer, número de capas, cabezas de atención, mecanismos de atención, etc.). La model card remite a la página del modelo base Kıvılcım-Bilge-9B-Instruct-TR para información sobre datos de entrenamiento y método.

Lo que sí se documenta es el proceso de cuantización: las cinco variantes GGUF se generaron con llama.cpp y se publicaron con el ajuste de pre-tokenizer `llama-bpe` para garantizar compatibilidad con las versiones actuales de LM Studio, Ollama y llama.cpp. El modelo base es un ajuste de instrucciones sobre Bilge-9B-Base de TÜBİTAK BİLGEM, pero no se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Generación de texto en turco con formato de instrucciones y conversación multi-turno.
- Ajuste específico para chat e instrucciones (etiquetas `instruct`, `chat`, `conversational`).
- Ejecución local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantilla de chat Jinja en llama-server (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo está ajustado para instrucciones y conversación, y su tamaño de 9B con cuantización Q4_K_M (5,5 GB) permite desplegarlo en un servidor modesto o en un equipo de escritorio para gestionar diálogos multi-turno en turco.
- Generación de texto local en entornos sin conexión: al ser GGUF ejecutable con llama.cpp u Ollama, se puede integrar en aplicaciones de escritorio o dispositivos con GPU de consumo para redacción y resumen en turco sin enviar datos a la nube.
- Prototipado de aplicaciones en turco: desarrolladores que necesitan un modelo instructivo en turco pueden usar la variante Q4_K_M o Q5_K_M para pruebas rápidas de prompts y evaluación de calidad antes de escalar a infraestructura mayor.
- Procesamiento de documentos en turco: con la ventana de contexto configurable en llama-server (el ejemplo usa 8192 tokens), el modelo puede resumir o extraer información de textos en turco.
- Educación e investigación en PLN turco: el modelo sirve como referencia comunitaria para experimentos de ajuste fino o evaluación de modelos en turco, dado su tamaño manejable y su licencia comunitaria.
- Despliegue en LM Studio para usuarios finales: la disponibilidad de cuantizaciones desde Q4_K_M hasta BF16 permite a usuarios sin conocimientos de infraestructura ejecutar el modelo mediante búsqueda directa en LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q4_K_M, 6,4 GB para Q5_K_M, 7,4 GB para Q6_K, 9,6 GB para Q8_0 y 18,1 GB para BF16 (tamaños de archivo; la VRAM real depende de la ventana de contexto y del backend).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 8 GB de VRAM o más; Q8_0 requiere al menos 10-12 GB; BF16 requiere GPU de 24 GB o superior.
- Cabe en GPU de consumo: sí, al menos las variantes Q4_K_M, Q5_K_M y Q6_K en tarjetas de 8-12 GB (estimación basada en el tamaño de los archivos, no confirmada por el autor).
- Opciones de despliegue: llama.cpp (`llama-server -hf merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M --jinja -c 8192`), Ollama (`ollama run hf.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF:Q4_K_M`), LM Studio (búsqueda por `merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF`).
- Latencia y throughput: no disponibles.
- Ajustes recomendados por el autor: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0`. En LM Studio se recomienda desactivar Repeat Penalty o fijarlo en 1.0, ya que el valor por defecto de 1.1 degrada notablemente la calidad de las respuestas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo compite en la categoría de modelos instructivos de ~9B parámetros en formato GGUF para ejecución local, pero no se han encontrado en la información disponible alternativas concretas con datos comparables de parámetros, contexto, rendimiento y licencia para establecer una tabla fiable.

## Limitaciones y advertencias

- Idioma: el modelo está orientado exclusivamente al turco (etiqueta `language: tr`); no se garantiza calidad en otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al derivar de un modelo base entrenado por TÜBİTAK BİLGEM y ajustado por un autor comunitario, pueden existir sesgos no evaluados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 9B, existe riesgo de alucinación, especialmente en dominios especializados.
- Licencia: Bilge Community License 1.0 (`bilge-community-1.0`); es una licencia "other" con términos específicos que deben revisarse en LICENSE, NOTICE y TRADEMARK.md antes de uso comercial. No se confirma en la información disponible si permite uso comercial sin restricciones.
- Relación con TÜBİTAK: el autor declara explícitamente que es un trabajo comunitario independiente y no está vinculado a TÜBİTAK ni a TÜBİTAK BİLGEM; no debe atribuirse al organismo oficial.
- Configuración sensible: el ajuste por defecto de Repeat Penalty en LM Studio (1.1) degrada la calidad; es necesario fijarlo en 1.0 o desactivarlo.
- Contexto: no se confirma la longitud máxima de contexto del modelo; el ejemplo de uso emplea 8192 tokens, pero podría no ser el límite real.
- Tamaño del repositorio: 329,4 GB en total, lo que implica descargar solo el archivo de cuantización deseado y no el repositorio completo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR-GGUF
- Modelo base (instruct): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
