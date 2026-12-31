# minimodels-ai/decision-speed

## Resumen

Minimodels Decision Speed es un modelo de decisión tipada de 31.000 millones de parámetros (31,27 B) publicado por minimodels-ai el 28 de diciembre de 2026. No es un modelo generativo al uso: opera en una sola pasada con cero tokens de salida y devuelve decisiones estructuradas de tipo `choice`, `noul` y `score` a partir de un estado y unas preguntas con criterios. Está construido sobre MachinePulseAI/karpo-decision-31B, con integraciones declaradas de utopia-lab/utopia-r2-v1, minimodels-ai/minimodels-fusion y minimodels-ai/fusion-v1.1, y se sirve mediante el motor C++20 con compilación anticipada en CUDA denominado Skyfall 1.1.37, sin dependencias de Python.

La propuesta es relevante porque evita la generación autoregresiva en tareas de clasificación y enrutamiento: en lugar de producir texto que luego hay que parsear, el modelo lee el estado y emite una lectura directa desde una cabeza de decisión en BF16. El pipeline declarado en el Hub es `text-classification` y el modelo se presenta como compatible con endpoints. La arquitectura interna se etiqueta como `gemma4` en los metadatos y en las etiquetas del repositorio. El repositorio ocupa 62,8 GB y acumula 80 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer etiquetado como gemma4; cabeza de decision tipada con lectura directa (`--decision-head-readout`) y compuerta noul (`--noul-gate`) sobre el motor Skyfall C++20/AOT-CUDA |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el modelo se publica y sirve en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); tamano del repo 62,8 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Transformer identificada como `gemma4` en las etiquetas del repositorio, con 31,27 B de parametros en BF16 y una cabeza de decisión tipada que sustituye la generación de texto por una lectura directa. Las tres salidas declaradas son `choice` (selección entre opciones), `noul` (compuerta binaria de validez o cumplimiento) y `score` (puntuación calibrada). La inferencia se ejecuta en una sola pasada y produce cero tokens, de modo que la latencia no escala con la longitud de la respuesta.

El entrenamiento es un ajuste fino sobre MachinePulseAI/karpo-decision-31B, con fusión o integración de utopia-lab/utopia-r2-v1, minimodels-ai/minimodels-fusion y minimodels-ai/fusion-v1.1, según los campos `base_model` del Hub. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El despliegue se realiza con el motor Skyfall 1.1.37, escrito en C++20 y con compilación anticipada para CUDA, que incluye una compuerta `noul` desactivable mediante `--no-noul-gate` para obtener probabilidades calibradas en bruto. No hay más detalles técnicos publicados sobre atención, decodificación especulativa o mecanismos de razonamiento.

## Capacidades

