# frenchtoasters/paw-smollm2-360m

## Resumen

`frenchtoasters/paw-smollm2-360m` es un programa `.paw` (program-as-weights) construido sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct` de Hugging Face. No se trata de un modelo de lenguaje de propósito general, sino de un artefacto que encapsula una regla de clasificación concreta dentro de los pesos de un LLM pequeño: dado un candidato a exoplaneta descrito por seis mediciones de catálogo (periodo, radio, temperatura efectiva, radio estelar, profundidad de tránsito y duración), devuelve la etiqueta `planet` o `false_positive`.

La lógica implementada es una regla umbral estricta: se clasifica como `false_positive` si el radio supera 100 radios terrestres o la profundidad supera 10000 ppm; en caso contrario, `planet`. Los valores exactamente iguales a los umbrales siguen siendo `planet`. El modelo se distribuye con licencia Apache 2.0 y su repo ocupa 0.0 GB en el momento de la consulta, con 0 descargas y 0 likes.

Su relevancia es metodológica: ilustra el paradigma *program-as-weights*, en el que un programa determinista se materializa como adaptador LoRA sobre un modelo base, y se ejecuta a través del SDK `programasweights`. Es un ejemplo de taller (workshop) más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360M (modelo base SmolLM2-360M-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | Base GGUF Q6_K (mirror de unsloth); no se documentan otras |
| Idiomas soportados | No disponibles (el modelo base es multilingue, pero la tarea es numerica/etiqueta) |
| Licencia | Apache-2.0 |
| Formato de pesos | LoRA sobre GGUF Q6_K (mirror `frenchtoasters/SmolLM2-360M-Instruct-GGUF-Q6_K`) |

## Arquitectura y entrenamiento

El artefacto se compone de tres piezas: un interprete (el modelo base `SmolLM2-360M-Instruct`, transformer decoder-only de 360M parametros, entrenado por Hugging Face en EE. UU. bajo Apache-2.0), un base GGUF Q6_K (mirror de la conversion de unsloth) y un adaptador LoRA de rango 64 entrenado desde cero, sin *mapper warm start*.

El entrenamiento del adaptador se realizo sobre 2400 ejemplos etiquetados por regla, durante 1500 pasos, con batch de 8 y longitud maxima de 1024 tokens. El autor reporta una evaluacion de holdout de 100/100 coincidencias exactas y que todas las sondas de frontera (valores exactamente en los umbrales) pasan. No se documenta composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion binaria de candidatos a exoplaneta a partir de seis mediciones de catalogo: periodo, radio, temperatura efectiva, radio estelar, profundidad de transito y duracion.
- Aplicacion de una regla umbral estricta: `false_positive` si radio > 100 Re o profundidad > 10000 ppm; `planet` en caso contrario.
- Manejo correcto de fronteras: valores exactamente en 100 Re o 10000 ppm se clasifican como `planet`.
- Ejecucion mediante el SDK `programasweights` (`paw.function(...)`), que descarga automaticamente el modelo base.
- Soporte de manifiesto de runtime para el repo mirror mediante la variable de entorno `PAW_RUNTIME_MANIFEST`.
- No se documentan capacidades de generacion libre, tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado rapido de candidatos a exoplaneta en pipelines de astronomia: el modelo aplica la regla umbral sobre seis mediciones de catalogo y devuelve `planet` o `false_positive` en una sola llamada, lo que permite descartar candidatos triviales antes de analisis mas costosos.
- Validacion de reglas deterministas como pesos: util como referencia en talleres y pruebas de concepto sobre el paradigma *program-as-weights*, comparando el comportamiento del adaptador con una implementacion en codigo.
- Prototipado de clasificadores basados en umbrales: sirve de plantilla para convertir reglas simples (radio, profundidad) en adaptadores LoRA entrenados desde cero sobre ejemplos etiquetados por regla.
- Pruebas de frontera en sistemas de clasificacion: los casos exactamente en 100 Re y 10000 ppm permiten verificar que el adaptador respeta comparaciones estrictas, util en tests de regresion de pipelines.
- Demostracion educativa de inferencia con modelos de 360M: al caber en GPU de consumo y en CPU con GGUF Q6_K, permite ejecutar el flujo completo del SDK en portatiles.
- Integracion en notebooks de analisis de transitos: el modelo se invoca desde Python con una cadena de mediciones y devuelve la etiqueta, lo que simplifica la clasificacion dentro de scripts de exploracion de catalogos.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Holdout exact match | 100/100 | Reportado por el autor |
| Sondas de frontera | Todas pasan | Valores exactamente en 100 Re y 10000 ppm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 360M parametros; en Q6_K ocupa del orden de 0.3-0.4 GB de pesos, mas overhead de contexto y runtime (estimacion, no reportada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: el SDK `programasweights` (instalable con `pip install programasweights`) gestiona la descarga del modelo base; el base GGUF Q6_K permite despliegue con llama.cpp u otros runtimes GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `frenchtoasters/paw-smollm2-360m` | 360M + LoRA | 1024 | Clasificacion de exoplanetas por regla | Apache-2.0 | Hugging Face (0 descargas) |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | No disponible en esta ficha | LLM generalista pequeno | Apache-2.0 | Hugging Face |
| Regla en codigo (Python) | No aplica | No aplica | Misma clasificacion | No aplica | Trivial |

No se dispone de otros modelos comparables de la misma categoria (program-as-weights) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM de proposito general: solo implementa la regla de clasificacion descrita; no debe usarse para generacion de texto libre ni otras tareas.
- La regla es deliberadamente simple (dos umbrales); no incorpora incertidumbre ni validacion de rangos fisicos de las mediciones.
- Riesgo de alucinacion en entradas fuera de distribucion: no se documenta comportamiento ante valores negativos, faltantes o mal formateados.
- El holdout de 100 ejemplos es pequeno; no hay evaluacion independiente ni benchmarks publicos.
- Longitud de contexto limitada a 1024 tokens en entrenamiento.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin senales de mantenimiento o adopcion.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base y el runtime deben verificarse por separado antes de produccion.
- No se documentan sesgos, idiomas soportados ni limitaciones multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/frenchtoasters/paw-smollm2-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Mirror GGUF Q6_K: https://huggingface.co/frenchtoasters/SmolLM2-360M-Instruct-GGUF-Q6_K
- SDK programasweights: https://paw.dev
