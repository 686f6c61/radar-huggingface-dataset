# intuitem/Paul-Gen2-14B-MLX-4bit

## Resumen

Paul-Gen2-14B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Paul Gen2, un ajuste fino de Ministral 3 14B Instruct desarrollado por intuitem y especializado en gobernanza, riesgo y cumplimiento (GRC) de ciberseguridad. Esta variante concreta esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm, con un peso de repositorio de 7,6 GB y 13.506.073.600 parametros reales almacenados en safetensors. La licencia es Apache 2.0.

El modelo cubre especificamente el marco EBIOS Risk Manager (EBIOS RM) de la ANSSI, la norma ISO/IEC 27005 y los procesos de homologacion de seguridad, con respuestas en frances e ingles. Puede actuar como backend de IA de CISO Assistant y funciona con cualquier aplicacion compatible con la API de chat de OpenAI, incluyendo soporte de tool calling y salida JSON validada por esquema.

Su relevancia practica radica en que es una alternativa abierta y ligera (4 bits, ejecutable en un Mac) para tareas de analisis de riesgos que normalmente requieren modelos propietarios o consultoria especializada. La iteracion publicada es la v64avg, resultado de promediar dos ejecuciones de ajuste con semillas distintas sobre unos 60.000 ejemplos generados por un modelo profesor a partir de documentos de ANSSI, ENISA, NIST y MITRE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Ministral 3 14B Instruct, tag mistral3) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, group size 64 (unica publicada en este repo) |
| Idiomas soportados | Frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Ministral 3 14B Instruct, un transformer denso de Mistral AI con alrededor de 13.500 millones de parametros. Sobre el se aplico un ajuste fino con QLoRA de rango 16, entrenado durante una sola epoca en una unica RTX 3090 con aproximadamente 60.000 ejemplos. Los pesos publicados son la media de dos ejecuciones con semillas distintas (iteracion v64avg).

Los datos de entrenamiento no son los documentos originales, sino reformulaciones generadas por un modelo profesor (Gemma 4 31B, Apache 2.0) a partir de fuentes publicas: guias de EBIOS RM de la ANSSI, informes de ENISA (CC BY 4.0), publicaciones del NIST y MITRE ATT&CK/CAPEC. El conjunto incluye pares pregunta-respuesta, correcciones de premisas falsas, sesiones de facilitacion multiturno, llamadas a herramientas y respuestas generales de TI generadas por el modelo base. Las formulas, escalas de valoracion y tablas que solo aparecen como figuras en los PDF de ANSSI fueron transcritas por el profesor a partir de las imagenes y verificadas antes de generar los ejemplos. La cuantizacion a 4 bits con MLX se aplico posteriormente sobre los pesos ajustados.

## Capacidades

- Generacion de texto conversacional en frances e ingles sobre ciberseguridad y TI.
- Razonamiento sobre el metodo EBIOS RM: talleres, conceptos, vocabulario, escalas de valoracion y entregables.
- Guia paso a paso de un analisis de riesgos, desde el encuadre hasta el plan de tratamiento.
- Deteccion y correccion de premisas falsas o parcialmente falsas en preguntas del usuario.
- Tool calling / function calling, verificado contra las herramientas MCP de CISO Assistant.
- Salida en JSON validada por esquema.
- Facilitacion multiturno de talleres y conduccion de estudios con respuestas breves.
- Respuestas generales de ciberseguridad y TI fuera del marco EBIOS.
- Declina temas fuera del ambito de ciberseguridad y TI.

## Casos de uso

- Asistente de analisis de riesgos EBIOS RM: el modelo guia al usuario por los talleres 1 a 5, propone escalas de gravedad y probabilidad y ayuda a redactar el plan de tratamiento, apoyandose en su ajuste especifico sobre la guia v1.5 de la ANSSI.
- Backend de CISO Assistant: integrado mediante la API de chat de OpenAI, ejecuta las herramientas MCP de la plataforma para consultar y registrar informacion de cumplimiento dentro del flujo de trabajo del usuario.
- Formacion interna en GRC: sesiones multiturno donde el modelo actua como facilitador de talleres simulados, corrigiendo premisas erroneas y explicando vocabulario del metodo.
- Generacion de informes estructurados: produce salidas JSON validas por esquema para alimentar pipelines de reporting de riesgos o sistemas de ticketing sin postprocesado manual.
- Soporte a equipos de homologacion de seguridad: responde consultas sobre ISO/IEC 27005 y procesos de homologacion, con la salvedad de que la validacion final recae en el analista.
- Despliegue local en portatiles Mac: al estar cuantizado a 4 bits (unos 7 GB), permite ejecutar el modelo en Apple Silicon sin GPU dedicada, util para entornos con requisitos de confidencialidad que impiden enviar datos a la nube.
- Primer filtro en mesas de ayuda de seguridad: responde consultas generales de TI y ciberseguridad y deriva al analista humano cuando la pregunta queda fuera de su ambito.

