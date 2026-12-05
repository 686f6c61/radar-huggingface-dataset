# delbina/delbina-sum

## Resumen

delbina-sum es un modelo especializado en compresión de contexto para conversaciones largas y sesiones de agentes. Lo desarrolla el proyecto delbina y se construye como un ajuste fino mediante LoRA (r=16, alpha=32, 2 épocas) sobre Qwen2.5-1.5B-Instruct, con el adaptador fusionado en los pesos finales. Su función no es conversar, sino resumir turnos antiguos de un historial preservando valores concretos: puertos, claves, versiones, fechas, rutas, hosts, responsables y decisiones, manteniendo únicamente el valor más reciente y bajo el proyecto correcto, y descartando el ruido de las herramientas.

El modelo resuelve un problema específico de los agentes de larga duración: cuando la ventana de contexto se llena, los resúmenes genéricos pierden datos operativos críticos o arrastran valores obsoletos. delbina-sum produce una salida estructurada en dos bloques (Facts y Context) diseñada para ser consumida por la capa de compresión del proyecto delbina. Con 1.543.714.304 parámetros y licencia Apache 2.0, es lo bastante pequeño para ejecutarse en hardware modesto.

Es relevante ahora porque los flujos de agentes multi-turno exigen mecanismos de memoria comprimida fiables. El autor reporta una mejora de recall de hechos del 22,5 % al 98,0 % frente al modelo base en su conjunto de test, con una tasa de valores inventados del 0,6 %. No obstante, el propio autor lo marca como experimental: solo se ha entrenado y evaluado con conversaciones sintéticas, no con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; se recomienda un contexto de al menos 8192 tokens para su uso |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M publicados en delbina/delbina-sum-GGUF; pesos base en safetensors (fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para Ollama y llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de aproximadamente 1,5 mil millones de parámetros. Sobre él se aplica un ajuste LoRA con rango 16 y alpha 32 durante 2 épocas, entrenado en fp16 para la base y fp32 para el adaptador, con batch efectivo de 16 y learning rate 2e-4 con scheduler coseno. El entrenamiento completo duró 131 minutos en 2 GPU T4. El adaptador se distribuye por separado en el directorio `adapter/` y también fusionado en los pesos principales.

Los datos de entrenamiento son 2.000 conversaciones de agente sintéticas generadas por el generador v5 del proyecto (dataset delbina-sum-data). Cada chat contiene varios proyectos, hechos declarados por el usuario, por el asistente o enterrados en la salida de herramientas, valores que cambian o se rechazan posteriormente, resúmenes previos que deben fusionarse, relleno sin valores y marcadores `[[SECRET_n]]`. Los objetivos se construyen a partir de los hechos plantados, por lo que son correctos por construcción y no dependen de un modelo profesor. La innovación principal es el formato de salida estructurado y la preservación explícita de valores con resolución de conflictos por proyecto y por recencia.

## Capacidades

- Resumen extractivo de conversaciones con preservación de valores concretos (puertos, claves, versiones, fechas, rutas, hosts, responsables).
- Resolución de valores obsoletos: conserva solo el valor más reciente cuando un hecho se actualiza o se rechaza.
- Vinculación de cada hecho a su proyecto correspondiente dentro de conversaciones con múltiples proyectos.
- Fusión de resúmenes previos con turnos nuevos.
- Filtrado de ruido procedente de salidas de herramientas.
- Preservación de marcadores `[[SECRET_n]]` sin exponer su contenido.
- Salida estructurada en bloques Facts y Context, con un máximo de 3 notas de contexto.
- No soporta tool calling ni razonamiento multi-paso general; es un modelo de tarea única orientada a compresión de contexto.
- Solo inglés.

## Casos de uso

- Compresión de memoria en agentes de larga duración: integrado mediante `delbina.Compressor`, resume turnos antiguos cuando la ventana se aproxima al límite, manteniendo los valores operativos necesarios para continuar la sesión.
- Asistentes de operaciones e infraestructura: conserva hosts, puertos, versiones y rutas citados a lo largo de una sesión de diagnóstico, de modo que el agente no pierda la configuración vigente tras varias horas de conversación.
- Soporte técnico multi-turno: mantiene el identificador de proyecto, las credenciales enmascaradas y las decisiones tomadas, evitando repetir preguntas al usuario.
- Pipelines de agentes con múltiples proyectos simultáneos: al vincular cada hecho a su proyecto, permite que un agente que trabaja sobre varios repositorios o entornos no mezcle configuraciones entre ellos.
- Reducción de costes de contexto: al sustituir historiales largos por resúmenes de unos 373 caracteres de mediana, disminuye el número de tokens enviados al modelo principal en cada turno.
- Despliegue local en hardware modesto: los GGUF Q4_K_M y Q8_0 permiten ejecutarlo con Ollama o llama.cpp en equipos sin GPU dedicada, integrándolo en flujos de agentes autoalojados.
- Limpieza de trazas de herramientas: descarta la salida ruidosa de comandos y APIs, reteniendo solo los valores relevantes para el estado de la sesión.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificación greedy y el prompt de producción de delbina, sobre 300 chats por conjunto. Los conjuntos de test emplean nombres de proyecto, tipos de hecho y formulaciones no vistas en entrenamiento.

| Metrica (test v2) | Qwen2.5-1.5B-Instruct | delbina-sum |
|---|---|---|
| Recall de hechos (valor presente) | 22,5 | 98,0 |
| Recall vinculado (valor en linea con su proyecto) | 20,5 | 97,6 |
| Recall en tipos de hecho no vistos en entrenamiento | 23,3 | 97,2 |
| Valores inventados (% de lineas de hecho) | 0,0* | 0,6 |
| Chats con valor obsoleto | 40,3 | 3,3 |
| Chats con fuga de valor distractor | 29,1 | 0,6 |
| Chats con todos los hechos correctos | 0,0 | 85,7 |
| Longitud mediana del resumen (caracteres) | 454 | 373 |

\* El modelo base no inventa porque apenas conserva valores.

| Conjunto | Recall de hechos | Recall en tipos no vistos | Inventados |
|---|---|---|---|
| test v2 | 98,0 | 97,2 | 0,6 |
| test v0 (generador anterior) | 92,7 | 86,3 | 0,5 |
| holdout v2 | 97,8 | 97,6 | 0,6 |
| holdout v0 | 90,6 | 87,3 | 0,5 |

Los umbrales de publicación (ganancia de recall de al menos +15 puntos, inventados no superiores al 2,0 %, recall en tipos no vistos de al menos 70, fugas de distractor no superiores al 5 %) se cumplen en test y holdout, tanto en fp16 como en las dos cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en fp16 para los 1,54 mil millones de parámetros; en torno a 1,6 GB con GGUF Q8_0 y 1,0 GB con Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; entrenamiento realizado en 2× T4. Para producción, T4, L4, RTX 3060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU mediante llama.cpp con las cuantizaciones GGUF.
- Opciones de despliegue: transformers, vLLM, llama.cpp server, LM Studio, Ollama y cualquier servidor compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda decodificación greedy (temperatura 0) y un contexto de al menos 8192 tokens, que es la configuración con la que se evaluó.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| delbina-sum | 1,54 B | No disponible (uso recomendado ≥ 8192) | Resumen con preservación de hechos | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 tokens (modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base es la más significativa: delbina-sum mejora el recall de hechos de 22,5 a 98,0 en el conjunto de test v2, a costa de especializarse y perder capacidades conversacionales generales. No se dispone de datos de benchmarks frente a otros modelos especializados en compresión de contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado con conversaciones sintéticas; no se ha medido en conversaciones reales. El autor lo marca explícitamente como experimental.
- El contenido ajeno a los tipos de hecho plantados (explicaciones largas, código, razonamiento matizado) puede comprimirse en exceso o perderse.
- Aproximadamente el 0,4 % de las líneas de hecho asignan un valor real al proyecto equivocado, a menudo por nombres de clúster similares; algunos hechos aparecen sin proyecto.
- Tasa de invención del 0,6 %: en entradas poco familiares puede generar valores con aspecto de predeterminados que no aparecen en el chat (por ejemplo, una URL de base de datos de relleno con `postgres:password@localhost`).
- En chats muy cortos puede añadir líneas de Context inventadas del tipo "X: not known yet" para elementos nunca mencionados; deben tratarse como no verificadas.
- El recall baja al 87-93 en el estilo v0, más antiguo, frente al 97-98 del estilo v2.
- Solo admite inglés.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda conservar los originales de cualquier información crítica y revisar los resúmenes antes de confiar en ellos.
- No es un modelo conversacional ni de propósito general; su uso previsto es como componente dentro de la capa de compresión de delbina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delbina/delbina-sum
- GGUF para Ollama y llama.cpp: https://huggingface.co/delbina/delbina-sum-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/delbina-sum-data
- Repositorio del proyecto delbina: https://github.com/delbina/delbina
- Repositorio del generador de datos: https://github.com/delbina/delbina-sum
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
