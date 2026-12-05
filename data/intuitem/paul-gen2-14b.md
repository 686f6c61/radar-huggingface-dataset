# intuitem/Paul-Gen2-14B

## Resumen

Paul-Gen2-14B es un modelo de lenguaje especializado en ciberseguridad, y más concretamente en gobernanza, riesgo y cumplimiento (GRC), desarrollado por intuitem. Se trata de un fine-tuning de Ministral-3-14B-Instruct-2512 de Mistral, orientado a la comunidad francófona y centrado en la metodología EBIOS Risk Manager (EBIOS RM) de la ANSSI, la norma ISO/IEC 27005 y la homologación de seguridad. El modelo responde en francés e inglés.

Esta es la iteración Gen2 (v64avg) del modelo, que sucede a Poulpe Gen1 sobre la misma base, con un 40 % más de datos de entrenamiento y habiendo eliminado las filas que contradecían las fuentes. El modelo está pensado para servir como backend de IA de CISO Assistant, la herramienta de gestión de ciberseguridad de intuitem, y funciona tanto de forma autónoma como integrado en cualquier aplicación compatible con la API de chat de OpenAI.

Con 13.945.031.680 parámetros (aproximadamente 14B), pesos en safetensors bf16 (unos 27 GB) y licencia Apache-2.0, el modelo declina explícitamente los temas fuera del ámbito de la ciberseguridad y la informática. Su relevancia radica en ser un modelo abierto y de tamaño contenido, especializado en un dominio regulado y con soporte nativo de tool calling y salida JSON, lo que facilita su integración en flujos de análisis de riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Ministral 3 14B Instruct); detalles internos no disponibles |
| Parametros totales | 13.945.031.680 (aproximadamente 14B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, unos 27 GB); incluye chat template y system prompt por defecto (SYSTEM_PROMPT.txt) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-14B-Instruct-2512 de Mistral y se ha ajustado mediante QLoRA con rango 16. Los pesos publicados son la media de dos ejecuciones con semillas distintas. El ajuste se realizó sobre aproximadamente 60.000 ejemplos durante una época, en una única RTX 3090, lo que indica un coste de entrenamiento contenido y un proceso reproducible en hardware de consumo.

Los datos de entrenamiento fueron generados por un modelo profesor (Gemma 4 31B, Apache-2.0) a partir de documentos de referencia: pares pregunta-respuesta, correcciones de premisas falsas, sesiones de facilitación multi-turno, además de llamadas a herramientas y respuestas generales de TI producidas por el modelo base. Los ejemplos son reformulaciones, no los documentos originales. Las fórmulas, escalas de valoración y tablas que los documentos de la ANSSI solo presentan como figuras fueron transcritas previamente por el profesor desde las imágenes de las páginas y verificadas contra ellas. Las fuentes incluyen documentos de la ANSSI (bajo Licence Ouverte / Etalab, con autorización expresa para los que no llevan licencia), informes de ENISA (CC BY 4.0), publicaciones del NIST y MITRE ATT&CK / CAPEC.

## Capacidades

- Generación de texto y razonamiento especializado en metodología EBIOS RM: talleres, conceptos, vocabulario, escalas de valoración y entregables.
- Guía paso a paso de un análisis de riesgos, desde el encuadre hasta el plan de tratamiento del riesgo.
- Tool calling / function calling cuando la aplicación proporciona herramientas (por ejemplo, las herramientas MCP de CISO Assistant).
- Salida en JSON bajo petición, validada contra esquema.
- Respuestas en francés e inglés.
- Conocimientos generales de ciberseguridad y de TI.
- Facilitación de sesiones multi-turno, incluida la conducción de estudios con respuestas breves.
- Declina explícitamente los temas fuera del ámbito de ciberseguridad e informática.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido, pese a que el pipeline figure como image-text-to-text en los metadatos de Hugging Face.

## Casos de uso

- Asistente de análisis de riesgos EBIOS RM: el modelo puede guiar al usuario por los cinco talleres de la metodología, explicar conceptos y escalas, y proponer entregables. Es adecuado porque fue entrenado específicamente sobre la guía EBIOS RM v1.5 (2024) y la corrección del estudio de caso de la ANSSI.
- Backend de CISO Assistant: integrado mediante las herramientas MCP de la plataforma, el modelo ejecuta llamadas a herramientas para consultar y registrar información de gestión de riesgos. Su puntuación de 1.000 en el conjunto de tool calling held out respalda esta función.
- Generación de informes estructurados en JSON: para pipelines que necesitan salida validada contra esquema (por ejemplo, extracción de eventos temidos, activos o escenarios), el modelo ofrece salida JSON determinista y validada.
- Formación y concienciación en ciberseguridad: puede responder preguntas de usuarios no expertos sobre EBIOS RM y seguridad general, declinando los temas fuera de ámbito, lo que lo hace apropiado para entornos de formación internos.
- Corrección de premisas erróneas en auditorías: el modelo está entrenado para corregir premisas falsas o parciales (36 de 60 corregidas firmemente en la evaluación), útil para revisar borradores de análisis de riesgos.
- Apoyo a la homologación de seguridad: responde preguntas sobre el proceso de homologación francés y su relación con ISO/IEC 27005, sirviendo de apoyo documental a equipos de cumplimiento.
- Integración vía API compatible con OpenAI: cualquier aplicación que hable la API de chat de OpenAI puede usar el modelo desplegado con vLLM mediante `vllm serve intuitem/Paul-Gen2-14B`.

