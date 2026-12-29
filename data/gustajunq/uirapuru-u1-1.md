# gustajunq/Uirapuru-U1.1

## Resumen
Uirapuru U1.1 (etiquetado en la model card como Uirapuru U1 0817) es una iteración de tipo hotfix del modelo de lenguaje Uirapuru U1, desarrollado por SynastrIA Networks. Se publica bajo el identificador de Hugging Face gustajunq/Uirapuru-U1.1 y toma como base SynastriaNetworks/Uirapuru-U1. El objetivo de esta versión es refinar la identidad del modelo, su estilo de razonamiento, sus capacidades aprendidas, su fluidez en portugués brasileño informal y su desempeño en tareas agénticas, sin constituir una nueva generación.

El modelo se distribuye en formato transformers con pesos safetensors, tiene 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y un tamaño de repositorio de 19,3 GB. La arquitectura declarada en los metadatos es qwen3_5, con soporte de image-text-to-text y text-generation, y la licencia es Apache 2.0. Los idiomas declarados en la model card son portugués y inglés.

Su relevancia actual radica en que es un ajuste experimental sobre un modelo base abierto, orientado a conversación, portugués brasileño y flujos de trabajo agénticos, publicado con licencia permisiva y compatible con endpoints. No obstante, se trata de un modelo poco adoptado (56 descargas y 1 like en la información disponible) y sin benchmarks publicados en la documentación consultada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (declarada en los metadatos de Hugging Face; sin detalle técnico en la model card) |
| Parámetros totales | 9.653.104.368 (~9,65 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se documentan cuantizaciones GGUF/AWQ/GPTQ en la información disponible) |
| Idiomas soportados | portugués (pt) e inglés (en); la model card indica rendimiento reducido en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation (metadatos: también image-text-to-text) |
| Librería | transformers |
| Tamaño del repositorio | 19,3 GB |
| Modelo base | SynastriaNetworks/Uirapuru-U1 |
| Versión posterior indicada | SynastriaNetworks/Uirapuru-U2 |
| Fecha de creación | 2026-08-17 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna más allá de la etiqueta qwen3_5 y de las categorías de pipeline (text-generation e image-text-to-text). Tampoco se informa del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Lo único que se especifica sobre el proceso de entrenamiento es que U1.1 se produjo mediante un nuevo ciclo de entrenamiento basado en Uirapuru U1, usando un LoRA de mayor rango para dotar al adaptador de más capacidad representacional.

El entrenamiento se centró en cinco áreas: identidad del modelo, comportamiento de razonamiento y resolución de problemas, nuevas capacidades, portugués brasileño informal y comportamiento en tareas agénticas y de múltiples pasos. Una decisión técnica destacable es que U1.1 se reentrenó sin el mecanismo de "thinking adaptativo" (adaptive thinking) usado en experimentos anteriores: el razonamiento se incorpora directamente en el comportamiento aprendido, con el objetivo de obtener un patrón de razonamiento más consistente entre distintos tipos de prompt, en lugar de depender de un mecanismo separado que controle dinámicamente el pensamiento. La model card no menciona el uso de etiquetas think, ni detalles sobre decodificación especulativa, atención lineal u otras innovaciones.

## Capacidades
- Generación de texto conversacional y multiturno en portugués brasileño e inglés.
- Razonamiento y resolución de problemas con un estilo que la model card describe como más consistente al no depender de thinking adaptativo.
- Capacidades nuevas aprendidas durante el reentrenamiento; no se enumeran de forma específica en la información disponible.
- Portugués brasileño informal, incluido lenguaje coloquial y cotidiano.
- Capacidades agénticas: seguimiento de objetivos, manejo de instrucciones de varios pasos y ejecución de flujos orientados a tareas.
- Seguimiento de instrucciones mejorado respecto a la versión base, según la model card.
- Identidad de modelo más consistente (perfil de comportamiento alineado con la identidad Uirapuru).
- Metadatos de pipeline compatibles con image-text-to-text, aunque la model card no describe capacidades de visión en detalle.
- No se informa de soporte explícito de tool calling/function calling en la documentación disponible.

