# mradermacher/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen
Qwen3-ASR-0.6B-Cantonese-HK es un modelo de reconocimiento automático del habla (ASR, speech-to-text) de 0,6 B de parámetros y especializado en cantonés de Hong Kong (yue-HK), con soporte para cambio de código entre cantonés, mandarín/chino y inglés. Está basado en la familia Qwen3-ASR de 0,6 B de parámetros y el autor del modelo base (koelony) lo ha adaptado al dominio lingüístico del cantonés, incluyendo *hotwords* y *code-switching*. Esta ficha corresponde a los cuantizados GGUF publicados por mradermacher a partir de ese modelo base, lo que permite ejecutarlo con llama.cpp y herramientas compatibles en hardware de muy baja capacidad.

El modelo resuelve un problema específico y poco cubierto por los ASR comerciales: la transcripción fiable de conversaciones informales en cantonés de Hong Kong, menús y jerga local, discursos con mezcla de inglés y cantonés, y dominios con vocabulario técnico o de producto que requiere el uso de listas de *hotwords*. Al tener únicamente 0,6 B de parámetros, su huella es mínima (los cuantizados GGUF rondan entre 0,4 y 0,7 GB) y puede ejecutarse en local en CPU, portátiles o GPU de consumo, algo relevante para desarrolladores que necesitan transcripción privada de audio en dispositivos sin acceso a la API de un proveedor externo.

La relevancia de esta ficha radica en la combinación de tres factores: licencia Apache 2.0 (uso comercial sin restricciones relevantes), soporte de los formatos GGUF/Q4–Q8 con archivo *mmproj* para el codificador multimodal de audio, y una ventana de idiomas dedicada al cantonés que no suele estar bien cubierta en los ASR generalistas ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio a texto (codificador de audio + modelo Qwen3-0,6 B, del tipo *Qwen3-ASR*); tipo exacto de codificador no disponible |
| Parametros totales | 596.049.920 (≈0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; adicionalmente archivos mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (inglés); soporta *code-switching* entre ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base koelony/Qwen3-ASR-0.6B-Cantonese-HK) |

## Arquitectura y entrenamiento
El modelo es un ASR encoder-decoder con un codificador de audio que consume espectrogramas o representaciones del audio y un decode Qwen3 de 0,6 B de parámetros que genera la transcripción por tokens. La model card no detalla la arquitectura exacta del codificador (p. ej., Whisper-like o Conformer) ni si se aplica destilación desde un Qwen3-ASR mayor; los tags del Hub solo indican `qwen3-asr` y la información de arquitectura detallada no está publicado en los datos disponibles.

Tampoco se han publicado números de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO o etapas de alineación. Sí constan en la model card dos características específicas del modelo base: soporte de *code-switching* (mezcla de cantonés, mandarín e inglés dentro del mismo enunciado) y soporte de *hotwords* (listas de palabras clave que se sesgan durante la decodificación para mejorar la transcripción de nombres propios, productos o terminología). El cuantizado de mradermacher incluye archivos `mmproj` para el codificador multimodal de audio, que en la práctica son obligatorios para usar estos GGUF como modelo ASR.

## Capacidades
- Reconocimiento automático del habla (speech-to-text) para cantonés de Hong Kong (`yue-HK`).
- Mezcla de idiomas (*code-switching*) entre cantonés, chino y inglés en una misma frase.
- Soporte de *hotwords* para sesgar la decodificación hacia vocabulario específico (marcas, nombres, términos técnicos).
- Transcripción orientada a dominio conversacional (tags `conversational` en el Hub).
- Inferencia en local sobre GGUF mediante llama.cpp y derivados.
- Compatibilidad con endpoints del Hub (tag `endpoints_compatible`).
- Capacidad multilingüe limitada a `yue`, `zh` y `en`; no se declara soporte para castellano ni para otros idiomas.
- No se anuncia de forma explícita capacidad de razonamiento, tool calling, agentes, visión ni generación de imágenes; la tarea principal es transcripción.

## Casos de uso
- **Transcripción de reuniones y llamadas en Hong Kong**: el modelo está entrenado para cantonés de Hong Kong y code-switching, por lo que puede transcribir conversaciones reales entre hablantes que mezclan cantonés, mandarín e inglés sin necesidad de pasar por dos modelos independientes.
- **Subtitulado de contenido audiovisual local**: generación de subtítulos para vídeos de YouTube, podcasts y retransmisiones dirigidas al mercado de Hong Kong, bien de forma batch o como pipeline post-proceso.
- **Atención al cliente telefónica en banca y seguros de HK**: el soporte de *hotwords* permite sesgar el reconocimiento hacia nombres de productos financieros, sucursales y códigos de cliente, lo que reduce errores en transcripciones de call centers.
- **Dictado en dispositivos sin conexión**: al ser un 0,6 B cuantizado a Q4 (~0,5 GB), puede ejecutarse en una app de escritorio o en un dispositivo móvil sin enviar audio a la nube, útil en entornos con requisitos de privacidad.
- **Anotación de corpus lingüísticos cantonés**: transcripción automática de entrevistas y grabaciones de campo para proyectos de investigación en lingüística o sociolingüística, con coste casi nulo de cómputo.
- **Pipelines de accesibilidad en streaming**: transcripción en tiempo real de eventos o clases en universidades de Hong Kong, donde el contenido se imparte en cantonés e inglés simultáneamente.
- **Verificación de calidad en grabaciones de contact centers**: transcribir grandes volúmenes de audio de forma local para auditar cumplimiento normativo, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye WER por idioma, ni comparaciones con Whisper, Qwen2-Audio o MACRO; los tags del Hub solo indican la familia y los idiomas, sin métricas. No se ha localizado información sobre MMLU, HumanEval, GSM8K u otras evaluaciones (que, por ser un modelo ASR, no serían de todas formas aplicables).

