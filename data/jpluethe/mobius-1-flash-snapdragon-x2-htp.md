# Jpluethe/MOBIUS-1-Flash-Snapdragon-X2-HTP

## Resumen
MOBIUS-1-Flash-Snapdragon-X2-HTP es una conversión experimental del modelo vllm-sr/mobius-1-flash (derivado de Qwen3.5-9B) realizada por Jpluethe, empaquetada para ejecutarse en la NPU Hexagon v81 de los SoC Snapdragon X2 sobre ARM64 Linux. En lugar de generar texto token a token, el modelo sustituye su cabecera de generación por una cabecera de decisión que devuelve puntuaciones o elecciones directamente sobre un documento compartido. El repositorio contiene los 200 matrices de proyección cuantizadas a Q4_K y almacenadas en mosaicos (tiles) v81 dentro de `projections.bin`, con un manifiesto `x2.json` que describe el layout.

La relevancia de esta ficha es acotada: no es un modelo nuevo entrenado desde cero, sino un port de inferencia para hardware específico (Snapdragon X2, Hexagon v81, FastRPC, GGML) que no puede cargarse con Transformers ni con `llama-cli` estándar. El repositorio ocupa 6,4 GB, no tiene descargas ni likes en el momento de la consulta y se publica bajo Apache 2.0. La capa práctica relevante es el runtime asociado, no los pesos aislados.

Dado que la model card no proporciona el número de parámetros totales, la longitud de contexto ni los idiomas, esta ficha marca dichos campos como «no disponible» en lugar de inferirlos a partir del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B con 44 aplicaciones de capa y 32 conjuntos de pesos (tres grupos de cuatro capas ejecutados dos veces); cabecera de decisión en lugar de cabecera de generación |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base se describe como derivado de Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K en 200 matrices de proyección (formato GGML); el resto de tensores de texto y los pesos de lectura (readout) se almacenan por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el repositorio remite a LICENSE y NOTICE para los términos y créditos del modelo upstream) |
| Formato de pesos | Layout propietario para Hexagon v81 (`projections.bin` + manifiesto `x2.json` + tensores y pesos de lectura separados); no es GGUF estándar ni safetensors |

## Arquitectura y entrenamiento
El modelo deriva de vllm-sr/mobius-1-flash, un Qwen3.5-9B entrenado por The MOBIUS Team y publicado por Semantic Router Labs. Lo distintivo del linaje es que la cabecera de generación de tokens se reemplaza por una cabecera de decisión: el modelo responde a varias preguntas sobre un documento compartido produciendo directamente puntuaciones o elecciones. En la parte central de la red, tres grupos de cuatro capas se ejecutan dos veces, lo que da un total de 44 aplicaciones de capa sobre 32 conjuntos de pesos.

Esta conversión concreta parte de la revisión upstream `4b60ab29d4ad62381f4af3deffca7c731031cc88` y **no conlleva reentrenamiento**: es exclusivamente un port cuantizado. Las 200 matrices de proyección se cuantizan a Q4_K y se recolocan en mosaicos del formato v81 de Hexagon, que se guardan en `projections.bin`. Los tensores restantes y los pesos de lectura van aparte. Hexagon ejecuta las operaciones de lenguaje y los productos de adaptador; en el camino híbrido opcional, Adreno ejecuta la visión mediante Vulkan y la CPU prepara las entradas, ejecuta operaciones de host y puntúa las respuestas. La model card no aporta volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO o similares.

## Capacidades
- Decisión y puntuación sobre documentos: responde a varias preguntas a la vez sobre un mismo contexto devolviendo puntuaciones o elecciones, no texto libre.
- Tareas verificadas en el ejemplo híbrido: Extract, Span, Verify y Box pasaron; Relation y Track fallaron las respuestas esperadas en las comprobaciones del autor.
- Capacidad de visión solo en el camino híbrido opcional, mediante checkpoint de visión separado, seis extensiones y librerías propietarias del dispositivo.
- Uso de la NPU Hexagon v81 del Snapdragon X2 con FastRPC y librerías GGML compatibles; requiere el runtime `snapdragon-x2-mobius-1-flash`.
- Ejecución ARM64 Linux (el autor reporta pruebas en un ASUS Zenbook A16).
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Enrutamiento semántico y clasificación de documentos: usar la cabecera de decisión para puntuar preguntas candidatas sobre un texto y elegir la intención o ruta adecuada, evitando la latencia de una generación libre. Encaja con modelos de router semántico porque devuelve scores directamente.
- Extracción de campos de formularios y facturas: ejecutar preguntas tipo Extract/Span sobre un documento compartido y recoger los spans con su puntuación. El autor verificó que las categorías Extract y Span pasaban en sus comprobaciones, lo que lo hace apto para pruebas de concepto en extractores locales.
- Verificación y validación de respuestas: preguntas `Verify` para comprobar si una afirmación está respaldada por el documento; útil como filtro previo en pipelines de RAG antes de responder al usuario.
- Detección de recuadros o regiones (Box) en vistas de documento: en el camino híbrido con Adreno/Vulkan, combinar el checkpoint de visión con las preguntas de caja para anotar formularios o páginas escaneadas en local.
- Asistentes locales en portátiles Snapdragon X2: despliegue de un clasificador/document reader que aprovecha la NPU con latencias bajas (~754 ms mediana en el ejemplo de 171 tokens y dos preguntas sobre Zenbook A16), dejando la GPU disponible para la interfaz.
- Prototipos de inferencia en borde sin NVIDIA: el runtime permite explorar un pipeline documento→decisión en ARM64 Linux sin depender de GPUs dedicadas, útil en entornos de investigación sobre NPUs.
- Comparación de layouts cuantizados en NPU: el port sirve como banco de pruebas para medir cuantización Q4_K en mosaicos v81 frente a ejecución en CPU o Adreno en tareas de decisión sobre documentos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado por el autor es el ejemplo de dos preguntas y 171 tokens: mediana de 754 ms en cinco llamadas en caliente con `--fast --final-only` en un ASUS Zenbook A16, excluyendo el arranque. En las comprobaciones híbridas separadas, Extract, Span, Verify y Box pasaron; Relation y Track fallaron. El propio autor advierte que estos ejemplos pequeños no establecen precisión general.

