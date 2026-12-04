# ayoubelhariri/SentraSec-3B-v3.2.3

## Resumen

SentraSec-3B-v3.2.3 es un modelo de lenguaje especializado en ciberseguridad, desarrollado por Ayyoub El Hariri en el marco del proyecto SentraSec. Está diseñado para asistir a investigadores de seguridad, pentesters, analistas de SOC, equipos de respuesta a incidentes e ingenieros de seguridad de aplicaciones en tareas de análisis estructurado, investigación de vulnerabilidades, seguridad web y móvil, ingeniería inversa, inspección de binarios, detección de amenazas e interpretación de evidencias técnicas.

El repositorio se distribuye en formato GGUF para inferencia local con runtimes compatibles con llama.cpp. Según los metadatos de safetensors, el modelo cuenta con 3.085.938.688 parámetros (aproximadamente 3,09 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para despliegue en hardware de consumo. La model card indica que esta versión corresponde a la "Stage 2" del pipeline de desarrollo de SentraSec.

Es relevante porque aborda un nicho vertical (ciberseguridad) con un modelo compacto y desplegable localmente, lo que permite a los equipos de seguridad procesar datos sensibles sin enviarlos a APIs externas. No obstante, la model card presenta inconsistencias notables: el título interno menciona "SentraSec-7B v5.1.3" mientras que el identificador del repositorio es "SentraSec-3B-v3.2.3", y el propio autor advierte que la designación "3B" debe verificarse contra la configuración real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la model card; distribuido como GGUF para llama.cpp) |
| Parametros totales | 3.085.938.688 (según metadatos de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene GGUF; no se detallan las variantes) |
| Idiomas soportados | inglés (en) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de transformer, atención, capas, dimensiones ocultas) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o fine-tuning supervisado). El modelo se distribuye exclusivamente en formato GGUF para inferencia local con runtimes compatibles con llama.cpp, lo que sugiere que se trata de un modelo derivado o convertido desde otro formato base, pero esta información no se confirma en la documentación disponible.

