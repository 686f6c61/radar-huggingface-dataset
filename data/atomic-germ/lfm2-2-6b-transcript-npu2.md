# Atomic-Germ/LFM2-2.6B-Transcript-NPU2

## Resumen

LFM2-2.6B-Transcript-NPU2 es un ajuste fino del modelo LFM2-2.6B de Liquid AI, publicado por el usuario Atomic-Germ en Hugging Face. El modelo original, desarrollado por Liquid AI en colaboración con AMD, está especializado en la summarización de transcripciones de reuniones largas (30-60 minutos) de forma completamente local, sin que los datos abandonen el dispositivo. Este checkpoint concreto parece ser una variante orientada a la ejecución en NPU (unidad de procesamiento neuronal), a juzgar por el sufijo "NPU2" del identificador, aunque la model card no detalla las modificaciones específicas respecto al modelo base.

El modelo se apoya en la arquitectura LFM2 (Liquid Foundation Model 2), una familia de modelos compactos diseñados para inferencia en el borde (edge). Con 2.6 mil millones de parámetros, el objetivo es ofrecer calidad de resumen cercana a modelos mucho más grandes consumiendo menos de 3 GB de RAM en reuniones largas. Es relevante para desarrolladores que necesitan procesar información sensible (reuniones internas, llamadas de ventas, sesiones de consejo) en entornos regulados o sin conectividad.

