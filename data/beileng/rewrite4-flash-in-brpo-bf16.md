# beileng/rewrite4-flash-in-brpo-bf16

## Resumen

rewrite4-flash-in-brpo-bf16 es un modelo de ajuste fino especializado en la reescritura de texto en chino para eliminar lo que el autor denomina «sabor a IA» (去 AI 味), orientado a novelas web, ficcion y textos de rol. Lo desarrolla el usuario beileng a partir del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de la generacion Qwen4. El repositorio publica un checkpoint intermedio (Wave 29) de una fase de aprendizaje por refuerzo combinada con BRPO y un LoRA temprano (`early-lora` v18), fusionado en pesos BF16 nativos.

El problema que aborda es muy concreto: el texto generado por modelos de lenguaje tiende a patrones formulaicos en chino («ocho piernas» u «ocho股文»), y este modelo se entrena para detectar y reescribir esas marcas manteniendo la coherencia de narrador y la logica del relato. No es un modelo de generacion creativa desde cero ni de continuacion de novelas, sino una herramienta de reescritura dirigida.

Es relevante porque publica pesos completos en BF16 junto con variantes cuantizadas (GGUF Q4_K_M, Q3_K_M, MLX 4-bit y NVFP4) y un backend de codigo abierto (`bei-leng/rewrite`) que integra la localizacion de cuerpo de texto (`locate`), la puntuacion por frases con `JEVnovel` y la exposicion de una API. El modelo esta pensado para investigacion en escritura local; los pesos siguen Apache-2.0, con las condiciones especificas del modelo base Qwen como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con backbone tipo transformer de Qwen4, encoder de vision, tabla de busqueda PLE y cabecera de decodificacion especulativa MTP |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (modelo base Qwen4-35B-A3B; incluye aproximadamente 20.5B en la tabla PLE) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No documentada en la model card; el autor recomienda configurar `max-model-len` en 16384 como minimo practico de despliegue (recomendado 16384, no inferior a 14336) y `max_tokens` de generacion en 10240 |
| Tipos de cuantizacion | BF16 nativo en este repositorio; variantes publicadas: GGUF Q4_K_M, GGUF Q3_K_M, MLX 4-bit y NVFP4 |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 (segun la model card, sujeta en ultima instancia a las condiciones oficiales de Qwen) |
| Formato de pesos | safetensors (33 fragmentos, aproximadamente 105.9 GiB / 113.7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen4-35B-A3B: un backbone MoE con unos 56.8B de parametros totales y una activacion de aproximadamente 3B por token. El checkpooint conserva integros el encoder de vision original, la tabla PLE (con cerca de 20.5B de parametros) y la cabecera nativa MTP para decodificacion especulativa. Segun la model card, el modelo emplea una unica estructura de mensaje `user`, sin rol `system`, y espera que el texto de entrada lleve marcadores de probabilidad de «sabor a IA» por frase entre `【0.000】` y `【1.000】`, generados por `jevnovel4` o `jevnovel3` (o bien `【NA】` si no hay modelo de puntuacion desplegado). El prompt de instrucciones de referencia se distribuye en el archivo `INSTRUCTION.txt` del repositorio.

El entrenamiento combina dos etapas fusionadas: `early-lora` (v18) y la fase de aprendizaje por refuerzo BRPO `wave_029`. La model card menciona BRPO y divpo entre las etiquetas y describe mejoras respecto al checkpoint SFT: reduccion de errores logicos y gramaticales «mas de la mitad», mayor estabilidad en las personas gramaticales, mayor fuerza en la reescritura anti-formulaica y mayor eficiencia de razonamiento con etiquetas think. El ajuste por refuerzo se realizo con `temperature = 0.85` y `min_p = 0.08`; se recomienda mantener `top_p = 1.0`, `top_k = -1` y `repetition_penalty = 1.0` para no desviarse de la distribucion de entrenamiento. La composicion exacta del dataset, el numero de tokens y los hiperparametros completos no se detallan en la model card y remiten al informe tecnico `TECHNICAL_REPORT.md`.

## Capacidades

- Reescritura de texto en chino orientada a eliminar patrones formulaicos de modelos de lenguaje (八股) en novelas web, ficcion y textos de rol.
- Diagnostico implicito: acepta marcadores de probabilidad de «sabor a IA» por frase y ajusta la reescritura en funcion de ellos.
- Razonamiento con etiquetas think (modo de razonamiento) heredado de las fases de RL.
- Soporte multilingue limitado al chino (zh).
- Compatible con decodificacion especulativa MTP nativa, que reduce latencia en despliegue con vLLM.
- Funcionamiento sin modelo de puntuacion externo degradando a marcadores `【NA】`.
- No documentado: soporte de tool calling o function calling, capacidades de agentes, audio y tareas de vision aun cuando se conserva el encoder de vision.

## Casos de uso

- Pulido editorial de novelas web en chino: se introduce un capitulo de 800 a 3000 caracteres con marcadores de probabilidad por frase y el modelo reescribe las secciones marcadas como formulaicas manteniendo narrador y estructura de escena.
- Integracion en flujo de escritura asistida con SillyTavern: el backend `bei-leng/rewrite` expone una integracion directa para reescribir respuestas generadas por otros modelos de rol antes de mostrarlas al usuario.
- Servicio API interno de reescritura: el backend permite exponer un puerto HTTP con el modelo detras, de modo que una plataforma de ficcion participativa pueda lanzar reescrituras en lote de parrafos concretos.
- Validacion de calidad anti-formulismo: combinado con `jevnovel4`, sirve para medir el delta de probabilidad de «sabor a IA» antes y despues de la reescritura en un corpus de evaluacion.
- Investigacion en RL aplicado a escritura: el checkpoint intermedio es util para estudiar la curva de aprendizaje BRPO frente al checkpoint SFT con las mismas entradas y prompt.
- Escritura local en Apple Silicon o GPU de consumo: las variantes MLX 4-bit y GGUF Q4_K_M permiten ejecutar reescrituras en portatiles Mac o equipos con 24-32 GB de VRAM sin depender de nubes.
- Generacion de datos de entrenamiento: reescribir salidas de modelos base para construir pares (original, reescritura) que alimenten nuevos ciclos de SFT o DPO sobre modelos de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `TECHNICAL_REPORT.md` y a `EXAMPLES.md` para evaluaciones doble ciego y comparaciones de reescritura, pero no incluye cifras resumidas en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia en BF16: la model card indica que se necesitan 120 GiB o mas para cargar los pesos completos en inferencia, dado que se conservan la tabla PLE (aproximadamente 20.5B) y el backbone MoE.
- GPU recomendadas para BF16: configuraciones multi-GPU de clase A100/H100 (por ejemplo, dos H100 80GB o equivalentes, con `--tensor-parallel-size 2` como ejemplo de la model card).
- Opciones para GPU de consumo: no es viable en BF16; se deben usar las variantes publicadas. Q4_K_M (GGUF) y MLX 4-bit apuntan a Mac y equipos de consumo; NVFP4 apunta a GPU de gran VRAM con alta concurrencia.
- Opciones de despliegue: vLLM con soporte de la arquitectura Qwen4 (recomendado en la model card, con `--language-model-only` y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`), llama.cpp u Ollama con los GGUF publicados, y backend `bei-leng/rewrite` como capa de servicio.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP nativa puede reducir la latencia, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-bf16 | 56.8B totales, aproximadamente 3B activos | No documentado (recomendado 16384 en despliegue) | apache-2.0 | Hugging Face (123 descargas en la fecha de consulta) | Especializado en reescritura anti-八股 en chino |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales (por nombre del repo), MoE | No disponible en la informacion | Apache-2.0 | Hub de Qwen | Modelo general; rewrite4 lo especializa por RL y LoRA |
| rewrite4-flash-in-brpo-mlx-4bit | Mismo modelo base, cuantizado | No disponible | apache-2.0 | Hugging Face | Variante para Apple Silicon |
| rewrite4-flash-in-brpo-q4km | Mismo modelo base, GGUF Q4_K_M | No disponible | apache-2.0 | Hugging Face | Variante para GPU de consumo y CPU |

No se dispone de otros modelos comparables de la misma categoria (reescritura anti-formulismo en chino) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de reescritura, no de generacion creativa ni continuacion: usarlo fuera de esa tarea produce resultados fuera de distribucion.
- Uso en investigacion: el autor indica explicitamente que el modelo es solo para investigacion y prohibe usos ilegales o contrarios a la normativa; conviene evaluar impactos antes de un uso comercial.
- Licencia: el repositorio figura como apache-2.0, pero la model card matiza que los terminos concretos quedan sujetos a las condiciones oficiales de Qwen; verificar antes de distribuir derivados.
- Idiomas: solo chino (zh) documentado; el rendimiento en otros idiomas no esta evaluado.
- Sampling: el autor advierte que temperaturas altas o `top_p`/`repetition_penalty` distintos de los recomendados provocan cambios de persona gramatical y reaparicion de formulas.
- Entrada: requiere marcadores de probabilidad por frase o `【NA】`; sin ellos la calidad puede degradarse.
- Longitud: el autor recomienda entradas de 800 a 3000 caracteres y segmentar capitulos largos por escenas para mayor estabilidad.
- Es un checkpoint intermedio (Wave 29) de RL, no una version final; el propio autor describe la mejora respecto al SFT pero no publica cifras cerradas en la model card.
- Alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible; cualquier uso en produccion deberia tener revision humana.
- Repositorio sin likes y con 123 descargas en la fecha de consulta, por lo que el ecosistema de validacion externa es minimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16/blob/main/EXAMPLES.md
- Backend `bei-leng/rewrite`: https://github.com/bei-leng/rewrite
- Coleccion de checkpoints intermedios rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante MLX 4-bit: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo de puntuacion `jevnovel4`: https://huggingface.co/beileng/jev-novel-4-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
