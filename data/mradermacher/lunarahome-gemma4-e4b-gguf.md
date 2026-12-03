# mradermacher/LunaraHome-Gemma4-E4B-GGUF

## Resumen

LunaraHome-Gemma4-E4B es un modelo de lenguaje derivado de la familia Gemma 4, especializado en la integración con asistentes domóticos como Home Assistant y Music Assistant y en el uso intensivo de tool calling. Lo desarrolla Maxinger15 y esta version concreta la publica mradermacher como cuantizaciones GGUF estáticas del modelo original, lo que permite ejecutarlo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo parte de una arquitectura transformer de tipo Gemma 4 con aproximadamente 7.460 millones de parámetros totales (7,46 B), según los pesos en safetensors del repositorio. La etiqueta "E4B" del nombre sugiere una variante eficiente de la familia Gemma 4, aunque la model card no detalla la configuración exacta de atención ni el número de capas. El modelo resultante es un merge de LoRA sobre la base, orientado a conversaciones con llamadas a herramientas en alemán e inglés.

Su relevancia práctica radica en que ofrece un modelo compacto, con licencia Apache 2.0 y cuantizaciones que van desde 4,5 GB (Q2_K) hasta 15 GB (f16), pensado para desplegar asistentes de voz y automatización del hogar en hardware de consumo. La disponibilidad de un fichero mmproj indica soporte multimodal (vision), lo que amplía su utilidad en escenarios domóticos con cámaras o capturas de pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles de capas y atención no disponibles |
| Parametros totales | 7.463.013.674 (7,46 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Maxinger15/LunaraHome-Gemma4-E4B, un modelo de la familia Gemma 4 con 7,46 B de parámetros totales. La model card del repositorio cuantizado no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros). La etiqueta "lora-merged" indica que el modelo publicado incorpora un adaptador LoRA fusionado en los pesos base, presumiblemente entrenado para tareas de asistencia domótica y tool calling en Home Assistant y Music Assistant.

La versión de mradermacher es una conversión a GGUF mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin recalibración por imatrix en este repositorio; las cuantizaciones ponderadas/imatrix se publican en un repositorio separado. Se incluyen ficheros mmproj para el proyector multimodal, lo que confirma que el modelo conserva capacidad de visión. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en aleman e ingles.
- Tool calling / function calling, con etiquetas explícitas para Home Assistant y Music Assistant.
- Integración con asistentes domóticos: control de dispositivos, automatizaciones y reproducción de música mediante herramientas.
- Capacidad multimodal de visión, gracias a los ficheros mmproj incluidos (Q8_0 y f16).
- Razonamiento multi-paso orientado a la resolución de intenciones del usuario y selección de herramientas.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su uso detrás de APIs compatibles con OpenAI.
- No se documentan capacidades de audio, thinking mode explícito ni matemáticas avanzadas.

## Casos de uso

- Asistente de voz para el hogar: el modelo interpreta órdenes en lenguaje natural y las traduce en llamadas a herramientas de Home Assistant para encender luces, ajustar termostatos o consultar sensores.
- Control de reproducción musical: integración con Music Assistant para pausar, cambiar de pista o seleccionar listas mediante tool calling, adecuado por su entrenamiento específico en este dominio.
- Automatizaciones conversacionales: generación de reglas y escenas a partir de descripciones del usuario, aprovechando el razonamiento multi-paso para encadenar acciones.
- Asistente local en Raspberry Pi o mini-PC: con cuantizaciones Q4_K_S o Q4_K_M (5,3-5,4 GB) puede ejecutarse en hardware de consumo y mantener la privacidad de los datos del hogar.
- Atención al cliente en aleman e ingles: conversaciones multi-turno con soporte de herramientas para consultar estado de pedidos o abrir incidencias, aunque el contexto máximo no está documentado.
- Procesamiento de imágenes de cámaras domésticas: el proyector multimodal permite describir o interpretar capturas dentro de flujos de automatización.
- Prototipado de agentes con APIs compatibles: al ser endpoints_compatible, puede conectarse a frameworks de agentes que esperan una interfaz tipo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (5,4 GB de fichero más overhead de contexto); unos 4,5-5 GB con Q2_K/Q3_K_S; unos 8-9 GB con Q8_0; unos 15-16 GB con f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100 o H100 para despliegues concurrentes en f16.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q2_K a Q4_K_S; Q4_K_M y Q5_K_M requieren 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LunaraHome-Gemma4-E4B (este) | 7,46 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en Home Assistant y tool calling; de/en |
| Gemma 4 base (familia) | no disponible | no disponible | no disponible | safetensors | Modelo generalista del que deriva |
| Modelos domóticos de 7-8 B con tool calling | no disponible | no disponible | variable | GGUF | Alternativas genéricas; no se dispone de datos concretos verificables |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks y contexto del modelo base no están publicados en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no está especificada, lo que impide planificar conversaciones largas con garantías.
- Riesgo de alucinación inherente a los modelos de 7 B, especialmente en tool calling con esquemas complejos.
- El entrenamiento específico en Home Assistant y Music Assistant puede reducir su rendimiento en dominios generales frente a modelos base no especializados.
- Las cuantizaciones Q2_K y Q3_K_M tienen pérdida de calidad notable; para producción se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Gemma 4 por si imponen restricciones adicionales de uso.
- No hay información sobre sesgos específicos ni sobre el proceso de alineación del modelo.
- El repositorio tiene muy poca tracción (1 like), por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LunaraHome-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/Maxinger15/LunaraHome-Gemma4-E4B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/LunaraHome-Gemma4-E4B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#LunaraHome-Gemma4-E4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
