# KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-GGUF es un repositorio de cuantizaciones GGUF del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo multimodal de tipo image-text-to-text derivado de meta-models/Muse-Glimmer-1.5-30B mediante abliteracion direccional (ablacion de direcciones de rechazo en los pesos). El publicador es KarlKinda y la conversion se ha realizado con `convert_hf_to_gguf.py` de llama.cpp, generando tres variantes de texto (`Q4_K_M`, `Q6_K` y `Q8_0`) y dos proyectores visuales (`BF16` y `Q8_0`).

El modelo base cuenta con 27.854.794.240 parametros segun los metadatos del Hub, aunque el repositorio lo etiqueta comercialmente como 30B. Su relevancia actual reside en que permite ejecutar localmente un modelo multimodal de ese tamano con llama.cpp, con una ventana de contexto configurada a 32768 tokens en los ejemplos de uso, sin restricciones de filtros de contenido integrados.

Licencia Apache-2.0 y un repositorio de 75,3 GB con 24.685 descargas en pocos dias. La ficha cubre las especificaciones derivadas de la model card del cuantizador; no se dispone de datos de la model card del modelo base ni de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna del modelo base no disponible |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de llama-server; no se declara maximo en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (texto); BF16 y Q8_0 para el proyector visual |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo original esta en BF16 |

## Arquitectura y entrenamiento
Se trata de un modelo multimodal de tipo image-text-to-text, es decir, un modelo de lenguaje con un proyector visual que admite entradas de imagen y video. El modelo base, meta-models/Muse-Glimmer-1.5-30B, ha sido transformado en OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored mediante abliteracion direccional, una tecnica que elimina de los pesos la direccion asociada a respuestas de rechazo. Sobre esa variante se han aplicado las cuantizaciones GGUF.

No se dispone de informacion sobre la arquitectura interna del modelo base (si es densa o MoE, tipo de atencion, mecanismo de fusion de la vision). Tampoco se conocen datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Las cuantizaciones Q4_K_M y Q6_K se generaron directamente desde BF16 con `llama-quantize`, sin matriz de importancia (imatrix), lo que puede implicar una perdida de calidad algo mayor respecto a cuantizaciones guiadas por imatrix. El proyector visual se ofrece en BF16 y Q8_0 y solo es necesario para entradas de imagen o video.

## Capacidades
- Generacion de texto conversacional en modo multi-turno.
- Comprension de imagenes y video mediante el proyector visual (`mmproj-*.gguf`).
- Procesamiento de entradas combinadas de imagen y texto (pipeline `image-text-to-text`).
- Modo conversacional con plantillas de chat (tag `conversational`).
- Respuestas menos restringidas que el modelo original, al haberse eliminado las direcciones de rechazo.
- No se dispone de informacion sobre tool calling, function calling, razonamiento multi-paso, capacidades de agentes ni modo thinking.
- Idiomas soportados: no disponible.

## Casos de uso
- Analisis de imagenes en local: sirve para describir imagenes, leer texto en capturas o extraer informacion visual usando el proyector Q8_0 en GPU consumer, con la ventaja de no enviar datos a terceros.
- Asistente conversacional privado: su ventana de 32.768 tokens permite mantener hilos largos en llama-server desplegado en una workstation; adecuado para tareas internas que requieren discrecion.
- Investigacion en seguridad de modelos: como variante abliterada documentada, resulta util para estudiar los efectos de la ablacion direccional sobre el comportamiento y las negativas del modelo.
- Generacion de contenidos creativos sin filtros editoriales integrados: indicado para prototipos de ficcion o guiones donde se quiere evitar rechazos automaticos, siempre con revision humana.
- Procesamiento de documentos escaneados: combinando entrada de imagen con texto, puede extraer y resumir el contenido de PDFs renderizados, facturas o formularios dentro de un pipeline con llama.cpp.
- Despliegue multiplataforma: las Q4_K_M (16,94 GB) permiten ejecutar el modelo en equipos con GPU de 24 GB, reduciendo el coste frente a la Q8_0 para entornos de prueba o demostracion.
- Base para fine-tuning posterior: la licencia Apache-2.0 y el formato GGUF facilitan adaptaciones sobre el modelo cuantizado, aunque para entrenamiento se recomienda partir del BF16 original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo texto, con contexto de 32.768 tokens):
  - Q4_K_M (16,94 GB): aproximadamente 18-22 GB de VRAM; posible en tarjetas de 24 GB con margen.
  - Q6_K (22,87 GB): aproximadamente 24-28 GB; requiere 32 GB o descargar capas a CPU.
  - Q8_0 (29,61 GB): aproximadamente 31-36 GB; necesita GPU de 40 GB o superiores.
- Con vision, sumar el proyector: Q8_0 (2,06 GB) o BF16 (3,85 GB); el Q8_0 es la opcion recomendada para equipos justos de VRAM.
- GPU recomendadas: A100 40 GB y H100 para Q8_0; A6000 48 GB, RTX 4090 24 GB o RTX 5090 para Q4_K_M y Q6_K con contexto reducido.
- En GPU consumer cabe con Q4_K_M en RTX 4090 24 GB o RTX 3090 24 GB; Q6_K puede caber en 32 GB si el contexto es menor de 32K.
- Despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF) y cualquier frontend compatible con llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible; no se proporcionan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27.854.794.240 | 32.768 (ejemplo) | Si (GGUF + mmproj) | Apache-2.0 | Hugging Face, 24.685 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 27.854.794.240 | no disponible | Si | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 27.854.794.240 | no disponible | Si | no disponible | Hugging Face |
| Otros modelos de 30B en GGUF | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparado para estos modelos.

## Limitaciones y advertencias
- Al tratarse de una variante abliterada (uncensored), el modelo puede producir contenido sensible o inapropiado que el modelo original rechazaria; es necesario aplicar filtros y politicas de uso en produccion.
- La ablacion direccional suele degradar ligeramente la calidad general y la capacidad de seguir instrucciones; no se dispone de evaluaciones que cuantifiquen esa perdida.
- Las cuantizaciones Q4_K_M y Q6_K se realizaron sin imatrix, lo que puede aumentar la perdida de calidad frente a cuantizaciones guiadas por importancia.
- El modelo base esta sujeto a la licencia Apache-2.0, pero no se especifican restricciones adicionales del modelo original ni condiciones de uso comercial mas alla de la licencia declarada.
- No se dispone de informacion sobre idiomas, sesgos, riesgo de alucinacion o comportamiento en contextos largos; conviene validar los resultados antes de uso en produccion.
- El proyector visual es opcional: sin el archivo `mmproj-*.gguf` cargado, el modelo solo procesa texto.
- Riesgo de desactualizacion: el repositorio se ha creado en diciembre de 2026 y no consta una version estable de mantenimiento.

## Enlaces
- Modelo GGUF: https://huggingface.co/KarlKinda/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base (BF16): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper o blog del modelo original: no disponible
