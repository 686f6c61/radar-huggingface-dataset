# easyminnn/dexbench-11task-net-pt40k-tower3-tl01-tlr2-preserve-s4-bs64-60k

## Resumen

`easyminnn/dexbench-11task-net-pt40k-tower3-tl01-tlr2-preserve-s4-bs64-60k` es un checkpoint de pesos de un modelo de política entrenado en el marco de trabajo Cosmos (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`) para el benchmark DexBench, según se desprende de la model card. El identificador del repositorio codifica el experimento: 11 tareas, arquitectura de red con torre 3 (`tower3`), preentrenamiento de 40k pasos (`pt40k`), tasas de aprendizaje `tl01`/`tlr2`, preservación `s4`, batch size 64 y 60k iteraciones totales.

Se trata de un artefacto de investigación publicado por el usuario `easyminnn`, con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repositorio de 30,9 GB. La model card indica que contiene únicamente los pesos finales EMA de la política (`iter_000060000/model`, en bf16 y formato torch DCP), sin estado del optimizador. No se trata de un modelo de lenguaje generativo al uso, sino de un checkpoint de política para tareas de manipulación o robótica evaluadas en DexBench, por lo que las métricas habituales de LLM (MMLU, HumanEval, etc.) no aplican.

La relevancia actual es limitada fuera del contexto del proyecto: es un checkpoint intermedio/final de un experimento concreto, sin model card divulgativa, sin licencia declarada y sin datos de evaluación publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona "tower3" y "tactile-wam" en la ruta del run; no se detalla la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 según la model card) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, EMA de política; sin estado del optimizador |
| Tamano del repositorio | 30,9 GB |
| Iteracion del checkpoint | iter_000060000 (pesos EMA finales) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Los únicos indicios son el nombre del repositorio, que sugiere una red con tres torres (`tower3`) entrenada sobre 11 tareas de DexBench, y la ruta del run, que incluye el segmento `cosmos3-tactile-wam`, lo que apunta a un modelo de política multimodal con entrada táctil dentro del marco Cosmos. El entrenamiento se realizó con el repositorio `cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`), con configuración en `config.yaml` y comando de lanzamiento en `launch_info.yaml`.

Los hiperparámetros deducibles del nombre del experimento son: preentrenamiento de 40 000 pasos (`pt40k`), 60 000 iteraciones totales (`60k`), batch size 64 (`bs64`), y ajustes de tasa de aprendizaje etiquetados `tl01` y `tlr2`. Se desconoce el número de tokens o episodios de entrenamiento, la composición del dataset y si se aplicó RLHF, DPO u otro método de alineación. El checkpoint publicado corresponde a los pesos EMA finales generados por `FinalEMAWeights`, sin estado del optimizador, lo que indica que está pensado para inferencia o evaluación, no para reanudar el entrenamiento.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La ruta del run (`tactile-wam`) sugiere entrada táctil y un modelo de política para tareas de manipulación, pero la model card no lo confirma explícitamente.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Evaluación en DexBench: el checkpoint está asociado al benchmark DexBench de 11 tareas y puede cargarse para reproducir las métricas del experimento `dexbench-11task-net-pt40k-tower3-tl01-tlr2-preserve-s4-bs64-60k` dentro del marco Cosmos.
- Investigación en políticas táctiles: la ruta `tactile-wam` indica que el modelo se entrenó con señales táctiles, por lo que es adecuado para estudiar el efecto de la entrada táctil en tareas de manipulación.
- Reproducibilidad de experimentos: al publicarse el commit exacto del código, la configuración y el comando de lanzamiento, el checkpoint sirve para reproducir el run en un entorno con el framework Cosmos.
- Punto de partida para fine-tuning: al ser pesos EMA en bf16 sin estado del optimizador, puede usarse como inicialización para ajuste posterior en tareas relacionadas, siempre que se disponga del código y la configuración del framework.
- Análisis de escalado de hiperparámetros: el nombre codifica variaciones concretas (`tl01`, `tlr2`, `preserve-s4`, `bs64`), lo que permite comparar este checkpoint con otros runs del mismo autor para estudiar el efecto de esos ajustes.
- Auditoría de artefactos de investigación: útil para equipos que revisan checkpoints publicados sin model card divulgativa y necesitan verificar formato, tamaño y procedencia antes de reutilizarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 30,9 GB en bf16, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos, pero se desconoce el número de parámetros y la memoria adicional de activaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con 30,9 GB de pesos en bf16, es improbable que quepa en GPU de consumo de 24 GB sin cuantización, pero no hay datos confirmados.
- Opciones de despliegue: el formato torch DCP requiere cargar los pesos con PyTorch y el código del framework Cosmos (`cosmos-framework`, commit `b903e790b5e76ecc11e06003b60994137860e930`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas táctiles entrenadas en DexBench dentro del marco Cosmos).

## Limitaciones y advertencias

- La model card es mínima: no describe arquitectura, datos de entrenamiento, evaluación ni uso previsto.
- No se declara licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- No se declaran idiomas soportados ni capacidades de lenguaje natural.
- El checkpoint contiene solo pesos EMA de política en bf16 sin estado del optimizador; no es adecuado para reanudar el entrenamiento.
- El formato torch DCP exige el código y la configuración del framework Cosmos para cargar los pesos correctamente.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, al no tratarse de un modelo de lenguaje generativo documentado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-23) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-tower3-tl01-tlr2-preserve-s4-bs64-60k
- Código del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros enlaces relevantes.
