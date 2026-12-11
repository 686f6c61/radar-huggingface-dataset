# BH-Language-AI/README

## Resumen

BH-Language-AI/README es el repositorio índice de la organización BH-Language-AI, no un modelo con pesos propios. La model card funciona como mapa de una familia de modelos centrados en bosnio (código ISO `bs`), con variantes entrenadas desde cero y variantes ajustadas sobre bases abiertas, principalmente Qwen3.5. El repositorio existe para resolver un problema de trazabilidad: fija un repositorio canónico por modelo, documenta alias duplicados con pesos idénticos y publica de forma explícita qué cifras han sido retiradas o corregidas.

La familia cubre varios tamaños y tareas: modelos de lenguaje desde cero de 375M y 1.2B parámetros con tokenizador propio (bs-65k), agentes de 2B, 4B y 9B con soporte de tool calling, modelos de decisión con salida JSON, modelos de visión para GUI grounding de 8B y 27B, traducción bosnio-inglés de 9B y un modelo LUMI de 9B. La licencia declarada es Apache 2.0 y el idioma principal es el bosnio, con soporte parcial de inglés en algunas variantes.

La relevancia de esta ficha es metodológica tanto como técnica: la organización publica benchmarks con archivos por ítem, un split sellado con compromiso SHA-256 y una sección de "where our published numbers stand" que retira afirmaciones no reproducibles. Es un caso poco habitual de documentación que prioriza la reproducibilidad sobre el marketing, con cifras concretas como 62,06 en BosnianBench v3 para el modelo de 1.2B y 48,32 para el de 375M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los modelos desde cero usan transformer decoder-only; las variantes de agente y decisión parten de Qwen3.5, arquitectura no detallada en la card) |
| Parametros totales | Familia con variantes de 375M, 1.2B, 2B, 4B, 8B, 9B y 27B |
| Parametros activos | No disponible (no se declara ningún modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible para `bs-sft-1.2b-v5` y `bh-decision-2-9b-merged`; el bundle `9q` del agente 9B es un único archivo Q8 |
| Idiomas soportados | Bosnio (`bs`); algunas variantes añaden inglés (traducción bs↔en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelos y adaptadores LoRA); GGUF para variantes cuantizadas |

## Arquitectura y entrenamiento

Los modelos "from scratch" de 375M y 1.2B se entrenaron con tokenizador propio (bs-65k) sobre 20.000 millones de tokens en fase de preentrenamiento, seguidos de SFT. La variante `bs-sft-1.2b-v8` aplica tres pasadas adicionales sobre la misma base, lo que mejora lectura en opción múltiple (85,64 % frente a 39,53 % en v5) a costa de degradar diacríticos (71,00 → 59,14), un compromiso publicado explícitamente por el autor. Los modelos de agente (`bh-agentmujo-1-*`) parten de Qwen3.5 y aplican un SFT denso en dialecto con formato de tool calls; los de decisión (`bh-decision-2-*`) son adaptadores LoRA fusionados en Qwen3.5-9B para emitir decisiones JSON y cargar sin PEFT.

La innovación documental es tan relevante como la técnica: cada cifra publicada tiene archivo de evaluación por ítem o comando reproducible. La card retira la cifra antigua "50,52" del 1.2B por no ser reproducible desde los pesos liberados (coincidencia de ítems del 67,3 %) y la sustituye por 60,39 con transformers a 128 tokens, luego 62,06 en v5. También corrige la métrica `ijekavica 56,5`, que era un artefacto de truncación, y aclara que el `0.979 task_success` del agente 9B corresponde a la métrica de bucle, no a single-shot. El benchmark BosnianBench v3.1 incluye 2.704 ítems en seis categorías (tool_call, classification, ijekavica, reading, topic, diacritics) más una versión de lectura v3.1 con 600 cloze y 592 de opción múltiple, y un split sellado de 250 ítems con compromiso SHA-256.

## Capacidades

- Generación de texto en bosnio, con variantes que añaden inglés.
- Razonamiento y lectura comprensiva en bosnio: el modelo de 1.2B alcanza 85,64 % en opción múltiple de lectura (v8).
- Tool calling / function calling en los modelos de agente (`bh-agentmujo-1-*`), con salida JSON y métricas separadas de gate y argumentos.
- Toma de decisiones estructurada en JSON con `bh-decision-2-9b-merged`, orientado a disciplina de formato más que a precisión adicional.
- Visión para GUI grounding (computer use) en `bh-vision-2-27b-cua` y `bh-vision-2-8b-cura`.
- Traducción bosnio-inglés en `bh-translate-1-9b`.
- Manejo de diacríticos bosnios como capacidad evaluada de forma específica.
- Los modelos de agente proponen llamadas a herramientas; no ejecutan acciones por sí mismos (la ejecución queda en el llamador, típicamente mediante un motor de políticas con allow / confirmation_required / deny).

## Casos de uso

- Atención al cliente en bosnio: los modelos de 1.2B y 375M pueden desplegarse en local para respuestas multi-turno en bosnio con un coste de hardware mínimo; el GGUF de 745 MB del 1.2B cabe en un portátil.
- Agentes de automatización con herramientas: `bh-agentmujo-1-9b` propone tool calls en JSON con métricas de gate de 0,70 y argumentos de 0,846 sobre 48 casos, adecuado para integrarse en un motor de políticas que valide y ejecute cada llamada.
- Enrutado y clasificación de texto bosnio: BosnianBench incluye categorías de classification y topic, por lo que el modelo de 1.2B sirve para etiquetado y triaje de documentos en pipelines de datos.
- Normalización de diacríticos: la categoría `diacritics` del benchmark permite usar el modelo para restaurar o verificar diacríticos en corpus bosnios, con la advertencia del compromiso v5/v8.
- Traducción bosnio-inglés en producción: `bh-translate-1-9b` cubre traducción bidireccional para localización de documentación o soporte multilingüe.
- Automatización de interfaz gráfica: los modelos de visión CUA de 8B y 27B realizan GUI grounding para agentes que operan aplicaciones de escritorio o web.
- Decisiones estructuradas en pipelines: `bh-decision-2-9b-merged` emite JSON cargable sin PEFT, útil para sistemas que necesitan decisiones parseables con formato disciplinado.
- Investigación lingüística del bosnio: la familia desde cero con tokenizador propio (bs-65k) y 20.000 millones de tokens permite estudiar el efecto del preentrenamiento específico de idioma frente a modelos multilingües.

## Benchmarks y rendimiento

| Modelo / metrica | Resultado | Notas |
|---|---|---|
| `bs-sft-1.2b-v5` en BosnianBench v3 | 62,06 | Cifra corregida; la antigua "50,52" fue retirada por no reproducible |
| `bs-sft-1.2b-v5` en `ijekavica` | 91,50 | Con presupuesto completo; el 56,5 previo era artefacto de truncación |
| `bs-sft-1.2b-v8` en lectura (opción múltiple) | 85,64 % | v5: 39,53 % |
| `bs-sft-1.2b-v8` en `diacritics` | 59,14 | v5: 71,00 (compromiso publicado) |
| `bs-sft-375m-v4` en BosnianBench v3 | 48,32 | Mismo tokenizador |
| `bh-agentmujo-1-9b` (gold06) en AgentMujo-Bench v0.5 | gate 0,70 / args 0,846; loop 0,833 / 0,979 | 48 casos, ±2,08 pp; el 0,979 es métrica de bucle, no single-shot |
| `bh-decision-2-9b-merged` en held-out | 18/19 | Paridad con la base (también 18/19); el adaptador aporta formato |
| Lectura cloze (abierta) | No usable | Incluso DeepSeek obtiene 0,00 % EM; por debajo de la línea base de frecuencia del 8,83 % |

## Requisitos de hardware

- `bs-sft-1.2b-v5` en GGUF: 745 MB, ejecutable en portátil con `ollama run hf.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF`; cabe en CPU y en cualquier GPU consumer con 2 GB o más de VRAM.
- `bs-sft-375m-v4`: por debajo de 1 GB en cuantización de 4 bits; apto para dispositivos de borde.
- `bh-agentmujo-1-9b` en Q8: 9,5 GB; requiere al menos 10-12 GB de VRAM para inferencia cómoda (RTX 3090, RTX 4090, A10) o ejecución en CPU con `llama-cli`.
- `bh-decision-2-9b-merged`: mismo orden que el agente 9B; la versión fusionada carga sin PEFT, lo que simplifica el despliegue.
- Modelos de visión 27B: no disponible el detalle de VRAM; por tamaño, requiere GPUs de 40-80 GB (A100, H100) en precisión completa.
- Opciones de despliegue documentadas: Ollama y llama.cpp para GGUF; transformers para los safetensors; vLLM, TGI u otros servidores no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bs-sft-1.2b-v5` (BH-Language-AI) | 1,2B | No disponible | 62,06 en BosnianBench v3 | Apache 2.0 | Hugging Face, GGUF |
| `bs-sft-375m-v4` (BH-Language-AI) | 375M | No disponible | 48,32 en BosnianBench v3 | Apache 2.0 | Hugging Face |
| `bh-agentmujo-1-9b` (BH-Language-AI) | 9B | No disponible | gate 0,70 / args 0,846 en 48 casos | Apache 2.0 | Hugging Face, GGUF Q8 |
| Qwen3.5-9B (base de los agentes) | 9B | No disponible | Base de referencia; el adaptador aporta formato | No disponible en la información | Hugging Face |

No se dispone de comparaciones con modelos bosnios de otros desarrolladores en la información proporcionada; el benchmark propio no incluye líneas base externas salvo la mención a DeepSeek en la tarea cloze.

## Limitaciones y advertencias

- El repositorio es un índice, no un modelo: no contiene pesos y no debe usarse como destino de descarga.
- El benchmark de agente consta de 48 casos (±2,08 pp); el autor lo califica de puerta de desarrollo, no de validación externa, y retiró la etiqueta "PRODUCTION".
- La tarea de lectura cloze abierta es inutilizable: los modelos quedan por debajo de la línea base de frecuencia del 8,83 %; solo la versión de opción múltiple es puntuable.
- Existe un compromiso explícito entre lectura y diacríticos en el 1.2B: v8 mejora lectura pero pierde 11,86 puntos en diacríticos respecto a v5.
- Los adaptadores `bh-decision-1-*` y `bh-decision-2-*` son byte-idénticos (sha256 `967477de…`); "v2" es un renombrado, no un nuevo entrenamiento.
- Varios repositorios son alias duplicados con pesos idénticos; usarlos distorsiona métricas de descargas y puede llevar a versiones no actualizadas.
- El soporte de idiomas se limita al bosnio (y bosnio-inglés en traducción); no se declara cobertura multilingüe general.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Los modelos de agente no ejecutan acciones; cualquier despliegue en producción debe añadir validación y un motor de políticas (allow / confirmation_required / deny).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de las bases subyacentes (Qwen3.5) para las variantes ajustadas, dato no incluido en la card.

## Enlaces

- Repositorio índice: https://huggingface.co/BH-Language-AI/README
- Modelo 1.2B v5: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- GGUF del 1.2B v5: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5-GGUF
- Modelo 1.2B v8: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v8
- Modelo 375M v4: https://huggingface.co/BH-Language-AI/bs-sft-375m-v4
- Agente 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Agente 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Agente 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Decisión 9B fusionado: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- GGUF de decisión 9B: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged-GGUF
- Visión 27B CUA: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Visión 8B CUA: https://huggingface.co/BH-Language-AI/bh-vision-2-8b-cura
- Traducción 9B: https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- LUMI 9B: https://huggingface.co/BH-Language-AI/gama-lumi-9b
- Dataset BosnianBench: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Dataset AgentMujo-Bench v0.5: https://huggingface.co/datasets/BH-Language-AI/agentmujo-bench-v05
