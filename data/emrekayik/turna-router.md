# emrekayik/turna-router

## Resumen

Turna Router 0.6.1 es un componente de enrutamiento de tool calling para turco desarrollado por emrekayik como proyecto independiente sobre el modelo de embeddings BILGEM-AI/Bilge-embedding-1B. No es un modelo generativo completo: combina representaciones congeladas de Bilge con clasificadores pequeños (intención y tokens), reglas específicas del turco y validación mediante JSON Schema para proponer llamadas a herramientas, solicitar argumentos faltantes y construir planes multi-paso acotados.

El repositorio no contiene pesos del modelo base: únicamente incluye ficheros de cabeceras de clasificación (`heads.safetensors`, `schema.safetensors`, `schema10k.safetensors`) y un fichero de calibración experimental. El runtime Python (`turna-router`) requiere acceso separado a Bilge y utiliza código de modelo personalizado fijado a una revisión concreta. Su relevancia radica en mostrar un patrón de diseño híbrido (embeddings congelados + clasificadores ligeros + validación simbólica) para tool calling en un idioma con recursos limitados como el turco, sin necesidad de fine-tuning completo de un LLM.

La información pública disponible es escasa: el repositorio ocupa 0.0 GB, tiene 0 descargas y 0 likes, y no se declara una licencia independiente para los componentes de Turna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Representaciones congeladas de Bilge-embedding-1B + clasificadores pequeños (intención y tokens) + reglas turcas + validación JSON Schema |
| Parametros totales | No disponible (los pesos del base no se incluyen en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Bilge-embedding-1B, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible para los componentes Turna; el base usa bilge-community-1.0 |
| Formato de pesos | safetensors (cabeceras de clasificación: `heads.safetensors`, `schema.safetensors`, `schema10k.safetensors`) |

## Arquitectura y entrenamiento

Turna Router no entrena un transformer generativo desde cero ni hace fine-tuning completo. Toma las representaciones congeladas de Bilge-embedding-1B y las combina con cabeceras clasificadoras pequeñas que se distribuyen en ficheros safetensors separados. El fichero `heads.safetensors` contiene los clasificadores de intención y de tokens; `schema.safetensors` es el clasificador de campos por defecto, entrenado sobre 1.520 pares sintéticos de campo y consulta; `schema10k.safetensors` es un experimento opcional entrenado sobre 10.000 pares, seleccionable mediante la variable de entorno `TURNA_SCHEMA=10k`.

El sistema añade reglas específicas del turco y validación con JSON Schema para filtrar y estructurar las llamadas propuestas. Un fichero `calibration.json` contiene una temperatura experimental para las intenciones integradas, desactivada por defecto. Según la model card, ambos modelos de campos alcanzaron 37/41 en el mismo test final pequeño, y el modelo por defecto rindió mejor en datos de desarrollo. El planificador pasó 20 ejemplos sintéticos de desarrollo que incluían condiciones meteorológicas, transferencias, llamadas ordenadas y entradas rechazadas. No se especifican detalles sobre datos de entrenamiento del base, RLHF/DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Propuesta de llamadas a herramientas (tool calling) en turco, con generación de argumentos estructurados.
- Detección de argumentos faltantes y solicitud de los mismos al usuario.
- Construcción de planes multi-paso acotados (bounded multi-step plans).
- Clasificación de intención y de tokens mediante cabeceras ligeras sobre embeddings congelados.
- Validación de argumentos y esquemas mediante JSON Schema.
- No ejecuta herramientas: solo propone llamadas y planes que el runtime o el integrador deben validar y ejecutar.
- Capacidades multilingües: únicamente turco (tr) según la información disponible.
- No se reportan capacidades de visión, audio, modo thinking ni razonamiento general.

## Casos de uso

- Asistentes de voz o chat en turco que necesiten mapear una petición del usuario a una llamada de API concreta (por ejemplo, consultar el tiempo o iniciar una transferencia), aprovechando la clasificación de intención y la validación de esquemas para reducir llamadas mal formadas.
- Automatización de back-office bancario o financiero en turco: el modelo propone transferencias y solicita los argumentos que falten antes de que el sistema ejecute la operación, lo que encaja con el ejemplo de transferencias citado en la model card.
- Integración en pipelines de agentes acotados donde el planificador construye secuencias de llamadas ordenadas y rechaza entradas inválidas, útil cuando no se quiere un LLM generativo completo por coste o latencia.
- Enrutamiento de consultas en aplicaciones de atención al cliente en turco: clasificar la intención del usuario y decidir qué herramienta interna invocar, dejando la validación final al backend.
- Prototipado de asistentes de dominio restringido (por ejemplo, consultas meteorológicas) donde las reglas turcas y el JSON Schema acotan el espacio de respuestas posibles.
- Evaluación comparativa de enfoques híbridos (embeddings congelados + clasificadores) frente a fine-tuning completo de LLM para tool calling en idiomas de recursos limitados, usando los ficheros `schema.safetensors` y `schema10k.safetensors` como experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados en la model card son internos y sintéticos:

| Evaluación | Resultado | Notas |
|---|---|---|
| Clasificador de campos (schema y schema10k) | 37/41 en test final pequeño | Ambos modelos empatan; el default rinde mejor en desarrollo |
| Planificador (ejemplos sintéticos de desarrollo) | 20/20 | Incluye clima, transferencias, llamadas ordenadas y entradas rechazadas |

La propia model card advierte que estas comprobaciones no estiman la precisión en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Bilge-embedding-1B (1B parámetros) más las cabeceras ligeras.
- GPU recomendadas: no disponible; al tratarse de un modelo de 1B parámetros, cabría esperar ejecución en GPU consumer, pero no se confirma en la documentación.
- Cabe en consumer GPU: no confirmado explícitamente; el tamaño del base (1B) sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: el runtime oficial es el paquete Python `turna-router[server]==0.6.1`, que expone un playground en `http://127.0.0.1:8741`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros routers de tool calling ni con modelos de embeddings turcos equivalentes. Como referencia estructural, el único modelo relacionado citado es el base BILGEM-AI/Bilge-embedding-1B, del que Turna Router depende pero no sustituye.

## Limitaciones y advertencias

- Los patrones de lenguaje soportados son limitados, según la propia model card; no hay estimación de precisión en producción.
- El modelo no ejecuta herramientas: propone llamadas y planes que deben validarse (argumentos y permisos) antes de su ejecución.
- Los resultados de benchmarks son sobre datos sintéticos pequeños (37/41 y 20/20) y no son representativos de uso real.
- Sesgos conocidos: no disponibles; la model card advierte de que las predicciones pueden ser incorrectas, incompletas, desactualizadas o sesgadas, y que las salidas políticas e históricas no constituyen hechos.
- Riesgo de alucinación: presente en cualquier sistema de clasificación/generación; se mitiga parcialmente con JSON Schema y reglas, pero no se cuantifica.
- Restricciones de licencia: no se concede licencia open source independiente para los componentes Turna; el base usa bilge-community-1.0 con su propia licencia, aviso y política de marcas. Se prohíbe el uso ilegal, engañoso, dañino o discriminatorio, la infracción de derechos y eludir las protecciones del modelo. No se puede usar el nombre o logotipo de Bilge como marca propia ni sugerir respaldo de TÜBİTAK o TÜBİTAK BİLGEM.
- Requiere acceso separado a Bilge y código de modelo personalizado fijado a una revisión concreta, lo que añade complejidad de despliegue y reproducibilidad.
- Solo soporta turco; no hay capacidades multilingües declaradas.
- El repositorio tiene 0 descargas y 0 likes, y no incluye pesos del base, por lo que su madurez y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/emrekayik/turna-router
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Código fuente y tests: https://github.com/emrekayik/turna-router/tree/v0.6.1
- Paquete PyPI: https://pypi.org/project/turna-router/0.6.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de Bilge: https://www.bilge.gov.tr/kullanici-bilgilendirme-ve-sorumluluk-metni/
- Reglas de uso: ACCEPTABLE_USE.md (en el repositorio)
- Privacidad: PRIVACY.md (en el repositorio)
- Seguridad: SECURITY.md (en el repositorio)