- Decisión tipada en una sola pasada: devuelve `choice`, `noul` y `score` sin generar ningún token de salida.
- Compuerta binaria de cumplimiento (`noul`): evalúa si un estado satisface ciertas instrucciones y criterios, con opción de desactivarla para leer probabilidades sin calibrar por la compuerta.
- Puntuación calibrada: la variante sin compuerta expone distribuciones de probabilidad utilizables en umbrales propios.
- Clasificación de texto según el pipeline declarado en el Hub (`text-classification`).
- Procesamiento de estado y preguntas anidadas: la API `/v1/systemone` acepta un campo `state` y un diccionario `questions` con tipo, instrucciones y criterios por pregunta.
- Etiqueta `image-text-to-text` en los tags del Hub, aunque la model card no documenta flujo de entrada de imagen.
- Compatibilidad con endpoints gestionados (`endpoints_compatible`) y endpoint de salud `/health`.
- Despliegue sin Python mediante binario único Skyfall (Docker o `entrypoint.sh`), lo que reduce la superficie de dependencias en producción.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en una plataforma de agentes: dado un estado con la conversación y las herramientas disponibles, el modelo devuelve en una pasada qué rama (`choice`) debe ejecutarse y si la petición es válida (`noul`), con la ventaja de que no hay texto que parsear ni latencia dependiente de la longitud de la respuesta.
- Control de cumplimiento de SLA en operaciones: el ejemplo de la propia model card evalúa si un tiempo medio de 24,5 min por trimestre cumple un límite de 32 min; sirve para monitorizar contratos y alertar sin un pipeline de generación.
- Validación de formularios y solicitudes: `noul` actúa como compuerta binaria que decide si una entrada cumple los criterios declarados antes de pasar a un proceso posterior, reduciendo falsos positivos frente a un clasificador de texto plano.
- Puntuación y ordenación de candidatos: la salida `score` permite rankear respuestas, documentos o propuestas con un umbral propio, útil en sistemas de recomendación y priorización de tickets.
- Filtrado previo en pipelines de moderación o calidad de datos: al ejecutarse en una sola pasada con motor C++ sobre GPU, se puede intercalar como etapa de bajo coste antes de un modelo generativo de mayor latencia.
- Clasificación de estados operativos en sistemas de decisión: el par estado más preguntas tipadas encaja en cuadros de mando que necesitan dictámenes repetibles por criterio, por ejemplo aprobar o rechazar una operación con reglas explícitas.
- Evaluación automática de sistemas con JevBench: la compuerta `noul` está asociada a JevBench O1S, de modo que el modelo puede usarse como juez binario en baterías de evaluación propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 62,5 GB solo para pesos (31,27 B × 2 bytes), más memoria para activaciones y búferes del motor; el repositorio completo ocupa 62,8 GB. No se publican cifras oficiales de memoria.
- GPU recomendadas: no indicadas por el autor. Con 31 B en BF16 el perfil entra con holgura en una H100 80 GB o una A100 80 GB; en una A100 40 GB o una RTX 4090 (24 GB) no caben los pesos en BF16 sin cuantización.
- Cabe en GPU de consumo: no en BF16 con una sola GPU de 24 GB; no se han publicado variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan confirmarlo.
- Opciones de despliegue: motor Skyfall 1.1.37 como binario único C++20 con compilación anticipada CUDA, mediante imagen Docker (`docker run --gpus all -p 8000:8000`) o ejecución directa (`PORT=8000 ./entrypoint.sh`). El repositorio declara la librería `transformers`, por lo que también podría cargarse con el stack estándar, aunque la model card solo documenta Skyfall. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La única indicación de rendimiento es estructural: al no generar tokens, el coste por petición no crece con la longitud de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/decision-speed | 31,27 B (BF16) | No disponible | Decisión tipada en una pasada, 0 tokens de salida | Apache 2.0 | Hugging Face; motor Skyfall |
| MachinePulseAI/karpo-decision-31B | No disponible (modelo base) | No disponible | Modelo de decisión, base del ajuste | No disponible | Hugging Face |
| utopia-lab/utopia-r2-v1 | No disponible | No disponible | Modelo base declarado | No disponible | Hugging Face |
| minimodels-ai/fusion-v1.1 | No disponible | No disponible | Modelo base declarado | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos base citados más allá de la relación declarada en el Hub, por lo que la comparación se limita a la identidad y al enfoque. Tampoco se identifican en la información disponible alternativas de la misma categoría (clasificadores de decisión tipada de 31 B) con cifras comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay documentación sobre composición del dataset ni evaluación de sesgo.
- Riesgo de alucinación: reducido por diseño al no generar texto, pero la salida `choice`/`score` puede estar mal calibrada en dominios alejados de los criterios de entrenamiento; no hay validación publicada.
- Longitud de contexto: no documentada, lo que impide garantizar el procesamiento de estados largos en producción.
- Idiomas: no disponibles; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; deben respetarse las atribuciones listadas en `NOTICES.md`. Los cuatro modelos base declarados pueden tener condiciones propias que conviene revisar antes de redistribuir.
- La cuantización no está documentada y el despliegue publicado es únicamente BF16, lo que restringe la ejecución a GPU con más de 64 GB de memoria en la práctica.
- La compuerta `noul` altera las probabilidades; si se necesita lectura calibrada hay que ejecutar con `--no-noul-gate` y establecer los umbrales por cuenta propia.
- El repositorio tiene exposición mínima (80 descargas, 1 like), por lo que no existe aún evidencia comunitaria de estabilidad, precisión ni soporte del motor Skyfall 1.1.37.
- El tag `image-text-to-text` no está respaldado por documentación en la model card: no debe asumirse capacidad multimodal de visión.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-speed
- Modelo base MachinePulseAI/karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base utopia-lab/utopia-r2-v1: https://huggingface.co/utopia-lab/utopia-r2-v1
- Modelo base minimodels-ai/minimodels-fusion: https://huggingface.co/minimodels-ai/minimodels-fusion
- Modelo base minimodels-ai/fusion-v1.1: https://huggingface.co/minimodels-ai/fusion-v1.1
- Atribuciones de licencia del repositorio: https://huggingface.co/minimodels-ai/decision-speed/blob/main/NOTICES.md
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