La ficha se basa en la información disponible en el repositorio de Hugging Face. Dado que el autor del ajuste no ha publicado detalles técnicos adicionales sobre el proceso de entrenamiento o los cambios respecto al modelo base, varios apartados indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2), transformer compacto para edge; detalles internos no disponibles |
| Parametros totales | 2.6 mil millones (heredado del modelo base LFM2-2.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el ecosistema del modelo base ofrece GGUF, ONNX y MLX (4-bit) en repositorios separados |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (licencia "other" según Hugging Face) |
| Formato de pesos | safetensors (repositorio de 1.9 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de LFM2-2.6B, un modelo de la familia Liquid Foundation Model 2 orientada a despliegue en dispositivos de borde. La model card del ajuste no describe la arquitectura interna más allá de las etiquetas "liquid", "lfm2" y "edge", por lo que no se dispone de detalles sobre el tipo de atención, la composición del dataset de entrenamiento ni el número de tokens utilizados. Tampoco se documenta si hubo RLHF, DPO u otras técnicas de alineación en este ajuste concreto.

El ajuste fino está especializado en una tarea muy concreta: la summarización de transcripciones de reuniones con un formato de entrada específico (título, fecha, hora, duración, participantes y turnos de intervención etiquetados por hablante). La model card indica que el modelo está pensado para conversaciones de un solo turno con ese formato y recomienda una temperatura de 0.3 para la generación. La variante "NPU2" sugiere una optimización para aceleradores neuronales, probablemente en plataformas AMD Ryzen, aunque no se detalla el proceso técnico.

## Capacidades

- Generación de resúmenes estructurados de transcripciones de reuniones de 30-60 minutos, incluyendo puntos clave, decisiones y elementos de acción.
- Producción de distintos tipos de resumen según el prompt: resumen ejecutivo (2-3 frases), resumen detallado en párrafos, lista de acciones con responsables, decisiones clave, lista de participantes y temas tratados.
- Combinación de varios tipos de resumen en un solo prompt (formato libre).
- Mantenimiento de tono y formato consistentes en las salidas.
- Ejecución local en CPU, GPU y NPU, con un consumo inferior a 3 GB de RAM en reuniones largas según el autor.
- Capacidad de generar resúmenes en segundos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Modelo monolingüe: solo inglés.

## Casos de uso

- Resumen de reuniones internas de equipo: el modelo recibe la transcripción con hablantes etiquetados y genera un resumen ejecutivo o detallado, adecuado para equipos que quieren actas automáticas sin enviar datos a la nube.
- Llamadas de ventas y conversaciones con clientes: permite extraer decisiones, objeciones y elementos de acción de cada llamada, manteniendo la confidencialidad de la conversación en el dispositivo del comercial.
- Reuniones de consejo y sesiones ejecutivas: en entornos donde la información es altamente sensible, la ejecución local evita el envío de transcripciones a servicios externos y facilita el cumplimiento normativo.
- Entornos regulados (sanidad, finanzas, legal): al no requerir conectividad, el modelo puede desplegarse en equipos aislados donde los datos no pueden salir del perímetro.
- Flujos de trabajo sin conexión o con conectividad limitada: grabaciones de reuniones en ubicaciones remotas pueden procesarse en el propio portátil o dispositivo edge.
- Generación de actas y seguimiento de acciones: a partir del prompt de "action items", el modelo produce listas de tareas con responsables, útiles para integrarlas en herramientas de gestión de proyectos.
- Procesamiento por lotes de transcripciones archivadas: al caber en menos de 3 GB de RAM, puede ejecutarse en paralelo en equipos modestos para resumir un histórico de reuniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 3 GB de RAM para reuniones largas según la model card; el repositorio de pesos ocupa 1.9 GB en safetensors.
- GPU recomendadas: no se especifican modelos concretos. El modelo está diseñado para CPU, GPU y NPU; la variante NPU2 apunta a aceleradores neuronales integrados (probablemente AMD Ryzen AI).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 3-4 GB de VRAM en precisión reducida, aunque no se publican requisitos oficiales.
- Opciones de despliegue: transformers (formato nativo de este repositorio); el ecosistema del modelo base ofrece GGUF para llama.cpp, ONNX Runtime y MLX para Apple Silicon en repositorios separados.
- Latencia y throughput: no disponibles. La model card afirma "resúmenes rápidos en segundos, no minutos", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B-Transcript-NPU2 (este) | 2.6B | no disponible | Resumen de reuniones en inglés, edge/NPU | lfm1.0 | Hugging Face (46 descargas) |
| LFM2-2.6B-Transcript (original) | 2.6B | no disponible | Resumen de reuniones en inglés | lfm1.0 | Hugging Face, con variantes GGUF, ONNX y MLX |
| LFM2-2.6B (base) | 2.6B | no disponible | Modelo generalista edge | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta inglés; no se ha entrenado para castellano ni otros idiomas.
- Diseñado para conversaciones de un solo turno con un formato de entrada muy específico; usarlo fuera de ese formato puede degradar la calidad de los resúmenes.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar decisiones, responsables o elementos de acción no presentes en la transcripción.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base entrenado con datos no especificados, pueden heredarse sesgos de ese corpus.
- Licencia lfm1.0: es necesario revisar los términos del archivo LICENSE del repositorio antes de un uso comercial; la licencia se etiqueta como "other" en Hugging Face.
- El repositorio tiene muy poca tracción (46 descargas, 0 likes) y no procede del desarrollador original (Liquid AI), sino de un tercero (Atomic-Germ); conviene validar la integridad de los pesos antes de usarlos en producción.
- No se documentan requisitos de contexto ni límites de longitud de entrada más allá de la referencia a reuniones de 30-60 minutos.
- La recomendación de temperatura 0.3 sugiere que valores más altos pueden producir salidas menos fieles.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Atomic-Germ/LFM2-2.6B-Transcript-NPU2
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Modelo original ajustado: https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript
- Variante GGUF: https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript-GGUF
- Variante ONNX: https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript-ONNX
- Variante MLX (4-bit): https://huggingface.co/mlx-community/LFM2-2.6B-Transcript-4bit
- Blog de AMD: https://www.amd.com/en/blogs/2026/liquid-ai-amd-ryzen-on-device-meeting-summaries.html
- Blog de Liquid AI: https://www.liquid.ai/blog/the-future-of-meeting-summarization-local-fast-private-and-fully-secure
- Documentación LFM: https://docs.liquid.ai/lfm
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Ejemplos de entrada y salida: https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript/tree/main/examples
