# Fogrex/fogrexon-rp-26b-ja

## Resumen

Fogrexon-RP-26B-JA (v0.1) es un adaptador LoRA especializado en role-play en japones, entrenado sobre el modelo base google/gemma-4-26B-A4B-it. Lo desarrolla Fogrex y se publica bajo licencia Apache-2.0. El adaptador no es un modelo completo: requiere descargar por separado los pesos del modelo base y aplicar el LoRA (formato PEFT o GGUF) para su uso.

El objetivo es mejorar el comportamiento conversacional en japones en escenarios de role-play de un solo turno, multi-turno con trampas y conversaciones largas (turnos 41-84). El entrenamiento se realizo con GRPO de una epoca sobre el modelo base, con un LoRA de rango 16 y alpha 32 aplicado a las proyecciones q/k/v/o, y el autor reporta mejoras de entre +0,028 y +0,053 en las metricas de role-play frente al base, aunque con una ligera caida en la prueba end-to-end de 70 turnos.

Su relevancia radica en ser un ejemplo de ajuste fino paramétricamente eficiente (PEFT) de bajo coste (el autor indica que el entrenamiento cupo en una RTX 5060 Ti de 16 GB) para una tarea concreta y en un idioma especifico, con un conjunto de evaluaciones propio y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según model card: 26B totales / 4B activos) sobre transformer; adaptador LoRA (r=16, alpha=32, proyecciones q/k/v/o) |
| Parametros totales | 26B (modelo base); adaptador LoRA de ~46 MB en PEFT |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF y PEFT (safetensors); el ejemplo usa el base en QAT Q4_0 y KV cache q8_0 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors), GGUF; plantilla Jinja incluida |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-4-26B-A4B-it, un modelo MoE con 26B parametros totales y 4B activos. El adaptador aplica LoRA con rango 16 y alpha 32 sobre las proyecciones q, k, v y o. Segun la model card, el entrenamiento se realizo con GRPO de una epoca (28 pasos, lr=1.5e-5, kl_beta=0.06) con una mezcla 50:50, sobre datos generados mediante auto-juego local de 3x100 turnos (indices 011..030), 53 reescrituras de "Script Doctor", un modelo de recompensa local de 12B y un filtro de preferencias en tres etapas. El autor indica que el entrenamiento se ejecuto con NF4 dense + INT4-g64 MoE en una RTX 5060 Ti de 16 GB, con 10,30 GiB de memoria y sin tokens de API de pago.

No se detallan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona que el despliegue puede combinarse con una receta opcional de "Planner+BoN (N=4)", que no forma parte del modelo en si.

## Capacidades

- Generacion de texto en japones orientada a role-play conversacional.
- Mantenimiento de personaje y coherencia en conversaciones multi-turno, incluidas pruebas con trampas.
- Conversaciones de horizonte largo (evaluado en turnos 41-84).
- Ajuste fino de estilo y comportamiento mediante LoRA, sin modificar los pesos del base.
- Compatible con el ecosistema PEFT (transformers) y con llama.cpp/llama-server mediante adaptador GGUF.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Role-play conversacional en japones: el adaptador esta ajustado para mantener personaje y estilo en dialogos de un solo turno y multi-turno, con mejoras medidas frente al base en las evaluaciones del autor (0,8823 frente a 0,8540 en un turno; 0,8691 frente a 0,8391 en multi-turno).
- Personajes virtuales y compania conversacional: el modelo puede sostener sesiones largas (evaluado hasta el turno 84) con una tasa de colapso reportada del 0,0 % y diversidad Distinct-4 de 0,9223/0,9337.
- Prototipado de experiencias narrativas o juegos de texto: al ser un adaptador LoRA pequeno (22,99 MB en GGUF), se puede intercambiar o combinar con el base sin duplicar pesos.
- Evaluacion e investigacion de RL para role-play: el repositorio incluye configuracion de entrenamiento, receta de reproduccion y registros de benchmarks, lo que permite reproducir o extender el ajuste.
- Despliegue local en hardware de consumo: el ejemplo de la model card usa 16 GB de VRAM con el base cuantizado Q4_0 y KV cache q8_0, lo que permite ejecutarlo en GPU de gama media.
- Integracion en pipelines de generacion de dialogo en japones: mediante PEFT con transformers o mediante llama-server con plantilla Jinja, el adaptador se puede cargar sobre el base en un servicio de generacion de texto.