La model card menciona una "integración planificada" con Ghidra para análisis de binarios y describe capacidades de análisis de PE, ELF y Mach-O, pero no especifica si estas capacidades provienen de entrenamiento específico o de la integración con herramientas externas. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Red team: reconocimiento de red, mapeo de superficie de ataque, descubrimiento de hosts/puertos/servicios, evaluación de seguridad web y de APIs, análisis de autenticación y autorización, investigación de inyecciones, evaluación de seguridad móvil, triaje de vulnerabilidades y preparación de informes de pentesting.
- Blue team: análisis de eventos y alertas, investigación y triaje en SOC, threat hunting, análisis de indicadores de compromiso, interpretación de logs y tráfico de red, planificación de respuesta a incidentes, triaje de malware, priorización y remediación de vulnerabilidades, recomendaciones de hardening y análisis de reglas de detección.
- Seguridad web y de APIs: análisis de peticiones y respuestas HTTP, evaluación de autenticación/sesiones, validación de entradas, evaluación de APIs REST y GraphQL, clasificación OWASP.
- Seguridad móvil: análisis de aplicaciones Android, inspección de APK, análisis estático y dinámico, investigación de almacenamiento inseguro, análisis de bytecode Java/Kotlin y librerías nativas.
- Ingeniería inversa y análisis de binarios: identificación de ejecutables, análisis de PE/ELF/Mach-O, descubrimiento de funciones, interpretación de desensamblado y decompilador, análisis de símbolos, strings y referencias cruzadas, grafos de llamadas y flujo de control, triaje de APIs sospechosas, inspección de firmware. Integración planificada con Ghidra.
- Investigación de vulnerabilidades y amenazas: clasificación CWE/CVE, mapeo a MITRE ATT&CK, clasificación OWASP Top 10, investigación de falsos positivos, evaluación de impacto técnico, priorización de riesgos y correlación de hallazgos de múltiples herramientas.
- Generación de texto conversacional en inglés.
- No se documenta soporte explícito de tool calling/function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de alertas en SOC: el modelo puede analizar alertas de seguridad, interpretar logs y tráfico de red, y priorizar incidentes según evidencia técnica, adecuado por su especialización en dominios defensivos y su despliegue local que evita enviar datos sensibles a terceros.
- Investigación de vulnerabilidades en aplicaciones web: permite clasificar hallazgos según OWASP Top 10 y CWE, analizar peticiones HTTP y evaluar problemas de control de acceso, útil para equipos de AppSec que necesitan contextualizar resultados de escáneres.
- Asistencia en pentesting autorizado: ayuda a mapear superficie de ataque, documentar evidencias y preparar informes estructurados de pruebas de penetración, siempre restringido a sistemas con autorización explícita.
- Análisis de malware y triaje de archivos sospechosos: interpreta resultados de desensamblado y decompilación, identifica APIs sospechosas y patrones de comportamiento, y extrae evidencias para investigación, apoyándose en la integración prevista con Ghidra.
- Evaluación de seguridad de aplicaciones Android: inspecciona APKs, analiza almacenamiento inseguro y evalúa la seguridad de comunicaciones de red, adecuado para equipos de seguridad móvil que necesitan análisis estático asistido.
- Análisis de binarios y firmware: identifica formatos PE/ELF/Mach-O, examina funciones, símbolos y grafos de llamadas para investigación de vulnerabilidades en entornos controlados.
- Correlación de hallazgos multi-herramienta: combina resultados de distintos escáneres de seguridad y prioriza riesgos según impacto técnico, útil en pipelines DevSecOps.
- Formación y concienciación en ciberseguridad: sirve como asistente para estudiantes e investigadores que necesitan explicaciones estructuradas de conceptos y flujos de análisis de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,09 mil millones de parámetros, en cuantización Q4_K_M se estiman aproximadamente 2-2,5 GB de VRAM; en Q8_0 alrededor de 3,5-4 GB; en FP16 unos 6-7 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamaño, aunque válidas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y otros runtimes compatibles con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| SentraSec-3B-v3.2.3 | ~3,09 B | no disponible | other | GGUF | Ciberseguridad |
| Llama 3.2 3B | 3,21 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Generalista |
| Qwen2.5 3B | 3,09 B | 32 K | Apache 2.0 | GGUF, safetensors | Generalista multilingüe |
| Phi-3 Mini | 3,8 B | 128 K | MIT | GGUF, safetensors | Generalista |

La comparativa se limita a parámetros y licencia, ya que no hay datos de rendimiento publicados para SentraSec. Frente a los modelos generalistas, SentraSec se posiciona como especialización vertical en ciberseguridad, pero carece de documentación sobre benchmarks que permita validar su ventaja en ese dominio. Su licencia "other" sin texto detallado es una desventaja frente a las licencias permisivas (Apache 2.0, MIT) de las alternativas.

## Limitaciones y advertencias

- La model card presenta inconsistencias graves: el título interno dice "SentraSec-7B v5.1.3" mientras que el repositorio es "SentraSec-3B-v3.2.3"; el propio autor advierte que la designación "3B" debe verificarse contra la configuración real. Esto genera incertidumbre sobre el modelo real que se está descargando.
- Licencia "other" sin texto detallado: no se especifican las condiciones de uso comercial, redistribución ni modificación. Es imprescindible contactar con el autor antes de cualquier uso en producción.
- Solo soporta inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo especializado en seguridad entrenado con datos no especificados, puede presentar sesgos hacia ciertos tipos de vulnerabilidades o herramientas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar referencias a CVE, CWE o técnicas MITRE ATT&CK inexistentes o incorrectas. Toda salida debe verificarse contra fuentes primarias.
- No se documenta longitud de contexto, lo que impide planificar su uso en análisis de logs extensos o documentos largos.
- La integración con Ghidra es "planificada", no confirmada como funcional en esta versión.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Uso ético: el modelo está orientado a pruebas autorizadas; su uso para actividades ofensivas sin autorización explícita es responsabilidad del operador y puede infringir la legislación aplicable.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración automatizada en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/ayoubelhariri/SentraSec-3B-v3.2.3
- Contacto del autor: ayyoub_elhariri@um5.ac.ma
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
