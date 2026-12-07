# ggml-org/Qwen4-35B-A3B-GGUF-wip

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La versión aquí descrita es una conversión a GGUF realizada por ggml-org, pensada para su ejecución en llama.cpp y en el ecosistema de herramientas locales (Llama app, Ollama y derivados). El modelo combina procesamiento de texto e imagen bajo un pipeline image-text-to-text, lo que lo sitúa en la categoría de modelos vision-language con activación dispersa.

La arquitectura emplea 35.000 millones de parámetros en total con aproximadamente 3.000 millones activos por token, distribuidos en 256 expertos enrutados más un experto compartido por capa, e incorpora una capa MTP (multi-token prediction) orientada a decodificación especulativa. El repositorio incluye cuantizaciones Q8_0, Q4_K_M y Q2_K, junto con un proyector multimodal (mmproj) en Q8_0 y sidecars MTP para acelerar la generación.

Su relevancia actual radica en que permite desplegar un modelo MoE multimodal de 35B con licencia Apache 2.0 en hardware de consumo, gracias a la combinación de cuantización agresiva, lazy-loading de la tabla PLE n-gram y decodificación especulativa nativa. El repositorio acumula más de 1,1 millones de descargas, lo que refleja una adopción amplia en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con 256 expertos enrutados + 1 compartido por capa, capa MTP y hyper-connections |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base); 35B nominales en la denominación |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K (expertos gate/up en Q2_K, down en Q4_K), IQ4_NL para tabla PLE, BF16 para hyper-connections y sidecars MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos: cada capa contiene 256 expertos enrutados más un experto compartido, de modo que solo una fracción reducida de parámetros se activa por token (~3B de 35B nominales). Incorpora además una capa de multi-token prediction (MTP) que actúa como cabecera auxiliar para decodificación especulativa, y utiliza hyper-connections en lugar de conexiones residuales convencionales, mantenidas en BF16 en esta conversión. El componente multimodal se materializa en un proyector (mmproj) cuantizado a Q8_0 que conecta el codificador visual con el tronco del lenguaje.

La conversión a GGUF ha sido realizada automáticamente con la herramienta ggml-org/convert. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Una innovación destacable de esta conversión es la tabla PLE n-gram de 20B, cuantizada a IQ4_NL y cargada de forma perezosa desde disco bajo `--lazy-mode auto`, lo que evita que resida en RAM y reduce sustancialmente el consumo de memoria. Los tensores no-expertos (embeddings, atención, expertos compartidos y PLE) se conservan en Q8_0 para preservar calidad.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text), incluyendo descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP y los sidecars incluidos (BF16, Q8_0, Q4_0).
- Ejecución local en llama.cpp con soporte `qwen4_moe` (requiere build con el PR correspondiente).
- Integración con la app Llama y con `llama serve` mediante descarga directa desde Hugging Face.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con contexto multimodal: desplegado vía `llama serve`, permite mantener diálogos multi-turno en los que el usuario adjunta imágenes (capturas, diagramas, fotos) y el modelo responde combinando información visual y textual.
- Análisis de documentos escaneados en estación de trabajo: con la cuantización Q4_K_M y el mmproj Q8_0, se puede procesar facturas, formularios o capturas y extraer información estructurada sin depender de la nube.
- Prototipado rápido de aplicaciones vision-language: la disponibilidad de GGUF y la integración con la app Llama facilitan validar ideas de producto en local antes de escalar a infraestructura.
- Generación asistida en entornos con GPU de consumo: la combinación de MoE con 3B activos y cuantización Q4_K_M permite ejecutar el modelo en GPUs de gama alta para consumidores, útil para demos y desarrollo.
- Investigación en decodificación especulativa: los sidecars MTP incluidos permiten experimentar con técnicas de aceleración de inferencia y medir su impacto en latencia y throughput.
- Despliegue en pipelines de CI/CD para evaluación de modelos: el formato GGUF y la compatibilidad con llama.cpp permiten automatizar pruebas de calidad y regresión sobre el modelo en entornos controlados.
- Servicio de atención al cliente autoalojado con requisitos de privacidad: al ejecutarse en hardware propio y con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Q8_0 requiere del orden de 35-40 GB; Q4_K_M en torno a 20-24 GB; Q2_K aproximadamente 12-15 GB. Estas cifras son estimaciones a partir del tamaño nominal y deben validarse con la build concreta de llama.cpp.
- La tabla PLE n-gram de 20B se carga de forma perezosa desde disco (`--lazy-mode auto`), por lo que no ocupa RAM residente de forma permanente, pero sí requiere espacio en disco y ancho de banda de E/S.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 sin compromisos; RTX 4090 (24 GB) para Q4_K_M; GPUs con 12-16 GB para Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M y en GPUs de 12-16 GB con Q2_K, asumiendo que el resto del sistema tenga RAM suficiente para el offloading.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen4_moe`, PR #33626), app Llama, `llama serve`. Compatibilidad con vLLM, TGI u Ollama no está confirmada en la información proporcionada.
- Latencia y throughput: no disponibles. La presencia de MTP y sidecars de decodificación especulativa sugiere mejoras frente a generación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 55,5B (35B nominales) | ~3B | no disponible | Apache 2.0 | GGUF | MoE multimodal con MTP y PLE n-gram |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas en la documentación proporcionada |

## Limitaciones y advertencias

- Repositorio marcado como WIP (work in progress): la conversión puede sufrir cambios y no debe asumirse estabilidad de artefactos.
- Requiere una build específica de llama.cpp con soporte `qwen4_moe`; las builds estándar no cargarán el modelo.
- La cuantización Q2_K degrada la calidad de forma notable en los expertos gate/up; para producción se recomienda Q4_K_M o superior.
- El lazy-loading de la tabla PLE implica dependencia de disco: en sistemas con almacenamiento lento puede aumentar la latencia del primer token.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento visual o matemático complejo; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe sin datos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los artefactos derivados deben cumplir las condiciones del autor original (Qwen); conviene revisar la model card del modelo base.
- La información de benchmarks, contexto y capacidades de tool calling no está disponible, lo que limita la evaluación previa a producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-wip
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Matriz de calibración para Q2_K: https://huggingface.co/pcuenq/qwen4-imatrix
- PR de llama.cpp con soporte `qwen4_moe`: https://github.com/ggml-org/llama.cpp/pull/33626
- Herramienta de conversión: https://github.com/ggml-org/convert
- App Llama: https://llama.app