## Benchmarks y rendimiento

Puntuaciones entre 0 y 1 sobre conjuntos reservados. Los conjuntos de conocimiento y facilitacion se evaluan con un juez LLM contra respuestas de referencia y las paginas fuente; tool calling y JSON se comprueban de forma determinista. El ruido del juez es de aproximadamente ±0,02.

| Conjunto | Items | Esta version | Poulpe Gen1 |
|---|---|---|---|
| Preguntas EBIOS RM a libro cerrado | 338 | 0,441 | 0,405 |
| Premisas verdaderas, falsas y parciales | 134 | 0,412 | 0,362 |
| Facilitacion de talleres (multiturno) | 36 | 0,525 | 0,528 |
| Conduccion de un estudio con respuestas breves (multiturno) | 18 | 0,640 | 0,546 |
| Identidad, alcance, TI general | 26 | 0,838 | 0,790 |
| Tool calling (herramientas MCP de CISO Assistant, reservado) | 36 | 1,000 | 0,986 |
| Salida JSON (validada por esquema) | 10 | 1,000 | 1,000 |

Metricas complementarias: 36 de 60 premisas falsas corregidas de forma firme; 29 de 338 respuestas a libro cerrado enmarcadas con el metodo o taller equivocado; 5 respuestas repetidas en 18 sesiones de respuestas breves; 0 llamadas a herramientas que declaren una accion sin ejecutarla.

## Requisitos de hardware

- VRAM estimada: al ser MLX para Apple Silicon, usa memoria unificada; el repo ocupa 7,6 GB y los pesos 4 bits rondan los 7 GB, por lo que se recomienda un equipo con al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con 16 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer hardware: si, en Macs con memoria unificada suficiente; no es desplegable directamente en GPUs de consumo tipo RTX 4090 sin reconvertir los pesos a otro formato.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.chat`), LM Studio en Mac (buscar "Paul" y elegir la version MLX). Para otros entornos seria necesario usar el modelo base no cuantizado o generar una cuantizacion GGUF propia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paul-Gen2-14B-MLX-4bit | 13,5B (4 bits) | no disponible | GRC y ciberseguridad (EBIOS RM, ISO 27005) | Apache 2.0 | Hugging Face, MLX |
| Ministral 3 14B Instruct (base) | ~14B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Poulpe Gen1 | no disponible | no disponible | GRC y ciberseguridad | no disponible en la informacion | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks de modelos de proposito general comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la evolucion frente a Poulpe Gen1 recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- La redaccion exacta de las escalas de valoracion (gravedad, probabilidad, criterios de partes interesadas) y los valores de los ejemplos resueltos de la guia pueden recuperarse de forma imperfecta; un valor de ejemplo puede presentarse como si el metodo lo fijara.
- Las respuestas a libro cerrado pueden enmarcarse con el metodo o taller equivocado (29 de 338 en la evaluacion).
- Los estudios largos conducidos con respuestas muy breves pueden desviarse o repetir un paso.
- Sigue la guia EBIOS RM v1.5 (2024); los terminos de la version de 2018 (por ejemplo, "criticite" de una parte interesada) no siempre se mapean a los actuales.
- No es asesoramiento legal ni regulatorio; el analisis de riesgos sigue siendo responsabilidad de quienes lo realizan.
- Riesgo de alucinacion en datos concretos: se recomienda verificar contra la guia de la ANSSI o proporcionar las paginas relevantes mediante recuperacion cuando la precision sea critica.
- Ambito limitado a ciberseguridad y TI; declina otros temas.
- Solo soporta frances e ingles.
- La licencia Apache 2.0 permite uso comercial, pero las fuentes subyacentes tienen sus propias condiciones (Etalab 2.0 con permiso de ANSSI, CC BY 4.0 de ENISA, obras del Gobierno de EE. UU. de NIST y licencia de MITRE para ATT&CK y CAPEC); conviene revisar `NOTICE-MITRE.txt` y las atribuciones antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intuitem/Paul-Gen2-14B-MLX-4bit
- Modelo base: https://huggingface.co/intuitem/Paul-Gen2-14B
- Sitio del autor: https://intuitem.com
- CISO Assistant (GitHub): https://github.com/intuitem/ciso-assistant-community
- Correccion del estudio de caso EBIOS RM (ANSSI): https://cyber.gouv.fr/documents/479/Correction_Etude_de_Cas.pdf
- Ficha metodo, taller 1 y 3, evaluar la gravedad: https://messervices.cyber.gouv.fr/documents-guides/Fiche_methode-Evaluer_la_gravite_des_evenements_redoute-atelier_1.pdf
- Ficha metodo, taller 1, identificar el perimetro: https://messervices.cyber.gouv.fr/documents-guides/Fiche_methode-Identifier_le_perimetre_metier_et_technique-atelier_1.pdf
