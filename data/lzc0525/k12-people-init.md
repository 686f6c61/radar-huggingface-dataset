# lzc0525/k12-people-init

## Resumen

`lzc0525/k12-people-init` es un repositorio de inicializaciones de módulos (checkpoints intermedios) para la rama `k12` del proyecto `zichuan-liu/languageWM`, un trabajo de investigación sobre memoria de trabajo en modelos de lenguaje. No es un modelo de chat ni un asistente instruido: contiene los pesos de dos componentes —Ground y Graph— entrenados sobre la tarea sintética "People" tomando como backbone `Qwen/Qwen3-1.7B` (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), con inyección en la capa 8.

El repositorio publica cuatro ficheros por vocabulario de entidades (`names`, `name_tokens`, `people_tokens` y `full_tokens`), con slots S de 96, 30, 105 y 32.000 respectivamente. El componente Ground se entrena para predecir la respuesta a partir de las representaciones del backbone y el componente Graph aprende una estructura de selección sobre ese Ground congelado. El interés actual es metodológico: documenta cómo se comporta un mecanismo de memoria externa sobre un transformer de 1.700 millones de parámetros y con qué métricas de validación (top-1 de token, F1/EM en el fin de pregunta) se degrada al crecer el vocabulario.

La relevancia es limitada fuera del ámbito de la investigación: no hay pipeline declarado, no hay idiomas declarados, cero descargas y cero likes, y el propio autor indica que las inicializaciones de lectura (Read) aún estaban en entrenamiento. El tamaño del repositorio (4,0 GB) se explica por los ficheros de `full_tokens` con 32.000 slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulos Ground y Graph sobre backbone transformer `Qwen/Qwen3-1.7B` (inyección en capa 8) |
| Parametros totales | No disponible (el repo pesa 4,0 GB; el backbone base tiene 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Ficheros PyTorch `.pt` (`ground/<vocabulary>_c1.pt`, `graph/<vocabulary>/graph.pt`) y logs `log.jsonl` |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen3-1.7B` en la revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, con inyección de los módulos en la capa 8. Sobre él se entrenan dos piezas. El Ground (`run_k12_ground` con sus valores por defecto) entrena conjuntamente `E_G`, `W_q`, `b`, `W_mq` y `W_mk` partiendo de la inicialización de embeddings/identidad, con los términos de token y de fin de pregunta, optimizador Adam a 1e-3, 32 filas por paso, 10 épocas, recorte de gradiente 1 y conservando la última época. El Graph (`run_k12_graph` con sus valores por defecto) se calienta sobre el Ground final congelado durante 128 épocas, con profesor Ground en cada token, sin normalización de grafo, recorte 5, learning rate 3e-3 para el Graph y 1e-4 para el Selector, sparsity 0,001, edge 0,004 y semilla 7310.

La configuración de `full_tokens` (S = 32.000) requirió ajustes dispersos: top-k de q igual a 32, 64 objetivos candidatos por fuente más 32 negativos aleatorios, 4.194.304 aristas muestreadas para el término de sparsity y profesor F con top 64 y mínimo 1e-3, ejecutado en 3 GPU L40S. El entrenamiento se detuvo en la época 58 de 128 porque el MSE de validación subía (4,02, 4,34 y 4,50 en las épocas 16, 32 y 48) mientras el F1 apenas mejoraba; el `graph.pt` publicado corresponde al estado de la época 57 y la última evaluación disponible es la de la época 48. Las inicializaciones de lectura (Read, 32 épocas) sobre estos Grounds seguían en entrenamiento en el momento de publicar la model card.

## Capacidades

- Generación de texto o conversación: no es la finalidad del repositorio; son pesos de módulos de memoria, no un modelo instruido.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas.
- Capacidad específica: recuperación de la respuesta en la tarea sintética "People" mediante los módulos Ground y Graph, con métricas de top-1 de token, top-1/masa de q y F1/EM en el fin de pregunta.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en memoria de trabajo en LLM: el repositorio sirve para reproducir los experimentos de la rama `k12` de `zichuan-liu/languageWM` sobre el backbone Qwen3-1.7B, comparando el comportamiento del Ground y el Graph en la tarea People.
- Estudio de escalado del vocabulario de slots: los cuatro vocabularios (96, 30, 105 y 32.000 slots) permiten analizar cómo degrada el rendimiento al pasar de nombres discretos a tokens del backbone y a un vocabulario general de 32.000 tokens.
- Análisis de la curva de entrenamiento del Graph: el `log.jsonl` y el `graph.pt` de la época 57 permiten estudiar el sobreajuste observado en `full_tokens` (MSE de validación al alza desde la época 16) y calibrar estrategias de parada temprana.
- Reproducción de métricas de referencia: los valores de validación publicados (por ejemplo, token top-1 de 1,0 en `names` y 0,976 en `full_tokens`; F1/EM de 99,9/96,8 en `names` para el Ground) sirven como línea base para comparar variantes de inicialización.
- Desarrollo de mecanismos de selección dispersa: la configuración de sparsity, edge y negativos aleatorios de `full_tokens` puede reutilizarse como receta para entrenar selectores sobre grafos de gran tamaño en 3 GPU L40S.
- Integración en pipelines de evaluación de memoria externa: los módulos pueden cargarse sobre el backbone Qwen3-1.7B para medir la contribución de la capa 8 a la recuperación de entidades en tareas controladas.

## Benchmarks y rendimiento

Resultados de validación del Ground en la época 10:

| Vocabulario | token top-1 | q top-1 / masa | Profesor F en fin de pregunta, F1 / EM |
|---|---|---|---|
| `names` | 1.0 | 1.0 / 1.0 | 99.9 / 96.8 |
| `name_tokens` | 1.0 | 0.41 / 0.75 | 100 / 100 |
| `people_tokens` | 0.988 | 1.0 / 1.0 | 100 / 99.9 |
| `full_tokens` | 0.976 | 0.89 / 0.65 | 99.3 / 94.2 |

Resultados de validación del Graph en la época 128 (época 57 para `full_tokens`, última evaluación en la época 48):

| Vocabulario | F1 / EM | Contra |
|---|---|---|
| `names` | 92.0 / 83.0 | los nombres de respuesta gold |
| `name_tokens` | 41.2 / 12.7 | los slots de los tokens posteriores del nombre |
| `people_tokens` | 46.0 / 15.2 | los slots de los tokens posteriores del nombre (22.2 / 0.0 contra todos los tokens posteriores) |
| `full_tokens` | 43.4 / 4.8 | los slots de los tokens posteriores del nombre (27.7 / 0.0 contra todos los tokens posteriores) |

El autor advierte que las cifras de los vocabularios de tokens no son comparables con las de `names`, porque el conjunto objetivo es distinto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,0 GB en disco y debe cargarse junto con el backbone Qwen3-1.7B.
- GPU recomendadas: el entrenamiento de `full_tokens` se ejecutó en 3 GPU L40S según la model card; no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no confirmado; el backbone de 1,7 B en precisión completa ronda los 3,4 GB de pesos, pero no hay datos publicados de consumo de los módulos Ground y Graph.
- Opciones de despliegue: no disponible (no hay pipeline declarado ni formatos GGUF, safetensors ni cuantizaciones publicadas; solo ficheros `.pt` de PyTorch).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo comparable con otros LLM de su tamaño, sino un conjunto de inicializaciones de módulos de memoria sobre Qwen3-1.7B, y no se han publicado comparativas frente a alternativas.

## Limitaciones y advertencias

- No es un modelo utilizable directamente para generación, chat ni agentes: son pesos de módulos intermedios que requieren el backbone Qwen3-1.7B y el código de la rama `k12` de `zichuan-liu/languageWM`.
- Las inicializaciones Read no estaban terminadas en el momento de publicar la model card (32 épocas en entrenamiento), por lo que el repositorio está incompleto.
- El Graph de `full_tokens` se detuvo en la época 58 de 128 por sobreajuste (MSE de validación creciente desde la época 16); el `graph.pt` publicado es el estado de la época 57 y no tiene evaluación propia, solo la de la época 48.
- Las métricas de los vocabularios de tokens no son comparables entre sí ni con `names`, porque cambia el conjunto objetivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la tarea es sintética y controlada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios términos que deben respetarse.
- No hay datos de idiomas soportados, contexto, cuantizaciones ni pipeline; no debe asumirse ninguna capacidad conversacional.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/k12-people-init
- Repositorio del proyecto base: https://github.com/zichuan-liu/languageWM (rama `k12`, commit `7ec843280`)
- Modelo backbone: https://huggingface.co/Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`)
