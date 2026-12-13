# justinli34/inkling-2-mini-swarm

## Resumen

Inkling-2-Mini Swarm (`r2b-sft2-merged`) es un fine-tune de tipo LoRA fusionado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por `@justinli34` y `@axue07` para la White Circle Halo Competition (pista `ft-inkling`, partner track `modal`). El modelo no busca mejorar la capacidad individual de razonamiento del base, sino especializarlo para operar como un enjambre de cuatro agentes que coordinan una resolución de problemas de programación competitiva compartiendo un tablón de mensajes, una única submission puntuable y un presupuesto conjunto de 78.000 tokens.

El entrenamiento combina un SFT de arranque en frío con dos rondas de GRPO offline, todo sobre problemas verificables de Codeforces en el rango 2100-2499, con un pipeline de fusión en streaming del adaptador sobre el base en cada etapa. El adaptador final LoRA (r=16, alpha=32, 7,72 M parámetros entrenables) se incluye además bajo el directorio `adapter/`.

La relevancia del modelo es acotada pero interesante: demuestra que un ajuste fino ligero puede inducir comportamiento de coordinación multi-agente (uso correcto del tablón, atribución de submissions, bonus de eficiencia) sin degradar el rendimiento individual, y que el modelo entrenado supera al base tanto en modo enjambre como en modo solitario en la evaluación held-out. La información pública sobre arquitectura interna, licencia y contexto del modelo base no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (text-tower) del base `thinkingmachines/Inkling-2-Mini`; fine-tune LoRA fusionado (r=16, alpha=32) |
| Parametros totales | no disponible (7,72 M parámetros entrenables en el adaptador LoRA) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible; el entrenamiento y la evaluación usan un presupuesto conjunto de 78.000 tokens repartidos entre cuatro agentes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos fusionados) y adaptador LoRA en `adapter/`; compatible con `transformers` |
| Modelo base | `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) |
| Libreria | transformers |
| Herramientas de entrenamiento | Halo 1.3.0, Modal (1x B200), vLLM para serving |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre la "text-tower" de atención de `thinkingmachines/Inkling-2-Mini`, con rango 16, alpha 32 y 7,72 millones de parámetros entrenables. El adaptador se fusiona en streaming sobre el base en cada etapa del pipeline, de modo que la release final contiene los pesos fusionados más el adaptador LoRA separado. El entrenamiento se ejecutó con Halo 1.3.0 sobre 1x B200 de Modal.

El pipeline tiene tres fases. Primero, un SFT de arranque en frío (`sft-coldstart-v2`) con destilación de contexto sobre 1.085 filas por turno (85 resoluciones de enjambre con ayuda causal y 39 resoluciones individuales disjuntas), 2 épocas y `lr = 5e-5`. Después, una Ronda 1 de GRPO offline (`r1-sft2`) con 5.719 filas on-policy de 200 problemas Codeforces 2100-2499 disjuntos, `K = 4`, ventajas centradas, atribución por equipo, `lr = 2e-5`, `kl_beta = 0.03` y 179 pasos. Finalmente, una Ronda 2b de GRPO offline (`r2b-sft2`) con 5.395 filas on-policy (200 problemas de enjambre más 40 anclas individuales), penalización por submission incorrecta de 0,25, atribución al submitter, bonus de eficiencia de 0,05, `lr = 4e-5`, `kl_beta = 0.015` y 169 pasos.

Los datos de entrenamiento provienen de `open-r1/codeforces` (split `verifiable` `train`, concursos hasta el 30 de julio de 2024), con solapamiento 0 de 1.126 enunciados contra el split `test` de Codeforces y contra LiveCodeBench posterior al 1 de agosto de 2024.

## Capacidades

- Generación de código en C++ y otros lenguajes para problemas de programación competitiva (rango de rating 1800-2500 en la evaluación).
- Razonamiento multi-paso orientado a resolución de problemas algorítmicos con verificación contra test cases.
- Coordinación multi-agente: cuatro agentes comparten un tablón de mensajes (`board`) y un presupuesto de tokens, con una única submission puntuable por equipo.
- Atribución correcta de submissions: el modelo entrenado elimina los errores de esquema `post_board` (0% frente al 50% del base en modo enjambre).
- Uso de "ayuda causal" entre agentes: 26,53% de las resoluciones del enjambre entrenado usan ayuda causal, frente a 0% del base.
- Modo solitario (`N=1`) además del modo enjambre (`N=4`), con rendimiento superior al base en ambos.
- Soporte de `reasoning_effort` (bajo en la evaluación) y temperatura configurable.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de coordinación multi-agente en programación competitiva: servir el modelo con vLLM y ejecutar `eval_code_contests_swarm.py` con `--n_agents 4 --token_budget 78000` para medir pass rate, tokens por resolución y tasa de ayuda causal en problemas Codeforces 1800-2500.
- Investigación sobre atribución en enjambres: el modelo permite estudiar cómo un equipo de agentes reparte trabajo entre un tablón compartido y una submission única, con métricas de errores de esquema y penalización por submission incorrecta.
- Generación de soluciones individuales de alta calidad: en modo `N=1` alcanza 32,12% de pass rate con 166.564 tokens por resolución, útil como generador de código competitivo en pipelines de evaluación automática.
- Baseline para experimentos de GRPO offline: el pipeline documentado (SFT en frío + dos rondas GRPO con `K=4`, ventajas centradas y `kl_beta` decreciente) sirve como receta reproducible para ajustar modelos pequeños a tareas verificables.
- Benchmark de eficiencia de tokens: el bonus de eficiencia de 0,05 y el presupuesto de 78.000 tokens permiten comparar políticas que priorizan resolución rápida frente a resolución exhaustiva.
- Estudio de fusión LoRA en streaming: la release incluye pesos fusionados y adaptador separado, lo que facilita reproducir la fusión y comparar el comportamiento del adaptador aislado frente al modelo fusionado.
- Docencia e investigación en sistemas multi-agente: el código en `github.com/justinli34/halo` (rama `work`) y el dataset público permiten replicar el entorno completo en hardware Modal.

## Benchmarks y rendimiento

Evaluación held-out sobre `open-r1/codeforces` `verifiable` `test`, rango 1800-2500, 55 problemas × 3 semillas, presupuesto `T = 78.000` tokens, `n=165`:

| Arm | Pass rate (n=165) | 2000-2199 (n=51) | Tok / solve | Errores esquema `post_board` | Resoluciones con ayuda causal |
|---|---:|---:|---:|---:|---:|
| Base solo | 27,27% (45/165) | 25,49% | 203.158 | — | — |
| Independent (Base N=4, sin board) | 28,48% (47/165) | 29,41% | 231.207 | — | — |
| Base swarm (Base N=4, con board) | 27,27% (45/165) | 27,45% | 239.044 | 50,0% (14/28) | 0,0% (0/45) |
| Trained swarm (este modelo, N=4, con board) | 29,70% (49/165) | 41,18% | 216.759 | 0,0% (0/145) | 26,53% (13/49) |
| Trained solo (este modelo, N=1) | 32,12% (53/165) | 31,37% | 166.564 | — | — |

El modelo entrenado mejora al base en pass rate global, en el subrango 2000-2199 (41,18% frente a 27,45% del base swarm), reduce tokens por resolución y elimina por completo los errores de esquema del tablón.

## Requisitos de hardware

- Entrenamiento: 1x B200 en Modal (según la model card).
- Inferencia: servido con `vllm/vllm-openai` (imagen con digest `sha256:c2dc759f...`) mediante `competition/modal/vllm_serve.py`; la model card no especifica VRAM mínima ni GPU alternativas.
- VRAM estimada: no disponible (el tamaño total del base no se publica en la información proporcionada).
- GPU recomendadas: B200 según la receta oficial; no se documentan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (OpenAI-compatible) documentado; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; la evaluación usa `--max_workers 192`, `--request_timeout 1500`, `--max_tokens 16384` y `--temperature 0.2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass rate (n=165) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Swarm (este modelo) | no disponible (LoRA 7,72 M entrenables sobre Inkling-2-Mini) | presupuesto de 78.000 tokens en evaluación | 29,70% (swarm) / 32,12% (solo) | no disponible | Hugging Face, 0 descargas, 0 likes |
| Inkling-2-Mini (base) | no disponible | no disponible | 27,27% (solo y swarm) | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Base N=4 sin board (Independent) | no disponible | no disponible | 28,48% | no disponible | derivado del base |

