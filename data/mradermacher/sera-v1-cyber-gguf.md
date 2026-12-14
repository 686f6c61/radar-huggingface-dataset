# mradermacher/Sera-V1-Cyber-GGUF

## Resumen

Sera-V1-Cyber es un modelo de lenguaje especializado en ciberseguridad, seguridad de código y AppSec, desarrollado por KaerLabs y distribuido en formato GGUF por mradermacher. Se trata de un ajuste fino del modelo Qwen2.5-Coder-3B-Instruct, con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones) y arquitectura Qwen2. El modelo está orientado a tareas de análisis de código, detección de vulnerabilidades y asistencia en seguridad de aplicaciones.

Esta ficha corresponde específicamente a la versión cuantizada en GGUF publicada por mradermacher, que ofrece 12 variantes de cuantización estática (desde Q2_K de 1,4 GB hasta f16 de 6,3 GB), facilitando su despliegue en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El modelo base se distribuye en safetensors con precisión bfloat16.

La relevancia de este modelo radica en su especialización vertical: frente a modelos generalistas del mismo tamaño, Sera-V1-Cyber está entrenado específicamente para razonamiento sobre seguridad de código, lo que lo hace adecuado para pipelines de análisis estático, revisión de código y asistencia a desarrolladores en tareas de AppSec. Su licencia qwen-research impone restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, code |
| Licencia | qwen-research (license: other) |
| Formato de pesos | GGUF (esta versión); safetensors bfloat16 (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2 con aproximadamente 3,09 mil millones de parámetros. La model card de esta versión cuantizada no proporciona detalles sobre el proceso de entrenamiento del ajuste fino: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas específicas del ajuste.

La información disponible se limita a los metadatos del Hub y a la model card de la cuantización, que indica que se trata de cuantizaciones estáticas generadas con quantize_version 2 y convert_type hf, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación. El modelo está etiquetado con los dominios cybersecurity, code-security y appsec, lo que indica la orientación temática del ajuste fino, pero no se detalla la metodología empleada para especializarlo.

## Capacidades

- Generación de texto y razonamiento sobre código fuente, con orientación a seguridad de aplicaciones.
- Análisis de código para detección de vulnerabilidades y problemas de seguridad (AppSec, code-security).
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Soporte de código en múltiples lenguajes (etiqueta code en idiomas).
- Capacidad de razonamiento sobre problemas de ciberseguridad.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües limitadas al inglés y código; no se documenta soporte de otros idiomas naturales.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y fragmentos de código para señalar posibles vulnerabilidades antes del merge, integrándose como paso de análisis en un pipeline automatizado. Su especialización en code-security lo hace más adecuado que un modelo generalista del mismo tamaño para esta tarea.
- Asistencia a desarrolladores en AppSec: integrado en un IDE o chat de desarrollo, puede responder preguntas sobre patrones de código seguro, explicar vulnerabilidades comunes (inyección SQL, XSS, deserialización insegura) y sugerir correcciones sobre el código del usuario.
- Análisis estático asistido por LLM: combinado con herramientas SAST, el modelo puede priorizar hallazgos, explicar el impacto de una alerta y proponer un parche, reduciendo el triaje manual de falsos positivos.
- Formación en seguridad: generación de explicaciones didácticas sobre vulnerabilidades y ejemplos de código vulnerable versus código corregido, útil en plataformas de formación para desarrolladores.
- Auditoría de dependencias y configuración: revisión de ficheros de configuración, Dockerfiles y manifiestos de dependencias para detectar malas prácticas de seguridad, aprovechando su conocimiento de código y su ventana de contexto (longitud no documentada).
- Despliegue en entornos con recursos limitados: al estar disponible en GGUF desde 1,4 GB (Q2_K) hasta 3,4 GB (Q8_0), puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, lo que permite análisis de código local sin enviar código propietario a servicios en la nube.
- Generación de pruebas de seguridad: el modelo puede redactar casos de prueba y fuzzers básicos para validar que una corrección de seguridad funciona, aunque requiere supervisión humana dada la naturaleza sensible del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF): aproximadamente 1,4 GB (Q2_K), 1,9-2,0 GB (Q4_K_S/Q4_K_M), 2,3 GB (Q5_K), 2,6 GB (Q6_K), 3,4 GB (Q8_0) y 6,3 GB (f16), más el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es ejecutable en GPU de consumo como RTX 3060 (12 GB), RTX 4060/4070/4090 y GPUs de datacenter como A100 o H100, aunque no hay datos de rendimiento publicados para estas plataformas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 4 GB o más de VRAM usando cuantizaciones Q4 o superiores; las cuantizaciones Q2/Q3 caben en GPUs de 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, etc.). La model card menciona endpoints_compatible en los tags del Hub. Para el modelo base en safetensors, transformers con vLLM o TGI serían opciones, aunque no se documentan explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sera-V1-Cyber (esta ficha, GGUF) | ~3,09 B | no disponible | Ciberseguridad / AppSec | qwen-research | GGUF en HF (mradermacher) |
| Qwen2.5-Coder-3B-Instruct (modelo base) | ~3,09 B | no disponible en esta ficha | Código general | qwen-research | safetensors y GGUF en HF |
| Alternativas de ~3B especializadas en seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el modelo base Qwen2.5-Coder-3B-Instruct, del que Sera-V1-Cyber deriva: comparten tamaño y arquitectura, y la diferencia principal es el ajuste fino orientado a ciberseguridad. No se dispone de datos de benchmarks que permitan cuantificar la mejora. No se han identificado en la información disponible otros modelos comparables de tamaño similar especializados en seguridad de código.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5-Coder-3B-Instruct, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: como todo LLM de ~3B parámetros, puede generar explicaciones de vulnerabilidades o parches incorrectos; en un dominio de seguridad, un falso negativo o un parche erróneo puede tener consecuencias graves, por lo que requiere validación humana y verificación con herramientas SAST.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte de idiomas se limita a inglés y código, sin garantías para otros idiomas naturales.
- Restricciones de licencia: la licencia es qwen-research (license: other), con enlace a la licencia de Qwen2.5-Coder-3B-Instruct. Es una licencia de investigación, no una licencia permisiva; el uso comercial está restringido y debe revisarse el texto completo antes de cualquier despliegue en producción.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación. El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de creación, lo que indica ausencia de validación comunitaria.
- Dominio sensible: un modelo especializado en ciberseguridad puede ser utilizado para fines ofensivos; deben establecerse controles de uso y políticas de acceso si se despliega en entornos compartidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sera-V1-Cyber-GGUF
- Modelo base: https://huggingface.co/KaerLabs/Sera-V1-Cyber
- Modelo Qwen2.5-Coder-3B-Instruct (referencia de licencia): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Página de descargas del autor: https://hf.tst.eu/model#Sera-V1-Cyber-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
