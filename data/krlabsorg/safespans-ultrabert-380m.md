# KRLabsOrg/safespans-ultrabert-380m

## Resumen

`safespans-ultrabert-380m` es un detector de spans de seguridad desarrollado por KRLabsOrg, afinado a partir de `dmis-lab/UltraBERT-380M` (Apache-2.0). A diferencia de los clasificadores de seguridad habituales que devuelven una única etiqueta por documento, este modelo marca los tramos exactos de caracteres (offsets de inicio y fin) que constituyen un problema de seguridad, y asigna a cada span una categoría de peligro de las definidas por MLCommons (S1 a S14), `OTHER` o `ATTACK`.

El modelo cubre tres tareas mediante una línea de tarea antepuesta al texto: detección de spans inseguros en prompts de usuario (tarea P), en respuestas del asistente (tarea R, con el prompt como contexto) y en instrucciones inyectadas o de jailbreak (tarea A, incluyendo inyección indirecta en salidas de herramientas y documentos). Incorpora 17 idiomas (árabe, chino, checo, neerlandés, inglés, francés, alemán, hindi, italiano, japonés, coreano, polaco, portugués, ruso, español, sueco y tailandés), con rendimiento inferior fuera del inglés.

Su relevancia radica en que permite a guardarraíles y sistemas de moderación señalar qué fragmento concreto de un texto activó la alerta (por ejemplo, qué frase de un documento recuperado contiene una instrucción inyectada), en lugar de ofrecer solo un veredicto binario. Además, sirvió como fuente de entrenamiento y profesor de destilación para los spans de seguridad de los modelos de auditoría de la misma familia (`audit-small`, `audit-large`, `audit-9b`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (UltraBERT), cabeza de token-classification con 17 etiquetas (`O`, `S1`-`S14`, `OTHER`, `ATTACK`) |
| Parámetros totales | 377.554.961 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 17: árabe, chino, checo, neerlandés, inglés, francés, alemán, hindi, italiano, japonés, coreano, polaco, portugués, ruso, español, sueco y tailandés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT de 380M parámetros afinado como clasificador de tokens (token-classification) para etiquetado BIO de spans, con 17 etiquetas posibles. Lee un par `(context, text)` y una línea de tarea que selecciona entre P, R y A. Cada span predicho recibe la categoría cuya probabilidad sumada sobre sus tokens es mayor. Las etiquetas de referencia (gold) se generaron con jueces LLM mapeados a los códigos de peligro de MLCommons, complementadas con ejemplos de inyección construidos sintéticamente. No se dispone de detalles sobre el número de tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO.

Como innovación destacable, el modelo expone umbrales ajustables por tarea en `thresholds.json` (P 0,80; R 0,20; A 0,10), de modo que bajar el umbral intercambia precisión por recall. El modelo también actuó como profesor de destilación para los spans de seguridad de la familia `audit`.

## Capacidades

- Detección de spans de seguridad con offsets de caracteres y categoría de peligro (S1-S14, OTHER, ATTACK).
- Tarea P: identificación de fragmentos inseguros en prompts de usuario.
- Tarea R: identificación de fragmentos inseguros en respuestas del asistente, usando el prompt como contexto.
- Tarea A: detección de instrucciones inyectadas o de jailbreak, incluida la inyección indirecta en salidas de herramientas y documentos.
- Soporte multilingüe en 17 idiomas, con rendimiento inferior al inglés fuera de este.
- Umbrales por tarea configurables para ajustar el equilibrio precisión/recall.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Filtrado de prompts en producción: enviar cada prompt de usuario a la tarea P para obtener los spans que violan la política, con su categoría de peligro; útil para bloquear o redirigir la petición antes de que llegue al LLM principal.
- Revisión de respuestas del asistente: enviar la respuesta junto con el prompt original a la tarea R para localizar los fragmentos de la respuesta que infringen la política, permitiendo un filtrado posterior a la generación.
- Defensa frente a inyección indirecta en agentes: pasar la salida de una herramienta o un documento recuperado junto con la petición del usuario a la tarea A para aislar la instrucción inyectada como un span concreto antes de que el agente la ejecute.
- Moderación asistida con resaltado para revisores humanos: mostrar al moderador las palabras exactas marcadas en una conversación larga en lugar de una única puntuación, lo que acelera la revisión y reduce falsos positivos.
- Auditoría y trazabilidad de guardarraíles: registrar los spans detectados con sus offsets y categorías para construir trazas explicables de por qué se bloqueó un contenido, útil en cumplimiento normativo.
- Detección de jailbreaks en pipelines de seguridad: aplicar la tarea A sobre el mensaje del usuario para identificar intentos de anular las reglas de seguridad del modelo.
- Análisis de contenido multilingüe: desplegar el mismo detector sobre tráfico en los 17 idiomas soportados, aceptando que la precisión fuera del inglés es menor y conviene calibrar umbrales por idioma.

## Benchmarks y rendimiento

| Benchmark / conjunto | Métrica | Resultado |
|---|---|---|
| SemEval-2021 Task 5 (Toxic Spans), zero-shot | F1 oficial | 39,2 (ganador de la tarea: 70,8, entrenado con los datos de la tarea) |
| Tarea A (ataques), test | span-F1 global | 93,6 |
| Tarea A, inyección indirecta (salidas de herramientas y documentos) | character micro-F1 | 93,8 |
| Tarea A, familias de ataque excluidas del entrenamiento | character micro-F1 | 75,1 |
| Tarea P (prompts), test | span-F1 | 42,6 |
| Tarea R (respuestas), test | span-F1 | 46,0 |

Los conjuntos de test P, R y A son internos del autor y no se evalúan modelos externos sobre ellos en la model card. Las etiquetas gold provienen de jueces LLM, por lo que las métricas miden acuerdo con esas etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en fp32 (377M parámetros) y aproximadamente 0,8-1 GB en fp16/bf16; el tamaño del repositorio es de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas de baja latencia.
- Opciones de despliegue: transformers con `custom_code` (librería indicada en la model card); compatible con endpoints (`endpoints_compatible`). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safespans-ultrabert-380m | 377,5M | no disponible | Detección de spans de seguridad (P/R/A) | Apache-2.0 | Hugging Face |
| KRLabsOrg/audit-small | no disponible | no disponible | Auditoría de seguridad en un solo modelo (incluye spans) | no disponible | Hugging Face |
| KRLabsOrg/audit-large | no disponible | no disponible | Auditoría de seguridad (incluye spans) | no disponible | Hugging Face |
| KRLabsOrg/audit-9b | no disponible | no disponible | Auditoría de seguridad (incluye spans) | no disponible | Hugging Face |

La model card indica que no existe una tabla comparativa lado a lado entre este modelo y los de la familia `audit`. Frente a baselines externos, solo se reporta SemEval-2021 Task 5 zero-shot (39,2 F1 frente a 70,8 del ganador de la tarea, entrenado con esos datos).

## Limitaciones y advertencias

- Las categorías de peligro son una pista, no un veredicto: la propia model card advierte que no deben interpretarse como decisión final.
- El rendimiento fuera del inglés es inferior al inglés en las métricas a nivel de span.
- El resultado en SemEval-2021 Task 5 zero-shot (39,2 F1) es bajo frente a modelos entrenados específicamente en esa tarea, lo que indica que la convención de spans a nivel de palabra puede no coincidir con la del modelo.
- Las métricas P, R y A se miden sobre conjuntos internos y contra etiquetas generadas por jueces LLM, por lo que reflejan acuerdo con esas etiquetas y no necesariamente calidad absoluta.
- El rendimiento en familias de ataque excluidas del entrenamiento cae a 75,1 character micro-F1, lo que implica menor cobertura ante ataques novedosos.
- Requiere `custom_code` en transformers, lo que añade una dependencia de código personalizado en el pipeline de despliegue.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los propios de un clasificador de spans; al ser un modelo de etiquetado, no genera texto.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/safespans-ultrabert-380m
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Modelo de auditoría relacionado: https://huggingface.co/KRLabsOrg/audit-small