No se dispone de información sobre otros modelos comparables de la misma categoría (fine-tunes de programación competitiva multi-agente) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en programación competitiva (Codeforces 1800-2500) y en el protocolo de enjambre de Halo 1.3.0; su comportamiento fuera de ese entorno no está documentado.
- La licencia no está disponible en la model card, por lo que no se puede confirmar el uso comercial del modelo ni del base.
- El modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia y condiciones, no especificadas aquí.
- El pass rate absoluto es bajo (29,70% en enjambre, 32,12% en solitario), por lo que no es adecuado como sistema autónomo de resolución de problemas sin verificación humana o test cases adicionales.
- El rendimiento depende críticamente del prompt simétrico del equipo, del tablón de mensajes y del presupuesto de 78.000 tokens; cambios en el protocolo pueden degradar la coordinación.
- Riesgo de alucinación en la generación de código y en la comunicación entre agentes; la evaluación usa verificación contra test cases, no juicio humano.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles (la model card está en inglés y no declara idiomas soportados).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- La evaluación se limita a 55 problemas × 3 semillas (`n=165`), por lo que las diferencias de 1-2 puntos porcentuales frente al base deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justinli34/inkling-2-mini-swarm
- Writeup: https://huggingface.co/spaces/justinli34/inkling-2-mini-swarm-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/justinli34/inkling-2-mini-swarm-data
- Código (rama `work`): https://github.com/justinli34/halo/tree/work
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de problemas: `open-r1/codeforces` (split `verifiable`)
