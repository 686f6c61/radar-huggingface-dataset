# EryriLabs/llama-3.2-uk-legislation-instruct-3b-GGUF

## Resumen

Llama 3.2 UK Legislation 3B Instruct GGUF es la version cuantizada en formato GGUF del modelo EryriLabs/llama-3.2-uk-legislation-instruct-3b, un ajuste fino sobre Llama 3.2 3B Instruct orientado a legislacion del Reino Unido. Lo desarrolla EryriLabs (Dwain Barnes), un proyecto independiente de investigacion y hobby, y se distribuye bajo licencia CC-BY-4.0. El modelo cuenta con 3.606.752.320 parametros y esta pensado para ejecutarse en hardware de bajos recursos en entornos offline.

La model card lo presenta como un asistente ligero en ingles para orientacion basica en ciberseguridad, entrenado como parte de una serie de articulos de blog sobre la construccion de "Sara", un asistente de ciberseguridad para portatiles cotidianos. El dataset declarado es EryriLabs/uk_legislation_alpaca_style_cleaned, en formato estilo Alpaca. El repositorio GGUF ocupa 13,3 GB, lo que indica que incluye multiples niveles de cuantizacion.

Su relevancia radica en que permite desplegar un modelo de 3B ajustado a un dominio especifico (legislacion britanica) en CPU o GPU de consumo mediante llama.cpp u Ollama, con una plantilla de chat compatible con el formato ChatML de Llama 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct; detalles finos no disponibles) |
| Parametros totales | 3.606.752.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples niveles incluidos en el repo; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Modelo base | EryriLabs/llama-3.2-uk-legislation-instruct-3b |
| Dataset de entrenamiento | EryriLabs/uk_legislation_alpaca_style_cleaned |
| Desarrollador | EryriLabs (Dwain Barnes) / GPT-LABS.AI segun la model card |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de Llama 3.2 3B Instruct, una arquitectura transformer decoder-only densa de 3.606.752.320 parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO en el ajuste. El dataset declarado, EryriLabs/uk_legislation_alpaca_style_cleaned, sugiere un formato instruccion estilo Alpaca orientado a contenido legislativo del Reino Unido, aunque la model card describe el uso previsto como asistencia basica en ciberseguridad, lo que introduce cierta ambiguedad sobre el dominio real del ajuste.

Esta version concreta del repositorio es una cuantizacion GGUF del modelo base, destinada a reducir el consumo de memoria y permitir inferencia en dispositivos con recursos limitados. La model card incluye una plantilla de chat en formato ChatML (etiquetas im_start/im_end) y parametros recomendados de temperatura 0,4. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a consultas sobre legislacion del Reino Unido y orientacion basica en ciberseguridad.
- Ajuste fino por instrucciones (formato Alpaca) para respuestas a preguntas y tareas de tipo asistente.
- Ejecucion offline en hardware de bajos recursos gracias a la cuantizacion GGUF.
- Compatibilidad con plantilla de chat ChatML y con el ecosistema Ollama/llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Consulta de referencia legislativa britanica en entornos sin conexion: el modelo puede responder preguntas sobre normativa del Reino Unido en portatiles o equipos sin acceso a internet, usando una cuantizacion GGUF de bajo consumo de memoria.
- Asistente local de orientacion en ciberseguridad: segun la model card, sirve como asistente ligero para guias basicas de ciberseguridad en ingles, integrado en aplicaciones de escritorio mediante Ollama.
- Prototipado rapido de asistentes legales: permite validar flujos de pregunta-respuesta sobre legislacion en un modelo de 3B antes de escalar a modelos mayores, con coste de infraestructura minimo.
- Educacion y demostraciones academicas: util para ilustrar tecnicas de fine-tuning y cuantizacion GGUF en cursos o talleres, dado su tamano reducido y licencia permisiva.
- Despliegue en dispositivos edge: al caber en CPU o GPU de consumo, puede embeberse en aplicaciones locales de consulta documental sin depender de APIs en la nube.
- Generacion de borradores de resumenes normativos: con temperatura baja (0,4 recomendada) puede producir resumenes preliminares de textos legales que un humano revisa despues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3,6B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 2-3 GB, pero el repo de 13,3 GB sugiere la presencia de multiples niveles, incluidos algunos de mayor precision.
- GPU recomendadas: no especificadas en la model card; el modelo esta disenado para hardware de bajos recursos y ejecucion offline.
- Cabe en GPU de consumo: si, es el caso de uso declarado (portatiles y equipos de gama baja), aunque no se enumeran modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (se incluye Modelfile de ejemplo), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EryriLabs/llama-3.2-uk-legislation-instruct-3b-GGUF | 3,6B | No disponible | CC-BY-4.0 | GGUF | Fine-tune de Llama 3.2 3B para legislacion UK |
| Llama 3.2 3B Instruct (Meta) | 3,2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Modelo base generalista |
| Modelos legales 3B de otros autores | No disponible | No disponible | Variable | Variable | No se dispone de datos verificados en la informacion proporcionada |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada mas alla del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente; al derivar de Llama 3.2 3B hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en un dominio legal; la propia model card advierte de que las salidas no constituyen asesoramiento legal, medico, financiero ni profesional.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero deben respetarse tambien las condiciones de la licencia del modelo base Llama 3.2 de Meta.
- Caveat de produccion: es un proyecto hobby e independiente distribuido "AS IS", sin garantias; no apto para toma de decisiones de alto riesgo ni consultas profesionales avanzadas.
- Ambiguedad de dominio: el nombre y el dataset apuntan a legislacion UK, mientras que la model card describe el uso previsto como orientacion basica en ciberseguridad; conviene validar el comportamiento real antes de usarlo en produccion.
- Popularidad muy baja (75 descargas, 0 likes) y sin benchmarks publicados, lo que limita la evidencia sobre su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/llama-3.2-uk-legislation-instruct-3b-GGUF
- Modelo base: https://huggingface.co/EryriLabs/llama-3.2-uk-legislation-instruct-3b
- Dataset: https://huggingface.co/datasets/EryriLabs/uk_legislation_alpaca_style_cleaned
- Blog del autor: https://www.eryrilabs.co.uk/post/building-sara-a-lightweight-cybersecurity-assistant-for-everyday-laptops
