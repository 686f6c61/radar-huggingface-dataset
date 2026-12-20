# mradermacher/voltron-1.4-mini-abliterated-GGUF

## Resumen

Voltron 1.4 Mini Abliterated es un modelo de lenguaje de aproximadamente 1.990.945.600 parámetros (en torno a 2.000 millones) distribuido en formato GGUF por el usuario mradermacher, y derivado del modelo base strangehuman/voltron-1.4-mini-abliterated. El autor original no se identifica en la información disponible; la model card únicamente indica que se trata de una cuantización estática del modelo base publicado en Hugging Face. Los tags asociados (lfm3, liquid, voltron) sugieren que la arquitectura subyacente pertenece a la familia Liquid Foundation Models (LFM) de Liquid AI, aunque no se detalla la arquitectura exacta.

La variante "abliterated" indica que el modelo ha sido modificado mediante técnicas de abliteration, un procedimiento de edición de pesos que elimina o reduce la dirección de rechazo en el espacio de activaciones, con el objetivo de disminuir las negativas del modelo ante ciertas peticiones. El modelo está orientado a generación de texto, código y razonamiento, y se distribuye bajo licencia lfm1.0 con soporte únicamente para inglés.

Su relevancia práctica radica en que permite ejecutar un modelo de 2.000 millones de parámetros en hardware de consumo mediante cuantizaciones GGUF de entre 0,9 GB (Q2_K) y 4,1 GB (f16), lo que facilita su despliegue local con llama.cpp, Ollama o herramientas compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los tags sugieren familia Liquid/LFM3, sin detalle en la informacion proporcionada) |
| Parametros totales | 1.990.945.600 (~2.000 millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); versiones con imatrix disponibles en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones) y transformers para el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la documentación proporcionada. Los tags del repositorio incluyen "lfm3", "liquid" y "voltron", lo que apunta a la familia de modelos Liquid Foundation Models de Liquid AI, pero no se especifica si se trata de una arquitectura transformer, híbrida o basada en modelos de estado espacial (SSM). Tampoco se documentan el número de capas, la dimensión de los embeddings ni el mecanismo de atención.

Respecto al entrenamiento, la información disponible no incluye el volumen de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El único detalle técnico relevante es que el modelo ha pasado por un proceso de abliteration sobre el modelo base strangehuman/voltron-1.4-mini-abliterated, que modifica los pesos para suprimir la dirección de rechazo. La cuantización GGUF la realiza mradermacher con cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generación de texto en inglés orientada a conversación y tareas generales.
- Generación de código, según los tags "code" y "reasoning".
- Razonamiento de múltiples pasos, indicado por el tag "reasoning".
- Conversación multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Reducción de rechazos ante peticiones que un modelo alineado estándar declinaría, gracias al proceso de abliteration.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en un portátil o estación de trabajo con GPU de consumo usando la cuantización Q4_K_M (1,3 GB), gestionando diálogos multi-turno en inglés sin depender de servicios en la nube.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp u Ollama, permite autocompletar y explicar código sin enviar datos a terceros, adecuado para entornos donde no se permite salida de datos.
- Prototipado rápido de aplicaciones de razonamiento: con 2.000 millones de parámetros y cuantizaciones de 1,3 GB, es viable integrarlo en pipelines de pruebas para tareas de razonamiento ligero antes de escalar a modelos mayores.
- Investigación sobre alineación y abliteration: la variante abliterated permite estudiar el efecto de la supresión de la dirección de rechazo en el comportamiento del modelo, comparando respuestas frente al modelo base no modificado.
- Chatbots de dominio acotado en inglés: para casos donde se necesita un modelo pequeño, desplegable en CPU o GPU modesta, con respuestas conversacionales y sin requisitos de multilingüismo.
- Evaluación de cuantizaciones: el repositorio ofrece doce niveles de cuantización (desde Q2_K hasta f16), lo que permite medir el impacto de la cuantización en calidad y velocidad para un modelo de ~2B, útil en estudios de eficiencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,9 GB (Q2_K) y 4,1 GB (f16) solo para los pesos; añadir overhead de contexto KV, típicamente 0,5-1,5 GB adicionales según longitud de contexto y backend.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 6 GB o más de VRAM usando Q4_K_M o Q5_K_M; también es viable en CPU con llama.cpp gracias al tamaño reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A modo orientativo por tamaño (~2B parámetros, licencia abierta con restricciones, solo inglés):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voltron 1.4 Mini Abliterated (GGUF) | ~2.000 M | No disponible | lfm1.0 | Hugging Face (GGUF) |
| Alternativas de ~2B | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables; se indica "no disponible" para evitar afirmaciones sin respaldo.

## Limitaciones y advertencias

- El proceso de abliteration reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido inapropiado, sesgado o dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de ~2B parámetros, probablemente superior al de modelos de mayor tamaño; requiere validación en tareas factuales.
- Soporte únicamente en inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificar la configuración del modelo base.
- Licencia lfm1.0: es una licencia con restricciones (etiquetada como "other"), por lo que el uso comercial debe revisarse en el texto de la licencia antes de desplegar en producción.
- La model card del repositorio GGUF no documenta la arquitectura ni el entrenamiento del modelo base; la información sobre el modelo original debe consultarse en strangehuman/voltron-1.4-mini-abliterated.
- El repositorio tiene 0 likes y 1.489 descargas en el momento de la consulta; es un modelo de nicho sin validación comunitaria extensa.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/voltron-1.4-mini-abliterated-GGUF
- Modelo base: https://huggingface.co/strangehuman/voltron-1.4-mini-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/voltron-1.4-mini-abliterated-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#voltron-1.4-mini-abliterated-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
