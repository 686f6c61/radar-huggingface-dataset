# IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF es una cuantización GGUF de tercera generación del modelo multimodal Agnes-3.1-Pro, desarrollada por el usuario IsValorum dentro de su serie de cuantizaciones APEX. El modelo base, Agnes-AI/Agnes-3.1-Pro, es un modelo de arquitectura Mixture of Experts (MoE) con atención por capas (PLE), decodificación n-gram y capacidades de imagen-texto-a-texto, que se distribuye en formato BF16 con un peso aproximado de 321 GiB.

La quantización MiniPlus reduce el peso a 64,48 GiB (el repositorio completo ocupa 295,2 GB) mediante una estrategia quirúrgica de precisión por tensor, calculada con matrices de importancia (imatrix) y auditada tensor a tensor. El resultado está pensado para ejecutarse en llama.cpp y es compatible con el agente de escritorio V-Agent del mismo autor, que integra motores locales (CUDA, Vulkan y CPU) junto con servidores MCP para flujos de trabajo con herramientas.

El interés actual radica en la escasez de cuantizaciones auditadas de modelos MoE multimodales de gran tamaño, donde mantener la precisión de las proyecciones de atención y de los tensores globales (embeddings y capa de salida) a Q6_K/Q8_0 mientras se comprime el resto del cuerpo permite desplegar el modelo en hardware de consumo con memoria unificada o GPUs de 48 GB o más, sin recurrir al formato original de 321 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (PLE, n-gram), familia base Agnes-3.1-Pro |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q6_K en embeddings y capa de salida; Q8_0 en proyecciones de atención; el resto según mapa de tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más fichero mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Pro emplea una arquitectura de mezcla de expertos (MoE) con capas de atención especializadas (PLE, probablemente atención por capas de expertos) y decodificación n-gram, así como una torre de visión que habilita la modalidad imagen+texto a texto. La serie APEX de IsValorum se apoya en una cuantización con matrices de importancia (imatrix) y un mapeo quirúrgico de precisiones por tensor: los embeddings de tokens y la capa de salida se mantienen en Q6_K, las proyecciones clave de atención en Q8_0 y el resto se ajusta según su impacto en la calidad.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá del etiquetado n-gram.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen+texto a texto), según pipeline image-text-to-text.
- Codificación de contexto multimodal: el modelo recibe imágenes y texto en la entrada y genera texto.
- Soporte de agentes y flujos multi-paso a través de V-Agent, que gestiona siete servidores MCP (ficheros, comandos, búsqueda web, navegador autónomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Posible razonamiento extendido mediante etiquetas think (el modelo base pertenece a una familia que usa razonamiento en cadena; no confirmado explícitamente en la model card).
- Ejecución local con llama.cpp (CUDA, Vulkan, CPU) y motores propios (Strata/PolyStrata, RustingStrata, Project Maya).
- Carga con verificación SHA-256 y gestión de contexto en V-Agent.

## Casos de uso

- **Asistente de escritorio con herramientas locales**: integrado en V-Agent, el modelo puede leer, escribir y analizar ficheros, ejecutar comandos con aprobación del usuario y consultar búsquedas web a través de servidores MCP, funcionando íntegramente en local con llama.cpp sobre GPU de 48 GB o más.
- **Análisis de documentos e imágenes**: al ser un modelo imagen-texto-a-texto, puede recibir capturas de pantalla, diagramas o páginas escaneadas y devolver extracciones estructuradas o resúmenes; la cuantización MiniPlus permite ejecutarlo en estaciones de trabajo sin tarjetas de servidor.
- **Atención al cliente automatizada con base de conocimiento local**: su ventana de contexto no está documentada, pero el diseño MoE permite atender conversaciones multi-turno con razonamiento; se usaría en despliegues con motores GGUF y privacidad total sin conexión a la nube.
- **Generación de código en pipelines de CI/CD**: el modelo puede integrarse con llama.cpp como backend local en scripts de verificación de sintaxis y análisis de parches, aprovechando las capacidades de razonamiento y la opción de agentes con acceso a ficheros.
- **Automatización de tareas administrativas con navegador**: V-Agent incluye un navegador autónomo; el modelo puede orquestar extracción de datos de portales, cumplimentación de formularios y descargas en entornos controlados, con aprobaciones por acción.
- **Investigación en IA local**: la disponibilidad de distintos niveles de cuantización (NanoPlus, MicroPlus, PicoPlus) permite realizar estudios de degradación de calidad frente a precisión en un modelo MoE multimodal de gran tamaño.
- **Evaluación en entornos restringidos**: al tener licencia Apache 2.0 y ejecutarse en formato GGUF, el modelo puede distribuirse en redes internas con verificación de integridad SHA-256 sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 64,48 GiB para el peso MiniPlus (más el fichero mmproj de la torre de visión, de tamaño no especificado). Se recomiendan al menos 70-80 GB de VRAM para dejar margen a la caché KV.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB), RTX 6000 Ada (48 GB x 2 en paralelo) o dos RTX 3090/4090 (24 GB x 2, 48 GB en total, insuficiente sin offload si no se usa una cuantización más agresiva como PicoPlus de 49,20 GiB).
- Cabe en GPU de consumo: RTX 4090 (24 GB) no es suficiente para MiniPlus; requerirá particionado y offload a RAM. Con la variante PicoPlus (49,20 GiB) y 128 GB de RAM sería posible la ejecución parcial.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motores Strata/PolyStrata, RustingStrata, Project Maya) y, presumiblemente, cualquier runtime GGUF compatible con modelos MoE multimodales (Ollama, LM Studio, Unsloth Studio para importación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Pro (BF16) | no disponible | no disponible | BF16 (~321 GiB) | Apache 2.0 | Modelo base sin cuantizar; requiere clústeres de varios nodos |
| Agnes-3.1-Pro VAL-APEX NanoPlus | no disponible | no disponible | GGUF (55,77 GiB) | Apache 2.0 | Cuantización más agresiva de la misma serie |
| Agnes-3.1-Pro VAL-APEX MicroPlus | no disponible | no disponible | GGUF (51,77 GiB) | Apache 2.0 | Cuantización más agresiva de la misma serie |
| Agnes-3.1-Pro VAL-APEX PicoPlus | no disponible | no disponible | GGUF (49,20 GiB) | Apache 2.0 | Cuantización más agresiva de la misma serie |
| Agnes-3.1-Pro VAL-APEX MiniPlus Abliterated | no disponible | no disponible | GGUF | Apache 2.0 | Variante sin mecanismos de rechazo |

No se han identificado en la información disponible modelos externos comparables de la misma categoría (MoE multimodal de gran tamaño) con datos verificables.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión frente al BF16; la estrategia quirúrgica mitiga el impacto en atención y embeddings, pero el resto de capas puede degradar tareas de razonamiento complejo o generación de código largo.
- No hay datos publicados sobre el número de parámetros activos ni el contexto máximo; no es posible estimar con exactitud el consumo de caché KV ni el rendimiento en secuencias largas.
- No se documentan sesgos conocidos ni el nivel de alucinación; al no haber benchmarks, no se puede validar la calidad frente a alternativas.
- La licencia del modelo base es Apache 2.0, permisiva para uso comercial, pero el autor de la cuantización no ofrece garantías sobre la exactitud del mapa de tensores más allá de la auditoría declarada; en producción conviene verificar el SHA-256 y comparar salidas con el modelo base.
- La serie incluye variantes "abliterated" sin filtros de rechazo; la versión MiniPlus aquí descrita es la base sin abliterar, pero el ecosistema de la familia sugiere que su uso debe alinearse con políticas de contenido.
- Compatibilidad: se requiere llama.cpp actualizado con soporte para modelos MoE multimodales y fichero mmproj; otros runtimes pueden no implementar la arquitectura PLE o el decodificador n-gram.
- El repositorio ocupa 295,2 GB (incluye múltiples artefactos), por lo que la descarga completa requiere espacio de disco considerable; conviene seleccionar solo el fichero GGUF del nivel deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Variante NanoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF
- Variante MiniPlus Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante BF16 Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Pro-Abliterated-BF16-GGUF
- Agente de escritorio V-Agent: https://github.com/IsValorum/V-Agent
- Última release de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Notas de versión de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Página de apoyo del autor (Ko-fi): https://ko-fi.com/isvalorum
