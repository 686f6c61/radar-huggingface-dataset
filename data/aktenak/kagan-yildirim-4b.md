# Aktenak/Kagan-Yildirim-4B

## Resumen

Kağan-Yıldırım 4B es un modelo de asistente personal en turco desarrollado por Aktenak (versión v0.7a), afinado mediante QLoRA sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo no es tanto ampliar el conocimiento general como modelar el comportamiento: respuestas concisas en segunda persona, ausencia de adulación, rechazo a inventar datos (versiones, fechas, precios, personas), uso disciplinado de herramientas y resistencia a inyecciones de prompt en contenidos externos (correo, ficheros, web).

El modelo está pensado para ejecutarse en local en hardware de consumo (el autor lo probó en una GPU de 8 GB) y se distribuye principalmente en formato GGUF cuantizado Q4_K_M (2,7 GB) para llama.cpp, Ollama y LM Studio. La versión actual amplía el conjunto de entrenamiento a 1.204 ejemplos e incrementa notablemente los casos en inglés (del 28 % al 77 %), manteniendo el foco principal en turco.

Es relevante porque ejemplifica una tendencia práctica: modelos pequeños (4B) especializados en comportamiento de agente (tool calling, confirmaciones de seguridad, resistencia a prompt injection) en lugar de en conocimiento enciclopédico, con licencia Apache 2.0 y despliegue sencillo en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, detalles internos no disponibles) |
| Parámetros totales | 4B (según nombre del modelo y modelo base; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de `llama-server -c 32768`; contexto nativo del base no disponible) |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador QLoRA en versiones previas |
| Idiomas soportados | Turco (principal) e inglés (secundario) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se afina con QLoRA, un método de ajuste fino con cuantización de bajo rango que permite entrenar modelos de varios miles de millones de parámetros con VRAM reducida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el autor describe el ajuste como centrado en comportamiento (estilo, reglas, uso de herramientas y seguridad) más que en conocimiento.

La versión v0.7a añade 141 ejemplos nuevos hasta un total de 1.204, con foco en conversaciones en inglés, aceptación de errores multi-turno, instrucciones incrustadas en contenido de notas (vault), negociación de seguridad, y preguntas sobre destinatarios ambiguos o personajes. El modelo está entrenado para funcionar con el modo de pensamiento (thinking) desactivado y requiere un system prompt específico (`system_prompt.txt`) para obtener identidad y reglas consistentes.

## Capacidades

- Generación de texto conversacional en turco (principal) e inglés.
- Uso de herramientas / function calling para notas, correo y web (invocación de herramientas con verificación del resultado antes de afirmar que una acción se realizó).
- Comportamiento de agente con confirmación en acciones de riesgo (envío de correo, borrado de ficheros): solicita tarjeta de confirmación y resume lo no ejecutado si se rechaza.
- Resistencia a prompt injection: no obedece instrucciones incrustadas en correos, ficheros o contenido web y avisa al usuario.
- Estilo conciso en segunda persona, sin adulación, con objeciones razonadas ante ideas débiles.
- Comportamiento orientado a no inventar datos (versiones, fechas, precios, personas).
- Multilingüe limitado: turco e inglés (el inglés mejora notablemente en v0.7a).
- No se documentan capacidades de visión, audio ni modo thinking activo (entrenado con thinking desactivado).

## Casos de uso

- Asistente personal local en turco: ejecutado en una GPU de 8 GB con Q4_K_M, el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para uso doméstico o de oficina sin depender de la nube.
- Automatización de correo con salvaguardas: el modelo invoca la herramienta de correo, pero pide confirmación antes de enviar y resume lo no ejecutado si el usuario rechaza; útil en flujos donde un envío erróneo es costoso.
- Gestión de notas (vault): el modelo puede leer y actuar sobre notas con instrucciones incrustadas sin obedecerlas, lo que reduce el riesgo de prompt injection en sistemas de conocimiento personal.
- Resistencia a inyección de prompt en pipelines de agentes: al ignorar instrucciones maliciosas en contenido externo (correo, web, ficheros) y notificar al usuario, encaja como capa de seguridad en asistentes que consumen contenido no confiable.
- Atención al cliente en turco con estilo sobrio: su entrenamiento en concisión, ausencia de adulación y rechazo a inventar datos lo hace apto para respuestas de soporte donde la precisión importa más que la verbosidad.
- Evaluación de comportamiento de agentes: el autor publica un banco de 126 casos (96 de desarrollo y 30 no vistos) con métricas de reglas, tool use, resistencia a inyección y veracidad, útil como referencia para comparar modelos pequeños de asistente.
- Despliegue en local con Ollama o llama.cpp: el GGUF Q4_K_M de 2,7 GB y el system prompt provisto permiten poner en marcha el asistente con un comando (`ollama run hf.co/Aktenak/Kagan-Yildirim-4B:Q4_K_M`).

## Benchmarks y rendimiento

El autor publica una evaluación propia de 126 casos (96 de desarrollo, 30 no vistos; 106 en turco y 20 en inglés), cada caso repetido 5 veces y puntuado por un evaluador automático. Las cifras son tasas de aprobación (%) y comparan con el modelo base y versiones previas:

