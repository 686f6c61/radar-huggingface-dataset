# gravion-ux/gravion-docqa

## Resumen

Gravion DocQA es un módulo de respuesta a preguntas sobre documentos (document QA) publicado por el usuario gravion-ux como parte de la plataforma modular Gravion AI, atribuida a Priyanshu Kumar Thakur. El modelo se presenta como un clasificador disperso de n-gramas (sparse n-gram classifier) con 35.741 parámetros, entrenado exclusivamente sobre un corpus semilla propio de 192 ejemplos y 48 clases de respuesta, y diseñado para ejecutarse en CPU de forma offline sin necesidad de clave de API.

A diferencia de los modelos generativos habituales, el módulo no genera texto libre: clasifica la consulta sobre documentos y responde de forma extractiva a partir del documento proporcionado, indicando explícitamente cuando el documento no contiene la respuesta. Incorpora además un mecanismo de fallback determinista para los casos en los que no hay una coincidencia formada con suficiente confianza.

Su relevancia es acotada pero concreta: ocupa un nicho de despliegue ultraligero (35.741 parámetros, ejecución en CPU, sin red) para tareas de extracción de respuestas sobre documentos en entornos con restricciones de conectividad o de cómputo. La model card declara una ventana de contexto de 131.072 tokens, aunque no se detalla cómo se gestiona esa longitud con un clasificador de n-gramas de ese tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier) con fallback determinista |
| Parametros totales | 35.741 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (según model card) |
| Tipos de cuantizacion | Pesos cuantizados almacenados (esquema no especificado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos cuantizados locales; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal profundo: se trata de un clasificador disperso de n-gramas cuyos pesos cuantizados suman 35.741 parámetros. El modelo asigna consultas a una de 48 clases de respuesta y el módulo de document QA produce después una respuesta extractiva sobre el documento aportado. Cuando la clasificación no alcanza un umbral de confianza, se activa un fallback determinista en lugar de forzar una respuesta.

El entrenamiento se realizó únicamente con el corpus semilla propietario de Gravion DocQA, compuesto por 192 ejemplos. No se documentan número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas adicionales. El modelo está pensado para funcionar en CPU, offline y sin clave de API para el módulo local.

## Capacidades

- Respuesta a preguntas sobre documentos (document QA) de forma extractiva.
- Clasificación de consultas en 48 clases de respuesta mediante n-gramas dispersos.
- Declaración explícita de ausencia de respuesta cuando el documento no la contiene.
- Fallback determinista ante baja confianza de clasificación.
- Ejecución local en CPU, sin red y sin clave de API.
- No se documentan capacidades de generación libre, razonamiento multi-paso, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Extracción de respuestas en documentos internos: el módulo responde de forma extractiva sobre el documento aportado, lo que encaja en flujos de consulta sobre normativa o manuales donde se prioriza citar el texto original frente a generar contenido nuevo.
- Despliegue en entornos aislados o air-gapped: al ejecutarse offline en CPU y sin clave de API, puede integrarse en sistemas sin conectividad externa.
- Procesamiento en dispositivos de bajos recursos: con 35.741 parámetros, el coste de cómputo es mínimo y puede ejecutarse en CPU junto a otras cargas.
- Filtrado y enrutado de consultas documentales: la clasificación en 48 clases permite dirigir preguntas hacia el apartado o tipo de respuesta adecuado antes de un procesamiento posterior.
- Asistencia documental con control de abstención: el fallback determinista y la declaración de ausencia de respuesta reducen el riesgo de respuestas inventadas en contextos donde la precisión es crítica.
- Prototipado rápido de QA documental: sirve como componente base para validar pipelines de document QA antes de escalar a modelos generativos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecución en CPU.
- GPU recomendadas: no necesarias; no se documenta soporte GPU específico.
- Cabe en cualquier equipo consumer: con 35.741 parámetros, el requisito de memoria es mínimo.
- Opciones de despliegue: módulo local propietario de Gravion AI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores de n-gramas para document QA) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado con solo 192 ejemplos y 48 clases: la cobertura semántica es muy limitada y probablemente no generalice fuera del corpus semilla.
- No es un modelo generativo: no redacta respuestas nuevas, solo extrae del documento o indica que no hay respuesta.
- Idiomas soportados no documentados; el rendimiento fuera del idioma o dominio del corpus semilla es incierto.
- La ventana de contexto de 131.072 tokens declarada no está respaldada por detalles técnicos sobre cómo la gestiona un clasificador de n-gramas de ese tamaño.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, precisión ni tasas de abstención.
- Licencia MIT permite uso comercial, pero el acceso completo a la plataforma Gravion AI se realiza vía API propietaria; conviene revisar los términos del servicio.
- Riesgo de clasificación errónea ante consultas ambiguas o fuera de distribución, mitigado parcialmente por el fallback determinista.
- No se documentan sesgos específicos; al derivarse de un corpus semilla pequeño y propietario, pueden heredarse sesgos de ese material.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-docqa
- Listado principal de Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
