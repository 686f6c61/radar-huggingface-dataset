# bartowski/Skywalker0410_ZoomLynx-GGUF

## Resumen

ZoomLynx es un modelo de visión-lenguaje (image-text-to-text) afinado a partir de Qwen3-VL-4B-Instruct, especializado en razonamiento visual sobre imágenes de alta resolución. Lo desarrolla el usuario Skywalker0410 y esta pensado para que el modelo aprenda a decidir cuándo hacer zoom sobre una región concreta de la imagen, dónde mirar y cuándo responder o abstenerse, empleando una única herramienta de zoom. Esta ficha documenta la versión cuantizada en GGUF publicada por bartowski.

El checkpoint original declara 5B parámetros, mientras que los pesos en safetensors del repositorio cuantizado suman 4.411.424.256 parámetros (aproximadamente 4,4B), coherente con una base Qwen3-VL-4B. El modelo tiene capacidades de percepción activa y uso de herramientas, con soporte de inglés y chino, y se distribuye bajo licencia Apache 2.0.

La relevancia actual reside en su enfoque de "percepción activa": en lugar de procesar la imagen completa de una sola pasada, el modelo puede invocar una herramienta de zoom para inspeccionar detalles en imágenes de alta resolución, lo que resulta útil en tareas como lectura de documentos, inspección de UI o análisis de detalles finos donde un VLM convencional pierde información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.411.424.256 (~4,4B); el autor del checkpoint declara 5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L (y otras en el repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. Sobre esa base, ZoomLynx se afina para razonamiento visual con percepción activa: el modelo aprende a invocar una única herramienta de zoom para inspeccionar regiones de la imagen antes de responder, y a abstenerse cuando no dispone de información suficiente.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación como decodificación especulativa (el autor indica explícitamente que no la soporta). La cuantización se realizó con llama.cpp (release b13019) usando imatrix, lo que permite preservar mejor la calidad en cuantizaciones bajas.

## Capacidades

- Generación de texto y razonamiento visual sobre imágenes (image-text-to-text).
- Percepción activa: decide cuándo hacer zoom, dónde mirar y cuándo responder o abstenerse mediante una herramienta de zoom.
- Uso de herramientas (tool calling / function calling) con formato XML `<tools>` y `<tool_call>`.
- Razonamiento multi-paso orientado a la inspección iterativa de la imagen.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de entrada de imagen mediante fichero mmproj en el ecosistema GGUF.
- No dispone de decodificación especulativa.

## Casos de uso

- Lectura de documentos de alta resolución: el modelo puede hacer zoom sobre regiones concretas (tablas, pies de página, texto pequeño) antes de extraer la información, lo que mejora la precisión frente a un VLM que procesa la imagen completa de una vez.
- Inspección de interfaces de usuario y capturas de pantalla: útil para localizar elementos concretos, leer etiquetas pequeñas o verificar estados en capturas densas mediante zoom selectivo.
- Análisis de imágenes técnicas o satelitales: el zoom permite examinar detalles finos en zonas específicas y responder preguntas localizadas sin perder contexto global.
- Asistentes de accesibilidad: descripción detallada de imágenes con capacidad de ampliar zonas relevantes para usuarios con discapacidad visual.
- Verificación documental y control de calidad: el modelo puede abstenerse cuando la imagen no contiene la información solicitada, reduciendo respuestas inventadas en flujos de revisión.
- Integración en pipelines de agentes: al soportar tool calling con formato estructurado, puede encadenarse con otras herramientas en flujos multi-paso de análisis de imágenes.
- Despliegue en local con llama.cpp/Ollama: las cuantizaciones Q4 rondan los 2,8 GB, lo que permite ejecución en equipos de consumo para prototipos y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q4_K_M (2,81 GB de pesos) más overhead de contexto y del proyector multimodal (mmproj); en torno a 5 GB para Q8_0 (4,69 GB); unos 9 GB para bf16 (8,83 GB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar cuantizaciones Q4/Q5; para bf16 se recomienda 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cuantizaciones Q4 y Q5 en GPUs de 6-8 GB; bf16 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj para entrada de imagen; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoomLynx (esta ficha) | ~4,4B | no disponible | VLM con percepción activa y zoom | apache-2.0 | GGUF en HF |
| Qwen3-VL-4B-Instruct | ~4B | no disponible | VLM generalista | no disponible | HF |
| Otros VLM de ~4B | no disponible | no disponible | VLM generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-VL hereda los sesgos de su base y de los datos de ajuste.
- Riesgo de alucinación: presente como en cualquier VLM; el modelo incorpora la capacidad de abstenerse, pero no garantiza corrección total.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL.
- Caveat para producción: las cuantizaciones bajas (Q3, IQ3) pueden degradar el razonamiento visual y la decisión de zoom; se recomienda Q4_K_M o superior para tareas sensibles.
- El modelo depende de un fichero mmproj para procesar imágenes en el ecosistema GGUF; sin él, la entrada multimodal no funciona.
- No soporta decodificación especulativa, lo que limita optimizaciones de latencia en algunos runtimes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Skywalker0410_ZoomLynx-GGUF
- Modelo base: https://huggingface.co/Skywalker0410/ZoomLynx
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
