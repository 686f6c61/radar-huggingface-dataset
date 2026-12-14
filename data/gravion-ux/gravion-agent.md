# gravion-ux/gravion-agent

## Resumen

Gravion Agent es un módulo de la plataforma modular Gravion AI, desarrollada por Priyanshu Kumar Thakur. Se presenta como un componente orientado a tareas agénticas que funciona en CPU, de forma offline y sin necesidad de clave de API para el módulo local. A diferencia de un modelo de lenguaje generativo convencional, el artefacto publicado consiste en pesos de un clasificador disperso de n-gramas con 711.201 parámetros, entrenado exclusivamente sobre un corpus semilla propio de 3.228 ejemplos y 191 clases de respuesta.

El modelo declara una ventana de contexto de 131.072 tokens y la etiqueta "agentic", pero su naturaleza técnica es la de un clasificador de n-gramas con pesos cuantizados almacenados, no la de un transformer generativo. Esto implica que no produce texto libre de forma autónoma: guía briefs y planes de agente y recurre a un fallback determinista cuando no encuentra una coincidencia entrenada con confianza suficiente. La ejecución real queda acotada por la política de despliegue y las aprobaciones del entorno.

Su relevancia actual es limitada y muy específica: sirve como ejemplo de empaquetado de un componente agéntico ligero y offline, con licencia MIT, pero no debe confundirse con un LLM de propósito general. La información pública disponible es escasa y no incluye benchmarks, idiomas soportados ni detalles de arquitectura más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier); no es un transformer generativo |
| Parametros totales | 711.201 (contados a partir de los pesos cuantizados almacenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos cuantizados almacenados; esquema concreto no disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos cuantizados almacenados; formato exacto no especificado) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador disperso de n-gramas, no un transformer ni un modelo híbrido. Los 711.201 parámetros corresponden a los pesos cuantizados almacenados del clasificador local. El entrenamiento se realizó únicamente con el corpus semilla propietario de Gravion Agent, compuesto por 3.228 ejemplos distribuidos en 191 clases de respuesta. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

El mecanismo de funcionamiento descrito consiste en guiar briefs y planes de agente a partir de las coincidencias del clasificador, con un fallback determinista cuando ninguna coincidencia supera el umbral de confianza. La ejecución posterior queda sujeta a la política de despliegue y a las aprobaciones configuradas. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal, y la ventana de contexto declarada de 131.072 tokens no viene acompañada de explicación sobre cómo la gestiona un clasificador de n-gramas.

## Capacidades

- Clasificación y enrutamiento de intenciones agénticas hacia 191 clases de respuesta predefinidas.
- Generación de briefs y planes de agente a partir de coincidencias entrenadas.
- Fallback determinista ante entradas sin coincidencia fiable.
- Ejecución en CPU, offline y sin clave de API para el módulo local.
- Integración dentro de la plataforma Gravion AI y su API completa.
- No se documentan capacidades de generación de texto libre, razonamiento matemático, código, visión, audio ni tool calling nativo.
- Soporte multilingüe no disponible.

## Casos de uso

- Enrutamiento de peticiones en un agente: el clasificador asigna la entrada a una de las 191 clases de respuesta y deriva la petición al módulo correspondiente de la plataforma.
- Clasificación de intenciones en entornos sin red: al ejecutarse offline en CPU, puede desplegarse en dispositivos aislados o con conectividad restringida.
- Generación de borradores de planes de agente: produce briefs estructurados que luego se validan contra la política de despliegue y las aprobaciones.
- Filtro previo en pipelines agénticos: descarta o redirige entradas de baja confianza mediante el fallback determinista antes de invocar módulos más costosos.
- Prototipado rápido de flujos agénticos: la licencia MIT y la ausencia de dependencia de API facilitan pruebas locales en etapas tempranas.
- Componente de demostración educativa: sirve para ilustrar el empaquetado de un módulo agéntico ligero con pesos cuantizados y corpus semilla propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; no requiere GPU según la model card.
- Cabe en cualquier CPU convencional dado el tamaño de 711.201 parámetros, aunque no se especifican requisitos de memoria RAM.
- Opciones de despliegue: ejecución local offline mediante el módulo de Gravion AI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores agénticos ligeros) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no produce texto libre más allá de las 191 clases entrenadas y sus briefs asociados.
- El corpus de entrenamiento es muy reducido (3.228 ejemplos), lo que limita la cobertura y aumenta el riesgo de fallback frecuente.
- La ventana de contexto declarada de 131.072 tokens no está respaldada por una arquitectura que la justifique; debe tratarse con cautela.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia MIT permite uso comercial, pero la model card no detalla restricciones adicionales sobre el corpus semilla ni sobre los pesos.
- El modelo no incluye pipeline declarado en Hugging Face, lo que dificulta su uso directo con las herramientas estándar del ecosistema.
- Para producción, la ejecución queda sujeta a la política de despliegue y a las aprobaciones del entorno, no solo al comportamiento del clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-agent
- Listado principal de la plataforma Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
