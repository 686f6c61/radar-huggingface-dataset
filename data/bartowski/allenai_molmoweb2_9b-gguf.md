# bartowski/allenai_molmoweb2_9B-GGUF

## Resumen

MolmoWeb2 9B es un modelo de lenguaje y visión (image-text-to-text) desarrollado por el Allen Institute for AI (Ai2) y cuantizado a formato GGUF por bartowski. Está afinado a partir de Qwen3.5-9B para actuar como agente visual de navegación web: recibe una tarea y una captura de pantalla de la página actual, genera un breve razonamiento y a continuación emite la siguiente acción de navegador (clic, escritura, desplazamiento o visita de una URL). Es, por tanto, un modelo orientado a la automatización de navegadores y a la interacción tipo computer-use.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B), se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para inglés. Su relevancia actual radica en la creciente demanda de agentes autónomos capaces de operar interfaces gráficas web de forma fiable, una tarea en la que la combinación de percepción visual y razonamiento de acciones resulta crítica.

Esta ficha describe la versión GGUF publicada por bartowski, que incluye múltiples niveles de cuantización (desde bf16 hasta Q4_0) y un archivo mmproj necesario para el procesamiento de imágenes. El repositorio ocupa 139,8 GB en total y acumula 1.603 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), afinado desde Qwen3.5-9B; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0 (y otras del repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, release b12843); incluye archivo mmproj para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se afina como modelo de visión-lenguaje para navegación web. La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se citan tres conjuntos de datos: allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding, lo que sugiere un entrenamiento orientado a preguntas visuales y a la localización (grounding) de elementos en pantalla.

La cuantización GGUF ha sido realizada con llama.cpp (release b12843) empleando imatrix, lo que mejora la calidad de las cuantizaciones de baja precisión. El modelo no emplea decodificación especulativa según la model card. El prompt format utiliza etiquetas de chat tipo ChatML con etiquetas think para el razonamiento previo a la acción, y admite definiciones de herramientas en formato XML para tool calling.

## Capacidades

- Generación de texto y razonamiento breve previo a la acción (etiquetas think).
- Percepción visual: interpretación de capturas de pantalla de páginas web.
- Acciones de navegador: clic, escritura de texto, desplazamiento y navegación a URLs.
- Soporte de tool calling / function calling mediante formato XML estructurado.
- Capacidades de agente orientadas a tareas de múltiples pasos en entornos web.
- Localización de elementos (grounding) sobre la interfaz visual.
- Respuesta a preguntas visuales (VQA) sobre el contenido de la página.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de pruebas de interfaz web: el modelo puede interpretar capturas de la aplicación y generar acciones de clic o escritura para validar flujos de usuario de forma autónoma.
- Agentes de navegación para tareas repetitivas: rellenar formularios, navegar entre páginas y extraer información siguiendo instrucciones en lenguaje natural.
- Asistencia a personas con dificultades de accesibilidad: interpretar la pantalla y ejecutar acciones descritas verbalmente por el usuario.
- Rellenado automatizado de formularios y gestión de back-office: combinar percepción visual con tool calling para introducir datos en sistemas web legacy sin API.
- Monitorización de portales y extracción de datos: navegar por páginas, localizar elementos concretos y devolver la información solicitada.
- Automatización de compras o reservas: ejecutar secuencias de clics y escritura en sitios web siguiendo un objetivo definido, con razonamiento intermedio para manejar variaciones de la interfaz.
- Integración en pipelines de agentes con herramientas externas: usar el formato de tool calling para consultar APIs auxiliares mientras se opera el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar el archivo mmproj ni el contexto):
  - bf16: ~18 GB.
  - Q8_0: ~9,5 GB.
  - Q6_K: ~7,8 GB.
  - Q5_K_M: ~6,9 GB.
  - Q4_K_M: ~5,8 GB.
  - Q4_K_S: ~5,5 GB.
- GPU recomendadas: A100 o H100 para bf16 y despliegues de alta concurrencia; RTX 4090 (24 GB) para bf16 y cuantizaciones altas; RTX 3090/4080 (16-24 GB) para Q6/Q8; GPUs de 8 GB para Q4_K_M y cuantizaciones menores.
- Cabe en GPU de consumo: sí, desde Q4_K_M (~5,8 GB) en adelante; las cuantizaciones Q6 y Q8 requieren 8-10 GB.
- Opciones de despliegue: llama.cpp (versión b12843 o superior), Ollama, y servidores compatibles con endpoints (el tag endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI). No se menciona vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al estar entrenado principalmente con datos web en inglés, puede heredar sesgos de ese dominio.
- Riesgo de alucinación: presente en tareas de razonamiento y en la interpretación de interfaces visuales; las acciones generadas deben validarse en producción.
- Limitaciones de contexto o idioma: solo soporta inglés y no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen3.5-9B) y de los datasets de entrenamiento.
- Caveat para producción: requiere el archivo mmproj para el procesamiento de imágenes; sin él, el modelo no puede interpretar capturas de pantalla. La cuantización puede degradar la precisión en tareas de grounding.
- El modelo está especializado en navegación web; su rendimiento en tareas generales de texto puede ser inferior al del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/allenai_molmoweb2_9B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp utilizada: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