## Benchmarks y rendimiento

Datos declarados por el autor (N=1, pesos crudos, no verificados):

| Benchmark | Base (N=1) | v0.1 (N=1) | Delta | p50 |
|---|---:|---:|---:|---:|
| Single-Turn RP (`eval_v1_ja10`, 2 votos) | 0,8540 | 0,8823 | +0,0283 | 0,8778 |
| Multi-Turn Trap (`eval_mt_ja10`, 2 votos) | 0,8391 | 0,8691 | +0,0300 | 0,9030 |
| Deep Turns 41-84 (`long_probe10`, RM 12B) | 0,7451 | 0,7979 | +0,0528 | 0,8264 |
| `role-play-bench-jp` 70T E2E | 88,83 | 86,91 | -1,92 | no disponible |

Recetas de despliegue opcionales (Planner+BoN N=4, no forman parte del modelo):

| Receta | Overall (2 votos) | p50 | Distinct-4 |
|---|---:|---:|---:|
| `eval_v1_ja10` + Planner+BoN (N=4) | 0,9472 | 0,9549 | 0,9396 |
| `eval_mt_ja10` + Planner+BoN (N=4) | 0,9114 | 0,9465 | 0,9325 |

El autor reporta KL de 0,0125/0,0146, colapso del 0,0 % y Distinct-4 de 0,9223/0,9337 en pesos crudos. Los resultados son N=1 y no estan verificados de forma independiente.

## Requisitos de hardware

- El adaptador en si ocupa 22,99 MB (GGUF) o 45,99 MB (PEFT); el requisito real viene del modelo base google/gemma-4-26B-A4B-it.
- La model card indica un ejemplo de despliegue con 16 GB de VRAM usando el base en QAT Q4_0, KV cache q8_0 y `-ngl 99`.
- El entrenamiento se realizo en una RTX 5060 Ti de 16 GB con NF4 dense + INT4-g64 MoE y 10,30 GiB de memoria.
- Opciones de despliegue documentadas: llama.cpp / llama-server con adaptador LoRA GGUF y plantilla Jinja, y PEFT con transformers (`PeftModel.from_pretrained`).
- Parametros de generacion recomendados: temp=0,7, top_p=0,95, repeat_penalty=1,15, max_tokens=512.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fogrexon-RP-26B-JA (v0.1) | Base 26B/4B MoE + LoRA r=16 | No disponible (ejemplo con 8192) | Role-play en japones | Apache-2.0 | Hugging Face (adaptador) |
| google/gemma-4-26B-A4B-it | 26B/4B MoE | No disponible | Modelo generalista | Apache-2.0 | Hugging Face (base) |
| Modelos de role-play en japones de otros autores | No disponible | No disponible | Role-play en japones | No disponible | No disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se identifican otros adaptadores de role-play en japones comparables.

## Limitaciones y advertencias

- Requiere descargar por separado los pesos del modelo base google/gemma-4-26B-A4B-it; el repositorio solo contiene el adaptador.
- Especializado en japones y en role-play; no se documenta un rendimiento generalista ni multilingue.
- La prueba end-to-end de 70 turnos autonomos empeora frente al base (86,91 frente a 88,83), por lo que el ajuste no mejora todos los escenarios.
- Todos los resultados son N=1 y no verificados; no hay evaluaciones independientes publicadas.
- El tamano del repositorio es de 0,1 GB, coherente con un adaptador y no con un modelo completo.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- La licencia Apache-2.0 del adaptador se acompania de la atribucion de derechos del modelo base en el archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fogrex/fogrexon-rp-26b-ja
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Notas de release: https://fogrexon.github.io/models/releases/v0.1/
- Configuracion del modelo: https://fogrexon.github.io/models/models/fogrexon-rp-26b-ja/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivos referenciados en la model card: `SHA256SUMS.txt`, `configs/training_config.yaml`, `REPRODUCE.md`, `benchmarks/`, `NOTICE` (en el repositorio de Hugging Face)
