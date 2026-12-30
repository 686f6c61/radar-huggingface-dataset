# leviamoni/bu-gemma4-31b-grpo

## Resumen

`bu-gemma4-31b-grpo` es una adaptación especializada en búlgaro del modelo `google/gemma-4-31B-it`, desarrollada por Levia Moni (autor `leviamoni`). El modelo parte del checkpoint instruction-tuned de 31 mil millones de parámetros de Google y aplica un ajuste en dos fases: primero un SFT con QLoRA de rango bajo (r=32, α=32, 1,45 % de parámetros entrenables) sobre un corpus búlgaro descontaminado por 13-gramas, y después un entrenamiento con GRPO de recompensa verificable en 16 pasos calibrados.

El problema que resuelve es concreto: el modelo base presenta defectos en búlgaro (gramática débil, verbosidad y filtraciones de caracteres rusos). El ajuste de rango bajo corrige esos defectos sin provocar el olvido de conocimiento que se observa en baselines de pretraining continuado a parámetros completos. En la evaluación comparativa con 12 benchmarks congelados (2.174 ítems, precisión 4-bit NF4 idéntica), alcanza un promedio macro del 77,35 % frente al 61,12 % de `INSAIT-Institute/BgGPT-4-G4-31B` y el 57,38 % del Gemma-4-31B base.

