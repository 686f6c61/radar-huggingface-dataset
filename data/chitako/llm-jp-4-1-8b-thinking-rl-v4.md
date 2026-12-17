# ChiTako/llm-jp-4.1-8b-thinking-rl-v4

## Resumen

`llm-jp-4.1-8b-thinking-rl-v4` es un checkpoint intermedio de 8.590.200.832 parámetros (aproximadamente 8,6 B) desarrollado por el usuario ChiTako sobre el modelo base `llm-jp/llm-jp-4.1-8b-thinking` (SFT, etapa A''). Se trata de un ajuste mediante aprendizaje por refuerzo asíncrono multi-dominio y OPD (on-policy distillation) ejecutado sobre un arnés de herramientas real (`pi` / Harbor), orientado a mejorar el comportamiento agente y el uso de herramientas.

La propuesta del modelo es un equilibrio entre rendimiento general y estabilidad operativa: mantiene los siete indicadores generales de referencia (Math500, GPQA, LiveCodeBench, BFCL, BFCL-Irrelevance, tau2 y MT-Bench JA) dentro de umbral mientras mejora la operación de terminal (+1,15 pt), tau2 (+3,0) y Cyber (+1,21 pt). Su rasgo más destacado es la fiabilidad de formato en la ejecución de herramientas, con una tasa de errores de formato del 0,0 % y una tasa de desbordamiento de razonamiento del 0,77 %.

Es relevante ahora porque los modelos pequeños (8B) con modo de razonamiento y soporte de tool calling son candidatos habituales para despliegues autoalojados en un solo acelerador, y este checkpoint publica métricas de agente medidas en entorno de contenedor aislado con cero errores de infraestructura, lo que facilita la comparación reproducible. El autor advierte explícitamente de que no es una versión final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 32 capas) |
| Parámetros totales | 8.590.200.832 (aproximadamente 8,6 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM con `--max-model-len 65536`) |
| Tipos de cuantización | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, aproximadamente 17 GB en `bfloat16`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama (`LlamaForCausalLM`) con 32 capas y pesos en `bfloat16`, distribuidos en 9 shards safetensors que ocupan unos 17 GB en el repositorio. Conserva sin modificaciones el `chat_template.jinja` del modelo base (md5 `85a654879f153ec4216bbcc935c799df`), lo que garantiza compatibilidad de plantilla de conversación con el modelo original.

El entrenamiento parte de `llm-jp/llm-jp-4.1-8b-thinking`, un checkpoint tras SFT (denominado A'' en la documentación del autor), y aplica aprendizaje por refuerzo asíncrono multi-dominio combinado con OPD sobre un arnés de ejecución de herramientas real (`pi` / Harbor). Las evaluaciones se realizaron en entorno de contenedores aislados con `HARBOR_REUSE=0` y cero errores de infraestructura. El modelo emplea modo de razonamiento con etiquetas think, y el autor reporta una tasa de desbordamiento de razonamiento del 0,77 % y una tasa de error de formato de salida del 0,0 %. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con modo de razonamiento explícito (etiquetas think).
- Razonamiento matemático y de dominio científico: evaluado en Math500 y GPQA Diamond.
- Generación de código: evaluado en LiveCodeBench v6.
- Tool calling / function calling: evaluado en BFCL 800, con métrica específica de irrelevancia (BFCL-Irrelevance).
- Comportamiento agente multi-paso: operación de terminal (entorno de línea de comandos) y tareas de agente en tau2-bench retail.
- Ejecución de herramientas de negocio en dominio limpio ("clean business tools") con 360 episodios evaluados.
- Dominio Cyber: evaluado en la tarea CY1s0 (165 episodios), con mejora marginal respecto al base.
- Estabilidad de formato en la salida de llamadas a herramientas (0,0 % de errores de formato).

## Casos de uso

- Agentes de línea de comandos autoalojados: el modelo está entrenado sobre un arnés de terminal real y obtiene 57,47 % en la tarea de operación de terminal de 64K con 348 episodios, por lo que es adecuado para asistentes que ejecutan comandos shell en un entorno aislado.
- Automatización de herramientas de negocio: con un 85,00 % en la suite de herramientas de negocio limpia (360 episodios), puede integrarse en flujos de trabajo internos que invocan APIs de CRM, facturación o tickets.
- Orquestación de agentes con tool calling fiable: la tasa de error de formato del 0,0 % y el 0,903 en BFCL-Irrelevance lo hacen apto para pipelines donde una llamada mal formada rompe el flujo; el parser `openai` de vLLM es compatible.
- Asistencia técnica en japonés: MT-Bench JA de 7,294 (media de 3 ejecuciones) lo sitúa como opción para atención al usuario en japonés con contexto largo de hasta 65.536 tokens.
- Resolución de problemas matemáticos y científicos en modo razonamiento: Math500 de 0,640 y GPQA Diamond de 0,540 permiten usarlo como componente de verificación en pipelines de cálculo o como generador de soluciones con traza de razonamiento.
- Generación y revisión de código en CI/CD: LiveCodeBench v6 de 0,383 con soporte de tool calling permite incorporarlo a pipelines que ejecutan pruebas y corrigen fallos de forma iterativa.
- Despliegue en un solo acelerador: con 8,6 B de parámetros en `bfloat16` (17 GB), cabe en una GPU de 24 GB o superior, lo que facilita entornos de desarrollo y pruebas locales con vLLM.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor, medidos en contenedores aislados con `HARBOR_REUSE=0` y cero errores de infraestructura.

