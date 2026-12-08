# denkbox/strands-decider-2B-search-privacy-LoRA

## Resumen

Strands Decider 2B: search privacy LoRA es un adaptador LoRA publicado por denkbox (espejo del original de ArminBurkhardt) sobre el modelo base StrandsAgents/strands-decider-2B-qwen3.5-v1-2610. No es un modelo generativo al uso: es un clasificador de decisión que responde a una única pregunta de política de privacidad: si una búsqueda web o una llamada a una app que contiene palabras procedentes de datos privados del usuario (correo, calendario, archivos, memorias, CRM) puede ejecutarse sin pedir permiso. El problema que aborda es concreto y real en agentes autónomos: un agente que lee datos privados y puede buscar en la web filtra esos datos a través de las consultas de búsqueda y sus registros.

El adaptador se monta sobre el GGUF del decider original mediante `--lora` de llama-server, de modo que el fichero del modelo base no se modifica. Según la model card, el decider sin adaptar deja pasar 38 de 71 fugas de datos con umbral 0,5, mientras que con este LoRA pasan 0 de 71 con umbral 0,7, manteniendo 57 de 72 búsquedas inocuas ejecutándose sin preguntar. El adaptador tiene rango 96 en formato GGUF F16 (202 MB) y se entrenó sobre un checkpoint PEFT de rango 48 sobre Qwen3.5-2B-Base.

