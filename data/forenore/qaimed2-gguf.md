# Forenore/qAImed2-gguf

## Resumen

qAImed2 (marca SPARM/qAImed) es un modelo médico multimodal desarrollado por la empresa СП.АРМ (SP.ARM) a partir de `google/medgemma-2-26B-A4B-it`, es decir, sobre la arquitectura Gemma 4 en configuración MoE de 26B parámetros totales con unos 4B activos y variante instruction-tuned multimodal. El repositorio `Forenore/qAImed2-gguf` contiene únicamente los pesos cuantizados en GGUF para su uso con `llama.cpp` y Ollama; los pesos originales en safetensors (BF16) residen en el repositorio base `Forenore/qAImed2`.

La propuesta del modelo es ofrecer un asistente de imagen y texto orientado al ámbito sanitario (pipeline `image-text-to-text`), capaz de procesar entradas visuales junto con instrucciones en lenguaje natural y generar respuestas conversacionales. Al estar construido sobre un MoE con aproximadamente 3,8B parámetros activos, mantiene un coste de inferencia inferior al de un modelo denso de 26B, lo que facilita su despliegue en equipos sin GPU de gama alta.

El paquete GGUF incluye el modelo de lenguaje cuantizado en Q4_K_M (~16 GB) y un proyector de visión en BF16 (~1,2 GB), lo que permite ejecutar tanto consultas de solo texto como consultas con imágenes. La identidad del modelo está personalizada mediante un chat template adaptado de Gemma 4 que lo presenta como qAImed, desarrollado por СП.АРМ.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4, transformer MoE multimodal (image-text-to-text); la familia se etiqueta como `gemma4`, derivada de MedGemma 2 |
| Parámetros totales | 25.233.142.046 (~25,2B) según metadatos del Hub |
| Parámetros activos | ~3,8B (según la model card, MoE) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de ejecución (`-c 32768`); el máximo nativo no se detalla |
| Tipos de cuantización | Q4_K_M (publicada en este repo); la model card indica que pueden generarse otras como Q8_0, F16 o BF16 mediante reconversión |
| Idiomas soportados | No disponible (el campo de idiomas no está informado en el Hub) |
| Licencia | `other` — Health AI Developer Foundations (https://developers.google.com/health-ai-developer-foundations/terms) |
| Formato de pesos | GGUF (`qAImed2-Q4_K_M.gguf` y `mmproj-BF16.gguf`); safetensors BF16 en el repo base `Forenore/qAImed2` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en variante MoE (Mixture of Experts) de 26B parámetros totales con aproximadamente 4B activos por token, y añade un codificador de visión más un proyector `mmproj` para el procesamiento conjunto de imagen y texto. El pipeline declarado es `image-text-to-text`, con soporte de plantilla de chat conversacional y modo de razonamiento ("thinking") propio de Gemma 4, gestionado en `llama.cpp` mediante el canal de razonamiento y la etiqueta `channel` de cierre del bloque.

No se dispone de información en la documentación proporcionada sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Tampoco se detalla el proceso de ajuste que СП.АРМ aplicó sobre el modelo base `google/medgemma-2-26B-A4B-it` para llegar a qAImed2. La model card sí documenta los metadatos de marca grabados en el GGUF (`general.organization = SP.ARM`, `sparm.model.family = SPARM/qAImed`) y un `tokenizer.chat_template` adaptado de Gemma 4 con la identidad qAImed.

## Capacidades

- Generación de texto conversacional y de tipo asistente médico.
- Comprensión de imágenes combinada con instrucciones de texto (pipeline `image-text-to-text`), con soporte para hasta 1120 tokens de imagen por entrada cuando se configura `--image-max-tokens 1120`.
- Modo de razonamiento ("thinking"), activable o desactivable mediante `enable_thinking` en `chat_template_kwargs` o el flag `--reasoning`, con opción de presupuesto de tokens de razonamiento (`--reasoning-budget`).
- Soporte de conversaciones multi-turno mediante chat template embebido en los metadatos GGUF (`--jinja`).
- Integración con servidor OpenAI-compatible de `llama.cpp` (`llama-server`).
- Capacidad de ejecución en CPU gracias al diseño MoE con ~3,8B parámetros activos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente; el modo thinking está disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- **Asistencia en revisión de imágenes médicas**: el modelo recibe una imagen (por ejemplo, una radiografía) junto con una pregunta o instrucción clínica y genera una descripción o respuesta orientativa. El límite configurable de tokens de imagen permite aumentar el detalle para estudios que lo requieran.
- **Triaje conversacional en servicios sanitarios**: conversaciones multi-turno con el paciente donde se recogen síntomas en texto y, si procede, se adjunta documentación visual; el contexto de 32.768 tokens permite mantener historiales largos.
- **Soporte a la lectura de documentación clínica escaneada**: interpretación de recetas, informes o etiquetas en imagen combinada con preguntas de texto para extraer información estructurada.
- **Asistente de formación para personal sanitario**: generación explicativa de conceptos médicos y discusión de casos en modo texto, con la posibilidad de adjuntar esquemas o diagramas.
- **Prototipado de aplicaciones sanitarias en local**: al publicarse en GGUF Q4_K_M (~16 GB), es posible desplegar un servicio OpenAI-compatible con `llama-server` en infraestructura clínica sin enviar datos a la nube.
- **Entornos con recursos limitados**: el diseño MoE (~3,8B activos) permite ejecución en CPU o en GPU de gama media, útil para pruebas y validaciones internas antes de escalar a infraestructura mayor.
- **Integración con Ollama**: distribución del modelo a desarrolladores mediante Modelfile, con identidad configurable vía `SYSTEM`, para prototipado rápido en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **Cuanto Q4_K_M publicado**: ~16 GB para el archivo principal más ~1,2 GB del proyector de visión en BF16, lo que suma aproximadamente 17,2 GB de almacenamiento.
- **VRAM estimada**: no se ha publicado una cifra oficial; por el tamaño del archivo Q4_K_M, se necesitaría del orden de esa cifra más la sobrecarga de contexto para una carga completa en GPU. Ejecución en memoria del sistema es viable sin GPU, dado el diseño MoE con ~3,8B activos.
- **GPU recomendadas**: no se especifican modelos concretos en la documentación. El uso de `-ngl 99` permite descargar todas las capas a GPU cuando la VRAM lo permita; en caso contrario, la ejecución híbrida GPU/CPU es compatible con `llama.cpp`.
- **GPU de consumo**: no se confirma una GPU de consumo específica. Por tamaño de pesos (~16 GB), tarjetas con 24 GB de VRAM son el mínimo razonable para carga completa; en configuraciones con menos VRAM, la ejecución parcial con `-ngl` y respaldo en CPU es la vía práctica.
- **Opciones de despliegue**: `llama.cpp` (master de diciembre de 2026 o posterior, con soporte de arquitectura `gemma4`), `llama-server` OpenAI-compatible, `llama-cli`, Ollama mediante Modelfile; también vLLM o Transformers usando los safetensors del repo base, aunque esos flujos no están documentados en esta model card.
- **Latencia y throughput**: no se han publicado cifras. La model card únicamente señala que el MoE con ~3,8B activos "funciona en CPU visiblemente más rápido que un modelo denso de 26B", sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forenore/qAImed2-gguf | ~25,2B totales, ~3,8B activos (MoE) | Hasta 32.768 en ejemplos | Imagen y texto | Health AI Developer Foundations (other) | GGUF en Hub; safetensors en `Forenore/qAImed2` |
| google/medgemma-2-26B-A4B-it | ~26B totales, ~4B activos (MoE) | No disponible en la información | Imagen y texto | Licencia de Google (presentada como modelo base) | Pesos originales en Hub de Google |
| Forenore/qAImed2 | 25.233.142.046 según metadatos | No disponible | Imagen y texto | Health AI Developer Foundations | Safetensors BF16 |

Las alternativas equivalentes en la misma categoría médica no están documentadas en la información proporcionada; la comparación más directa posible es con el modelo base `google/medgemma-2-26B-A4B-it` y con el repositorio sin cuantizar `Forenore/qAImed2`. No se indican cifras de rendimiento comparativas.

## Limitaciones y advertencias

- **Uso médico no validado**: la información disponible no documenta validaciones clínicas, estudios longitudinales ni evaluación regulatoria del modelo. No debe utilizarse como herramienta de diagnóstico ni sustituir juicio clínico profesional.
- **Sesgos**: no disponibles.
- **Riesgo de alucinación**: no se ha cuantificado; los modelos generativos médicos son propensos a respuestas plausibles pero incorrectas, por lo que el resultado requiere supervisión humana.
- **Idiomas**: el campo de idiomas no está informado en el Hub; no se garantiza cobertura de castellano ni de otros idiomas.
- **Contexto**: los ejemplos muestran 32.768 tokens, pero el máximo nativo del modelo y el comportamiento con ventanas muy largas no están documentados.
- **Modo thinking**: en versiones recientes de `llama.cpp` con `--jinja`, el servidor puede emitir primero contenido en `reasoning_content` y dejar `content` vacío hasta que la etiqueta de cierre de bloque aparece. En aplicaciones que consuman la salida de forma directa debe considerarse desactivar el modo (`enable_thinking: false`) o acotar el presupuesto de razonamiento.
- **Tokens de imagen**: el valor por defecto de `llama.cpp` es 280 tokens por imagen, frente a los 1120 que soporta el modelo; sin subir `--image-max-tokens` se pierde detalle en imágenes médicas.
- **Compatibilidad**: la arquitectura `gemma4` solo es reconocida por compilaciones de `llama.cpp` master de diciembre de 2026 o posteriores; versiones anteriores no cargarán el modelo.
- **Licencia**: restringida al marco Health AI Developer Foundations de Google; el uso comercial está sujeto a los términos enlazados y no a una licencia permisiva genérica. Conviene revisar las condiciones antes de producción.
- **Repositorio recién creado**: sin descargas ni "likes" en el momento de la consulta; el soporte de la comunidad y la estabilidad de la publicación no están consolidados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Forenore/qAImed2-gguf
- Repositorio base (safetensors): https://huggingface.co/Forenore/qAImed2
- Modelo base original: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
