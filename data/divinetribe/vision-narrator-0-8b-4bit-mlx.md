# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision-Narrator-0.8B-4bit-mlx es un modelo de visión-lenguaje (pipeline image-text-to-text) desarrollado por divinetribe, un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, orientado a asistencia visual accesible para personas ciegas y con baja visión. Resuelve el problema de responder preguntas concretas sobre una fotografía captada con el móvil y devolver la respuesta hablada, en lugar de generar descripciones genéricas de toda la escena. Es relevante porque demuestra que un modelo de aproximadamente 0,8B de parámetros, cuantizado a 4 bits, puede ejecutarse completamente en un dispositivo móvil (probado en un iPhone 14 Pro Max) sin conexión.

La versión v09 se reentrenó con preguntas reales del conjunto de datos VizWiz, mejorando de forma notable la capacidad de responder primero la pregunta planteada (65,8 % frente a 34,6 % en v08) y la tasa de acierto global en VizWiz (66,4 % frente a 46,1 %). La parte de visión no está cuantizada (se mantiene en precisión completa) mientras que la parte de lenguaje se cuantiza a 4 bits con cuantización afín de grupo 64.

El repositorio ocupa 1,3 GB, usa la librería mlx, tiene licencia Apache-2.0 y está publicado en inglés. La ficha siguiente recoge las especificaciones y métricas disponibles en la información de Hugging Face y la model card; los datos no proporcionados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language derivada de qwen3_5 (transformador multimodal: torre de visión + componente de lenguaje); el componente de lenguaje en 4 bits (cuantización afín, group size 64) y la torre de visión en precisión completa |
| Parametros totales | Aproximadamente 0,8B (modelo base Qwen/Qwen3.5-0.8B); el recuento exacto del ajuste no está verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afín, group size 64) en la parte de lenguaje; torre de visión sin cuantizar; tamaño aproximado del modelo: 620 MB; repo: 1,3 GB |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen3.5-0.8B (relación de ajuste fino) y sigue un esquema multimodal visión-lenguaje: una torre de visión procesa la imagen y un componente de lenguaje genera la respuesta. La cuantización se aplica solo al componente de lenguaje, a 4 bits con cuantización afín y tamaño de grupo 64; la torre de visión permanece en precisión completa porque, según la model card, comprimir la parte de visión degradaba la lectura precisa de importes (la cuantización a 8 bits de la visión bajaba la precisión al 96,2 % y la de 4 bits al 91,5 %). El entrenamiento incluye LoRA, según las etiquetas del modelo.

La versión v09 se reentrenó sobre preguntas reales de personas ciegas extraídas del conjunto de datos VizWiz (preguntas visuales de personas ciegas sobre fotos propias). El modelo se condiciona con dos system prompts, uno por modo: responder a una pregunta sobre una foto (modo ASK, primero la respuesta y después detalles breves) y describir una escena o documento. La model card indica que el modelo fue entrenado para decir explícitamente que no puede determinar la respuesta cuando la imagen no permite responder, en lugar de inventar. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, ni procesos de RLHF o DPO.

## Capacidades

- Contestar preguntas concretas sobre una imagen (visual question answering) priorizando la respuesta (sí/no, número, color, nombre, texto impreso) en una frase corta hablada.
- Descripción de escenas para orientación espacial (qué hay delante y dónde).
- Lectura orientada a documentos: identificar el tipo de documento, remitente, importe y consecuencia de no pagar (por ejemplo, facturas de servicios).
- Indicar "no lo puedo saber" ante fotos ilegibles o incompletas, en lugar de inventar (el 92,0 % de acierto en indicación de "no puedo saber" en fotos sin respuesta en VizWiz).
- Sugerir cómo mejorar la foto cuando no puede leer (por ejemplo, añadir luz o aplicar flash).
- Capacidades multilingües: solo inglés (en).
- Soporte de tool calling y de agentes: no disponible / no se documenta en la información proporcionada.
- Otros modos con system prompt (descripción de escena; consignas específicas), con salida de texto para locución.

## Casos de uso

- Asistencia a personas ciegas o con baja visión en tiempo real: la aplicación RealTime AI Cam apunta la cámara y pronuncia la respuesta a preguntas como "¿está encendida la luz?"; es adecuado porque el modelo responde primero y está entrenado con preguntas reales de VizWiz.
- Lectura de correspondencia y facturas: el modelo identifica remitente, importe y plazo en fotos de cartas o facturas (por ejemplo, "$81.13, due October 8th, 2026"), lo que permite saber qué pagar y cuándo sin visión.
- Orientación en interiores y manipulación de objetos: descripción de escenas según qué hay delante y a los lados (por ejemplo, una cama que bloquea el paso, una persona a la izquierda), útil para navegación asistida.
- Control de electrodomésticos y equipos: preguntas del tipo "¿hay una luz bajo Add Water?" o "¿está lleno este vaso?", con respuestas cortas y accionables.
- Captura guiada de documentos: cuando la foto está oscura, cortada o desenfocada, el modelo indica que no puede leer y pide recolocar la cámara o encender la luz; como caso de uso, un flujo de captura con reintentos puede usar estas indicaciones.
- Aplicaciones móviles offline: el modelo (unos 620 MB cuantizados) puede embeberse en una app nativa de Apple Silicon (iOS) y Android sin conexión, lo que es adecuado para entornos sin red o con privacidad estricta.
- Investigación y evaluación de VQA accesible: sirve como referencia pequeña y abierta (Apache-2.0) para probar el comportamiento en VizWiz, tanto en precisión como en la tasa de respuesta "No puedo saber".