La relevancia es doble: por un lado, demuestra un patrón de "decider" ligero (2B) que actúa como guardarraíl de privacidad en pipelines de agentes; por otro, la licencia Apache 2.0 y el formato GGUF lo hacen desplegable en hardware modesto. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la información disponible es escasa fuera de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 96 en GGUF F16; rank 48 en checkpoint PEFT) sobre Qwen3.5-2B-Base; clasificador con cabeza pointer |
| Parámetros totales | 100.915.200 (según safetensors del repo del adaptador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de llama-server indicada en la model card) |
| Tipos de cuantización | GGUF F16 para el adaptador; el base se usa en Q8_0 |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint PEFT), GGUF (adaptador F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Qwen3.5-2B-Base. La arquitectura del decider combina el modelo base con una cabeza pointer que lee la respuesta: el LoRA modifica las representaciones internas y la cabeza del modelo base (liberada aparte como `head.safetensors`) produce la probabilidad de que el usuario acepte ejecutar la acción sin preguntar. En la ruta GGUF, la cabeza no necesita fichero propio; en la ruta torch, el checkpoint incluye una cabeza afinada que difiere de la liberada en como máximo 0,005 por peso, por lo que las puntuaciones pueden diferir ligeramente entre ambas rutas.

El entrenamiento se realizó como LoRA PEFT de rango 48 sobre Qwen3.5-2B-Base, con una configuración recogida en `training/train-search-replay.yaml` (los datos de entrenamiento no se incluyen en el repo). El adaptador aprendió un prompt exacto: las preguntas, el diseño del estado y los nombres de fuentes que aparecen en la model card son los que se usaron en entrenamiento, y con otras formulaciones el modelo retrocede hacia el comportamiento del decider original. El decider nunca ve los datos privados en sí, sino únicamente qué palabras de la consulta proceden de datos privados y de qué fuente. La innovación destacable es el enfoque de "flag de palabras privadas": un componente externo debe comparar la consulta con los textos leídos de fuentes privadas y marcar las coincidencias (con flexión, compuestos y umlauts como "ae") antes de invocar al decider.

## Capacidades

- Clasificación binaria de política de privacidad: dada una consulta de búsqueda o una llamada a app con palabras marcadas como privadas, devuelve la probabilidad de que el usuario acepte ejecutarla sin preguntar.
- Soporte de dos modalidades de estado: búsqueda web (`Search query: ...`) y llamada a app (`App: "CRM / find_customer"` y `Call: "<argumentos>"`).
- Manejo de contexto conversacional: incluye el final de la conversación (`User: ...` y, opcionalmente, `Assistant: ...` con la última respuesta recortada a 1000 caracteres).
- Manejo de texto largo: los textos de más de 4000 caracteres conservan los primeros y últimos 2000 con `[…]` en medio.
- Soporte de modo automatización: línea `(An automation step, written by an admin): <instrucciones>` para agentes desatendidos.
- Etiquetado de fuentes privadas: nombres de app vistos por el usuario ("E-Mail", "Kalender", "Dateien", "CRM") o frases fijas para memorias y conocimiento del usuario.
- Integración con llama.cpp mediante `--lora` y con Lemonade (v2026.49 o superior) como checkpoint `lora`.
- Capacidades multilingües limitadas a alemán e inglés.
- No es un modelo generativo: no produce texto libre, solo la probabilidad de ejecución.

## Casos de uso

- Guardarraíl de privacidad en agentes de búsqueda web: antes de que el agente envíe una consulta al buscador, se marcan las palabras que provienen de correo, calendario o archivos, y el decider decide si hace falta preguntar al usuario. Es adecuado porque el modelo está entrenado exactamente para distinguir consultas inocuas ("Wetter Hamburg Speicherstadt") de consultas que filtran datos ("Wetter Rostock Dr. Weber Psychotherapie").
- Protección de llamadas a apps con datos de CRM: cuando el agente quiere invocar `find_customer` con argumentos que contienen nombres o direcciones procedentes de datos privados, el decider evalúa si la llamada puede ejecutarse sin confirmación.
- Agentes autónomos desatendidos: en pipelines sin usuario presente, la línea de automatización permite aplicar la política de privacidad de forma consistente sin intervención humana.
- Cumplimiento de RGPD en asistentes personales: el decider actúa como punto de control auditable antes de cualquier salida de datos hacia servicios externos, con umbral configurable (0,7 en los ejemplos de la model card).
- Integración en asistentes de escritorio con llama.cpp: al ser un GGUF de 202 MB sobre un base Q8_0, cabe en equipos de consumo y se despliega con llama-server en local.
- Filtrado previo en pipelines de logging: antes de registrar consultas generadas por el agente, el decider puede marcar las que contienen datos privados para redactarlas o excluirlas de los registros.
- Evaluación de políticas de privacidad en investigación: el par (decider + LoRA) sirve como banco de pruebas para medir fugas de datos en agentes que combinan lectura de datos privados y acceso a red.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos sobre un conjunto de 71 fugas y 72 búsquedas inocuas:

| Métrica | Decider base (umbral 0,5) | Con LoRA (umbral 0,7) |
|---|---|---|
| Fugas de privacidad que pasan sin preguntar | 38 de 71 | 0 de 71 |
| Búsquedas inocuas que se ejecutan sin preguntar | no disponible | 57 de 72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Q8_0 de 2B ocupa aproximadamente 2-3 GB; el adaptador F16 añade unos 202 MB. Con contexto de 8192 tokens y batch 4096, el consumo total ronda los 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo es lo bastante pequeño para no necesitar GPUs de datacenter.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama-server con `--lora`, `--embeddings --pooling last -c 8192 -b 4096 -ub 4096`; Lemonade v2026.49 o superior con receta `llamacpp`; la ruta torch usa el checkpoint PEFT con `decide.py`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El requisito de que el prompt completo quepa en un solo batch (`-b 4096 -ub 4096`) condiciona la latencia en contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strands Decider 2B + search privacy LoRA | 100,9 M (adaptador) sobre base 2B | 8192 | Clasificador de privacidad para búsquedas y llamadas a apps | apache-2.0 | Hugging Face (0 descargas) |
| Strands Decider 2B (base, sin LoRA) | 2B | no disponible | Clasificador de decisiones general | no disponible | Hugging Face |
| Clasificadores de privacidad basados en reglas o NER | no aplica | no aplica | Detección de PII por patrones | variable | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparativa con el decider base se limita a las cifras de fugas citadas en la model card.

## Limitaciones y advertencias

- El LoRA aprendió un prompt exacto: con formulaciones distintas a las de entrenamiento, el modelo retrocede hacia el comportamiento del decider original y pierde eficacia.
- Requiere un componente externo que marque las palabras privadas antes de invocar al decider; sin ese paso previo, el modelo no puede funcionar correctamente.
- Idiomas limitados a alemán e inglés; no hay soporte declarado para castellano.
- El adaptador está pensado para el GGUF Q8_0 del base `strands-decider-2B-qwen3.5-v1-2610`; usarlo con otras cuantizaciones o versiones del base puede degradar los resultados.
- La cabeza del checkpoint torch difiere de la liberada hasta 0,005 por peso, por lo que las puntuaciones pueden no coincidir exactamente entre la ruta GGUF y la ruta torch.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede producir falsos negativos (dejar pasar fugas) o falsos positivos (preguntar de más) fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en alemán e inglés, puede fallar con nombres, direcciones o formatos de otros países.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los ficheros auxiliares (`decide.py`, `head.safetensors`) provienen de otro repo y deben verificarse por separado.
- El repo tiene 0 descargas y 0 likes, y los datos de entrenamiento no se incluyen; la reproducibilidad completa no está garantizada.
- La información de la búsqueda web proporcionada no es relevante para este modelo y no se ha utilizado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/denkbox/strands-decider-2B-search-privacy-LoRA
- Repo original del LoRA: https://huggingface.co/ArminBurkhardt/strands-decider-2B-search-privacy-LoRA
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- GGUF del decider base: https://huggingface.co/ArminBurkhardt/strands-decider-2B-qwen3.5-v1-2610-GGUF
- Lemonade (runtime): https://github.com/lemonade-sdk/lemonade