## Requisitos de hardware
- Hardware objetivo: NPU Hexagon v81 en SoC Snapdragon X2 sobre ARM64 Linux; el repo ocupa 6,4 GB.
- VRAM/tamaño de memoria: no disponible; el despliegue es sobre memoria unificada del Snapdragon X2, no sobre VRAM de GPU dedicada.
- GPUs: no aplica para el camino principal (Hexagon). En el camino híbrido opcional, Adreno ejecuta la visión vía Vulkan y la CPU el host y el scoring.
- Consumer GPU (RTX 4090, etc.): el layout no es compatible con `llama-cli` ni Transformers estándar, por lo que no hay despliegue directo en GPU consumidora.
- Opciones de despliegue: runtime `snapdragon-x2-mobius-1-flash` (Python + librerías GGML compatibles + drivers + FastRPC); vLLM, llama.cpp, TGI y Ollama no se indican como soportados para este repositorio.
- Latencia/throughput reportados: mediana de 754 ms para el ejemplo de 171 tokens y dos preguntas en caliente (el autor no reporta throughput general ni contexto largo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1-Flash-Snapdragon-X2-HTP | no disponible (derivado de Qwen3.5-9B) | no disponible | ejemplo de 754 ms / 171 tokens; sin benchmarks generales | Apache 2.0 | 0 descargas, 0 likes; requiere runtime específico |
| vllm-sr/mobius-1-flash (modelo base) | no disponible en la informacion proporcionada | no disponible | referencia del port; no se reportan métricas aquí | no disponible | publica como upstream en Hugging Face |
| Qwen3.5-9B (fuente del linaje) | familia de 9B, número exacto no disponible | no disponible | no se reporta | no disponible | no disponible |
| Llama.cpp / GGUF de un router semántico similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables con datos suficientes en la informacion proporcionada; los dos únicos puntos de comparación fiables son el modelo base (vllm-sr/mobius-1-flash) y la afirmación de que deriva de Qwen3.5-9B.

## Limitaciones y advertencias
- Es un port experimental: la model card lo califica como experimental y el propio autor señala que los ejemplos aportados no establecen precisión general.
- Incompatibilidad con el ecosistema estándar: Transformers y `llama-cli` no pueden cargar el modelo; hay que usar el runtime específico y el layout v81.
- Resultados mixtos en las pruebas de tareas: Relation y Track fallaron las respuestas esperadas en las comprobaciones híbridas.
- Sin métricas de benchmarks publicadas ni número de parámetros, contexto o idiomas declarados; la fiabilidad para producción no está cuantificada.
- El camino de visión requiere descargas adicionales (checkpoint de visión, seis extensiones y librerías propietarias del dispositivo), lo que condiciona licencias y portabilidad.
- Riesgo de alucinación no evaluado en la información disponible; al sustituir la cabecera de generación por una de decisión, las salidas son scores y elecciones, por lo que el fallo puede manifestarse como decisión incorrecta silenciosa sin texto explicativo.
- La licencia Apache 2.0 del repositorio de conversión convive con LICENSE y NOTICE de los términos upstream; antes de uso comercial conviene revisar los créditos y términos del modelo base.
- Repositorio sin tracción (0 descargas, 0 likes) y con una única prueba reportada en un equipo concreto (ASUS Zenbook A16), por lo que la reproducibilidad en otros equipos no está garantizada.

## Enlaces
- Hugging Face: https://huggingface.co/Jpluethe/MOBIUS-1-Flash-Snapdragon-X2-HTP
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
- Runtime Snapdragon X2: https://github.com/JLuethe/snapdragon-x2-mobius-1-flash
- Setup: https://github.com/JLuethe/snapdragon-x2-mobius-1-flash/blob/main/SETUP.md
- Camino híbrido y mediciones: https://github.com/JLuethe/snapdragon-x2-mobius-1-flash/blob/main/HYBRID.md
- Comprobaciones del póster: https://github.com/JLuethe/snapdragon-x2-mobius-1-flash/blob/main/POSTER.md
- Resultados registrados: https://github.com/JLuethe/snapdragon-x2-mobius-1-flash/tree/main/results/hybrid
- HexEngine: https://github.com/abdelkareemkobo/hexengine
