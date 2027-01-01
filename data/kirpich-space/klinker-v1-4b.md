# Kirpich-Space/Klinker-V1-4B

## Resumen

Klinker V1 4B es un modelo multimodal (imagen-texto-a-texto) de tipo experimental desarrollado por Kirpich Space, orientado a tareas cientificas y de ingenieria en los ambitos de biologia, fisica, matematicas, astronomia, investigacion espacial y dominios interdisciplinares. Se construye mediante ajuste fino completo (full fine-tuning) sobre el modelo base multimodal Qwen/Qwen3.5-4B-Base de Alibaba Cloud / Qwen Team, con 4.539.265.536 parametros totales (texto y vision).

La relevancia del proyecto radica en dos aspectos: por un lado, demuestra un proceso de ajuste fino completo en una unica GPU consumer (RTX 4060 de 8 GB de VRAM con offloading a CPU), lo que reduce la barrera de entrada para adaptar modelos multimodales de ~4,5B a dominios cientificos; por otro, introduce KTP-1, un protocolo de llamadas a herramientas implementado mediante cuatro tokens reservados que no amplian el vocabulario del modelo, junto con la capa de integracion KAIC. El modelo esta publicado bajo licencia Apache-2.0.

Un caveat de primer orden: los pesos no estan todavia publicados. El repositorio proporciona unicamente archivos de integracion (perfil KAIC, plantilla de chat, documentacion tecnica), por lo que la ejecucion local requiere un checkpoint separado. Las evaluaciones disponibles corresponden a un piloto interno de 500 pasos con 1.843.710 tokens no de padding, con resultados preliminares que el propio autor califica de no concluyentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido con 24 capas Gated DeltaNet y 8 capas de atencion completa (atencion completa cada cuarta capa); dimension del decoder 2.560; embeddings de entrada y cabeza de salida con pesos compartidos; encoder de vision que proyecta caracteristicas de imagen a la anchura del decoder |
| Parametros totales | 4.539.265.536 (texto + vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y checkpoint descritos en BF16) |
| Idiomas soportados | Ruso (ru), ingles (en), multilingue; evaluaciones piloto centradas en ruso e ingles, el resto sin evaluar |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (checkpoint no publicado; el repositorio contiene archivos de integracion: ChatML template, perfil KAIC) |

## Arquitectura y entrenamiento

El modelo emplea un decoder compartido que recibe embeddings de texto y caracteristicas visuales proyectadas a la anchura de 2.560. De las 32 capas del decoder, 24 son capas Gated DeltaNet (mecanismo de atencion lineal recurrente) y 8 son capas de atencion completa, intercaladas una cada cuatro. Los embeddings de entrada y la cabeza de salida comparten pesos. La salida unica del decoder produce respuestas en texto o llamadas a herramientas estructuradas.

El proceso publicado corresponde a un piloto denominado "Pilot 2P": ajuste fino de todos los parametros en BF16 con offloading a CPU, que proceso 1.843.710 tokens no de padding en 500 pasos, con un promedio de 501,7 tokens/s incluyendo validacion y almacenamiento de checkpoints. La perdida de validacion compuesta alcanzo su minimo de 1,2651 en el paso 400. Existe una ejecucion pendiente sobre el dataset depurado `klinker_v1_kaic`, que supero una auditoria pero cuyo entrenamiento aun no habia comenzado en el momento de actualizar la model card. No se documentan etapas de RLHF ni DPO.

La innovacion destacada es KTP-1: un protocolo de llamadas a herramientas que utiliza cuatro tokens reservados para marcar invocaciones y resultados sin ampliar el vocabulario del modelo. La integracion se gestiona a traves de KAIC, cuyos perfiles y plantilla ChatML acompanian al repositorio.

## Capacidades

- Generacion de texto y razonamiento en dominios cientificos (fisica, biologia, matematicas, astronomia, ingenieria).
- Entrada multimodal de imagenes y texto con salida de texto o llamadas a herramientas estructuradas.
- Soporte de tool calling / function calling mediante el protocolo KTP-1 y KAIC, con cuatro tokens reservados y mensajes de tipo `tool` para devolver resultados.
- Conversacion multiturno con plantilla ChatML y mensaje de sistema opcional.
- Capacidades multilingues: diseno multilingue heredado del modelo base, con evaluacion piloto limitada a ruso e ingles.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada (la model card no detalla etiquetas think ni modos de pensamiento).
- Soporte de agentes multi-paso: parcial, sujeto a la validacion de cada llamada en la aplicacion anfitriona.

## Casos de uso

- Tutoria cientifica en ruso o ingles: el modelo recibe capturas de un articulo o diagrama experimental junto con una pregunta de fisica o biologia y devuelve una explicacion razonada, usando ruso o ingles como idioma de trabajo y aprovechando la entrada visual para interpretar figuras y graficos.
- Asistente de resolucion de problemas de matematicas con apoyo visual: dado un enunciado en imagen y texto adicional, el modelo genera desarrollo y resultado, y puede delegar calculos a una herramienta externa mediante KTP-1 si la aplicacion anfitriona la expone.
- Extraccion de datos de figuras cientificas: el modelo lee graficos o tablas en imagen y los convierte en texto estructurado o en llamadas a herramientas que inseran los valores en una base de datos o en un pipeline de analisis.
- Generacion y revision de codigo cientifico en Python: la evaluacion piloto reporta 9/10 en Python pass@1, lo que lo hace adecuado como asistente de scripts de analisis numerico, siempre que la aplicacion verifique la ejecucion del codigo y las salidas.
- Ingenieria asistida por documentacion tecnica: con el contexto de un esquema o un plano en imagen, el modelo responde preguntas sobre componentes y pasos de montaje, delegando el acceso a fichas tecnicas o bases de datos mediante llamadas a herramientas.
- Correccion y apoyo educativo bilingue ruso-ingles: el modelo puede trabajar en sesiones de traduccion conceptual o de explicacion de terminos tecnicos entre ambos idiomas, dados los datos de entrenamiento centrados en ellos.
- Prototipado de agentes con KAIC: un desarrollador puede montar una integracion local de llamadas a herramientas siguiendo el perfil KAIC y la plantilla ChatML del repositorio, usando el modelo como planificador que propone llamadas y la aplicacion como validador.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas internas pequenas que comparan el modelo base con el piloto (Paso 400) y cuyos resultados el propio autor advierte que no permiten establecer fiabilidad general.

