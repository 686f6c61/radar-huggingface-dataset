# MarxistLeninist/AGILLM-4.3-checkpoints

## Resumen

AGILLM-4.3-checkpoints es un repositorio de copias de seguridad de puntos de control (checkpoints) del modelo AGILLM-4.3, desarrollado por el usuario de Hugging Face MarxistLeninist. No se trata de un modelo publicado para inferencia, sino de un archivo de respaldo de un entrenamiento en curso: el repositorio original AGILLM-4.3 alcanzó el límite de 20.000 archivos de Hugging Face el 20 de agosto de 2026 y quedó congelado como archivo histórico, por lo que este repositorio continúa almacenando los checkpoints promovidos y las copias periódicas del entrenamiento "continue-400B".

El repositorio ocupa 230,9 GB y contiene checkpoints en formato block-sharded-zstd junto con tokenizer y estado de ejecución (run_state). La model card describe con detalle el proceso de entrenamiento, incluyendo correcciones de bugs de gradiente, gobernadores de learning rate y anclas de composición AR/SAT/NAT, pero no ofrece especificaciones del modelo en sí (arquitectura, parámetros totales, longitud de contexto o idiomas).

El checkpoint recomendado por el autor es `checkpoints/step2787024_20260906/`, presentado como el primero entrenado tras corregir un bug de gradiente en la entropía cruzada fusionada, con una mejora de CE en held-out de 7,1075 a 6,2800 en ventanas de 257 tokens. La relevancia de este repositorio es, por tanto, documental y de investigación: permite reproducir y auditar un entrenamiento a gran escala, no desplegar un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "DiffusionBlocks", pila de 28 capas y contratos de decodificacion AR, SAT y NAT) |
| Parametros totales | no disponible (el nombre del run "continue-400B" sugiere un objetivo de 400B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua con ventanas de 257 y 2048 tokens) |
| Tipos de cuantizacion | no disponible (checkpoints en block-sharded-zstd, no cuantizados para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | block-sharded-zstd (checkpoint + tokenizer + run_state); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura completa del modelo. La model card menciona una "pila de 28 capas" ("plain 28-layer stack") usada para la evaluacion en held-out, un vocabulario de 129.280 tokens, y un componente llamado "DiffusionBlocks" sobre el que se aplica gradiente exacto de la parte superior de la pila a una subcapa seleccionada. El entrenamiento combina tres contratos de decodificacion: AR (autoregresivo), SAT (shift-2) y NAT (sufijos enmascarados de 16, 32 y 64), con anclas de composicion multi-fila.

El proceso de entrenamiento documentado incluye una correccion critica (v27.16.5) de un bug en la retropropagacion de la entropia cruzada fusionada: con autocast bf16 y sin GradScaler, las entradas de softmax por debajo de ~2e-3 se desbordaban a cero antes de llegar a los pesos, con un coseno medido de 0,70-0,79 frente al gradiente exacto en N ≈ 32k. La correccion aplica 1/N en fp32 tras las matmuls bf16 (coseno 1,000). Tambien se describe un gobernador de learning rate protegido por held-out que sube el LR de 5e-6 a 2e-5 en pasos de x1,5 solo mientras tres sondas consecutivas de 20 minutos mejoran. Los entrenadores exactos estan publicados como archivos unicos con SHA-256 verificable.

## Capacidades

- Generacion de texto autoregresiva (contrato AR), evaluada con perplejidad y top-1 en held-out.
- Decodificacion no autoregresiva (NAT) con sufijos enmascarados de 16, 32 y 64 tokens.
- Decodificacion SAT (shift-2).
- Entrenamiento multi-objetivo con anclas de composicion AR, SAT y NAT.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingues.
- No se documenta soporte de function calling ni razonamiento multi-paso.

## Casos de uso

- Investigacion sobre estabilidad de gradientes: el repositorio documenta un bug de underflow en softmax bajo bf16 y su correccion, util para quien entrene modelos con vocabularios grandes y autocast bf16.
- Reproducibilidad de entrenamientos a gran escala: los entrenadores exactos con SHA-256 y la configuracion de lanzamiento permiten auditar y replicar el proceso.
- Estudio de decodificacion no autoregresiva: los checkpoints permiten comparar contratos AR, SAT y NAT sobre el mismo modelo y conjunto held-out.
- Analisis de gobernadores de learning rate: el esquema de subida de LR condicionado a sondas de held-out es un caso de estudio para tecnicas de ajuste adaptativo.
- Recuperacion ante desastres: las copias periodicas de `live400B/` sirven como respaldo de un run en produccion, no como modelo desplegable.
- Formacion y docencia: la model card detalla metricas de CE, top-1 y geometria de anclas, util como material didactico sobre evaluacion de LLM.

## Benchmarks y rendimiento

Datos de held-out publicados en la model card (heldout_v3, 12.404 tokens, pila de 28 capas, fp32 en CPU; menor es mejor):

| Checkpoint | AR CE, ventanas 257 | AR CE, ventanas 2048 | Estado |
|---|---|---|---|
| step2745507_20260905 | ≈7,18 (val del trainer) | – | pre-correccion |
| step 2785394 (rollback) | 7,1075 | 7,355 | mejor pre-correccion |
| step2788257_20260906 | ≈7,95 (val 7,99) | – | degradado, no usar |
| step2787024_20260906 | 6,2800 | 6,3718 | recomendado |

Contratos de decodificacion sobre el conjunto held-out completo (48 ventanas):

| Contrato | 2785394 (pre-correccion) | 2786523 (v27.16.5) | 2787024 (recomendado) |
|---|---|---|---|
| AR CE / top-1 | 7,1075 / 12,7% | 6,3738 / 13,9% | 6,2800 / 14,4% |
| SAT shift-2 CE / top-1 | 7,886 / 8,0% | 7,682 / 7,8% | 7,566 / 7,0% |
| NAT suffix-16 CE / top-1 | 8,242 / 7,0% | 8,354 / 2,6% | 8,136 / 4,7% |
| NAT suffix-32 CE / top-1 | 8,089 / 6,6% | 8,202 / 3,6% | 7,963 / 5,6% |
| NAT suffix-64 CE / top-1 | 8,366 / 7,3% | 8,415 / 3,2% | 8,163 / 7,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 230,9 GB contiene checkpoints sin cuantizar, no pesos listos para servir.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el formato block-sharded-zstd requiere el codigo de entrenamiento publicado en el repositorio de codigo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar modelos comparables de la misma categoria, ya que no se especifican parametros, contexto ni tarea objetivo del modelo.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un repositorio de checkpoints de entrenamiento, sin pipeline de inferencia documentado.
- La model card no declara parametros totales, contexto, idiomas ni arquitectura completa, lo que impide evaluar su idoneidad para tareas concretas.
- Los checkpoints antiguos se eliminan automaticamente para respetar el limite de archivos, por lo que el historial no es completo.
- El checkpoint step2788257_20260906 esta marcado explicitamente como degradado y no debe usarse.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no documentados.
- Licencia MIT permite uso comercial segun los terminos de la licencia, pero la ausencia de especificaciones del modelo hace arriesgado su uso en produccion.
- El contenido de la model card debe tratarse como referencia, no como instrucciones operativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-4.3-checkpoints
- Repositorio original congelado: https://huggingface.co/MarxistLeninist/AGILLM-4.3
- Codigo de entrenamiento en Hugging Face: https://huggingface.co/MarxistLeninist/agillm44-live-training-code
- Codigo de entrenamiento en GitHub: https://github.com/Marxist-Leninist/agillm44-live-training-code
