# ggufvault/Shield-Jev-1.0-9B-GGUF

## Resumen

Shield-Jev-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Shield-Jev-1.0-9B, desarrollado por ggufvault a partir del modelo base ant-intl/Shield-Jev-1.0-9B (linaje upstream: baselabs/elephant-1). Se trata de un modelo vision-lenguaje de 9,41B parametros orientado a tareas de gestion de riesgos, cumplimiento normativo y toma de decisiones basada en documentos e imagenes.

La publicacion responde a la necesidad de desplegar localmente un modelo multimodal de ~9B con cuantizacion estatica K-Quant (Q6_K, Q5_K_M, Q4_K_M) compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio incluye proyector multimodal (mmproj) y una plantilla ChatML de Qwen lista para modo thinking y tool calling, lo que facilita su integracion en pipelines de analisis documental y agentes.

Su relevancia actual radica en la combinacion de capacidades multimodales con cuantizaciones que reducen el consumo de VRAM hasta rangos de GPU de consumo, manteniendo soporte de function calling y razonamiento multi-paso dentro de un flujo conversacional tipo ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 9,41B segun model card; 8.953.803.264 parametros en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (con mmproj para vision), repositorio de 22,0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-lenguaje con pipeline image-text-to-text. La plantilla de chat incrustada en el GGUF (ChatML de Qwen, 7.756 caracteres) soporta contenido multimodal con marcadores de vision para imagenes y video, etiquetas think para razonamiento y bloques tool_call para function calling. El checkpoint GGUF se genera mediante conversion estatica K-Quant con llama.cpp.

Los detalles de entrenamiento del modelo base no se documentan en la informacion disponible. Como referencia del proceso de cuantizacion, ggufvault emplea el corpus de calibracion bartowski_v6 Hybrid, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el proposito declarado de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo. No consta informacion sobre numero de tokens de entrenamiento, composicion del dataset del modelo base ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla ChatML.
- Procesamiento multimodal image-text-to-text mediante proyector mmproj: interpretacion de imagenes para analisis y decision.
- Soporte de vision para imagenes y video en la plantilla de chat (marcadores vision_start, image_pad, video_pad).
- Modo thinking integrado en la plantilla (etiquetas think), orientado a razonamiento antes de responder.
- Tool calling y function calling con formato de bloque tool_call en JSON.
- Adecuado para flujos de analisis de riesgos, cumplimiento normativo y toma de decisiones (tags declarados: risk-management, compliance, decision-model, technical-report).
- Capacidad de razonamiento multi-paso mediante cadenas de pensamiento.

## Casos de uso

- Analisis de documentos regulatorios: el modelo puede extraer clausulas y requisitos de informes tecnicos o normativos en ingles, gracias a su especializacion declarada en compliance y risk-management.
- Revision de imagenes en auditorias: con mmproj puede procesar capturas, formularios escaneados o fotografias de infraestructuras y generar descripciones estructuradas para informes de cumplimiento.
- Asistente de evaluacion de riesgos: integrado en una aplicacion interna mediante ChatML y etiquetas think, permite razonar sobre evidencias textuales y visuales antes de emitir una recomendacion.
- Automatizacion de triaje de incidencias: con function calling puede clasificar incidentes y llamar a herramientas internas (bases de datos, ticketing) definiendo argumentos en JSON.
- Agente de soporte en pipelines de decision: soporta tool_call encadenados, lo que permite consultar registros y emitir decisiones documentadas en flujos multi-paso.
- Despliegue local con privacidad de datos: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar en Ollama o LM Studio sin conexion, adecuado para entornos donde no se pueden exponer documentos sensibles a APIs externas.
- Generacion de informes tecnicos asistida: dado su tag technical-report, puede redactar secciones de sintesis a partir de notas e imagenes de soporte.

## Benchmarks y rendimiento

La model card incluida en la informacion proporcionada muestra referencias de benchmarks del modelo base como imagenes (overview_paradigm.png, cmda_framework.png, grc_9b_dual.png, con resultados "9B overall and pillar results"), pero no ofrece cifras numericas en texto.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, cuantizaciones K-Quant de un modelo de ~9B suelen situarse en rangos de 5 a 8 GB segun nivel de cuantizacion, pero el dato no consta en la ficha.
- GPU recomendadas: no disponible de forma especifica en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en los datos; el uso de Q4_K_M y Q5_K_M y el soporte de llama.cpp/Ollama sugiere ese escenario, pero no hay cifras oficiales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y endpoints compatibles (tag endpoints_compatible); la cuantizacion se ha realizado con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de alternativas concretas comparadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shield-Jev-1.0-9B-GGUF | 9,41B | no disponible | other | GGUF estatico (Q6_K, Q5_K_M, Q4_K_M) y repositorio i1-GGUF |
| ggufvault/Shield-Jev-1.0-9B-i1-GGUF | 9,41B | no disponible | other | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M, entre otros) |
| ant-intl/Shield-Jev-1.0-9B | 9,41B | no disponible | other | Pesos originales en transformers |
| baselabs/elephant-1 | no disponible | no disponible | no disponible | modelo de linaje upstream |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (en); su rendimiento en castellano no esta garantizado ni documentado.
- Licencia: identificada como "other", sin terminos detallados en la informacion disponible; es necesario revisar los terminos de la licencia del modelo base antes de cualquier uso comercial.
- Alucinaciones: no hay evaluaciones publicadas en la informacion disponible sobre tasas de alucinacion, especialmente en tareas criticas de compliance y riesgos donde los errores tienen impacto regulatorio.
- Contexto: no se documenta la longitud maxima de contexto; no se deben asumir ventanas largas sin verificar en la ficha del modelo base.
- Cuantizacion: las versiones K-Quant introducen degradacion frente a los pesos en punto flotante originales; para tareas sensibles se recomienda validar con Q6_K o usar el modelo base.
- Proyector multimodal: para tareas de vision es imprescindible cargar tambien el archivo mmproj; sin el, las capacidades visuales no estaran disponibles en llama.cpp/Ollama.
- Uso en produccion: no hay cifras publicadas de latencia, throughput ni rendimiento tras cuantizacion, por lo que las pruebas deben realizarse en el entorno objetivo antes de desplegar.
- Plantilla de chat: la longitud de la plantilla (7.756 caracteres) exige soporte de Jinja (--jinja en llama.cpp) para que el formato ChatML y las herramientas funcionen correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Linaje upstream: https://huggingface.co/baselabs/elephant-1
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