| Prueba | Base | Piloto (paso 400) |
|---|---:|---:|
| Protocolo KTP-1 | 4/15 | 12/15 |
| Prompts de datos factuales | 0/10 | 8/10 |
| Solicitudes benignas respondidas | 0/6 | 6/6 |
| Ambas posturas presentadas | 0/6 | 4/6 |
| Python pass@1 | 9/10 | 9/10 |
| Reconocimiento de incertidumbre | 1/10 | 0/10 |
| Coincidencias factuales Q4 2026 | 0/10 | 1/10 |

Contexto adicional de la model card: en 8 de 10 prompts factuales el modelo base no produjo respuesta final dentro del limite de tokens, y las puntuaciones mezclan la finalizacion de la respuesta con su contenido. No hay resultados en MMLU, HumanEval ni GSM8K publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4,54B parametros, las estimaciones orientativas son de aproximadamente 2,3-2,5 GB en BF16, 4,5-5 GB en FP8 o 2,5-3 GB en int4, aunque el repositorio no publica cifras oficiales ni cuantizaciones disponibles.
- Entrenamiento: la model card documenta ajuste fino completo viable en una RTX 4060 con 8 GB de VRAM mediante offloading a CPU (propio del piloto descrito).
- GPU recomendadas: no disponible un listado oficial. Por tamano, el modelo encaja en GPU consumer de 8 GB en cuantizacion, y en A100/H100 o RTX 4090 con margen amplio para inferencia en BF16 o FP8.
- Despliegue: el repositorio usa la libreria transformers con plantilla ChatML y perfil KAIC; la model card no documenta soporte para vLLM, llama.cpp, Ollama o TGI, y no hay pesos publicados que probar.
- Latencia y throughput: durante entrenamiento se registraron 501,7 tokens/s de media incluyendo validacion y checkpoints en la configuracion de offloading. No hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klinker V1 4B (Kirpich Space) | 4,54B (texto + vision) | no disponible | Apache-2.0 | Experimental; pesos no publicados |
| Qwen3.5-4B-Base (modelo base) | ~4B, multimodal | no disponible | no disponible | Publicado en Hugging Face |
| Otros modelos cientificos multimodales | no disponible | no disponible | no disponible | no disponible |

El unico equivalente identificable en la informacion es Qwen3.5-4B-Base, que comparte arquitectura y tamano, pero la comparacion se limita al hecho de la relacion base-ajuste; no hay datos publicos de terceros comparables en esta ficha. Las puntuaciones internas del piloto (12/15 en KTP-1 y 8/10 en factualidad frente a 4/15 y 0/10 del base) estan sesgadas hacia tareas especificas del proyecto y no sostienen una afirmacion de superioridad general.

## Limitaciones y advertencias

- Pesos no publicados: el estado es experimental y el repositorio solo contiene archivos de integracion; no es ejecutable sin un checkpoint separado.
- Alucinacion factica: el piloto invento detalles sobre proyectos de Kirpich Space y fallo las diez pruebas de reconocimiento de incertidumbre (paso de 1/10 a 0/10 tras el ajuste).
- Las puntuaciones internas son pequenas y parciales; el autor advierte explicitamente que no establecen fiabilidad general. Las coincidencias factuales Q4 2026 fueron 1/10.
- Seguridad de agentes: solo 1 de 3 llamadas que requerian aprobacion paso la comprobacion del protocolo. La aplicacion anfitriona debe imponer aprobacion humana en acciones destructivas o de red y tratar contenido externo y resultados de herramientas como no confiables.
- Cobertura linguistica: solo se evaluaron ruso e ingles; el resto de idiomas esta sin evaluar pese al caracter multilingue declarado.
- Longitud de contexto: no documentada; no se recomienda disenar aplicaciones que dependan de ventanas largas sin verificacion previa.
- Licencia Apache-2.0 permite uso comercial y modificacion, con las obligaciones habituales (atribucion, NOTICE, y mencionar cambios). El modelo base Qwen queda sujeto a su propia licencia, no especificada en la informacion disponible.
- Codigo y calculos: aunque Python pass@1 es 9/10, el fallo de las pruebas de incertidumbre recomienda verificar en ejecucion los calculos y codigo generados.

## Enlaces

- Hugging Face: https://huggingface.co/Kirpich-Space/Klinker-V1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Documentacion tecnica del repositorio: TECHNICAL.md (secciones architecture, training, evaluation, integration)
- Perfil KAIC: kaic_profile.json
- Plantilla de chat: chat_template.jinja
- Licencia: LICENSE (Apache-2.0), NOTICE, CITATION.bib
- Version en ruso de la model card: README.ru.md
- Otros enlaces (papers, blogs, demos): no disponibles
