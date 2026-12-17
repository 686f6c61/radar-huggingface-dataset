# ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della

## Resumen

`llm-jp-4.1-8b-thinking-rl-m4-della` es un checkpoint intermedio de investigación publicado por el usuario ChiTako sobre el modelo base `llm-jp/llm-jp-4.1-8b-thinking` (familia LLM-jp 4.1, 8B parámetros). Se trata de un modelo de lenguaje causal de tipo LlamaForCausalLM (32 capas, bfloat16) especializado en razonamiento con modo "thinking", uso de herramientas (tool-use) y operación de terminal, entrenado mediante refuerzo multi-dominio y fusionado después con la técnica DELLA (amplitud ponderada con selección de signo) sin entrenamiento adicional.

Su relevancia radica en el método de integración: parte de tres checkpoints especializados (RL balanceado `rl-v4`, especialista en operación de terminal y especialista en herramientas de negocio) y los fusiona anclando `rl-v4` en precisión bf16 con poda de amplitud DELLA (`density=0.5`, `epsilon=0.15`), logrando conservar el 100 % de la norma bf16 y mantener el rendimiento en código mientras mejora tareas de terminal y razonamiento científico.

Es un modelo de 8 590 200 832 parámetros, ventana de contexto de 65 536 tokens (según la configuración de despliegue recomendada), licencia Apache 2.0, idiomas japonés e inglés, y está marcado explícitamente por el autor como un checkpoint intermedio en desarrollo, no una versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, 32 capas) |
| Parametros totales | 8 590 200 832 (~8,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65 536 tokens (según `--max-model-len 65536` en la guía de uso) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, ~17 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal estándar de la familia Llama (`LlamaForCausalLM`), con 32 capas y pesos en bfloat16. Parte del checkpoint `llm-jp/llm-jp-4.1-8b-thinking`, que actúa como base SFT (etiquetado como `A''` en la model card). Sobre esa base se entrenaron tres checkpoints especializados mediante aprendizaje por refuerzo: un RL balanceado multi-dominio (`rl-v4`), un especialista en operación de terminal y un especialista en herramientas de negocio.

El checkpoint publicado no añade entrenamiento: es el resultado de una fusión 3-way DELLA (Della Merging con poda ponderada por amplitud y selección de signo). El proceso fija `rl-v4` como ancla estricta en la rejilla bf16 y aplica poda de amplitud DELLA con `density=0.5` y `epsilon=0.15`, eliminando la cola de ruido de baja amplitud del especialista de terminal. El resultado declarado es una tasa de supervivencia de norma bf16 del 100,0 % y la preservación del rendimiento en código. La plantilla de chat original (`chat_template.jinja`, md5 `85a654879f153ec4216bbcc935c799df`) se mantiene sin cambios. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto en japonés e inglés, con plantilla de chat conversacional.
- Modo de razonamiento extendido ("thinking"), heredado del modelo base `llm-jp-4.1-8b-thinking`.
- Operación de terminal: el modelo destaca en tareas de terminal no solapadas (`s3`), con un 54,78 % frente al 43,48 % de `rl-v4` (+11,30 pt) y un 26,67 % en el subconjunto difícil `AL2`.
- Uso de herramientas y function calling: soportado vía `--enable-auto-tool-choice` y `--tool-call-parser openai` en vLLM; evaluado con BFCL 800 (puntuación de irrelevancia 0,890).
- Razonamiento científico: GPQA Diamond 0,570 en modo `[high]`.
- Matemáticas: Math500 0,660 en modo `[high]` (valor de 1 seed).
- Generación de código: LiveCodeBench v6 0,380 en modo `[high]`.
- Capacidades de agente multi-paso: integrado en el entrenamiento RL con dominios de herramientas y terminal; evaluado con tau2-bench retail en los modelos hermanos.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Automatización de operaciones de terminal: el modelo puede ejecutar tareas de shell y administración de sistemas dentro de agentes, aprovechando su mejora de +11,30 pt en el benchmark de terminal no solapado (`s3`) y su ventana de 65 536 tokens para mantener el estado de sesiones largas.
- Agentes de herramientas de negocio: con soporte de tool calling (parser `openai` en vLLM) y una puntuación de irrelevancia BFCL de 0,890, es adecuado para asistentes que deciden cuándo invocar herramientas y cuándo no, evitando llamadas espurias.
- Razonamiento científico y técnico asistido: GPQA Diamond 0,570 en modo `[high]` lo hace utilizable en flujos de respuesta a preguntas de posgrado en ciencias, con trazas de razonamiento en japonés o inglés.
- Generación de código en pipelines de desarrollo: LiveCodeBench v6 0,380 y compatibilidad con vLLM permiten integrarlo en servicios de autocompletado o revisión de código, siempre que se acepte que es un checkpoint intermedio.
- Asistencia matemática paso a paso: Math500 de 0,660 en modo `[high]` permite usarlo en tutores o validadores de problemas de competición, con la cautela de ser un valor de una sola semilla.
- Atención al cliente y chat multilingüe japonés-inglés: con plantilla de chat sin modificar y 65 536 tokens de contexto, puede gestionar conversaciones multi-turno largas en japonés, su idioma principal.
- Investigación en fusión de modelos: como artefacto reproducible de la técnica DELLA 3-way (ancla bf16, `density=0.5`, `epsilon=0.15`), sirve de referencia para estudiar el compromiso entre poda de amplitud y retención de capacidades.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las celdas con guion no se reportan para ese modelo. Los valores marcados con asterisco son de una sola semilla (referencia); `A''` y `rl-v4` son medias de varias semillas.

| Benchmark | SFT base (`A''`) | `rl-v4` | `rl-m4-della` (este) | `rl-m11-della-synergy` |
|---|---:|---:|---:|---:|
| Terminal 64K x3 (`AL1s1+AL2s1`, 348 eps) | 56,32 % | 57,47 % | — | — |
| Terminal no solapado `s3` (115 tareas) | — | 43,48 % (`AL2` 18,3 %) | **54,78 %** (`AL2` 26,7 %) | 53,04 % (`AL2` 23,3 %) |
| Herramientas de negocio limpias x3 (360 eps) | 86,11 % | 85,00 % | 84,72 % (`BL2` 86,7 %) | **87,50 %** |
| Cyber `CY1s0` x3 (165 eps) | 0,00 % | 1,21 % | — | — |
| BFCL 800 (irrelevancia) | 0,752 | 0,737 (0,903) | 0,743 (0,890) | 0,741 (**0,910**) |
| Math500 `[high]` | 0,640 | 0,640 | 0,660* | **0,690*** |
| GPQA Diamond `[high]` | 0,537 | 0,540 | **0,570*** | 0,490* |
| LiveCodeBench v6 `[high]` | **0,403** | 0,383 | 0,380* | 0,340* |
| tau2-bench retail | 21,7 | 24,7 | — | — |
| MT-Bench JA (x3) | 7,27 | 7,294 | — | — |

El autor indica que todas las evaluaciones se realizaron con 0 errores de infraestructura y en entorno aislado por contenedores (`HARBOR_REUSE=0`).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17 GB de pesos más la caché KV; con 65 536 tokens de contexto la caché KV añade varios GB adicionales según el batch, por lo que se recomienda al menos 24-32 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue de producción con contexto completo; una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, pero el contexto de 65 536 tokens requerirá cuantización o reducir `--max-model-len`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más (RTX 3090/4090) si se limita la longitud de contexto; en tarjetas de 16 GB solo con cuantización (el autor no publica versiones GGUF, por lo que habría que generarlas).
- Opciones de despliegue: vLLM (comando documentado por el autor con `--dtype bfloat16 --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser openai --trust-remote-code`); llama.cpp/Ollama serían posibles tras convertir a GGUF, aunque no están documentados oficialmente.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `llm-jp-4.1-8b-thinking-rl-m4-della` (este) | ~8,6 B | 65 536 | Apache 2.0 | Fusión DELLA 3-way; terminal 54,78 %, GPQA 0,570, LiveCodeBench 0,380 |
| `ChiTako/llm-jp-4.1-8b-thinking-rl-v4` | ~8,6 B | 65 536 | Apache 2.0 | RL balanceado multi-dominio; más estable en formato (0,0 % errores), MT-Bench JA 7,294 |
| `ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy` | ~8,6 B | 65 536 | Apache 2.0 | Fusión DELLA-Synergy; mejor en herramientas de negocio (87,50 %), Math500 0,690 y BFCL irrelevancia 0,910 |
| `llm-jp/llm-jp-4.1-8b-thinking` (base) | ~8,6 B | no disponible | Apache 2.0 (según el checkpoint derivado) | Base SFT `A''`; LiveCodeBench 0,403, GPQA 0,537 |

Los tres checkpoints derivados de ChiTako comparten base, tamaño y licencia; la elección entre ellos depende del dominio: `rl-m4-della` para terminal y GPQA, `rl-m11-della-synergy` para herramientas de negocio y matemáticas, y `rl-v4` como opción más equilibrada.

## Limitaciones y advertencias

- Checkpoint intermedio en desarrollo: el autor advierte explícitamente de que no es una versión final y que las especificaciones y el rendimiento pueden cambiar sin aviso.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en japonés e inglés, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado por el autor; como modelo de 8B con modo thinking, conviene validar salidas en tareas críticas.
- Limitaciones de contexto e idioma: la ventana de 65 536 tokens requiere hardware suficiente; el soporte multilingüe se limita a ja y en.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de `llm-jp/llm-jp-4.1-8b-thinking` conviene verificar las condiciones de la licencia del modelo base.
- Caveats para producción: los valores de Math500, GPQA y LiveCodeBench de este checkpoint son de una sola semilla; el rendimiento en herramientas de negocio (84,72 %) es ligeramente inferior al de la base SFT (86,11 %) y al de `rl-m11-della-synergy` (87,50 %); el soporte de tool calling depende de configuración específica de vLLM (`--tool-call-parser openai`) y de `--trust-remote-code`.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama media sin trabajo adicional de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Modelo hermano `rl-v4`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Modelo hermano `rl-m11-della-synergy`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