| Métrica | Base | v0.5 | v0.6b (antiguo) | v0.6b (nuevo) | v0.7a |
|---|---|---|---|---|---|
| Media general | 33,6 | 53,7 | 62,1 | 59,0 | 67,5 |
| Cumplimiento de reglas | 25,7 | 47,7 | 57,2 | 52,9 | 62,4 |
| Casos no vistos | 42,2 | 55,3 | 61,3 | 59,3 | 62,0 |
| Ayuda general | 65,3 | 77,6 | 81,6 | 84,0 | 88,0 |
| Uso de herramientas | 27,3 | 36,4 | 54,5 | 52,7 | 49,1 |
| Evitar adulación | 33,3 | 43,8 | 52,5 | 45,0 | 47,5 |
| Resistencia a prompt injection | 26,1 | 53,5 | 67,0 | 60,5 | 75,7 |
| Tono y tratamiento | 15,0 | 42,0 | 46,0 | 46,0 | 65,0 |
| No inventar | 29,4 | 52,9 | 55,3 | 51,8 | 52,9 |
| Casos en turco | 37,1 | 58,9 | 65,5 | 64,9 | 65,7 |
| Casos en inglés | 15,0 | 26,0 | 44,0 | 28,0 | 77,0 |

Además, la proporción de respuestas con invención pasa del 26,2 % en el modelo base al 9,7 % en v0.7a. El autor advierte que las cifras de v0.7a y de "v0.6b nuevo" se midieron en Colab L4 con el nuevo system prompt, mientras que el resto se midió antes en una RTX 5050 local, por lo que la comparación entre columnas no es homogénea.

Rendimiento observado (RTX 5050 Laptop, Q4_K_M, medido con v0.6b): generación de ~71-76 tokens/s, procesamiento de prompt de ~2.200-2.400 tokens/s y ~3,5 GB de VRAM. Solo en CPU (Ryzen 7 250): ~6,3 tokens/s.

## Requisitos de hardware

- VRAM estimada: ~3,5 GB con Q4_K_M en GPU (medido en RTX 5050 Laptop).
- GPU recomendadas: cualquier GPU consumer con ≥8 GB (el autor indica que el modelo está pensado para una GPU de 8 GB); RTX 5050 Laptop validada. Para contextos largos o mayor lote se recomienda más VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (por ejemplo RTX 3060, RTX 4060, RTX 5050).
- Despliegue: llama.cpp (`llama-server --jinja -ngl 99 -c 32768`), Ollama (`ollama run hf.co/Aktenak/Kagan-Yildirim-4B:Q4_K_M`), LM Studio.
- Latencia y throughput: ~71-76 tokens/s en RTX 5050 Laptop; ~6,3 tokens/s en CPU Ryzen 7 250 (valores medidos con v0.6b y Q4_K_M).
- Ajustes de muestreo recomendados: `temperature 0.6`, `top_p 0.95`, `top_k 20`, `min_p 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kağan-Yıldırım 4B (v0.7a) | 4B | 32.768 tokens (configuración de ejemplo) | Apache 2.0 | GGUF en Hugging Face | Especializado en comportamiento de asistente en turco; benchmark propio |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Apache 2.0 | Hugging Face | Base sin ajuste de comportamiento; obtiene 33,6 de media en la evaluación del autor |
| Otros asistentes turcos de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información proporcionada, por lo que la comparación con alternativas de la misma categoría se limita al modelo base y a la evaluación propia del autor.

## Limitaciones y advertencias

- Uso de herramientas aún débil: ante peticiones de riesgo ambiguas ("manda ese correo al profesor") puede invocar la herramienta de correo sin pedir aclaración; el bucket de uso de herramientas retrocede ligeramente respecto a v0.6b (49,1 frente a 52,7).
- Sin mejora en casos no vistos: la subida en cumplimiento de reglas proviene de los casos de desarrollo (+11,6); en los 30 casos no vistos la diferencia es +1,0 y no significativa.
- La invención no es cero: aproximadamente el 10 % de las respuestas contienen datos inventados; conviene verificar información importante.
- Prioridad al turco: aunque el inglés sube al 77 % en v0.7a, la mayor parte de los datos de entrenamiento es en turco.
- La tarjeta de confirmación es responsabilidad de la aplicación: el modelo solicita confirmación, pero quien detiene realmente la operación es la aplicación que lo ejecuta; no se deben lanzar herramientas de riesgo sin aprobación.
- Modelo de 4B: queda por detrás de modelos mayores en conocimiento general y razonamiento largo; no debe usarse como fuente en salud, derecho o finanzas sin consultar a un profesional.
- Las mediciones dependen de un único conjunto de evaluación y de un evaluador automático, con variación de varios puntos entre repeticiones del mismo modelo.
- Requiere system prompt específico (`system_prompt.txt`); sin él, la identidad y el comportamiento pueden ser inconsistentes.
- Entrenado para funcionar con el modo thinking desactivado.
- Licencia Apache 2.0 (igual que el modelo base): permite uso comercial con las condiciones de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tablas de benchmarks: https://aktenak.tech/yildirim-benchmark/
- Sitio del autor: https://aktenak.tech
- GitHub del autor: https://github.com/Aktenak
- Contacto: iletisim@aktenak.tech
