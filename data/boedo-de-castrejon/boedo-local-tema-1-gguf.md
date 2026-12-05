# boedo-de-castrejon/boedo-local-tema-1-gguf

## Resumen

Boedo Local · Tema 1 es una variante experimental del modelo Salamandra 2B Instruct desarrollado por el Barcelona Supercomputing Center (BSC), publicada por el usuario boedo-de-castrejon dentro del llamado Proyecto Eloísa. Se distribuye como un archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,5 GB, pensado para ejecutarse en local con llama.cpp o LM Studio. El modelo conserva sin cambios los pesos del Salamandra 2B Instruct original: no es un modelo entrenado desde cero ni un ajuste fino de pesos, sino una redistribución con una plantilla conversacional modificada y material documental añadido.

La propuesta del autor es empaquetar las fichas públicas del "Tema 1: Identidad y localización" junto con el modelo base, de modo que el usuario pueda consultar datos concretos (por ejemplo, la altitud de Boedo, distinguiendo entre una cota aproximada de 1.100 m y la cota puntual de 1.098 m registrada por el IGN). El paquete incluye además un modo de chat acotado en un ZIP opcional que muestra los datos y las fuentes de las fichas, en contraposición al texto libre que genera el GGUF por sí solo.

Con 2.253.490.176 parámetros, licencia Apache 2.0 y soporte únicamente para español, el modelo es relevante como ejemplo de distribución de un LLM pequeño en formato GGUF para entornos sin GPU y como caso de estudio de cómo separar la generación libre de la consulta documental verificable. No incorpora los otros 17 temas del proyecto y no está afiliado al BSC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Salamandra 2B Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 2.253.490.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Salamandra 2B Instruct del BSC, un transformer decoder-only de 2.253.490.176 parámetros. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce en la documentación proporcionada. Tampoco se especifica la longitud de contexto soportada.

Lo relevante desde el punto de vista técnico es que Boedo Local no modifica los pesos: parte de la conversión GGUF Q4_K_M publicada por el usuario rdrgzln (revisión `aa89dd25b41657ede5ff8f6d3fcb84485202ac91`) y solo altera el nombre y los metadatos de la plantilla de conversación, añadiendo instrucciones y fichas del Tema 1. El autor verifica el archivo con el SHA-256 `5b93efa4cca376c2739a16820b4bf284be9e19c3c7938f5985ff7d1eb3f60ec0` y confirma que se probó en CPU con llama.cpp. No se verificó la instalación en el LM Studio de un usuario final.

## Capacidades

- Generación de texto conversacional en español, heredada de Salamandra 2B Instruct.
- Consulta de las fichas del Tema 1 (identidad y localización), con distinción entre valores aproximados y cotas puntuales.
- Plantilla conversacional adaptada al proyecto, que debe permanecer activa en el chat.
- Modo acotado opcional (ZIP) que muestra datos y fuentes de las fichas y descarta las respuestas libres del modelo.
- Ejecución en CPU mediante llama.cpp, sin necesidad de GPU.
- Importación en LM Studio mediante `lms import`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consulta documental local sin conexión: el usuario descarga el GGUF y el ZIP, importa el modelo en LM Studio y consulta las fichas del Tema 1 sin depender de servicios en la nube, gracias a que el paquete funciona íntegramente en CPU.
- Despliegue en equipos sin GPU: al tratarse de un Q4_K_M de 1,5 GB, cabe en portátiles modestos y permite probar un LLM conversacional en español con llama.cpp como único requisito.
- Demostración educativa de separación entre generación libre y respuesta verificable: el modo acotado del ZIP sirve para ilustrar por qué un modelo pequeño puede alucinar y cómo una capa documental con fuentes corrige ese comportamiento.
- Prototipado de asistentes temáticos de alcance reducido: el patrón de empaquetar fichas junto al modelo es replicable para otros dominios (normativa local, catálogos, guías internas) con un coste de infraestructura mínimo.
- Evaluación de la plantilla conversacional de Salamandra: el GGUF permite comparar el comportamiento del modelo base con y sin la plantilla modificada por el proyecto.
- Consulta puntual de datos geográficos de Boedo: preguntas encadenadas del tipo "¿A qué altitud está Boedo?" y "¿Y qué cifra marca el IGN en el mapa?" se resuelven contra las fichas, no contra el conocimiento paramétrico del modelo.
- Base para experimentos de cuantización: al estar disponible el SHA-256 y la revisión exacta del GGUF de origen, sirve como referencia reproducible para comparar Q4_K_M con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el archivo Q4_K_M ocupa aproximadamente 1,5 GB y puede ejecutarse en RAM de sistema.
- GPU recomendadas: no se especifican; el autor solo confirma pruebas en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM libre podría alojar el archivo cuantizado, aunque no se ha verificado ni documentado.
- Opciones de despliegue: llama.cpp (verificado) y LM Studio mediante `lms import` (documentado, no verificado por el autor). No se mencionan vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Boedo Local · Tema 1 | 2,25 B | no disponible | es | Apache 2.0 | GGUF Q4_K_M | Variante de Salamandra con fichas del Tema 1 |
| Salamandra 2B Instruct (BSC-LT) | 2,25 B | no disponible | es y otros | Apache 2.0 | safetensors | Modelo base oficial, sin material documental añadido |
| Salamandra 2B Instruct GGUF (rdrgzlng) | 2,25 B | no disponible | es y otros | Apache 2.0 | GGUF | Conversión de origen sobre la que se construye Boedo Local |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- El GGUF directo genera texto libre y puede equivocarse o salirse del tema; el propio autor lo advierte.
- Solo incorpora el Tema 1 de los 18 del proyecto; el resto de temas no está cubierto.
- Los pesos son idénticos al Salamandra 2B Instruct original: no hay mejora de capacidades por el hecho de llamarse Boedo Local.
- Riesgo de alucinación inherente a un modelo de 2,25 B parámetros, especialmente en preguntas factuales fuera de las fichas.
- Idioma limitado al español; no se documenta soporte multilingüe.
- Longitud de contexto no especificada, lo que impide planificar conversaciones largas con garantías.
- La instalación en LM Studio no fue verificada por el autor; solo se probó en CPU con llama.cpp.
- El Proyecto Eloísa no está afiliado al BSC; la licencia Apache 2.0 se hereda del modelo base y conviene revisar los términos de atribución al redistribuir.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf
- Descarga directa del GGUF: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf/resolve/main/Boedo-Local-Tema-1-Salamandra-2B-Q4_K_M.gguf?download=true
- Paquete de chat acotado (ZIP): https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf/resolve/main/Boedo_Local_Tema_1_para_LM_Studio.zip?download=true
- Documentación de importación en LM Studio: https://lmstudio.ai/docs/app/advanced/import-model
- Demo documental del Tema 1: https://huggingface.co/spaces/boedo-de-castrejon/boedo-data-tema-1
- Modelo base Salamandra 2B Instruct: https://huggingface.co/BSC-LT/salamandra-2b-instruct
- Conversión GGUF de origen: https://huggingface.co/rdrgzlng/salamandra-2b-instruct-GGUF
