# gravion-ux/gravion-summary

## Resumen
Gravion Summary es un componente del proyecto Gravion AI, una plataforma modular desarrollada por Priyanshu Kumar Thakur que agrupa 19 modelos propios. Este módulo concreto está orientado a tareas de resumen (summarization) y se distribuye como un clasificador disperso de n-gramas entrenado exclusivamente sobre un corpus semilla propietario de Gravion (192 ejemplos, 48 clases de respuesta).

El modelo es extremadamente pequeño: 34.983 parámetros, contados a partir de los pesos cuantizados almacenados. No se trata de un transformer generativo al uso, sino de un clasificador local que guía las peticiones de resumen y que delega la generación efectiva en un resumidor extractivo local incluido en el módulo. Incorpora un mecanismo de fallback determinista cuando no encuentra una coincidencia entrenada con confianza suficiente.

Su relevancia práctica es limitada fuera del ecosistema Gravion: funciona en CPU, sin conexión de red y sin clave de API, lo que lo hace adecuado para entornos totalmente offline y con restricciones de recursos. La ventana de contexto declarada es de 131.072 tokens, aunque el mecanismo real de resumen es extractivo y basado en n-gramas, no en atención sobre esa ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier), no transformer |
| Parametros totales | 34.983 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantizacion | Pesos almacenados en formato cuantizado (tipo exacto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos cuantizados, formato de fichero no especificado) |

## Arquitectura y entrenamiento
La arquitectura no es un transformer ni un modelo generativo: se describe como un clasificador disperso de n-gramas con 34.983 parámetros, derivados de los pesos cuantizados almacenados. El entrenamiento se realizó únicamente sobre el corpus semilla propietario de Gravion (192 ejemplos repartidos en 48 clases de respuesta), sin que se documenten tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

El módulo incorpora un resumidor extractivo local como ruta offline de generación de resúmenes, y el clasificador de n-gramas actúa como guía de las peticiones. Cuando no hay una coincidencia entrenada con confianza suficiente, se activa un fallback determinista. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades
- Resumen de texto mediante un resumidor extractivo local, ejecutable en CPU y sin conexión.
- Clasificación de peticiones de resumen en 48 clases de respuesta aprendidas del corpus semilla.
- Fallback determinista ante entradas sin coincidencia confiable, lo que garantiza una respuesta predecible.
- Funcionamiento offline completo: no requiere red ni clave de API para el módulo local.
- No se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Resumen extractivo en entornos air-gapped: el módulo se ejecuta en CPU sin red, por lo que encaja en sistemas con aislamiento de red donde no se permite llamar a APIs externas.
- Preprocesado de documentos en pipelines ligeros: al ser un clasificador de 34.983 parámetros, puede filtrar y resumir lotes de texto con un coste computacional mínimo antes de pasarlos a un modelo mayor.
- Prototipado rápido de funcionalidades de resumen: sirve para validar flujos de resumen en una aplicación sin depender de infraestructura GPU ni de credenciales de proveedores.
- Clasificación de intenciones de resumen: las 48 clases de respuesta permiten enrutar peticiones de resumen hacia distintas rutas de procesamiento dentro de una aplicación.
- Despliegue en dispositivos de bajos recursos: su tamaño permite ejecutarlo en entornos embebidos o contenedores con CPU limitada.
- Integración como módulo dentro de la plataforma Gravion AI: forma parte de un conjunto de 19 modelos modulares y puede combinarse con los hermanos de pesos abiertos Gravion Canvas (imagen) y Gravion Melody (música).
- Fallback determinista en producción: útil cuando se necesita una respuesta estable y reproducible ante entradas no cubiertas por el entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: ninguna necesaria; el runtime declarado es CPU.
- Cabe en cualquier GPU consumer y en CPU convencional dado su tamaño de 34.983 parámetros.
- Opciones de despliegue: ejecución local offline según la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores de n-gramas para resumen con corpus semilla propietario).

## Limitaciones y advertencias
- El corpus de entrenamiento es muy reducido (192 ejemplos, 48 clases), lo que limita severamente la cobertura y generalización.
- No es un modelo generativo: el resumen real lo produce un resumidor extractivo local, no el clasificador de n-gramas.
- La ventana de contexto de 131.072 tokens es declarada, pero el mecanismo extractivo no aprovecha atención de largo alcance.
- Riesgo de respuestas de fallback ante entradas fuera de la distribución del corpus semilla.
- Sesgos conocidos: no disponibles; el corpus propietario no está documentado públicamente.
- Idiomas soportados no especificados; probablemente limitado al idioma del corpus semilla.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del resto de la plataforma Gravion AI.
- Para producción a escala se recomienda un modelo generativo dedicado; este módulo es adecuado solo como componente auxiliar o en escenarios offline muy restringidos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-summary
- Listado principal de la plataforma Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
