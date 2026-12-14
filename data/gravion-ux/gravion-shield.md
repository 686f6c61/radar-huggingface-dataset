# gravion-ux/gravion-shield

## Resumen

Gravion Shield es un clasificador de n-gramas disperso de muy pequeño tamaño (699.503 parámetros) publicado por el desarrollador gravion-ux como parte de la plataforma modular Gravion AI, atribuida a Priyanshu Kumar Thakur. No es un modelo generativo de lenguaje: es un módulo de clasificación orientado a ciberseguridad que mapea entradas de texto hacia 182 clases de respuesta predefinidas, entrenado exclusivamente sobre un corpus semilla propio de 2.372 ejemplos.

El modelo está diseñado para ejecutarse en CPU, de forma totalmente offline y sin necesidad de clave de API, lo que lo sitúa en la categoría de clasificadores ligeros embebibles. Su interés práctico radica en el despliegue local de filtros o etiquetadores de contenido de seguridad sin dependencias de red ni infraestructura de GPU, con un mecanismo de fallback determinista cuando no hay coincidencia fiable con el corpus entrenado.

La información pública disponible es muy limitada: la model card no detalla arquitectura interna más allá de "clasificador sparse n-gram", no publica resultados de benchmarks ni especifica idiomas soportados. La ficha siguiente refleja únicamente lo declarado por el autor y marca como "no disponible" todo aquello que no consta en la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador sparse n-gram (no transformer) |
| Parametros totales | 699.503 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado (no se especifica el esquema) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos cuantizados propietarios del runtime Gravion) |

## Arquitectura y entrenamiento

Gravion Shield no emplea una arquitectura transformer. Según la model card, se trata de un clasificador de n-gramas disperso ("sparse n-gram classifier") con 699.503 parámetros contados a partir de los pesos cuantizados almacenados. El modelo asigna una de 182 clases de respuesta a partir de la entrada de texto, y cuenta con un mecanismo de fallback determinista que se activa cuando ninguna coincidencia entrenada supera el umbral de confianza.

El entrenamiento se realizó únicamente con el corpus semilla propietario "Gravion Shield", compuesto por 2.372 ejemplos etiquetados sobre 182 clases. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino, RLHF o DPO. Tampoco se especifica la técnica de tokenización ni el esquema de cuantización aplicado a los pesos.

## Capacidades

- Clasificación de texto en 182 clases de respuesta orientadas a ciberseguridad (dominio declarado como "cyber").
- Ejecución en CPU, completamente offline, sin clave de API ni conexión de red.
- Fallback determinista ante entradas sin coincidencia fiable en el corpus entrenado.
- Ventana de contexto declarada de 131.072 tokens (aunque el mecanismo de n-gramas no implica procesamiento atencional de esa longitud).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Soporte multilingüe: no disponible.

## Casos de uso

- Filtrado local de contenido de seguridad: el clasificador puede etiquetar entradas de texto en una de las 182 clases del dominio cyber directamente en CPU, sin enviar datos a servicios externos, lo que encaja en entornos con requisitos de privacidad.
- Preclasificación en pipelines SOC: como primera etapa de triaje de alertas o mensajes, derivando solo los casos relevantes a modelos mayores o a analistas humanos, aprovechando su bajo coste computacional.
- Moderación embebida en aplicaciones de escritorio: al no requerir red ni API key, puede integrarse en clientes locales que necesiten una capa de clasificación de seguridad sin dependencia de la nube.
- Etiquetado de datasets de seguridad: uso como anotador automático de primer paso sobre corpus de texto para generar clases preliminares que luego se revisan manualmente.
- Enrutamiento de consultas en asistentes: clasificar la intención de una consulta de seguridad y dirigirla al módulo adecuado dentro de la plataforma modular Gravion AI.
- Despliegue en dispositivos con recursos limitados: su tamaño de 699.503 parámetros permite ejecutarlo en CPU de bajo consumo, incluso en entornos sin GPU, como parte de un sistema de clasificación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica (runtime CPU declarado).
- Cabe en cualquier hardware consumer: el tamaño de 699.503 parámetros es inferior a 1 MB en precisión de 32 bits, por lo que se ejecuta en CPU de forma trivial.
- Opciones de despliegue: runtime propio de Gravion AI (local, offline); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores sparse n-gram de dominio cyber) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 2.372 ejemplos para 182 clases (unas 13 muestras por clase de media), lo que limita la cobertura y la robustez ante entradas fuera de distribución.
- Idiomas soportados no documentados; el rendimiento fuera del idioma o idiomas del corpus semilla es desconocido.
- No es un modelo generativo: no produce texto libre, solo asigna clases predefinidas.
- La ventana de contexto de 131.072 tokens declarada no es coherente con un mecanismo de n-gramas, por lo que debe tratarse con cautela.
- El fallback determinista puede enmascarar casos de baja confianza; conviene monitorizar la tasa de fallback en producción.
- Riesgo de sesgo derivado del corpus propietario y no documentado.
- Licencia MIT permite uso comercial, pero la model card no detalla condiciones de atribución ni garantías.
- Sin benchmarks publicados ni validación externa; no se recomienda como única capa de decisión en sistemas críticos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-shield
- Listado principal de la plataforma Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
