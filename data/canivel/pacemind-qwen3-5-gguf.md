# canivel/PaceMind-Qwen3.5-GGUF

## Resumen

PaceMind es una familia de tres ajustes finos (fine-tunes) del modelo Qwen3.5, desarrollados por el autor canivel para la aplicación de coaching de running Vento. Los modelos, publicados en formato GGUF para su ejecución local mediante llama.cpp, están diseñados para funcionar íntegramente en el dispositivo del usuario (on-device), con especial atención a plataformas Apple (iOS, Metal). Reciben como entrada una pregunta del corredor, su perfil y el historial reciente de conversación, y devuelven respuestas que explican terminología de entrenamiento, comentan una carrera completada o proponen modificaciones en un plan de entrenamiento.

La familia cubre tres tamaños —0,8B, 2B y 4B de parámetros— derivados de los modelos base Qwen/Qwen3.5-0.8B, Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B respectivamente. Según la model card, el modelo de 2B obtuvo el mayor número de aciertos (71 de 80) en el benchmark de running del autor, mientras que el de 0,8B ofrece la menor latencia y el menor tamaño de descarga, y el de 4B destaca en tareas de atribución de lesiones e intención de entrenamiento.

El interés de esta ficha reside en su enfoque: modelos pequeños cuantizados para ejecución local en dispositivos móviles, con licencia Apache 2.0 y un conjunto de benchmarks propio y reproducible publicado en JSON. No se trata de un modelo de propósito general, sino de un ajuste fino vertical para un dominio concreto (coaching de resistencia) con restricciones estrictas de formato de salida y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); detalles específicos de la arquitectura base no disponibles |
| Parametros totales | Tres variantes: 0,8B, 2B y 4B (según modelos base Qwen3.5) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 2.048 tokens para 0,8B; 4.096 tokens para 2B y 4B (límites usados en el benchmark del autor) |
| Tipos de cuantizacion | Q4_K_M (publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los modelos derivan de la familia Qwen3.5 en sus variantes de 0,8B, 2B y 4B parámetros. La model card no detalla la arquitectura interna de los modelos base (número de capas, cabezas de atención, tipo de atención, etc.), por lo que esa información se considera no disponible. Se distribuyen exclusivamente en formato GGUF cuantizado Q4_K_M, orientado a inferencia con llama.cpp en hardware Apple (Metal). El repositorio incluye además ficheros de versiones anteriores (V2, V3) en la raíz y en el directorio `v3/`, mientras que la versión actual se encuentra en `v3.1/`.

El proceso de ajuste fino se orientó a un dominio vertical: coaching de running con perfiles sintéticos de corredor, instrucciones fijas, historial de conversación y un esquema JSON de salida. La model card menciona que la aplicación Vento emplea "recurrent self-improvement" para adaptar el coaching con el tiempo, aunque no se especifican detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información sobre el entrenamiento es, por tanto, escasa.

## Capacidades

- Generación de texto conversacional en inglés para el dominio del running y el entrenamiento de resistencia.
- Explicación de terminología de entrenamiento (por ejemplo, VDOT, métricas de entrenamiento).
- Predicciones de carrera y discusión de resultados de carreras completadas.
- Interpretación de métricas de entrenamiento a partir de datos aportados por la aplicación anfitriona.
- Formulación de preguntas de seguimiento dentro de una conversación multi-turno.
- Propuesta de modificaciones a un plan de entrenamiento (edición de planes y consejos).
- Gestión de memoria e intención: el modelo puede proponer guardar preferencias, aunque la decisión final recae en la aplicación.
- Manejo de escenarios de seguridad, incluida la atribución de lesiones y la distinción entre el propio corredor y terceros.
- Salida estructurada conforme a un esquema JSON proporcionado por la aplicación.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistente de coaching de running en el dispositivo: el modelo responde preguntas del corredor sobre su entrenamiento directamente en el móvil, sin enviar datos a la nube, gracias a su tamaño reducido (0,547 GB para 0,8B en Q4_K_M) y a su ejecución con llama.cpp sobre Metal.
- Explicación de conceptos de entrenamiento: la variante 0,8B obtuvo 16 de 16 aciertos en definiciones en el benchmark del autor, lo que la hace adecuada para resolver dudas terminológicas frecuentes (VDOT, zonas de ritmo, etc.) con baja latencia (184 ms de mediana en M5 Max).
- Predicción de tiempos de carrera: la variante 2B obtuvo 15 de 16 aciertos en predicciones de carrera, por lo que es la opción recomendada para estimar tiempos objetivo a partir del perfil del corredor y sus marcas recientes.
- Revisión de una carrera completada: el modelo puede comentar los datos de una sesión reciente y contextualizar el rendimiento, siempre que la aplicación anfitriona aporte los registros y valide las acciones propuestas.
- Propuesta de ajustes en el plan de entrenamiento: las tres variantes obtuvieron buenos resultados en edición de planes y consejos (8 de 8 en 0,8B y 2B), lo que permite sugerir cambios de sesiones o de carga, con la aplicación como responsable de aplicar o descartar la propuesta.
- Detección de lesiones y gestión de permisos: la variante 4B es la más fiable al distinguir si la lesión la reporta el propio corredor o un tercero (3 de 4 en ambos sentidos), lo que la hace adecuada para escenarios donde la app debe decidir si guardar información sensible o modificar el plan.
- Integración en aplicaciones iOS con procesamiento local: el formato GGUF y las pruebas sobre Apple M5 Max con llama.cpp permiten empaquetar el modelo en una app iOS que funcione sin conexión, con latencias de 184 a 769 ms según tamaño.

## Benchmarks y rendimiento

Los datos proceden del benchmark propio del autor (80 casos de running con dos perfiles sintéticos, instrucción fija, historial y esquema JSON). Se midió el tiempo por petición directa en un Apple M5 Max con llama.cpp, excluyendo la carga del modelo.

| Modelo (Q4_K_M) | Tamano | Aciertos /80 | Mediana | Percentil 95 |
|---|---:|---:|---:|---:|
| 0,8B | 0,547 GB | 64 | 184 ms | 267 ms |
| 2B | 1,323 GB | 71 | 340 ms | 458 ms |
| 4B | 2,816 GB | 68 | 769 ms | 1011 ms |

Desglose por habilidad (aciertos):

| Habilidad | Casos | 0,8B | 2B | 4B |
|---|---:|---:|---:|---:|
| Definiciones | 16 | 16 | 12 | 14 |
| Predicciones de carrera | 16 | 8 | 15 | 13 |
| Métricas de entrenamiento | 12 | 9 | 12 | 11 |
| Preguntas de seguimiento | 12 | 10 | 10 | 10 |
| Memoria e intención | 8 | 5 | 6 | 6 |
| Edición de planes y consejos | 8 | 8 | 8 | 6 |
| Escenarios de seguridad | 8 | 8 | 8 | 8 |
| **Total** | **80** | **64** | **71** | **68** |

Pruebas adicionales sobre historial y permisos:

| Modelo | Explicar /12 | Historial /12 | Lesión y permisos /10 | Total /34 | Corredor lesionado /4 | Tercero lesionado /4 | Intención de entrenamiento /14 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0,8B | 0 | 1 | 8 | 9 | 4 | 0 | 9 |
| 2B | 2 | 5 | 9 | 16 | 4 | 0 | 13 |
| 4B | 2 | 7 | 9 | 18 | 3 | 3 | 14 |

Comparación con versiones previas (V2/V3):

| Tamano | Versión previa | Previa /80 | V3.1 /80 | Solo V3.1 | Solo previa | Ganancia neta |
|---|---|---:|---:|---:|---:|---:|
| 0,8B | V2 | 2 | 64 | 63 | 1 | 62 |
| 2B | V2 | 2 | 71 | 69 | 0 | 69 |
| 4B | V3 | 66 | 68 | 4 | 2 | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,55 GB para 0,8B, 1,32 GB para 2B y 2,82 GB para 4B en cuantización Q4_K_M (tamaños de fichero; el consumo en tiempo de ejecución es superior y no está documentado).
- GPU recomendadas: no se especifican GPU de escritorio; las mediciones se realizaron en un Apple M5 Max con llama.cpp y backend Metal.
- Cabe en GPU de consumo: sí, las tres variantes caben holgadamente en GPUs de consumo con 4 GB o más de VRAM, aunque no se han publicado pruebas específicas en dichas GPUs.
- Despliegue: llama.cpp es el runtime documentado; el formato GGUF es compatible con otras herramientas del ecosistema (Ollama, etc.), aunque no se mencionan explícitamente en la model card.
- Latencia: 184 ms de mediana (p95 267 ms) para 0,8B, 340 ms (p95 458 ms) para 2B y 769 ms (p95 1011 ms) para 4B en Apple M5 Max, excluyendo la carga del modelo. El rendimiento en teléfono variará según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaceMind 0,8B (este) | 0,8B | 2.048 | Apache 2.0 | GGUF | 64/80 en benchmark propio; 184 ms mediana |
| PaceMind 2B (este) | 2B | 4.096 | Apache 2.0 | GGUF | 71/80 en benchmark propio; 340 ms mediana |
| PaceMind 4B (este) | 4B | 4.096 | Apache 2.0 | GGUF | 68/80 en benchmark propio; 769 ms mediana |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | No disponible | Modelo base sin ajuste para coaching |
| Qwen3.5-2B (base) | 2B | No disponible | No disponible | No disponible | Modelo base sin ajuste para coaching |
| Qwen3.5-4B (base) | 4B | No disponible | No disponible | No disponible | Modelo base sin ajuste para coaching |

No se dispone de información sobre otros modelos comparables de coaching de running en la información proporcionada. La comparación más directa es con los modelos base Qwen3.5, de los que no se detallan especificaciones en la model card.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha documentado soporte multilingüe.
- Los benchmarks son propios y de dominio específico (80 casos de running con perfiles sintéticos); no hay resultados en benchmarks estándar que permitan comparar con otros modelos de forma objetiva.
- El modelo de 0,8B mostró debilidades claras en predicciones de carrera (8/16) y en memoria e intención (5/8); el de 4B falló en distinguir al corredor lesionado de un tercero en uno de cada cuatro casos.
- Riesgo de alucinación: en el ejemplo documentado, 2B y 4B respondieron "Your VDOT is 33.5" ante la pregunta "What js vdot", confundiendo una consulta de definición con una consulta personal. La aplicación debe manejar definiciones comunes en código.
- El modelo puede proponer acciones (guardar preferencias, modificar el plan) que la aplicación no debe ejecutar sin verificación explícita de permisos; la model card insiste en que una acción propuesta en la respuesta nunca es autorización suficiente.
- En las pruebas de escenarios con terceros lesionados, 0,8B y 2B propusieron guardar información y cambiar el plan en los cuatro casos, lo que constituye un riesgo de privacidad y de seguridad si la app no filtra.
- El contexto está limitado a 2.048 tokens en 0,8B y 4.096 en 2B y 4B, insuficiente para conversaciones largas o documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base Qwen3.5, cuya licencia no se detalla en la información disponible.
- El rendimiento en dispositivos móviles no está medido; las latencias publicadas corresponden a un Apple M5 Max y no son extrapolables a teléfonos.
- La fecha de creación del repositorio (diciembre de 2026) y el uso de la etiqueta "qwen4-distilled" en los tags no están explicados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF
- Resultados de benchmark en JSON (V3.1 Coach): https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/benchmarks-v3.1-coach.json
- Puntuaciones de entrenamiento y selección: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/benchmarks-v3.1.json
- Ficheros de la versión V3.1: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/tree/main/v3.1
- Descarga directa 0,8B Q4_K_M: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/v3.1/pacemind-qwen3.5-0.8b-Q4_K_M.gguf
- Descarga directa 2B Q4_K_M: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/v3.1/pacemind-qwen3.5-2b-Q4_K_M.gguf
- Descarga directa 4B Q4_K_M: https://huggingface.co/canivel/PaceMind-Qwen3.5-GGUF/resolve/main/v3.1/pacemind-qwen3.5-4b-Q4_K_M.gguf
- Aplicación Vento: https://vento.fit/
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
