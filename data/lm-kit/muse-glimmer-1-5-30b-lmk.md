# lm-kit/muse-glimmer-1.5-30b-lmk

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por meta-models y empaquetado para el ecosistema LM-Kit por el usuario lm-kit. El repositorio `lm-kit/muse-glimmer-1.5-30b-lmk` distribuye un archivo LMK que agrupa el modelo oficial cuantizado en INT4 Q4_K junto con su proyector de visión correspondiente, sin recuantización adicional y sin drafter especulativo. Adicionalmente incluye dos archivos GGUF en BF16 procedentes de ggml-org como opción de precisión completa.

El modelo cuenta con 27.854.794.240 parámetros según los metadatos del Hub y declara una longitud de contexto de hasta 1.048.576 tokens, lo que lo sitúa en la categoría de contexto largo. Su relevancia actual radica en que combina visión, tool calling y ventanas de contexto de un millón de tokens en un formato listo para despliegue mediante el SDK de LM-Kit, orientado a aplicaciones conversacionales y agentes.

La licencia es Apache 2.0 y el tamaño total del repositorio es de 76,9 GB, reflejo de la inclusión simultánea del paquete INT4 y de los GGUF BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | INT4 Q4_K (paquete LMK); BF16 (GGUF de ggml-org) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LMK (archivo `muse-glimmer-1.5-30b-INT4-Q4_K.lmk`), GGUF |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible el detalle de la arquitectura interna (tipo de transformer, mecanismos de atención, si emplea mezcla de expertos o arquitectura híbrida). Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se documenta es que el modelo es multimodal con pipeline `image-text-to-text`, incluye un proyector de visión emparejado y soporta llamadas paralelas mediante ATEM en las builds de LM-Kit que lo implementan. El paquete LMK no incorpora drafter especulativo, por lo que no hay decodificación especulativa en esta distribución. La ventana de contexto declarada alcanza 1.048.576 tokens, aunque el autor recomienda seleccionar un contexto de trabajo menor en función del hardware.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante proyector de visión emparejado.
- Tool calling / function calling, según las etiquetas del repositorio.
- Llamadas paralelas a herramientas mediante ATEM (requiere una build de LM-Kit compatible con el proyector de Muse Glimmer 1.5).
- Contexto extendido de hasta 1.048.576 tokens, adecuado para documentos largos y conversaciones con historial extenso.
- Integración nativa con el SDK de LM-Kit (C#), con carga por identificador de modelo (`muse-glimmer-1.5:30b`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente conversacional con historial extenso: el modelo puede mantener diálogos multi-turno con hasta 1.048.576 tokens de contexto, lo que permite conservar conversaciones muy largas o documentos de referencia completos sin truncar.
- Análisis de documentos con imágenes: gracias al pipeline image-text-to-text y al proyector de visión, se pueden procesar capturas, diagramas o páginas escaneadas junto con texto para extraer información estructurada.
- Agentes con uso de herramientas: el soporte de tool calling y de llamadas paralelas ATEM permite construir agentes que consulten varias APIs en una misma iteración.
- Automatización de flujos en aplicaciones .NET: el SDK de LM-Kit en C# facilita integrar el modelo en aplicaciones de escritorio o servicios empresariales sin salir del ecosistema .NET.
- Procesamiento de contratos o expedientes largos: con un millón de tokens de contexto se pueden analizar documentos extensos completos en una sola pasada para resumen, extracción de cláusulas o preguntas y respuestas.
- Soporte técnico multimodal: combinando visión y tool calling, el modelo puede recibir una captura de error del usuario, consultar una base de conocimiento mediante herramientas y generar una respuesta con pasos de resolución.
- Generación asistida en pipelines de datos: al ser compatible con endpoints, puede desplegarse detrás de una API compatible con OpenAI para tareas de enriquecimiento de datos con texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de ~27,9 mil millones de parámetros en INT4 Q4_K ocupa del orden de 15-17 GB solo en pesos, a lo que hay que sumar el proyector de visión, la caché KV y el overhead de runtime; en BF16 los pesos rondan los 55 GB.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el paquete INT4 es apto para GPU de 24 GB (RTX 4090, A5000) con contexto moderado; para contexto muy largo o BF16 se requerirían A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: el paquete INT4 Q4_K es viable en tarjetas de 24 GB si se reduce el contexto de trabajo, tal como recomienda el autor.
- Opciones de despliegue: SDK de LM-Kit (C#) para el archivo LMK; llama.cpp y derivados (Ollama, LM Studio) para los GGUF BF16 de ggml-org; endpoints compatibles según la etiqueta del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| lm-kit/muse-glimmer-1.5-30b-lmk | 27,85 B | 1.048.576 | Apache 2.0 | LMK, GGUF |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | GGUF INT4 Q4_K |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | GGUF BF16 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica; como en cualquier modelo generativo, debe validarse la salida en producción.
- Limitaciones de contexto: aunque se declara 1.048.576 tokens, el autor recomienda reducir el contexto de trabajo según el hardware; contextos muy largos incrementan el consumo de memoria de la caché KV.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de lo que indique la model card original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la licencia y política de uso del modelo original de meta-models, que deben revisarse.
- Compatibilidad de runtime: requiere una build de LM-Kit que soporte el proyector de Muse Glimmer 1.5 y las llamadas paralelas ATEM; las builds anteriores solo soportan el formato original de Muse Glimmer.
- El paquete LMK no incluye drafter especulativo, por lo que no se beneficia de decodificación especulativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/muse-glimmer-1.5-30b-lmk
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial INT4 Q4_K: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
