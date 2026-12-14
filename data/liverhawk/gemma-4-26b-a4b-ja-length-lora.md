# liverHawk/gemma-4-26b-a4b-ja-length-lora

## Resumen

`liverHawk/gemma-4-26b-a4b-ja-length-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture-of-Experts (MoE) de Google. El adaptador no modifica el modelo base: se carga encima de una revisión concreta (`4d7ae4984b7db7de8f8457170b3f1a419ee76d52`) y añade una capacidad muy específica de edición de longitud en japonés, orientada a tareas de titulares, resúmenes y reescrituras con restricciones de número de caracteres.

El adaptador fue desarrollado por el usuario `liverHawk` para la competición White Circle Halo, y su entrenamiento se realizó con la herramienta Halo 1.3.0 sobre una única GPU Modal B200 durante una época, usando solo 37 respuestas japonesas verificadas generadas por Gemma. Se entrenaron las proyecciones de atención con rango 16.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de ajuste fino ligero (LoRA de rango bajo, dataset mínimo, una sola GPU) para una capacidad concreta y medible, la edición de longitud en japonés. No es un modelo generalista ni mejora las capacidades globales del modelo base; es un parche especializado con una evaluación limitada a pasajes sintéticos de 304 a 348 caracteres NFC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | no disponible (el adaptador; el base se denomina 26B-A4B) |
| Parametros activos | no disponible (modelo base MoE; el nombre sugiere ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las proyecciones de atención del modelo base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos. El entrenamiento se llevó a cabo con Halo 1.3.0 sobre una GPU Modal B200 durante una única época, con un conjunto de solo 37 respuestas japonesas verificadas generadas por Gemma. No se documenta el uso de RLHF ni DPO, ni la composición detallada del dataset más allá de esas 37 respuestas.

La innovación técnica es mínima y de naturaleza procedimental: ajuste ligero de bajo rango sobre un dataset muy pequeño para una tarea acotada de control de longitud. No se describen técnicas como decodificación especulativa ni atención lineal. El adaptador debe cargarse sobre la revisión exacta del modelo base indicada por el autor para garantizar compatibilidad.

## Capacidades

- Edición de longitud en japonés: titulares, resúmenes y reescrituras con restricciones de rango, máximo y longitud exacta de caracteres.
- Trabajo sobre pasajes japoneses de 304 a 348 caracteres NFC (según la evaluación del autor).
- Hereda las capacidades generales del modelo base Gemma 4 26B-A4B-it (generación de texto, razonamiento, código, etc.), aunque el adaptador no las mejora ni las evalúa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el adaptador está orientado a japonés; el resto de idiomas depende del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de titulares con límite de caracteres: el adaptador ajusta la salida para respetar rangos y máximos en japonés, útil en medios digitales y SEO donde el titular debe caber en un espacio fijo.
- Resúmenes con longitud controlada: para boletines, fichas de producto o newsletters en japonés donde se exige un número de caracteres concreto.
- Reescritura de textos para formatos específicos: adaptar un párrafo a un espacio de maquetación (por ejemplo, 300-350 caracteres) en flujos editoriales automatizados.
- Localización de contenido al japonés con restricciones de espacio: interfaces, banners y metadescripciones que requieren longitudes exactas.
- Preprocesado en pipelines de publicación: integrar el adaptador como paso de normalización de longitud antes de la publicación automática.
- Evaluación de control de longitud en modelos japoneses: servir como referencia metodológica para experimentos de ajuste fino ligero con datasets pequeños.
- Prototipado rápido de adaptadores LoRA: ejemplo reproducible de entrenamiento en una sola GPU con Halo sobre un modelo MoE grande.

## Benchmarks y rendimiento

El autor reporta una evaluación propia sobre 72 tareas nuevas de edición en japonés, evaluadas tres veces (216 juicios en total):

| Metrica | Modelo base | Con LoRA |
|---|---|---|
| Cumplimiento de requisitos de longitud y calidad (216 juicios) | 54 | 108 |
| Subconjunto de longitud exacta (72 juicios) | 7 | 6 |

La mejora se atribuye a las restricciones de rango y máximo; en el subconjunto de longitud exacta el adaptador no supera al base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Gemma 4 26B-A4B-it y de su cuantización.
- GPU recomendadas: el autor entrenó en una Modal B200; para inferencia se requiere hardware capaz de alojar el modelo base (no se especifica).
- ¿Cabe en GPU de consumo? No disponible; el tamaño del modelo base (26B) sugiere que requiere cuantización agresiva o hardware de gama alta.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), potencialmente compatible con frameworks que soporten adaptadores LoRA (no confirmado en la información).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información. Como referencia cualitativa, el adaptador se apoya en `google/gemma-4-26B-A4B-it`; cualquier comparación con otros adaptadores de longitud en japonés requeriría datos que no se han facilitado.

## Limitaciones y advertencias

- Evaluación muy limitada: 37 respuestas de entrenamiento y 72 tareas de evaluación sobre pasajes sintéticos de 304 a 348 caracteres NFC; no demuestra una mejora general en japonés.
- En el subconjunto de longitud exacta el adaptador rinde ligeramente peor que el base (6 frente a 7 juicios superados).
- Dependencia de una revisión concreta del modelo base; cargarlo sobre otra revisión puede romper la compatibilidad.
- Riesgo de alucinación heredado del modelo base; el adaptador no lo mitiga.
- Sesgos: no documentados por el autor; se heredan los del modelo base.
- Restricciones de licencia: apache-2.0 para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Gemma.
- Orientado exclusivamente a japonés; no se debe esperar transferencia a otros idiomas.
- No hay datos sobre tool calling, agentes ni capacidades multimodales del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/liverHawk/gemma-4-26b-a4b-ja-length-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
