# meepen/Marrow-1.5-30B-MLX-8bit

## Resumen

Marrow-1.5-30B-MLX-8bit es una cuantizacion en 8 bits (cuantizacion afín de MLX con `group_size=64`) del modelo base `meepen/Marrow-1.5-30B`, orientado a roleplay, escritura creativa y prosa. La cuantizacion ha sido realizada por el usuario `meepen` mediante `mlx-vlm` 0.8.5, lo que convierte este repositorio en una variante optimizada para su ejecucion en Apple Silicon a traves del framework MLX de Apple.

El modelo pertenece a la familia Muse-Glimmer y conserva las capacidades multimodales del modelo base (pipeline `image-text-to-text`), con soporte para seis idiomas (ingles, frances, italiano, japones, coreano y ruso). Su relevancia actual radica en que permite ejecutar un modelo de 30.000 millones de parametros en hardware de consumo de Apple con requisitos de memoria reducidos respecto a los pesos en precision completa, manteniendo las capacidades de razonamiento (etiquetas think nativas) y tool calling del original.

La arquitectura subyacente, el numero de tokens de entrenamiento y los detalles del dataset no estan documentados en la informacion disponible; la model card remite al repositorio del modelo base para benchmarks y metodologia completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Muse-Glimmer, multimodal image-text-to-text) |
| Parametros totales | 30B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX affine, `group_size=64` |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `meepen/Marrow-1.5-30B` en la informacion proporcionada. Los tags indican que pertenece a la familia Muse-Glimmer y que soporta entrada de imagen y texto (`image-text-to-text`), lo que implica un componente de vision acoplado a un modelo de lenguaje. El modelo fue entrenado con razonamiento habilitado de forma nativa (etiquetas think), segun la seccion de muestreo recomendado de la model card.

Esta variante concreta no ha sido reentrenada: es una conversion de pesos del modelo base a cuantizacion afín de 8 bits con `group_size=64`, realizada con `mlx-vlm` 0.8.5. La verificacion se limito a la carga de pesos y configuracion mediante `mlx[cpu]` en Linux x86_64; la velocidad de inferencia en GPU Metal sobre Apple Silicon no ha sido medida por el autor de la conversion.

## Capacidades

- Generacion de texto y prosa creativa, con enfasis declarado en roleplay y escritura creativa.
- Razonamiento con modo de pensamiento nativo (etiquetas think), que la model card recomienda mantener activado.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y function calling, segun las recomendaciones de muestreo para "General Chat / Code / Tool Calling".
- Generacion de codigo (mencionada en la seccion de muestreo recomendado).
- Soporte multilingue en seis idiomas: ingles, frances, italiano, japones, coreano y ruso.
- Conversacion multi-turno (tag `conversational`).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta explicitamente ajustado para roleplay y escritura creativa, con parametros de muestreo recomendados (`temperature=0.8`, `top_p=0.95`, `min_p=0.05`) y una penalizacion de repeticion opcional de 1.05-1.08 para sesiones largas, lo que lo hace adecuado para personajes persistentes en conversaciones extensas.
- Generacion de prosa y ficcion: la orientacion a `prose` y `creative-writing` permite usarlo como asistente de redaccion literaria, con modo de razonamiento activado para planificar tramas antes de escribir.
- Asistente de chat multimodal en escritorio Mac: al estar cuantizado en MLX 8-bit, puede desplegarse localmente en equipos Apple Silicon mediante `mlx-vlm.generate`, procesando imagenes y texto sin depender de la nube.
- Integracion en pipelines de agentes con tool calling: la model card documenta parametros de muestreo especificos para tool calling, lo que permite usarlo como planificador en flujos multi-paso que invocan funciones externas.
- Asistencia de codigo en entornos locales: el soporte de codigo y tool calling documentado permite integrarlo en editores o scripts de automatizacion en maquinas Apple.
- Atencion multilingue: con soporte para en, fr, it, ja, ko y ru, es util para prototipos de chat o generacion de contenido en esos idiomas sin cambiar de modelo.
- Evaluacion e investigacion de cuantizacion: al ser una conversion verificada de un modelo base, sirve como referencia para estudiar el impacto de la cuantizacion MLX 8-bit en tareas creativas y multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base `meepen/Marrow-1.5-30B` para benchmarks, metodologia y evaluacion completos. Tampoco se ha medido la velocidad de inferencia en GPU Metal sobre Apple Silicon.

## Requisitos de hardware

- El repositorio ocupa 33,5 GB, lo que da una cota superior del espacio en disco necesario para los pesos cuantizados en 8 bits.
- La VRAM o memoria unificada necesaria para inferencia no esta documentada; como referencia orientativa, unos pesos de 30B en 8 bits requieren del orden de 30 GB solo para los pesos, mas overhead de contexto y activaciones, aunque el autor no ha publicado mediciones.
- No se han publicado GPU recomendadas ni pruebas en A100, H100 o RTX 4090; el formato MLX esta orientado a Apple Silicon (GPU Metal), y la unica verificacion realizada fue en CPU Linux x86_64.
- No cabe en GPU de consumo con 8-24 GB de VRAM en esta cuantizacion; en Apple Silicon requeriria equipos con memoria unificada de 32 GB o superior (estimacion no confirmada por el autor).
- Opciones de despliegue: `mlx-vlm` (libreria principal, con el comando `mlx_vlm.generate` documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no ha medido la velocidad en Metal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La unica alternativa identificable es el propio modelo base sin cuantizar:

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| meepen/Marrow-1.5-30B-MLX-8bit | 30B | 8-bit MLX affine | no disponible | apache-2.0 | safetensors MLX |
| meepen/Marrow-1.5-30B (base) | 30B | sin cuantizar | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- La cuantizacion en 8 bits puede degradar la calidad de generacion respecto al modelo base; no se han publicado evaluaciones comparativas del impacto.
- No se ha verificado el rendimiento en GPU Metal de Apple Silicon; solo se comprobo la carga de pesos y configuracion en CPU Linux.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- El modelo esta orientado a roleplay y escritura creativa, lo que puede implicar menor alineacion para tareas de precision factual o produccion critica.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si impone condiciones adicionales no reflejadas en esta conversion.
- El pipeline declarado es `image-text-to-text`, pero no se documentan detalles sobre el componente de vision ni su calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una variante reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meepen/Marrow-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Libreria de inferencia: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
