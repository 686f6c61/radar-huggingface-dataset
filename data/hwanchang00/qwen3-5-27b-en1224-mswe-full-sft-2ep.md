# hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep

## Resumen

`hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep` es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base `Qwen/Qwen3.5-27B`, desarrollado por el usuario hwanchang00. El modelo especializa el decodificador de texto (se conservan intactos la torre de vision y las capas MTP del modelo original) para tareas agénticas de largo horizonte, concretamente trayectorias del agente `mini-swe-agent` con uso de habilidades ("skills") y llamadas a herramientas tipo `bash`.

El entrenamiento se realizo durante 2 epocas sobre 3.414 trayectorias filtradas por debajo de 262.144 tokens (414,63M de tokens por epoca), batching 16 trayectorias por paso durante 427 pasos de optimizador. El resultado es un modelo que mantiene la arquitectura multimodal base (image-text-to-text) pero optimiza la generacion de razonamiento encadenado y tool calling orientados a agentes de ejecucion de comandos y resolucion de tareas largas.

Es relevante ahora porque la comunidad esta pasando del SFT generico a ajustes especificos para agentes con contexto extenso: esta ficha muestra un caso real de fine-tuning a escala de 27B con ventana de 262.144 tokens, publicada bajo licencia Apache 2.0 y con receta de despliegue en vLLM incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal heredado de Qwen3.5 (decodificador de texto + torre de vision + capas MTP conservadas) |
| Parametros totales | 27.781.427.952 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica configuracion MoE) |
| Longitud de contexto | 262.144 tokens (maximo de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors bf16; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-27B` y aplica un SFT de parametros completos en precision mixta bf16 con pesos maestros y momentos de Adam en FP32. Solo se ajusta el decodificador de texto; la torre de vision y las capas MTP (multi-token prediction) se preservan tal cual. El contexto maximo durante el entrenamiento es de 262.144 tokens, con empaquetado THD online por lote global y enmascarado de perdida restringido a tokens del asistente (razonamiento, contenido, llamadas a herramientas y `im_end`).

El dataset (privado, `hwanchang00/final_envs_1224-en-full_with_skill_trajectories`) contiene 3.414 trayectorias con un presupuesto estricto de longitud: media 121.449,2 tokens, mediana 114.377, p90 192.183 y maximo 262.115. Se excluyen de forma explicita las 210 tareas de evaluacion de `hwanchang00/skill_use_eval_1221` para evitar solapamiento. El formato es un esquema chat-tool de 7 columnas renderizado con la plantilla nativa de Qwen3.5, incorporando la herramienta `bash` de `mini-swe-agent` 2.4.6.

Hiperparametros: 2 epocas (427 pasos), batch global de 16 trayectorias, learning rate 1e-5 con decaimiento coseno y 3% de warmup lineal, optimizador Distributed Fused Adam (beta1=0.9, beta2=0.999, weight_decay=0.0, grad_clip=1.0), paralelismo TP=4, CP=4, DP=1 sobre 16 GPUs. La perdida evoluciona de 1.0515 inicial a 0.7637 de media en epoca 1 y 0.6899 en epoca 2, terminando en 0.7227; no hubo pasos saltados ni NaN.

## Capacidades

- Generacion de texto conversacional y razonamiento encadenado (el razonamiento se preserva entre turnos en el entrenamiento).
- Llamadas a herramientas (tool calling / function calling), en particular invocacion de `bash` dentro del entorno `mini-swe-agent`.
- Ejecucion agéntica de largo horizonte con trayectorias de hasta 262.144 tokens.
- Uso de "skills" (habilidades registradas) como parte del flujo del agente.
- Capacidad multimodal heredada de Qwen3.5 (pipeline image-text-to-text), aunque el fine-tuning solo afecta al decodificador de texto.
- Multilingue: no se documenta en la informacion disponible.
- Modo de razonamiento: la model card hace referencia a las etiquetas think en la plantilla nativa de Qwen3.5.

## Casos de uso

- Automatizacion de tareas de shell e ingenieria: el modelo invoca `bash` de forma estructurada y sigue trayectorias de multiples pasos, adecuado para agentes que ejecutan comandos en un entorno controlado.
- Resolucion de incidencias de repositorio: con 262.144 tokens de contexto puede cargar arboles de proyecto, diffs y registros extensos para diagnosticar y proponer parches.
- Pipelines agenticos de CI/CD: integrado con un orquestador que interprete sus llamadas a herramientas, sirve para automatizar verificaciones, ejecutar pruebas y corregir fallos de forma iterativa.
- Asistentes de desarrollo con memoria larga: el modelo mantiene el razonamiento y el estado entre turnos, util para sesiones prolongadas de depuracion o refactorizacion.
- Agentes con habilidades especializadas: pensado para entornos donde existen "skills" registradas que el modelo decide invocar segun la tarea.
- Investigacion sobre SFT agéntico: punto de partida reproducible (receta, hiperparametros y verificacion de logits) para estudiar el efecto del fine-tuning de parametros completos en ventanas de contexto muy largas.
- Procesamiento de entradas que combinen texto e imagen: al conservar la torre de vision, puede usarse en tareas de image-text-to-text aunque el autor no garantiza ni evalua este uso tras el SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta diagnostico de entrenamiento (perdida media por epoca) y una verificacion de logits tras la exportacion:

| Metrica | Valor |
|---|---|
| Perdida inicial | 1,0515 |
| Perdida media epoca 1 | 0,7637 |
| Perdida media epoca 2 | 0,6899 |
| Perdida final | 0,7227 |
| KL(ref||cand) | 4,627e+00 |
| top1_agree | 0,5455 |
| NLL ref / cand | 4,2484 / 5,2247 |

## Requisitos de hardware

- VRAM estimada (inferencia en bf16): aproximadamente 55-60 GB para los pesos (~27,78B parametros en bf16) mas cache KV; el tamano del repo en el Hub es de 55,6 GB.
- Con cuantizacion en 8 bits se situa en el entorno de 30 GB; en 4 bits, en ~15-17 GB para pesos, aunque la informacion proporcionada no documenta cuantizaciones disponibles.
- La longitud de contexto de 262.144 tokens exige planificacion de memoria muy generosa (cache KV proporcional), por lo que en la practica se reduce el `max-model-len` o se usan tecnicas de KV en cuantizacion.
- GPU recomendadas: la receta de vLLM del autor usa `--tensor-parallel-size 2`, lo que sugiere nodos con 2 GPU de >=40-80 GB (A100 80GB, H100, H200). El entrenamiento se realizo en 16 GPU con TP=4, CP=4.
- En consumer GPU (RTX 4090, 24 GB) solo es viable con cuantizacion de 4 bits y ventanas mucho mas cortas; no esta documentado por el autor.
- Despliegue: vLLM es la opcion documentada, con `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice`. Otras opciones (llama.cpp, Ollama, TGI) no se mencionan ni se verifican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`Qwen3.5-27B` SFT agéntico) | 27,78B | 262.144 | Agentic tool use con `mini-swe-agent`, skills | Apache 2.0 | Fine-tuning completo de 2 epocas sobre 3.414 trayectorias |
| `Qwen/Qwen3.5-27B` (base) | 27,78B | no disponible | Multimodal general | Apache 2.0 | Modelo de partida sin el ajuste agéntico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es un fine-tuning experimental de un usuario individual, con 0 descargas y 0 "likes" en el Hub en el momento de la consulta: no hay validacion externa ni evaluacion publica de calidad.
- La verificacion de logits muestra `top1_agree = 0.5455` y una divergencia KL elevada respecto al modelo base; el ajuste desplaza la distribucion de forma significativa, lo que puede degradar capacidades generales o la rama multimodal no supervisada.
- El dataset de entrenamiento es privado, por lo que no se puede auditar la composicion ni los posibles sesgos del particular.
- El uso de la herramienta `bash` implica riesgo de ejecucion de comandos: en produccion debe aislarse en sandbox y con permisos restringidos.
- Riesgo de alucinacion heredado de modelos de 27B y acentuado por el SFT en tareas especificas; no se reportan evaluaciones de fidelidad.
- Limitaciones de idioma: no se documentan, pero el dato de entrenamiento esta etiquetado como `en-full`, lo que sugiere predominio del ingles.
- La cuantizacion y el despliegue fuera de vLLM no estan documentados ni verificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento son privados y no se detalla su origen, lo que conviene revisar antes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-en1224-mswe-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de entrenamiento (privado, referenciado en la model card): `hwanchang00/final_envs_1224-en-full_with_skill_trajectories`
- Conjunto de evaluacion (referenciado, sin solapamiento): `hwanchang00/skill_use_eval_1221`
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