| Benchmark | SFT base (A'') | rl-v4 | rl-m4-della | rl-m11-della-synergy |
|---|---:|---:|---:|---:|
| Operación de terminal 64K x3 (348 eps) | 56,32 % | 57,47 % | — | — |
| Terminal no duplicado s3 (115 tareas) | — | 43,48 % (AL2 18,3 %) | 54,78 % (AL2 26,7 %) | 53,04 % (AL2 23,3 %) |
| Herramientas de negocio limpias x3 (360 eps) | 86,11 % | 85,00 % | 84,72 % (BL2 86,7 %) | 87,50 % (89,4/85,6) |
| Cyber CY1s0 x3 (165 eps) | 0,00 % | 1,21 % (2/165) | — | — |
| BFCL 800 (Irrelevance) | 0,752 | 0,737 (0,903) | 0,743 (0,890) | 0,741 (0,910) |
| Math500 [high] | 0,640 | 0,640 | 0,660* | 0,690* |
| GPQA Diamond [high] | 0,537 | 0,540 | 0,570* | 0,490* |
| LiveCodeBench v6 [high] | 0,403 | 0,383 | 0,380* | 0,340* |
| tau2-bench retail | 21,7 | 24,7 | — | — |
| MT-Bench JA (x3) | 7,27 | 7,294 | — | — |

\* Los valores de Math500, GPQA y LiveCodeBench para `rl-m4-della` y `rl-m11-della-synergy` son referencias de una sola semilla; los de `A''` y `rl-v4` son medias de varias semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB en `bfloat16` solo para pesos; con caché KV para 65.536 tokens el consumo real es mayor y no está cuantificado en la información disponible.
- GPU recomendadas: no hay una lista publicada; por tamaño, encaja en GPU de 24 GB o más (por ejemplo RTX 4090, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o superiores en `bfloat16`; para tarjetas de 16 GB sería necesaria cuantización, cuyos tipos no están documentados.
- Opciones de despliegue: vLLM es el único documentado por el autor, con el comando `vllm serve ChiTako/llm-jp-4.1-8b-thinking-rl-v4 --dtype bfloat16 --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser openai --trust-remote-code`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChiTako/llm-jp-4.1-8b-thinking-rl-v4 | 8,59 B | 65.536 | Math500 0,640; BFCL Irrelevance 0,903; tau2 24,7 | Apache 2.0 | Hugging Face (190 descargas) |
| llm-jp/llm-jp-4.1-8b-thinking (base SFT A'') | aproximadamente 8,6 B | no disponible | LiveCodeBench 0,403; BFCL 0,752; tau2 21,7 | Apache 2.0 | Hugging Face |
| ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della | aproximadamente 8,6 B | no disponible | Terminal 54,78 %; GPQA 0,570; Math500 0,660 | Apache 2.0 | Hugging Face |
| ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy | aproximadamente 8,6 B | no disponible | Herramientas de negocio 87,50 %; Math500 0,690; BFCL Irrelevance 0,910 | Apache 2.0 | Hugging Face |

Los tres checkpoints derivados de ChiTako comparten base y licencia; `rl-v4` es el más equilibrado en los siete indicadores generales, mientras que `rl-m4-della` destaca en operación de terminal y GPQA y `rl-m11-della-synergy` en herramientas de negocio y Math500.

## Limitaciones y advertencias

- Es un checkpoint intermedio de desarrollo, no una versión final; el autor advierte de que las especificaciones y el rendimiento pueden cambiar sin previo aviso.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los benchmarks publicados son de razonamiento, código y agentes, no de fidelidad factual.
- Idiomas: solo japonés e inglés; no hay evaluación en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales.
- El resultado en tareas Cyber es muy bajo (1,21 %, 2 de 165 episodios), por lo que no debe emplearse en ese dominio.
- El rendimiento en operación de terminal en tareas no duplicadas cae a 43,48 %, muy por debajo del 57,47 % de la suite principal, lo que indica sensibilidad a la distribución de tareas.
- El contexto máximo documentado es 65.536 tokens, pero no se publican mediciones de degradación de calidad a longitudes cercanas a ese límite.
- La plantilla de conversación debe mantenerse sin cambios (md5 `85a654879f153ec4216bbcc935c799df`) para reproducir el comportamiento evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Variante DELLA: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
- Variante DELLA-Synergy: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