## Casos de uso
- Asistentes de IA en portugués brasileño: el modelo está entrenado específicamente para conversación natural e informal en pt-BR, por lo que es adecuado para asistentes conversacionales dirigidos a usuarios brasileños que requieren un tono coloquial.
- Aplicaciones conversacionales de atención al cliente: U1.1 enfatiza el seguimiento de instrucciones y la consistencia en conversaciones multiturno, útil para gestionar diálogos de soporte con lenguaje cotidiano. La ventana de contexto no está documentada, por lo que conviene validarla antes de definir el tamaño de las sesiones.
- Sistemas agénticos: la model card declara mejoras en el manejo de instrucciones de varios pasos y flujos orientados a tareas, adecuado para prototipos de agentes que descomponen objetivos y ejecutan secuencias de acciones. No obstante, la misma model card advierte que pueden fallar en completar flujos agénticos complejos.
- Automatización de tareas: automatización de tareas textuales con seguimiento de objetivos, como generación de resúmenes, reescritura de textos o clasificación guiada por instrucciones, aprovechando el seguimiento de instrucciones mejorado.
- Prototipado y experimentación con LLM: al publicarse con licencia Apache 2.0, safetensors y transformers, es adecuado para investigación y prototipado rápido de aplicaciones conversacionales o de razonamiento.
- Herramientas para usuarios brasileños que requieran lenguaje informal: generación de respuestas de chat, borradores de mensajes o reescritura de textos en registro coloquial.
- Base para ajuste fino adicional: al ser un modelo de ~9,65B parámetros con pesos safetensors y licencia permisiva, puede servir como punto de partida para ajustes específicos de dominio, aunque su escasa adopción pública implica que las guías y ejemplos disponibles sean reducidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas ni cifras de MMLU, HumanEval, GSM8K u otras evaluaciones, ni comparaciones numéricas con la versión base Uirapuru U1.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19,3 GB solo para pesos, más memoria para KV cache y activaciones (el tamaño del repositorio es de 19,3 GB, coherente con ~9,65B parámetros a 16 bits). En la práctica, cabría en GPU de 24 GB como la RTX 4090 con margen limitado para contexto corto.
- GPU recomendadas (estimación basada en el tamaño de pesos, no documentada por el autor): A100 40/80 GB, H100 y múltiples RTX 4090 o L40S para servir en FP16 con mayor contexto o concurrencia.
- En consumer GPU: sí en RTX 4090 (24 GB) en precisión de 16 bits con contexto moderado; en formatos cuantizados (que no están documentados por el autor) podría caber en GPU de 12-16 GB, pero no hay ficheros cuantizados publicados en la información disponible.
- Opciones de despliegue: al usar transformers y safetensors, es compatible con transformadores estándar y con servidores que carguen safetensors; vLLM, TGI o llama.cpp no están documentados por el autor, y llama.cpp requeriría conversión previa a GGUF, no disponible en la información consultada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uirapuru U1.1 (gustajunq/Uirapuru-U1.1) | ~9,65B | no disponible | pt, en | Apache 2.0 | Hugging Face (56 descargas, 1 like) |
| Uirapuru U1 (SynastriaNetworks/Uirapuru-U1) | no disponible | no disponible | no disponible | no disponible | referenciado como modelo base en la model card |
| Uirapuru U2 (SynastriaNetworks/Uirapuru-U2) | no disponible | no disponible | no disponible | no disponible | referenciado como versión posterior en los metadatos |

No se dispone en la información proporcionada de comparaciones con modelos externos de tamaño similar (por ejemplo, otros modelos de ~9B con soporte multilingüe), por lo que la comparativa se limita a las versiones de la propia familia Uirapuru. No hay datos de benchmarks ni de contexto que permitan contrastar rendimiento frente a alternativas.

## Limitaciones y advertencias
- El propio autor lo califica como modelo experimental, con riesgo de generar información incorrecta o fabricada y de cometer errores de razonamiento.
- Puede malinterpretar instrucciones y producir resultados inconsistentes en tareas complejas.
- Puede fallar al completar correctamente flujos de trabajo agénticos.
- El rendimiento puede variar según el prompt y el contexto.
- Rendimiento reducido en idiomas distintos de portugués e inglés: la model card declara específicamente pt y en.
- Un LoRA de mayor rango no garantiza que todos los comportamientos y capacidades entrenadas generalicen correctamente a situaciones no vistas, según la model card.
- No debe asumirse que sea seguro o fiable; las aplicaciones que lo utilicen deben implementar salvaguardas, validación y supervisión humana adecuadas al caso de uso.
- No debe usarse como única fuente de verdad en decisiones de alto impacto.
- La longitud de contexto no está documentada, lo que dificulta dimensionar aplicaciones conversacionales o de documentos largos.
- No se documentan cuantizaciones ni configuración recomendada de inferencia.
- Doble declaración de idiomas: los metadatos de Hugging Face listan solo "en", mientras que la model card declara pt y en; conviene validar el comportamiento real en portugués brasileño.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan las obligaciones de la licencia (aviso de copyright y de licencia, cambios documentados). No se recogen restricciones adicionales en la información disponible.
- Adopción muy baja (56 descargas, 1 like) y ausencia de benchmarks: para producción convendría evaluar el modelo en los casos de uso concretos antes de adoptarlo.

## Enlaces
- Hugging Face: https://huggingface.co/gustajunq/Uirapuru-U1.1
- Modelo base: https://huggingface.co/SynastriaNetworks/Uirapuru-U1
- Versión posterior (U2): https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Logo del autor (imagen citada en la model card): https://ol0qculvfdcjt1p5.public.blob.vercel-storage.com/112%20Sem%20T%C3%ADtulo_20260718173634.png
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales del modelo.
