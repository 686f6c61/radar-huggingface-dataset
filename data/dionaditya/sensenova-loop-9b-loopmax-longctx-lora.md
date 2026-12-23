# dionaditya/sensenova-loop-9b-loopmax-longctx-lora

## Resumen

LoopMax longctx-LoRA es una cabeza de borrador (*draft head*) para decodificación especulativa sobre el modelo SenseNova-Loop-9B, publicada por el usuario dionaditya. No es un modelo de lenguaje completo, sino un adaptador de 0,1 GB de tamaño que se acopla a una instantánea concreta del modelo base (la revisión `ca05fa026b14e19a897afaa0c38d07809e84aabb` de `sensenova/SenseNova-Loop-9B`) tras fusionarle un LoRA de contexto largo (`r=32`, `alpha=64`). Su función es acelerar la inferencia del modelo objetivo mediante decodificación especulativa con `gamma=4`.

La variante se distingue de `dionaditya/sensenova-loop-9b-loopmax` en que los estados ocultos y logits del profesor con los que se destiló la cabeza provienen de los pesos ya fusionados con el LoRA de contexto largo, no del modelo base sin adaptar. Por tanto, la cabeza debe apuntarse a la instantánea fusionada, no al base original. El repo mantiene un contrato v2 con `config.json` y `tokenizer.json` idénticos byte a byte a la revisión fijada del base, de modo que la comprobación de hash del contrato pasa sin cambios.

Es relevante para desarrolladores que despliegan SenseNova-Loop-9B con ventanas de contexto extendidas y quieren reducir la latencia por token sin modificar el modelo objetivo, siempre que acepten el acoplamiento estricto a una revisión y a un LoRA concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador (draft head) para decodificación especulativa sobre SenseNova-Loop-9B; arquitectura interna no disponible |
| Parametros totales | No disponible (tamaño del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base fusionado con el LoRA longctx |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (repo de 0,1 GB; compatible con `LoopMax.from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de decodificación especulativa denominado LoopMax, con `gamma=4` en el ejemplo de uso. Se destiló contra los estados ocultos y logits de un profesor formado por `sensenova/SenseNova-Loop-9B` con el LoRA `dionaditya/sensenova-loop-9b-longctx-lora` (`r=32`, `alpha=64`) fusionado en los pesos, sobre la revisión `ca05fa026b14e19a897afaa0c38d07809e84aabb`. El proceso de fusión se realiza con `scripts/merge_lora.py`.

La model card no detalla la arquitectura interna de la cabeza, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica el mecanismo exacto de verificación de tokens especulativos más allá de la API `LoopMax.from_pretrained` con `checkpoint`, `model_path`, `device`, `dtype` y `gamma`. La innovación destacable es el contrato v2: `config.json` y `tokenizer.json` son idénticos a los del base fijado, lo que permite validar la compatibilidad mediante hash sin tocar el modelo objetivo.

## Capacidades

- Decodificación especulativa como cabeza de borrador sobre SenseNova-Loop-9B fusionado con el LoRA longctx.
- Aceleración de la generación autoregresiva mediante propuestas de tokens verificadas por el modelo objetivo (`gamma=4` en el ejemplo).
- Integración mediante la librería `loopmax` (`LoopMax.from_pretrained` y `model.generate`).
- Compatibilidad verificada por hash de contrato con la revisión fijada del modelo base.
- No se documentan capacidades propias de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo: esas capacidades residen en el modelo base, no en esta cabeza.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Servicio de inferencia de baja latencia con SenseNova-Loop-9B: desplegar el modelo fusionado con el LoRA longctx y añadir esta cabeza para reducir el tiempo por token en generación de texto interactiva.
- Atención al cliente con contexto largo: al estar destilada contra el objetivo con LoRA longctx, la cabeza es coherente con despliegues que manejan conversaciones multi-turno extensas.
- Generación de documentación técnica en lotes: la decodificación especulativa amortiza el coste cuando se generan muchas secuencias con el mismo modelo objetivo.
- Evaluación comparativa de cabezas de borrador: usar esta variante frente a `dionaditya/sensenova-loop-9b-loopmax` para medir la tasa de aceptación de tokens cuando el objetivo lleva LoRA longctx.
- Pipelines de resumen de documentos largos: el objetivo fusionado con longctx y la cabeza asociada permiten procesar entradas extensas con menor latencia que la decodificación estándar.
- Investigación en decodificación especulativa: reproducir el contrato v2 y el proceso de fusión (`scripts/merge_lora.py`) para estudiar el efecto de destilar contra pesos fusionados en lugar de contra el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para la cabeza: no disponible; el repo ocupa 0,1 GB, por lo que el peso del adaptador es mínimo frente al del modelo base de 9B.
- VRAM total necesaria: dominada por SenseNova-Loop-9B en `bfloat16` (el ejemplo usa `dtype=torch.bfloat16` y `device="cuda"`); no se proporciona cifra exacta.
- GPU recomendadas: no disponibles en la ficha; el ejemplo asume CUDA.
- Cabe en GPU de consumo: no confirmado por la documentación; depende del modelo base de 9B y de la cuantización elegida.
- Opciones de despliegue: librería `loopmax` (`LoopMax.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único parámetro conocido es `gamma=4` para la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| dionaditya/sensenova-loop-9b-loopmax-longctx-lora | Cabeza de borrador LoopMax | No disponible (repo 0,1 GB) | No disponible | apache-2.0 | Destilada contra base + LoRA longctx fusionado |
| dionaditya/sensenova-loop-9b-loopmax | Cabeza de borrador LoopMax | No disponible | No disponible | No disponible | Mismo contrato v2, destilada contra el base sin LoRA |
| sensenova/SenseNova-Loop-9B | Modelo base | 9B (según nombre) | No disponible | No disponible | Objetivo sobre el que opera la cabeza |

## Limitaciones y advertencias

- Acoplamiento estricto: la cabeza debe usarse con la instantánea fusionada (base @ `ca05fa026b14e19a897afaa0c38d07809e84aabb` + LoRA longctx `r=32`, `alpha=64`); apuntarla al base sin fusionar invalida la calibración de la destilación.
- No es un modelo autónomo: no genera texto por sí sola, requiere el modelo objetivo y la librería `loopmax`.
- Sin datos de benchmarks, tasa de aceptación de tokens ni ganancia de latencia publicados.
- Sin información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe; esos riesgos dependen del modelo base.
- Licencia apache-2.0 para el adaptador; deben verificarse por separado las condiciones del modelo base SenseNova-Loop-9B y del LoRA longctx.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte documentado.
- No se documentan formatos de cuantización ni compatibilidad con motores de inferencia distintos de `loopmax`.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/sensenova-loop-9b-loopmax-longctx-lora
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- LoRA longctx referenciado: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora
- Variante sin LoRA: https://huggingface.co/dionaditya/sensenova-loop-9b-loopmax
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