## Requisitos de hardware
- **VRAM estimada en inferencia**: entre ~0,5 GB (Q4_K_M) y ~0,7 GB (Q8_0) para los pesos del modelo ASR; a eso hay que sumar el archivo *mmproj* (~0,3–0,5 GB) y la memoria intermedia del codificador de audio, por lo que el pico total ronda 1–1,5 GB en Q4–Q8. En Q2_K, Q3_K_S o Q3_K_M cabe por debajo de 1 GB en total.
- **GPU recomendadas**: cualquier GPU consumer con 2 GB de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4060, RTX 4090). Para inferencia de mayor throughput, A100/H100 obviamente soportan el modelo, pero son sobredimensionadas para un 0,6 B.
- **Cabe en GPU de consumo**: sí; el modelo cabe en cualquier GPU consumer actual y también en la mayoría de iGPU (Intel Arc, Apple Silicon) con cuantización Q4_K_M o inferior.
- **Opciones de despliegue**: llama.cpp, llama-cpp-python, Ollama (con Modelfile + *mmproj*), servidores compatibles con GGUF, y `transformers` sobre el modelo base safetensors. No consta soporte en vLLM o TGI para esta variante GGUF concreta (vLLM puede cargar el modelo base en safetensors).
- **Latencia y throughput**: no disponibles en la información proporcionada. En un 0,6 B cuantizado a Q4 se espera un throughput elevado en GPU consumer, pero no hay números oficiales en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| **Qwen3-ASR-0.6B-Cantonese-HK (mradermacher GGUF)** | ~0,6 B | yue, zh, en | Apache 2.0 | no disponible | GGUF + mmproj | Hugging Face, 561 descargas, 0 likes |
| Qwen3-ASR-0.6B (base, koelony) | ~0,6 B | presumiblemente yue, zh, en | Apache 2.0 | no disponible | safetensors | Hugging Face (base del modelo) |
| Whisper-large-v3 | 1,55 B | 99 idiomas, cantonés cubierto de forma indirecta | MIT | 30 s de audio por segmento | safetensors, GGUF | Abierto, ampliamente desplegado |
| Wh whisper-small (Cantonese) | ~244 M | multi | MIT | 30 s por segmento | safetensors | Abierto, pero rendimiento limitado en cantonés de HK |
| Qwen2-Audio-7B | 7 B | multilingüe | Apache 2.0 | no disponible | safetensors | Abierto, pero no especializado en yue-HK |

En la categoría ASR de <1 B orientado a cantonés de Hong Kong, la oferta abierta es limitada: Whisper-small y Whisper-medium cubren cantonés de forma genérica, pero no están ajustados a jerga ni a *code-switching* sistemático. La ventaja declarada de este modelo es la combinación de tamaño mínimo, idioma específico y soporte explícito de *hotwords*.

## Limitaciones y advertencias
- **Riesgo de alucinación y transcripción errónea**: como todo ASR, el modelo puede insertar palabras no pronunciadas o "inventar" transcripciones plausibles en audio con ruido, música o solapamiento de voces. No se aportan métricas de WER en la model card.
- **Cobertura lingüística restringida**: no se declara soporte para castellano ni para idiomas distintos de `yue`, `zh` y `en`. Forzar otros idiomas puede degradar la calidad sin garantía.
- **Dependencia del archivo mmproj**: es obligatorio cargar el archivo `mmproj` correspondiente junto al GGUF del modelo; si se omite, el modelo ASR no funciona correctamente. Asegurarse de descargar `mmproj-Q4` o `mmproj-f16` según el caso.
- **Cuantizaciones de baja precisión**: Q2_K y Q3_K_M pueden degradar de forma notable la precisión del reconocimiento; para producción se recomienda Q4_K_M o Q5_K_M como mínimo, y Q6_K/Q8_0 cuando el margen de VRAM lo permita.
- **Sin cuantizaciones ponderadas (imatrix)**: la model card indica que el autor no ha publicado (por ahora) cuantizaciones ponderadas; las estáticas son la única opción oficial del repo.
- **Documentación escasa**: no hay información sobre contexto máximo, pasos de entrenamiento, dataset ni métricas; antes de llevar el modelo a producción conviene evaluar WER manualmente sobre un conjunto de validación en cantonés de HK.
- **Licencia**: Apache 2.0 permite uso comercial y modificación; se recomienda mantener el aviso de copyright y la mención al modelo base `koelony/Qwen3-ASR-0.6B-Cantonese-HK`.
- **Metadatos de uso**: el modelo tiene 561 descargas y 0 likes en el momento de la ficha, por lo que la comunidad de validación es pequeña y conviene hacer pruebas propias antes de adoptarlo.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo base (koelony): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Página de descarga y vista general de mradermacher para este modelo: https://hf.tst.eu/model#Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Repositorio de peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa patrocinadora del cuantizado: https://www.nethype.de/
