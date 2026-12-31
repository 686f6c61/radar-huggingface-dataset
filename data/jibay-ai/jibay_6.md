# Jibay-Ai/Jibay_6

## Resumen

Jibay 6 es la sexta generacion de la familia de modelos de lenguaje de Jibay-Ai, un equipo que declara haber entrenado el modelo desde cero en Iran. La model card lo presenta como un salto generacional de aproximadamente 15 veces el tamano de Jibay 5 y Jibay 5.1, superando los 100.000 millones de parametros (sin cifra exacta publicada), y con capacidades reforzadas en programacion, ciberseguridad, uso de herramientas y control de navegador.

El modelo se distribuye exclusivamente como servicio: la model card indica explicitamente que no es open-weight ni open-source y que el acceso se realiza a traves de la plataforma https://platform.jibay.ir/. Incluye una ventana de contexto de 1.050.000 tokens, hasta 262.000 tokens de salida, entrada multimodal limitada a audio y video con reconocimiento de voz, y seis niveles de esfuerzo de razonamiento (minimal, low, medium, high, xhigh y max), siendo max el unico no disponible en API ni en la aplicacion.

Su relevancia actual radica en dos decisiones de diseno: el enfasis declarado en reducir alucinaciones respecto a modelos frontera (con un benchmark privado propio, J-HRE) y la apuesta por agentes con control de ordenador, navegacion web y generacion de artefactos como PDF o posters. La vertiente de seguridad tambien se presenta como diferencial, con resistencia a jailbreaks y rechazo de codigo malicioso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descripcion generica como LLM; no se detalla transformer ni MoE) |
| Parametros totales | mas de 100.000 millones, cifra exacta no divulgada |
| Parametros activos | no disponible |
| Longitud de contexto | 1.050.000 tokens de entrada; hasta 262.000 tokens de salida |
| Tipos de cuantizacion | no disponible (modelo cerrado, sin pesos publicados) |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | apache-2.0 declarada en la model card, aunque los pesos no se publican |
| Formato de pesos | no disponible (pesos cerrados, solo API) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna: no se especifica si es un transformer denso, un mezcla de expertos (MoE) ni si incorpora atencion lineal o capas hibridas. Tampoco se indican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni procedimiento de post-entrenamiento. Lo unico declarado es que el modelo fue entrenado desde cero por Jibay-Ai en Iran y que su numero de parametros supera los 100.000 millones.

Las innovaciones que la model card si menciona son de producto mas que de arquitectura: seis niveles de esfuerzo de razonamiento seleccionables por el usuario, ejecucion con razonamiento extendido ("thinking") activado en las evaluaciones publicadas, y una capa de integracion con ordenador y navegador para agentes. Las puntuaciones de benchmark reportadas se obtuvieron con el modo de razonamiento activado en nivel max y con herramientas habilitadas; en niveles inferiores, como xhigh, las pruebas no usaron herramientas.

## Capacidades

- Generacion de texto y analisis "profesional" segun la model card, con enfasis en conocimiento general, historia y politica.
- Programacion avanzada, incluyendo ejemplos declarados de aplicaciones y juegos 3D con Three.js, HTML y Unity.
- Tool calling y function calling con una precision superior a Jibay 5.1, segun el autor.
- Agentica de varios pasos: la model card describe tolerancia a workflows automatizados y agentes.
- Control de ordenador, navegacion web y control del navegador.
- Generacion de PDF profesionales y posters basados en texto, con seleccion libre de tipografia y maquetacion.
- Entrada multimodal limitada: acepta ficheros de audio y video, pero el analisis se restringe a reconocimiento de voz y contenido hablado.
- Razonamiento configurable en seis niveles: minimal, low, medium, high, xhigh y max (este ultimo no ofrecido en API ni en app).
- Resistencia declarada a jailbreaks y rechazo de generacion de codigo malicioso.
- Capacidades multilingues: no detalladas.

## Casos de uso

