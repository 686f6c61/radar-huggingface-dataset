# Gogo2015/gemma-4-26B-A4B-it-brief-v2-lora

## Resumen

`gemma-4-26B-A4B-it-brief-v2-lora` es un adaptador LoRA desarrollado por el usuario Gogo2015 sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y 4 mil millones activos por token. El adaptador se ha entrenado para que el modelo resuelva tareas de razonamiento multi-paso consumiendo muchos menos tokens, tanto en modo `thinking=off` como en `thinking=on`, y sin necesidad de system prompt. Se presenta como candidato en la competicion White Circle Halo (pista `ft-gemma`).

La tecnica empleada es autodestilacion con contexto privilegiado (SDPG, siglas de self-distillation with privileged guidance) implementada en el framework Halo 1.3.0. El adaptador final es una composicion exacta al 50/50 en espacio de pesos de dos adaptadores LoRA entrenados sobre el mismo conjunto de datos dual de 6.100 filas: uno orientado a pistas numericas concisas y otro a pistas paso a paso seguras a nivel de palabra. Ambos se combinan excluyendo la torre de vision del modelo base.

La relevancia del adaptador reside en su capacidad de reducir drasticamente el numero de tokens generados en tareas de razonamiento (de 524 a 154 de media en `thinking=off`, y de aproximadamente 1.700 a 180 en `thinking=on`) manteniendo o mejorando la precision en el conjunto de evaluacion propio del autor. Es, por tanto, una pieza util para entornos de produccion donde el coste por token y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B (modelo base); el adaptador ocupa 0,2 GB en el repositorio |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de transformers/vLLM) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r=64, lora_alpha=128 |
| Modulos adaptados | proyecciones de atencion y MLP de texto; torre de vision excluida |
| Framework de entrenamiento | Halo 1.3.0 (`halo launch self-distill`) |
| Dataset de entrenamiento | `Gogo2015/brief-gemma-v2-data` (6.100 filas, dual-mode) |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura del modelo base: se aplica como LoRA sobre las proyecciones de atencion y MLP de la parte de texto del transformer MoE, dejando fuera la torre de vision. El checkpoint final es una composicion simetrica (50/50) en espacio de pesos de dos adaptadores entrenados de forma independiente con la misma receta SDPG pero con pistas de profesor distintas: uno con pistas numericas/operacionales concisas (`sdpg_beta_base=2.0`, checkpoint-287) y otro con pistas paso a paso seguras a nivel de palabra (`sdpg_beta_base=1.5`, checkpoint-190). La composicion se realiza con el script `brief/compose_lora.py`.

El entrenamiento emplea autodestilacion con contexto privilegiado (SDPG) y una divergencia de Jensen-Shannon simetrica calculada por chunks, lo que permite al alumno aprender de las distribuciones del profesor sin colapsar en una unica modalidad de razonamiento. El conjunto de datos contiene 6.100 filas duales (modo `thinking=off` y `thinking=on`) y el adaptador se evalua sobre un conjunto held-out de 480 items con 3 semillas. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla del numero de filas.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo conciso, con y sin modo `thinking`.
- Razonamiento matematico y aritmetico (evaluado en GSM8K).
- Conocimiento general y respuesta a preguntas de opcion multiple (evaluado en MMLU).
- Seguimiento de instrucciones de formato (48 instrucciones comprobadas con 0,979 de cumplimiento).
- Tool calling / function calling (20 llamadas comprobadas; 0,950 en transformers, 1,000 en vLLM).
- Capacidades multilingues: solo se declara ingles (`en`).
- Capacidades de vision heredadas del modelo base, aunque la torre de vision no se ha adaptado con el LoRA.
- Modo dual `thinking=on` / `thinking=off` sin necesidad de system prompt.

## Casos de uso

- Razonamiento matematico en produccion: el adaptador reduce la media de tokens de 218,8 a 102,2 en GSM8K manteniendo la precision (0,926 frente a 0,910 del base), lo que abarata y acelera pipelines de resolucion de problemas aritmeticos a gran escala.
- Agentes con tool calling: el adaptador conserva la capacidad de emitir llamadas a funciones (1,000 en vLLM), por lo que puede integrarse en orquestadores de agentes que necesiten respuestas cortas y estructuradas.
- Asistentes conversacionales de bajo coste: al reducir la longitud media de respuesta en modo `thinking=off` a 154 tokens, encaja en escenarios de atencion al cliente o chat donde la latencia por turno es critica.
- Evaluacion comparativa de razonamiento: util como referencia para estudiar el efecto de la autodestilacion con contexto privilegiado sobre modelos MoE de gran tamano.
- Generacion de respuestas con formato estricto: el cumplimiento de instrucciones de formato (0,979) permite usarlo en tareas de extraccion estructurada o generacion de JSON controlado.
- Investigacion en destilacion de modelos: el repositorio incluye los scripts de composicion y las configuraciones de entrenamiento, lo que facilita reproducir o extender la receta SDPG a otros modelos base.
- Despliegue en modo `thinking=on` con presupuesto de tokens: la reduccion de aproximadamente 1.700 a 180 tokens en ese modo permite activar razonamiento extendido sin disparar el coste por consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `brief/data/eval_test.jsonl` (480 items, 3 semillas) y sobre GSM8K (n=500) y MMLU (n=500), todos en `thinking=off` salvo donde se indique.

