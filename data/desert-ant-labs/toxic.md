# desert-ant-labs/toxic

## Resumen

Toxic es un modelo de clasificacion de texto multilingue desarrollado por Desert Ant Labs, disenado para la deteccion de discurso de odio, lenguaje abusivo y amenazas en entornos on-device. El modelo clasifica el texto en once cabezas de salida: tres de contenido (HATEFUL, ABUSIVE, THREAT) y ocho de objetivo (RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE, OTHER), lo que permite no solo detectar toxicidad sino identificar el colectivo afectado.

Su principal valor diferencial es la ejecucion completamente local en dispositivos de consumo: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Segun la model card, en un iPhone 16 Pro puntua un mensaje corto en 2,0 ms, lo que lo hace adecuado para moderacion en tiempo real sin enviar datos a servidores externos. Soporta 35 idiomas y se distribuye mediante SDKs en Swift, Kotlin y JavaScript/TypeScript, con pesos en formato Ant Kernels (4-bit en la tabla de embeddings, 8-bit en las capas) y un grafo Core ML.

El modelo se encuentra en estado Beta (version de pesos v0.2.3) y su licencia es source-available con restricciones, no open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto; grafo Core ML con tabla de embeddings) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana (aproximadamente 80 palabras); ventanas solapadas para textos mas largos |
| Tipos de cuantizacion | Tabla de embeddings en 4-bit, capas en 8-bit |
| Idiomas soportados | 35 (ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, ga, he, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | Ant Kernels (`.antk`), binario de tabla de embeddings (`.bin`), tokenizador binario; runtime Core ML en Apple |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se ejecuta como un grafo Core ML en Apple y mediante Ant Kernels en WebAssembly y nativo. El paquete incluye una tabla de embeddings en 4-bit (50 MB) y un grafo con capas en 8-bit (95 MB), lo que sugiere un modelo compacto orientado a inferencia en dispositivo. No se especifican el numero de parametros, la profundidad de capas ni el mecanismo de atencion.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card indica que los umbrales por defecto de cada cabeza se eligieron sobre texto de validacion, pero no detalla el proceso de entrenamiento ni la metodologia de evaluacion. El tokenizador es un encoder tipo BPE con piezas, merges y tokens adicionales, compartido entre los distintos runtimes.

## Capacidades

- Clasificacion de toxicidad en tres cabezas de contenido: HATEFUL (incitacion al odio o violencia contra un grupo), ABUSIVE (lenguaje insultante o degradante) y THREAT (amenaza de violencia).
- Identificacion del colectivo objetivo mediante ocho cabezas: RACE, RELIGION, NATIONAL_ETHNIC_ORIGIN, SEXUAL_ORIENTATION, GENDER, DISABILITY, AGE y OTHER.
- Salida con probabilidades por cabeza en el rango 0 a 1, umbrales configurables por cabeza y lista de cabezas activadas.
- Procesamiento de textos largos mediante ventanas solapadas de 128 tokens, tomando la puntuacion maxima de cualquier ventana.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, sin envio de datos a la nube.
- SDKs en Swift, Kotlin y JavaScript/TypeScript, con builds precompilados para linux-x64, linux-arm64 y darwin-arm64 en Node.
- Soporte de cancelacion de analisis en curso (CancellationError en Swift).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo puede puntuar cada comentario antes de publicarse y retenerlo para revision si se supera el umbral de HATEFUL, ABUSIVE o THREAT, con latencia de milisegundos en dispositivo.
- Filtrado de mensajes en aplicaciones de mensajeria: al ejecutarse localmente en Android e iOS, permite avisar al usuario antes de enviar un mensaje ofensivo sin exponer el contenido a servidores externos.
- Moderacion en foros y comunidades multilingues: con 35 idiomas soportados, un mismo SDK puede cubrir comunidades en espanol, arabe, hindi, japones o vietnamita sin modelos separados por idioma.
- Revision previa de contenido generado por usuarios en plataformas UGC: el desglose por colectivo objetivo (religion, genero, edad, etc.) facilita politicas de moderacion diferenciadas y metricas de incidentes por tipo de discurso.
- Moderacion en el navegador para chats y comentarios: la build WebAssembly permite integrar la deteccion en el cliente sin backend adicional, reduciendo costes de infraestructura.
- Analisis de grandes volumenes de texto en pipelines de Node: la build nativa para linux-x64 y linux-arm64 permite procesar lotes de mensajes en servidor cuando se prefiere un despliegue centralizado.
- Cumplimiento normativo y auditoria: al no salir el texto del dispositivo, encaja en escenarios con requisitos de privacidad estrictos (RGPD, datos de menores) donde el envio a la nube no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la latencia: 2,0 ms para un mensaje corto en un iPhone 16 Pro.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa aproximadamente 95 MB en formato Ant Kernels (mas 50 MB de tabla de embeddings y 9,4 MB de tokenizador), por lo que cabe en memoria de dispositivos moviles y navegadores.
- GPU recomendadas: no se especifican GPU de servidor; en Apple se ejecuta en el Neural Engine por defecto, con posibilidad de seleccionar otras unidades de computo mediante el parametro `computeUnits`.
- Compatibilidad con GPU de consumo: si, el modelo esta disenado para ejecutarse en iPhone, iPad, Mac, Apple TV, Vision Pro, Android, Linux, Windows y navegador, es decir, hardware de consumo y movil.
- Opciones de despliegue: SDKs oficiales en Swift (paquete desert-ant-core 7.0.1), Kotlin (ai.desertant:toxic 7.0.1) y JavaScript (`@desert-ant-labs/toxic`, con subruta `/native` para Node). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,0 ms por mensaje corto en iPhone 16 Pro; no se publican datos de throughput para otros dispositivos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de deteccion de toxicidad en la informacion proporcionada. Como referencia cualitativa, la propuesta de Toxic se diferencia de clasificadores multilingues habituales por su ejecucion on-device en movil y navegador, su desglose por colectivo objetivo y su licencia source-available, pero no es posible comparar rendimiento numerico con alternativas sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Ejecucion on-device |
|---|---|---|---|---|
| Toxic (desert-ant-labs) | No disponible | 128 tokens por ventana | Source-available | Si (iOS, Android, navegador, Node) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado Beta (v0.2.3): la model card indica explicitamente que el modelo esta en beta, por lo que su comportamiento puede cambiar entre versiones.
- Licencia source-available con restricciones: no es open source estandar; el uso comercial y la redistribucion estan sujetos a los terminos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en produccion.
- Ventana de contexto limitada a 128 tokens por ventana: los textos largos se evaluan por ventanas solapadas y se toma la puntuacion maxima, lo que puede producir falsos positivos si un fragmento aislado es toxico aunque el conjunto no lo sea.
- Riesgo de alucinacion y falsos positivos/negativos: no se publican metricas de precision, recall ni F1, por lo que no es posible calibrar el riesgo de error sin evaluacion propia.
- Sesgos no documentados: no se detalla la composicion del dataset de entrenamiento ni se reportan analisis de sesgo por idioma o colectivo.
- Cobertura idiomatica desigual: aunque se listan 35 idiomas, no se especifica el rendimiento por idioma; es previsible que los idiomas con menos datos de entrenamiento tengan peor desempeno.
- Dependencia de umbrales: los umbrales por defecto se eligieron sobre texto de validacion no descrito; en produccion sera necesario ajustarlos con datos propios.
- Dependencia de la infraestructura del proveedor: el modelo se distribuye a traves de SDKs propietarios (desert-ant-core) y formatos propios (Ant Kernels), lo que limita la portabilidad a otros runtimes.
- Descarga de pesos desde Hugging Face en el primer uso: requiere conectividad inicial y cache local; en entornos sin red o con politicas restrictivas de descarga habra que preaprovisionar los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/toxic
- Pesos v0.2.3: https://huggingface.co/desert-ant-labs/toxic/tree/v0.2.3
- Demo: https://desertant.com/models/toxic/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentacion de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentacion de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
- Documentacion fuente del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core (ruta docs/models/toxic.md)
