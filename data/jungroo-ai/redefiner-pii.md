# jungroo-ai/redefiner-pii

## Resumen

ReDefiNER PII es un paquete de configuración (rulebook y ajustes) publicado por Jungroo AI Labs para el modelo ReDefiNER 0.8B, un modelo de 0,8 mil millones de parámetros especializado en token-classification para la detección y el enmascarado de datos personales (PII) en texto en inglés. No se trata de un modelo independiente: los pesos se cargan desde `jungroo-ai/redefiner-0.8b`, mientras que esta página aporta un conjunto de reglas en inglés natural que define qué tipos de datos enmascarar (20 tipos por defecto, como personas, organizaciones, correos, teléfonos, direcciones, números de identificación o fechas).

La propuesta diferencial es el control mediante reglas legibles y editables: en lugar de reentrenar para cambiar qué se enmascara, el usuario modifica el rulebook (`pii.txt`) y lo pasa con `--rules`. El modelo devuelve el texto enmascarado y un fichero de auditoría con cada span, su tipo, su confianza y los offsets de caracteres en el original, o bien los spans exactos vía `Tagger.extract`.

Es relevante por su enfoque de privacidad local: funciona en CPU (unos 3 GB de memoria en pico), sin GPU, sin clave de API y sin coste por uso, y una vez descargado opera offline, de modo que el texto no sale de la máquina. La licencia Apache 2.0 permite uso comercial. El modelo está limitado al inglés y a spans de hasta 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ReDefiNER 0.8B; esta página contiene rulebooks y ajustes, no pesos) |
| Parametros totales | 0,8B (según model card del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; span máximo enmascarable de 64 tokens; textos largos se procesan por partes |
| Tipos de cuantizacion | un fichero int8 de 0,77 GB |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos se cargan desde `jungroo-ai/redefiner-0.8b`; librería `redefiner`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base (transformer, MoE, SSM u otra), más allá de que es un modelo de 0,8B parámetros orientado a token-classification y etiquetado de spans. La model card indica explícitamente que el modelo no se ha entrenado con ningún conjunto de datos de datos personales, lo que reduce el riesgo de memorización de PII real. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación destacable no es arquitectónica sino de control: el comportamiento de enmascarado se define mediante un rulebook en inglés natural que el modelo interpreta, con la etiqueta `rule-following` entre las del repositorio. El rulebook se lee una vez y se cachea, lo que explica que el primer texto tarde unos 11 segundos en un Apple M2 y los siguientes textos cortos menos de un segundo. El modelo devuelve spans con tipo y confianza, lo que permite auditar cada decisión.

## Capacidades

- Detección y enmascarado de datos personales en inglés: 20 tipos por defecto (persona, organización, correo, teléfono, dirección, número de identificación, fecha y hora, entre otros).
- Salida enmascarada con etiquetas `[TYPE]` y fichero de auditoría JSON con tipo, confianza y offsets de caracteres (`redefiner redact`).
- Extracción de spans exactos con tipo y confianza vía `Tagger.extract`.
- Personalización del comportamiento mediante políticas en inglés natural (`--rules`), sin reentrenamiento: se puede enmascarar más, menos o tipos propios.
- Ejecución local en CPU, offline tras la descarga, sin API key ni coste por uso.
- Interfaces: CLI (`redefiner redact`), Python, servidor HTTP local (`redefiner serve`) y plugins para Presidio, spaCy, LangChain y LlamaIndex.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Redacción de notas clínicas: el modelo enmascara nombres de pacientes, fechas de nacimiento y números de tarjeta, pero permite conservar fechas de visita o nombres de personal mediante una política propia; la ejecución local evita que el texto clínico salga del centro.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al envío de textos a sistemas externos, con el fichero de auditoría como evidencia de qué se enmascaró y con qué confianza.
- Limpieza de logs y tickets de soporte: aunque la model card advierte que logs, código y registros de API puntúan muy por debajo de la prosa, sirve como primera capa de redacción en textos conversacionales.
- Anonimización de correos y documentos antes de compartirlos con terceros o de subirlos a servicios en la nube, aprovechando el funcionamiento offline.
- Integración en aplicaciones Python mediante los plugins de Presidio, spaCy, LangChain y LlamaIndex para añadir redacción de PII a flujos RAG o de procesamiento documental.
- Servicio HTTP local (`redefiner serve`) para que varias aplicaciones de una organización compartan un endpoint de redacción sin depender de APIs externas ni asumir costes por uso.
- Auditoría y revisión de políticas de privacidad: al ser el rulebook legible y editable, equipos legales y de seguridad pueden revisar y ajustar exactamente qué se enmascara sin tocar el modelo.

## Benchmarks y rendimiento

La model card reporta una media F2 de 87,2 en las cuatro tareas en inglés del PII Masking Benchmark (PIIMB) con el rulebook por defecto, lo que situaría al sistema en 8.ª posición entre 37 modelos y por delante de OpenAI Privacy Filter (71,4) en cada tarea. También se mencionan RedactionBench y PolicyMask, pero no se aportan sus cifras en la información disponible.

| Benchmark | Resultado | Referencia comparada |
|---|---|---|
| PIIMB (media F2, 4 tareas en inglés) | 87,2 | OpenAI Privacy Filter: 71,4 |
| Posición en PIIMB | 8.ª de 37 modelos | no disponible |
| RedactionBench | no disponible | no disponible |
| PolicyMask | no disponible | no disponible |

## Requisitos de hardware

- Memoria: unos 3 GB en pico durante la inferencia en CPU.
- GPU: funciona en CPU; también admite GPU NVIDIA, aunque no se especifican modelos recomendados.
- Consumer GPU: no es necesario GPU; el modelo cabe holgadamente en cualquier equipo con 3 GB de memoria disponible.
- Despliegue: CLI `redefiner redact`, Python (`Tagger.extract`), servidor HTTP local (`redefiner serve`) y plugins para Presidio, spaCy, LangChain y LlamaIndex. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en un Apple M2, 11 segundos para el primer texto (carga y cacheo del rulebook) y menos de un segundo para textos cortos posteriores. No se aportan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PIIMB (F2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDefiNER PII (sobre ReDefiNER 0.8B) | 0,8B | no disponible (span máx. 64 tokens) | 87,2 | Apache-2.0 | Hugging Face, ejecución local en CPU |
| OpenAI Privacy Filter | no disponible | no disponible | 71,4 | no disponible | no disponible |
| Otros 36 modelos del PIIMB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas más allá de la referencia al Privacy Filter de OpenAI.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Span máximo de 64 tokens: entidades más largas pueden no enmascararse correctamente; los textos largos se procesan por partes, con posible pérdida de contexto entre fragmentos.
- Rendimiento muy inferior en logs, código y registros de API respecto a prosa; no es fiable como única capa en esos dominios.
- Riesgo de falsos negativos y positivos inherente a la detección de PII; la confianza por span y el fichero de auditoría permiten revisión, pero no sustituyen una validación humana en entornos regulados.
- No se han publicado análisis de sesgos en la información disponible.
- Aunque el modelo no se entrenó con datos personales, no se garantiza cobertura completa de todos los formatos de PII; conviene probar la política propia sobre datos representativos antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo (RGPD u otras) en su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungroo-ai/redefiner-pii
- Modelo base: https://huggingface.co/jungroo-ai/redefiner-0.8b
- Paper: https://arxiv.org/abs/2612.14592
- Código: https://github.com/jungroo-ai/redefiner
- Guía de redacción de PII: https://jungroo.com/redefiner/pii-redaction
- Sitio del autor: https://jungroo.com/redefiner/
- Contacto: hello@jungroo.com