| Metrica | Base `gemma-4-26B-A4B-it` | `brief-v2` (SFT previo) | Este adaptador (SDPG Soup) |
|---|---:|---:|---:|
| `eval_test` `thinking=off` `budget_avg_acc` | 0,4340 | 0,7262 ± 0,0114 | 0,7491 ± 0,0067 |
| `eval_test` `thinking=off` tokens medios | 524,0 | 174,6 | 154,0 ± 5,9 |
| `eval_test` `thinking=off` acc @ 2.048 | 0,9917 | 0,9680 | 0,9542 |
| `eval_test` `thinking=on` `budget_avg_acc` | ~0,055 | 0,2901 (dev) | 0,7150 ± 0,0107 |
| `eval_test` `thinking=on` tokens medios | ~1.700 | ~1.045 (dev) | 180,2 ± 3,8 |
| GSM8K (n=500) | 0,910 (218,8 t) | 0,920 (147,2 t) | 0,926 (102,2 t) |
| MMLU (n=500) | 0,822 (336,0 t) | 0,808 (245,6 t) | 0,796 (206,3 t) |
| Instrucciones de formato (48) | 1,000 | 0,979 | 0,979 |
| Tool calls (20) | 1,000 | 1,000 | 0,950 (vLLM: 1,000) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB, pero requiere cargar el modelo base `gemma-4-26B-A4B-it` completo. Al ser MoE con 4B parametros activos, la VRAM necesaria depende de la cuantizacion y del backend; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: el modelo base, por su tamano (26B totales), requiere GPUs de clase profesional (A100, H100, L40S) para precision bfloat16. No se confirma en la informacion disponible el soporte en GPUs de consumo.
- Cabe en GPU de consumo: no disponible (depende de la cuantizacion del modelo base, no documentada aqui).
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), y vLLM (mencionado en los resultados de tool calls). Otras opciones como llama.cpp, Ollama o TGI no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles como cifras absolutas; los resultados de tokens medios (154 en `thinking=off`, 180 en `thinking=on`) permiten estimar una reduccion de coste de generacion de aproximadamente 3,4x y 9,4x respectivamente frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Gogo2015/gemma-4-26B-A4B-it-brief-v2-lora` (este) | 26B totales / 4B activos (base) + LoRA r=64 | no disponible | apache-2.0 | Hugging Face | Adaptador de razonamiento conciso via SDPG |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptar; referencia de los benchmarks |
| `brief-v2` SFT previo (mismo autor) | 26B totales / 4B activos (base) + LoRA | no disponible | no disponible | no disponible | Version previa por SFT; peor en `thinking=on` |

No se dispone de informacion sobre otros adaptadores LoRA comparables de la misma competicion ni de modelos alternativos con la misma receta de destilacion, por lo que la comparativa se limita al modelo base y a la version previa del mismo autor.

## Limitaciones y advertencias

- Solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- El adaptador se evalua sobre un conjunto propio del autor (480 items); no hay validacion independiente publicada.
- La precision en MMLU baja ligeramente respecto al base (0,796 frente a 0,822), lo que sugiere una posible perdida de conocimiento general a cambio de concision.
- El cumplimiento de instrucciones de formato baja de 1,000 a 0,979 y el tool calling en transformers baja de 1,000 a 0,950 (aunque en vLLM se mantiene en 1,000); conviene validar en el backend de despliegue elegido.
- El modo `thinking=on` del base tiene una precision muy baja (~0,055) segun los datos del autor; el adaptador la eleva a 0,7150, pero sigue por debajo del modo `thinking=off` (0,7491).
- La torre de vision no se ha adaptado, por lo que las capacidades multimodales no se benefician del entrenamiento.
- Licencia apache-2.0 declarada para el adaptador; deben verificarse las condiciones del modelo base `google/gemma-4-26B-A4B-it` antes de uso comercial.
- Riesgo de alucinacion inherente al modelo base; la reduccion de tokens puede aumentar la probabilidad de respuestas incompletas en tareas de razonamiento largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Gogo2015/gemma-4-26B-A4B-it-brief-v2-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Gogo2015/brief-gemma-v2-data
- Framework Halo: no disponible
- Paper o blog de SDPG: no disponible
- Repositorio de codigo (`brief/compose_lora.py`, configs): no disponible como enlace publico en la informacion proporcionada