Es relevante porque se publica en Apache-2.0, se distribuye en GGUF listo para Ollama y llama.cpp, e incluye el adaptador LoRA fusionado y el cuaderno de laboratorio completo, lo que lo hace útil para transparencia cívica, análisis de contratación pública búlgara y NLP búlgaro en general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), derivado de `google/gemma-4-31B-it` |
| Parametros totales | ~31B (modelo base `gemma-4-31B-it`); recuento no verificado por el autor |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (~18,3 GB), IQ4_XS (~16,4 GB); safetensors (cuantizable a NF4/AWQ/GPTQ según herramientas estándar) |
| Idiomas soportados | Búlgaro (bg) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, GGUF, adaptador LoRA fusionado (`lora_adapter/`, r=32, α=32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de `google/gemma-4-31B-it` y no la modifica: el trabajo es de ajuste fino. La fase 1 es un QLoRA SFT con r=32 y α=32, con 1,45 % de parámetros entrenables y enmascarado de pérdida solo sobre turnos del asistente, sobre 17.391 filas en búlgaro descontaminadas mediante n-gramas de 13. La pérdida de validación decreció de forma monótona de 0,4263 a 0,3565 en 1.005 pasos empaquetados, con un tiempo de 3 h 04 min en una única A100 de 40 GB.

La fase 2 aplica GRPO (Group Relative Policy Optimization) con recompensas verificables durante 16 pasos calibrados, combinando `bg_gsm8k`, `bg_ifeval` y verificación de licitaciones anclada al sistema `monibu`. La innovación técnica destacable es precisamente este esquema de recompensa verificable sobre tareas de contratación pública: lleva `bg_tender_rag` del 0 % (base y BgGPT-4) al 100 %, y `bg_law_rag` (F1) del 39,78 % (base) al 98,85 %. El autor documenta que el ajuste de rango bajo evita la pérdida de conocimiento de entre 5,6 y 7,6 puntos porcentuales observada en baselines con pretraining continuado de parámetros completos.

## Capacidades

- Generación de texto conversacional en búlgaro e inglés (pipeline `text-generation`, `conversational`).
- Razonamiento general en búlgaro: `bg_mmlu` 74,80 %, `bg_arc_challenge` 87,50 %, `bg_winogrande` 73,00 %.
- Matemáticas: `bg_gsm8k` 90,00 %.
- Seguimiento de instrucciones: `bg_ifeval` 66,25 %.
- Gramática búlgara: `bg_grammar` 77,50 % frente al 37,50 % del base.
- Conocimiento histórico y cultural búlgaro: `bg_history_qa` 60,47 %.
- Recuperación en contratación pública (`bg_tender_rag`, 100 %) y legal (`bg_law_rag`, F1 98,85 %).
- Abstención en licitaciones: 100 % en `bg_tender_abstention` (el modelo se abstiene correctamente ante información insuficiente).
- Pureza ortográfica en cirílico búlgaro: 0 caracteres exclusivamente rusos (ы/э/ё) y 0 filtraciones de alfabeto extranjero en 400 generaciones libres; 4 homóglifos latinos dentro de cirílico (frente a 265 caracteres rusos y 701 homóglifos del base).
- No hay evidencia publicada de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Análisis de licitaciones públicas búlgaras: el modelo responde preguntas ancladas en documentación de contratación y alcanza el 100 % en `bg_tender_rag`. Se integraría sobre un pipeline RAG con recuperación previa del pliego.
- Atención al ciudadano en plataformas de transparencia cívica: conversaciones multi-turno en búlgaro con abstención calibrada (100 % en `bg_tender_abstention`) para evitar respuestas inventadas cuando no hay datos en los registros oficiales.
- Asistencia jurídica búlgara: preguntas sobre la ley de contratación pública (ЗОП) con recuperación de artículos, dado el F1 de 98,85 % en `bg_law_rag`; siempre con verificación humana contra el texto oficial.
- Investigación en NLP búlgaro: base para experimentos académicos en búlgaro con licencia Apache-2.0 y pesos GGUF listos para reproducir la evaluación a 4 bits.
- Resolución de problemas matemáticos en búlgaro: el 90 % en `bg_gsm8k` permite usarlo en tutoría o generación de ejercicios escolares en ese idioma.
- Generación de contenido editorial en búlgaro: el seguimiento de instrucciones (`bg_ifeval` 66,25 %) y la pureza ortográfica permiten redactar y revisar textos con instrucciones de formato estrictas.
- Despliegue local soberano: los GGUF de ~16–18 GB permiten inferencia en una GPU de consumo (como se detalla abajo) para organizaciones que necesitan procesar documentación pública sin salida de datos a terceros.
- Traducción y adaptación búlgaro-inglés de documentos técnicos, aprovechando que el sector de evaluación es bilingüe (bg/en) aunque el autor no reporta un benchmark de traducción específico.

## Benchmarks y rendimiento

Evaluación head-to-head a precisión 4-bit NF4 idéntica, 12 benchmarks congelados (n = 2.174 ítems):

| Benchmark | n | Base Gemma-4-31B | BgGPT-4-G4-31B | bu-gemma4 SFT | bu-gemma4 GRPO | Δ vs. BgGPT-4 | McNemar p |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bg_bulmmlu` | 485 | 41,03 % | 35,46 % | 35,46 % | 35,88 % | +0,42 pp | 0,9413 |
| `bg_history_qa` | 339 | 64,31 % | 57,23 % | 60,47 % | 60,47 % | +3,24 pp | 0,2836 |
| `bg_mmlu` | 250 | 71,20 % | 63,60 % | 74,80 % | 74,80 % | +11,20 pp | 0,000394 |
| `bg_arc_challenge` | 200 | 82,50 % | 81,50 % | 86,50 % | 87,50 % | +6,00 pp | 0,02266 |
| `bg_winogrande` | 200 | 66,00 % | 64,00 % | 71,00 % | 73,00 % | +9,00 pp | 0,05354 |
| `bg_hellaswag` | 200 | 68,50 % | 67,50 % | 61,50 % | 64,00 % | -3,50 pp | 0,4426 |
| `bg_grammar` | 80 | 37,50 % | 68,75 % | 77,50 % | 77,50 % | +8,75 pp | 0,21 |
| `bg_ifeval` | 80 | 43,75 % | 65,00 % | 65,00 % | 66,25 % | +1,25 pp | 1,00 |
| `bg_gsm8k` | 100 | 74,00 % | 88,00 % | 89,00 % | 90,00 % | +2,00 pp | 0,7539 |
| `bg_tender_abstention` | 40 | 100,00 % | 100,00 % | 100,00 % | 100,00 % | +0,00 pp | 1,00 |
| `bg_tender_rag` | 50 | 0,00 % | 0,00 % | 100,00 % | 100,00 % | +100,00 pp | 1,78e-15 |
| `bg_law_rag` (F1) | 50 | 39,78 % | 42,42 % | 99,56 % | 98,85 % | +56,43 pp | — |
| **Macro avg (12 benchmarks)** | **2.174** | 57,38 % | 61,12 % | 76,73 % | **77,35 %** | **+16,23 pp** | — |
| **10 benchmarks públicos generales** | **2.074** | 64,88 % | 69,10 % | 72,12 % | **72,94 %** | **+3,84 pp** | — |

Resumen comparativo adicional: victorias 10, empates 1 y derrota 1 frente a BgGPT-4 (11 de 12 victorias o empates). En pureza de escritura búlgara sobre 400 generaciones libres: 0 caracteres rusos exclusivos, 0 filtraciones de alfabeto extranjero y 4 homóglifos latinos, frente a 265 caracteres rusos y 701 homóglifos del modelo base.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 62 GB de pesos para 31B, más caché KV; no cabe en GPU de consumo a precisión completa (cálculo derivado del tamaño de 31B, el autor no lo reporta).
- GGUF 4-bit recomendado (`Q4_K_M`, ~18,3 GB de fichero) y compacto (`IQ4_XS`, ~16,4 GB de fichero): según la herramienta de inferencia, el consumo en VRAM superará el tamaño del fichero por las capas no offloaded y la caché KV; el autor no publica ese desglose exacto.
- Entrenamiento del autor: una sola A100 de 40 GB para el SFT QLoRA (3 h 04 min, 1.005 pasos empaquetados).
- GPU de referencia: A100-40GB validada en entrenamiento. Para inferencia, opciones razonables aparte de A100/H100 son GPU de consumo de 24 GB en modo parcial offload (no confirmado por el autor) o GPU de datacenter de 40 GB o más para carga completa.
- Opciones de despliegue: Ollama (`ollama run hf.co/leviamoni/bu-gemma4-31b-grpo:Q4_K_M`), llama.cpp, `transformers` con safetensors. vLLM y TGI son compatibles a nivel de formato (safetensors) pero no hay evidencia publicada de configuración probada.
- Latencia y throughput: no disponibles.
- No se publican resultados de búsqueda web adicionales; los datos provienen de la model card.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Macro avg (12 benchmarks, NF4) | 10 benchmarks públicos | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| `bu-gemma4-31b-grpo` | Gemma-4-31B-it | ~31B denso | No disponible | 77,35 % | 72,94 % | Apache-2.0 | HF (safetensors + GGUF) |
| `INSAIT-Institute/BgGPT-4-G4-31B` | Gemma-4-31B-it | ~31B denso | No disponible | 61,12 % | 69,10 % | No disponible | HF |
| `google/gemma-4-31B-it` (base) | — | ~31B denso | No disponible | 57,38 % | 64,88 % | Apache-2.0 | HF |

Los tres comparten el mismo backbone, lo que hace la comparativa estrictamente controlada. `bu-gemma4` supera a BgGPT-4 en 10 de 12 benchmarks, empata en 1 y solo pierde en `bg_hellaswag` (-3,50 pp, estadísticamente no significativo, p=0,4426). En los 10 benchmarks públicos generales la ventaja sobre BgGPT-4 se reduce a +3,84 pp, de modo que buena parte del salto del macro promedio viene de las dos pruebas de RAG propietarias de contratación y jurisprudencia.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo demográfico, político o cultural; el corpus de entrenamiento es de temática cívica y legal búlgara.
- Alucinación: el autor advierte explícitamente de verificar frente a registros oficiales (EU TED, АОП/ЦАИС ЕОП) cualquier número de licitación o cita legal extraído. El rendimiento en `bg_law_rag` (98,85 % F1) y `bg_tender_rag` (100 %) es alto en el benchmark, pero no garantiza exactitud fuera de esos dominios ni ante contextos recuperados incorrectamente.
- `bg_bulmmlu` (485 ítems, el mayor) solo alcanza 35,88 %, inferior al 41,03 % del Gemma-4-31B base; el ajuste ha degradado parcialmente esta tarea.
- `bg_hellaswag` cae de 68,50 % (base) a 64,00 % (GRPO) y `bg_grammar` de 77,50 % a 77,50 % sin caída, pero con p=0,21 (no significativo).
- Cobertura lingüística limitada: solo búlgaro e inglés; no se espera buen rendimiento en catalán, gallego, euskera ni otros idiomas del entorno de hablantes de España.
- Longitud de contexto no documentada: conviene no asumir la de Gemma 4 sin verificar en la ficha oficial del modelo base.
- El recuento de parámetros no está verificado por el autor; no debe inferirse VRAM exacta a partir de las etiquetas del repo.
- Fecha de creación 30 de diciembre de 2026, 0 descargas y 0 likes: modelo muy reciente y sin validación comunitaria independiente.
- Uso comercial permitido por Apache-2.0, pero con las obligaciones estándar de la licencia (atribución y aviso de cambios).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leviamoni/bu-gemma4-31b-grpo
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Comparativa en Hugging Face: https://huggingface.co/INSAIT-Institute/BgGPT-4-G4-31B
- Cuaderno de laboratorio (TinyChaucer Lab Notebook): https://github.com/leviathanmonitor/budata/blob/main/docs/bu_gemma4_v1_lab_notebook/LESSON_LAB_NOTEBOOK.md
- Repositorio de la familia Levia Moni Budata: https://github.com/leviathanmonitor/budata
- Modelos hermanos: https://huggingface.co/leviamoni/ro-gemma4-26b-dpo y https://huggingface.co/leviamoni/hu-gemma4-26b-sft