- Agentes de automatizacion web: la combinacion de navegacion, control de navegador y tool calling permite construir agentes que rellenan formularios, extraen informacion de paginas y ejecutan flujos multi-paso sobre sitios externos.
- Ingenieria de software asistida: sus capacidades declaradas de programacion y tool calling encajan en pipelines de revision de codigo o generacion de modulos, aunque el rendimiento exacto no esta verificado con benchmarks publicos.
- Desarrollo de prototipos 3D y juegos: la model card cita ejemplos en Three.js, HTML y Unity, lo que lo hace candidato para prototipado rapido de escenas interactivas y mecanicas de juego.
- Investigacion con documentos extensos: la ventana de 1.050.000 tokens permite cargar libros completos, expedientes o bases de codigo y hacer preguntas cruzadas sobre el material sin trocear.
- Generacion documental: la creacion de PDF profesionales y posters de texto puede usarse para informes, dosieres comerciales y material grafico sencillo a partir de plantillas o instrucciones.
- Analisis de material audiovisual hablado: la entrada de audio y video con reconocimiento de voz sirve para resumir reuniones, entrevistas o transcripciones de clases.
- Atencion al cliente con razonamiento calibrado: los niveles de esfuerzo permiten elegir entre respuestas rapidas (minimal/low) y analisis profundo (high/xhigh) segun el coste tolerado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark privado propio, J-HRE, orientado a penalizar fabricaciones y alucinaciones (menor puntuacion es mejor), y afirma que Jibay 6 alucina menos que Jibay 5.1, GPT-6.3 Astra y Claude Opus 5.5, pero no se incluyen las cifras concretas. Tampoco se detallan resultados de MMLU, HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- No aplica inferencia local: el modelo es cerrado, no publica pesos y solo se accede via API de Jibay.
- VRAM estimada: no disponible; con mas de 100.000 millones de parametros, la inferencia en local requeriria infraestructura multigrafica si los pesos existieran, pero no estan disponibles.
- GPUs recomendadas: no aplica para usuarios finales; el calculo recae en la infraestructura del proveedor.
- Consumo en GPU de consumo: no es posible ejecutarlo en RTX 4090, A100, H100 ni similares al no existir pesos descargables.
- Opciones de despliegue: exclusivamente API (https://platform.jibay.ir/). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque los pesos no se distribuyen.
- Latencia y throughput: no disponibles; dependen del nivel de esfuerzo de razonamiento escogido y no se publican mediciones.

## Comparativa con modelos similares

| Aspecto | Jibay 6 | GPT-6.3 Astra (mencionado por el autor) | Claude Opus 5.5 (mencionado por el autor) |
|---|---|---|---|
| Parametros | mas de 100.000 millones | no disponible | no disponible |
| Contexto | 1.050.000 tokens | no disponible | no disponible |
| Salida maxima | 262.000 tokens | no disponible | no disponible |
| Licencia | apache-2.0 declarada en metadatos, pesos cerrados | cerrado | cerrado |
| Disponibilidad | solo API de Jibay | no disponible | no disponible |
| Rendimiento comparado | afirmado mejor en J-HRE (alucinacion), sin cifras | no disponible | no disponible |

La unica comparacion cuantitativa disponible es la declaracion del autor de que Jibay 6 obtiene mejor puntuacion en J-HRE que GPT-6.3 Astra y Claude Opus 5.5, sin datos numericos publicados. No hay disponibilidad de comparativas con modelos abiertos de tamano equivalente.

## Limitaciones y advertencias

- Licencia contradictoria: los metadatos declaran apache-2.0, pero la model card afirma que el modelo no es open-weight ni open-source. No se publican pesos, por lo que la licencia no es ejercitable en la practica.
- Cifra de parametros sin confirmar: solo se afirma "mas de 100.000 millones", sin arquitectura, numero exacto ni parametros activos.
- Entrada multimodal muy limitada: acepta audio y video, pero solo reconoce voz; no se declara vision general sobre imagenes.
- Idiomas no especificados: la model card no enumera idiomas soportados, lo que dificulta evaluar su rendimiento en castellano u otras lenguas.
- Riesgo de alucinacion: aunque el autor lo presenta como su principal mejora, no hay evaluaciones independientes que lo respalden.
- Benchmarks no verificables: las afirmaciones sobre J-HRE y comparativas con modelos frontera se apoyan en un benchmark privado sin datos publicados.
- Dependencia de un unico proveedor: al ser API cerrada en una plataforma regional, la disponibilidad, latencia, politica de datos y estabilidad del servicio no estan documentadas.
- Precios por millon de tokens: 1,50/4,00 USD en minimal/low, 2,25/5,50 USD en medium y 3,00/8,00 USD en high/xhigh; el nivel max no esta disponible en API.
- Es posible que las capacidades de "computer use" requieran la aplicacion oficial y permisos adicionales, y la model card solo detalla la disponibilidad de imagenes de trabajo para usuarios Plus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibay-Ai/Jibay_6
- Plataforma de API: https://platform.jibay.ir/
- Sitio del autor: https://jibay.ir/
- No se han encontrado papers, repositorios de codigo ni demos adicionales en la informacion proporcionada.