## Benchmarks y rendimiento

Puntuaciones entre 0 y 1 sobre conjuntos held out. Los conjuntos de conocimiento y facilitación se evalúan con un juez LLM contra respuestas de referencia y páginas fuente; tool calling y JSON se comprueban de forma determinista. El ruido del juez es de aproximadamente ±0,02.

| Conjunto | Elementos | Esta versión | Poulpe Gen1 |
|---|---|---|---|
| Preguntas EBIOS RM a libro cerrado | 338 | 0.441 | 0.405 |
| Premisas verdaderas, falsas y parciales | 134 | 0.412 | 0.362 |
| Facilitación de talleres (multi-turno) | 36 | 0.525 | 0.528 |
| Conducción de estudio con respuestas breves (multi-turno) | 18 | 0.640 | 0.546 |
| Identidad, ámbito, TI general | 26 | 0.838 | 0.790 |
| Tool calling (herramientas MCP de CISO Assistant, held out) | 36 | 1.000 | 0.986 |
| Salida JSON (validada contra esquema) | 10 | 1.000 | 1.000 |

Datos adicionales de la evaluación: 36 de 60 premisas falsas corregidas firmemente; 29 de 338 respuestas a libro cerrado enmarcadas con el método o taller equivocado; 5 respuestas repetidas en 18 sesiones de respuestas breves; 0 llamadas a herramientas que afirmen una acción sin invocar la herramienta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 28 GB solo para pesos, más overhead de contexto y KV cache; se recomienda al menos 40 GB de VRAM para uso cómodo.
- Cuantizaciones de 8 bits o 4 bits permitirían reducir el requisito a rangos de 14-16 GB y 8-10 GB respectivamente, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 (40 u 80 GB), H100, L40S o RTX A6000 para bf16 sin cuantizar. En consumer, una RTX 4090 (24 GB) requiere cuantización para bf16 completo; una RTX 3090 (24 GB) se usó para el entrenamiento QLoRA, no necesariamente para inferencia bf16.
- Opciones de despliegue: transformers (pipeline), vLLM (`vllm serve intuitem/Paul-Gen2-14B`), y cualquier runtime compatible con safetensors. No se documentan opciones GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paul-Gen2-14B | ~14B | no disponible | GRC / EBIOS RM / ciberseguridad | Apache-2.0 | Hugging Face |
| Ministral-3-14B-Instruct-2512 (base) | ~14B | no disponible | Propósito general | no disponible en la información | Hugging Face (Mistral) |
| Poulpe Gen1 | ~14B (misma base) | no disponible | GRC / EBIOS RM | Apache-2.0 (según autor) | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos especializados en GRC comparables en la información proporcionada.

## Limitaciones y advertencias

- El texto exacto de las escalas de valoración (gravedad, probabilidad, criterios de partes interesadas) y los valores de los ejemplos resueltos de la guía pueden recordarse de forma imperfecta; un valor de ejemplo puede presentarse como si el método lo fijara. Conviene verificarlo contra la guía de la ANSSI o proporcionar las páginas relevantes mediante recuperación (RAG) cuando la precisión sea crítica.
- Los estudios largos conducidos con respuestas muy breves pueden derivar o repetir un paso.
- Sigue la guía EBIOS RM v1.5 (2024); los términos de la versión de 2018 (por ejemplo, "criticité" de una parte interesada) no siempre se mapean a los actuales.
- No es asesoramiento legal ni regulatorio; el análisis de riesgos sigue siendo responsabilidad de quienes lo realizan.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor recomienda contrastar las respuestas con la guía de la ANSSI.
- Declina los temas fuera de ciberseguridad e informática, lo que limita su uso como asistente generalista.
- Solo soporta francés e inglés.
- No se documentan sesgos específicos más allá de los derivados de las fuentes (ANSSI, ENISA, NIST, MITRE).
- La licencia Apache-2.0 permite uso comercial, pero las fuentes subyacentes tienen sus propias condiciones (Etalab, CC BY 4.0, licencia MITRE), que deben respetarse al redistribuir contenido derivado.

## Enlaces

- Hugging Face: https://huggingface.co/intuitem/Paul-Gen2-14B
- Web del autor: https://intuitem.com
- CISO Assistant (repositorio): https://github.com/intuitem/ciso-assistant-community
- Guía EBIOS RM de la ANSSI (documento de referencia): https://cyber.gouv.fr/documents/479/Correction_Etude_de_Cas.pdf
- Ficha método ANSSI – Atelier 1 y 3 (gravedad de eventos temidos): https://messervices.cyber.gouv.fr/documents-guides/Fiche_methode-Evaluer_la_gravite_des_evenements_redoute-atelier_1.pdf
- Ficha método ANSSI – Atelier 1 (perímetro de negocio y técnico): https://messervices.cyber.gouv.fr/documents-guides/ (enlace truncado en la información disponible)
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
