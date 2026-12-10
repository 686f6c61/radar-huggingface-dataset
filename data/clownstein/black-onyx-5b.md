# Clownstein/Black-Onyx-5B

## Resumen

Black-Onyx-5B es un ajuste fino (fine-tune) del modelo google/gemma-4-E2B-it, publicado por el usuario Clownstein en Hugging Face. Segun los metadatos del repositorio, esta especializado en ciberseguridad: generacion de codigo seguro, inteligencia de amenazas y deteccion de vulnerabilidades. El modelo base pertenece a la familia Gemma 4 de Google, concretamente a la variante E2B en su version instruida.

El repositorio contiene 5.123.178.051 parametros en formato safetensors, con un tamano total de 29,8 GB. La nomenclatura "E2B" del modelo base sugiere una arquitectura con parametros activos reducidos (probablemente una variante eficiente o con mezcla de expertos), aunque la informacion disponible no detalla la configuracion exacta. El nombre comercial "5B" hace referencia al total de parametros almacenados.

La relevancia de este modelo radica en su orientacion vertical hacia tareas de seguridad informatica, un nicho donde los modelos generalistas suelen carecer de profundidad. Sin embargo, la informacion publica es muy limitada: no hay model card detallada, benchmarks ni documentacion de entrenamiento en los datos proporcionados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en los datos proporcionados. El modelo base es google/gemma-4-E2B-it, perteneciente a la familia Gemma 4 de Google. La denominacion "E2B" sugiere una variante eficiente dentro de esa familia, pero no se confirma si emplea mezcla de expertos (MoE), atencion lineal u otra optimizacion. El repositorio almacena 5.123.178.051 parametros en safetensors, lo que indica que el fine-tune conserva la estructura completa del modelo base.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada especifica. Los tags del repositorio (cybersecurity, secure-code-generation, threat-intelligence, vulnerability-detection) indican el dominio del ajuste, pero no hay detalle sobre el corpus utilizado ni sobre el proceso de alineacion. Cualquier afirmacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto y codigo orientada a seguridad informatica, segun los tags del repositorio.
- Generacion de codigo seguro (secure-code-generation): el ajuste fino busca producir codigo con practicas defensivas.
- Inteligencia de amenazas (threat-intelligence): posible uso para resumir o analizar indicadores y reportes de amenazas.
- Deteccion de vulnerabilidades (vulnerability-detection): orientado a identificar patrones de riesgo en codigo o configuraciones.
- Herencia del modelo base instruido (gemma-4-E2B-it): se presume soporte de conversacion multi-turno e instrucciones, aunque no se detalla.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se especifican.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de analisis estatico asistido por LLM para detectar patrones inseguros (inyeccion SQL, desbordamientos, manejo deficiente de secretos) en pull requests, aprovechando su ajuste en generacion de codigo seguro.
- Asistente de desarrollo seguro en el IDE: autocompletado y sugerencias que priorizan APIs seguras y validacion de entradas, adecuado por su especializacion en secure-code-generation.
- Triaje de alertas de seguridad: uso para resumir y clasificar alertas de SIEM o reportes de vulnerabilidades, gracias a su orientacion a threat-intelligence.
- Generacion de parches defensivos: proponer correcciones a fragmentos de codigo vulnerable, con el desarrollador como revisor final.
- Formacion y concienciacion: explicar clases de vulnerabilidad (OWASP Top 10, CWE) con ejemplos de codigo, en un entorno controlado.
- Analisis de configuraciones e infraestructura como codigo: revisar manifiestos de Kubernetes, Terraform o Dockerfiles en busca de configuraciones inseguras.
- Enriquecimiento de informes de threat intelligence: transformar indicadores tecnicos en resumenes legibles para equipos de operaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.123.178.051 parametros, en FP16 se requieren aproximadamente 10,2 GB solo para pesos; en BF16, similar. En cuantizacion de 8 bits, unos 5,1 GB; en 4 bits, unos 2,6 GB (estimaciones teoricas, sin margen para KV cache ni overhead).
- GPU recomendadas: para FP16, una GPU con 16 GB o mas (RTX 4080/4090, A10G, L4 con margen limitado); para produccion con contexto largo, A100 40/80 GB o H100.
- GPU de consumo: cabe en GPUs consumer de 8-12 GB si se cuantiza a 4-8 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: al ser safetensors compatible con la familia Gemma, puede servirse con vLLM, TGI o transformers; para cuantizacion, llama.cpp/Ollama requeririan conversion a GGUF (no se proporciona en el repo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black-Onyx-5B | 5.123.178.051 | no disponible | Ciberseguridad (fine-tune) | Gemma | Gated en Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Generalista instruido | Gemma | Publico (modelo base) |
| Modelos de seguridad especializados | no disponible | no disponible | Ciberseguridad | variable | no disponible |

La comparativa con alternativas especializadas en ciberseguridad no puede completarse con la informacion disponible; no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, evaluacion ni limitaciones conocidas, lo que dificulta la validacion en produccion.
- Riesgo de alucinacion: como todo LLM, puede generar explicaciones de vulnerabilidades o parches plausibles pero incorrectos; requiere revision humana obligatoria en contextos de seguridad.
- Sesgos: no documentados; al derivar de Gemma 4, puede heredar sesgos del modelo base y del corpus de ajuste fino.
- Limitaciones de idioma y contexto: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; debe revisarse antes de desplegar.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion para evaluacion y despliegue automatizado.
- Madurez: con 11 descargas y 0 likes, el modelo carece de validacion comunitaria; no hay evidencia publica de su calidad frente a alternativas.
- Uso dual: las capacidades de deteccion de vulnerabilidades podrian emplearse con fines ofensivos; debe aplicarse un uso responsable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clownstein/Black-Onyx-5B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