## Benchmarks y rendimiento

La información disponible incluye resultados propios en el conjunto de validación de VizWiz (295 preguntas con imágenes excluidas del entrenamiento, puntuación estándar de VizWiz: acuerdo con 10 respuestas humanas). No se aportan MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

| Metrica | v08 | v09 |
|---|---|---|
| Precisión global | 46,1 % | 66,4 % |
| Preguntas de sí/no | 10,9 % | 62,5 % |
| Preguntas numéricas | 47,3 % | 61,3 % |
| Preguntas de otro tipo | 50,2 % | 60,7 % |
| "No puedo saber" correcto en fotos sin respuesta | 78,0 % | 92,0 % |
| Respuesta primero | 34,6 % | 65,8 % |
| Test de descripción (hechos correctos sobre 200) | 194/200 | 192/200 |

Para el resto de benchmarks no se han publicado resultados en la información disponible.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 620 MB el modelo cuantizado; el repositorio en total ocupa 1,3 GB. El tamaño exacto de VRAM no se indica y la información advierte de que el recuento de parámetros no está verificado, por lo que no se debe inferir la VRAM a partir de él.
- Prueba real reportada: ejecución completamente offline en un iPhone 14 Pro Max (Apple Silicon, 2022), lo que indica que cabe en hardware móvil.
- Apple Silicon: es el entorno objetivo (librería MLX). Los Mac con Apple Silicon y los dispositivos iOS son los principales candidatos.
- GPU de consumo: cabe previsiblemente en GPUs de consumo con 8 GB o menos, pero no se documentan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: mlx_vlm (load, generate y apply_chat_template); no se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Android: la app está publicada en Google Play, pero no se detallan los requisitos técnicos del backend Android ni su rendimiento.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada, ni de resultados de benchmarks de terceros que permitan situar a Vision-Narrator frente a alternativas. La model card solo compara con sus propias versiones (v08 y v09).

| Modelo | Parametros | Contexto | VizWiz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision-Narrator 0.8B 4-bit MLX (v09) | aprox. 0,8B | no disponible | 66,4 % (295 preguntas, reporte propio) | apache-2.0 | Hugging Face (repo mlx) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe ni específicamente en castellano.
- Riesgo de alucinación en documentos: aunque se entrenó para decir "no puedo saber", la precisión global de 66,4 % en VizWiz implica que cerca de un tercio de las respuestas quedan por debajo de lo aceptado; la lectura de importes y datos sensibles debe tratarse con cautela.
- Debilidad conocida: la dirección de ascensores (subir/bajar) no la determina con fiabilidad; la model card recomienda formular la pregunta como "¿qué flecha está encendida?".
- La parte de visión no está cuantizada, a diferencia del componente de lenguaje; comprimirla degrada la precisión.
- El recuento de parámetros no está verificado y no se deben inferir tamaños de pesos o VRAM a partir de él.
- Longitud de contexto no disponible; no se documentan comportamientos con documentos largos o múltiples imágenes.
- Licencia Apache-2.0: en principio permite uso comercial, pero sin la garantía habitual de que datos de entrenamiento o Validación de terceros no planteen reclamaciones; revisar los términos del modelo base Qwen3.5-0.8B y de VizWiz (uso de este último puede tener sus propias condiciones).
- La salida está orientada a frases cortas habladas; no es un capturador detallado ni un motor de razonamiento general.
- La model card contiene etiquetas de razonamiento (etiquetas think) en su ejemplo de prompt; el comportamiento exacto de razonamiento del modelo no está documentado.

## Enlaces

- [Modelo en Hugging Face: divinetribe/Vision-Narrator-0.8B-4bit-mlx](https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx)
- [Repositorio en GitHub: nicedreamzapp/RealTimeAICam](https://github.com/nicedreamzapp/RealTimeAICam)
- [Perfil del autor en GitHub: nicedreamzapp](https://github.com/nicedreamzapp)
- [Perfil del autor en Hugging Face: divinetribe](https://huggingface.co/divinetribe)
- [App Store (iPhone): RealTime AI Cam](https://apps.apple.com/us/app/realtime-ai-cam/id6751230739)
- [Google Play (Android): RealTime AI Cam](https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam)
- [VizWiz: tareas y conjuntos de datos](https://vizwiz.org/tasks-and-datasets/vqa/)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [arXiv:1802.08218](https://arxiv.org/abs/1802.08218)
- [arXiv:2002.08565](https://arxiv.org/abs/2002.08565)
