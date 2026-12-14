# gravion-ux/gravion-builder

## Resumen

Gravion Builder es un módulo de la plataforma modular Gravion AI, desarrollada por Priyanshu Kumar Thakur. Se presenta como un componente especializado en la generación de briefs y sitios web estáticos, pensado para ejecutarse en CPU, de forma offline y sin necesidad de clave de API. El repositorio de Hugging Face aloja únicamente los pesos de un clasificador local de n-gramas dispersos, no un modelo de lenguaje generativo completo.

El artefacto publicado contiene 296.751 parámetros contados a partir de los pesos cuantizados almacenados, entrenados exclusivamente sobre un corpus semilla propio de Gravion Builder compuesto por 2.204 ejemplos y 130 clases de respuesta. La ventana de contexto declarada es de 131.072 tokens, aunque esa cifra corresponde a la especificación de la plataforma y no a la capacidad efectiva del clasificador local.

Su relevancia es limitada para el ecosistema general: no es un modelo de propósito general ni compite con LLM convencionales. Resulta de interés como ejemplo de arquitectura modular con fallback determinista y como pieza de un ecosistema mayor (Gravion AI, con 19 modelos propios) cuyo acceso completo se realiza a través de la API de Gravion AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador local de n-gramas dispersos (sparse n-gram classifier) |
| Parametros totales | 296.751 (contados de los pesos cuantizados almacenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (según model card; no aplicable al clasificador local) |
| Tipos de cuantizacion | Pesos cuantizados (tipo concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos cuantizados; formato de fichero no especificado) |

## Arquitectura y entrenamiento

El componente publicado no es un transformer generativo, sino un clasificador de n-gramas dispersos con 296.751 parámetros. Se entrenó únicamente con el corpus semilla propietario de Gravion Builder, formado por 2.204 ejemplos etiquetados en 130 clases de respuesta. El sistema incorpora un mecanismo de fallback determinista que se activa cuando no existe una coincidencia entrenada con confianza suficiente, de modo que el comportamiento es predecible incluso fuera de la distribución de entrenamiento.

No se documentan detalles sobre el proceso de tokenización, la composición exacta del corpus, el uso de RLHF/DPO ni innovaciones de decodificación. La model card indica que los pesos entrenados guían los briefs de sitios web, mientras que el constructor de sitios estáticos local sigue siendo la ruta de compilación offline. No hay información sobre el modelo subyacente que atiende la API completa de Gravion AI.

## Capacidades

- Generación de briefs para sitios web: el clasificador local asigna briefs a una de 130 clases de respuesta entrenadas.
- Construcción de sitios estáticos: la ruta offline se apoya en el constructor estático local incluido en el ecosistema Gravion.
- Ejecución offline en CPU, sin red y sin clave de API para el módulo local.
- Fallback determinista ante entradas sin coincidencia fiable, lo que evita salidas arbitrarias.
- Clasificación de intención limitada al dominio del corpus semilla (2.204 ejemplos).
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, visión, audio, matemáticas ni generación de código más allá del contexto de construcción web.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de briefs web en entornos sin conectividad: el clasificador asigna un brief a partir de la entrada del usuario y el constructor estático genera el sitio, todo en local y en CPU.
- Entornos con requisitos de privacidad estrictos: al no requerir red ni clave de API, los datos del brief no salen de la máquina.
- Clasificación de peticiones de construcción web en pipelines internos: las 130 clases permiten enrutar solicitudes hacia plantillas o flujos predefinidos.
- Pruebas de integración de la plataforma Gravion AI: sirve como módulo de referencia para validar el patrón modular con fallback determinista.
- Educación y demostración de arquitecturas ligeras: 296.751 parámetros permiten inspeccionar el comportamiento de un clasificador de n-gramas en un caso real.
- Preprocesado antes de llamar a la API completa de Gravion AI: el módulo local puede filtrar o clasificar la petición y decidir si merece la pena invocar el servicio remoto.
- Generación de sitios estáticos en entornos con recursos muy limitados (CPU única, sin GPU), donde un LLM generativo no sería viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el módulo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; el tamaño de pesos (296.751 parámetros) es despreciable en memoria.
- Opciones de despliegue: ejecución local offline según la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este artefacto).
- Latencia y throughput: no disponibles; al ser un clasificador de n-gramas con fallback determinista, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. El artefacto es un clasificador de n-gramas específico de dominio dentro de una plataforma modular propietaria; no se han identificado en la información proporcionada modelos comparables de la misma categoría, tamaño o tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no produce texto libre, solo clasifica entre 130 clases entrenadas.
- El corpus de entrenamiento es muy reducido (2.204 ejemplos), lo que limita la generalización fuera del dominio de briefs web.
- La ventana de contexto de 131.072 tokens corresponde a la especificación de la plataforma, no al clasificador local; no debe asumirse esa capacidad en el módulo publicado.
- Idiomas soportados no documentados; se desconoce si el corpus semilla es monolingüe.
- Riesgo de alucinación bajo en el clasificador gracias al fallback determinista, pero el comportamiento fuera de distribución se reduce a la respuesta por defecto.
- Licencia MIT permite uso comercial del artefacto publicado, pero el acceso completo a la plataforma Gravion AI se realiza vía API propietaria, con condiciones no detalladas.
- Sesgos conocidos: no documentados; al entrenarse solo con corpus propio, puede heredar sesgos de ese material.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día (2026-12-14), lo que sugiere un artefacto reciente y sin validación comunitaria.
- Para producción real de sitios web se depende del constructor estático local y/o de la API de Gravion AI, no del clasificador por sí solo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/gravion-ux/gravion-builder
- Listado principal de la plataforma Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
