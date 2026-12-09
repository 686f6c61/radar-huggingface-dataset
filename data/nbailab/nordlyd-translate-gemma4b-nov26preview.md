# NbAiLab/nordlyd-translate-gemma4b-nov26preview

## Resumen

Nordlyd Translate Gemma 4b (noviembre 2026 preview) es un modelo de traduccion automatica de texto desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket, NbAiLab). Se trata de un ajuste fino supervisado seguido de aprendizaje por refuerzo (GRPO) sobre el modelo base google/translategemma-4b-it, de la familia Gemma 3. El modelo resuelve la traduccion entre las lenguas escandinavas continentales y el ingles, cubriendo 14 tareas de traduccion dirigidas entre danes, ingles, noruego bokmal, noruego nynorsk y sueco, incluyendo la direccion bokmal a nynorsk y viceversa.

Con 4.300.079.472 parametros y un repositorio de 8,6 GB, el modelo se distribuye en formato safetensors y es compatible con la libreria transformers (exportado con la version 5.6.1), ademas de con text-generation-inference y endpoints compatibles. Su relevancia radica en que cubre un hueco poco atendido por los modelos multilingues generalistas: la traduccion de alta calidad entre lenguas nordicas, incluida la conversion entre los dos estandares escritos del noruego, una tarea con escasa representacion en corpus paralelos.

Se publica como version preview (noviembre de 2026), destinada unicamente a revision y evaluacion, no a produccion. La licencia es la Gemma Terms of Use, con restricciones de uso comercial que conviene revisar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de inferencia) |
| Idiomas soportados | no, nb, nn, da, sv, en (14 direcciones de traduccion dirigidas) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/translategemma-4b-it, un transformer de la familia Gemma 3 con capacidad image-text-to-text (procesador multimodal AutoProcessor y clase AutoModelForImageTextToText). Sobre esa base se aplico un ajuste fino supervisado y, posteriormente, aprendizaje por refuerzo con GRPO mediante la libreria TRL, segun indican las etiquetas del repositorio. El objetivo del entrenamiento es la traduccion de texto entre las lenguas nordicas continentales y el ingles.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset paralelo ni los hiperparametros del RL. La evaluacion declarada utiliza las metricas BLEU y chrF, lo que sugiere un enfoque orientado a calidad de traduccion medible sobre corpus de referencia. El checkpoint se exporto con transformers 5.6.1 y se distribuye con acceso publico sin aprobacion previa.

## Capacidades

- Traduccion de texto en 14 direcciones dirigidas entre danes, ingles, noruego bokmal, noruego nynorsk y sueco.
- Conversion entre los dos estandares escritos del noruego: bokmal a nynorsk y nynorsk a bokmal.
- Traduccion bidireccional danes-ingles, sueco-ingles, bokmal-ingles, danes-sueco, danes-bokmal y sueco-bokmal.
- Procesamiento multimodal por herencia de la arquitectura Gemma 3 (image-text-to-text), aunque la tarea declarada es la traduccion de texto.
- Formato de prompt mediante plantilla de chat con codigos de idioma de origen y destino (da, en, no, nn, sv).
- Inferencia con transformers, text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Traduccion editorial entre lenguas nordicas: el modelo permite convertir articulos, informes o documentacion del danes o sueco al bokmal con un unico paso de inferencia, lo que resulta adecuado para editoriales y administraciones publicas que trabajan con las cuatro lenguas.
- Conversion bokmal a nynorsk en la administracion noruega: organismos publicos que deben ofrecer contenidos en ambos estandares escritos pueden automatizar la conversion de textos institucionales, una tarea para la que existen pocos sistemas especializados.
- Localizacion de productos para el mercado escandinavo: empresas que publican el mismo contenido en danes, sueco y noruego pueden generar las tres versiones desde un original en ingles, reduciendo el coste de traduccion humana a revision.
- Traduccion de documentacion tecnica y juridica entre ingles y bokmal: el modelo cubre la direccion ingles-bokmal y bokmal-ingles, util para manuales y contratos que requieren terminologia consistente.
- Preprocesamiento en pipelines de datos multilingues: investigadores que construyen corpus paralelos nordicos pueden usar el modelo para alinear y traducir textos de forma masiva mediante transformers o TGI.
- Prototipado de asistentes de traduccion en entornos de investigacion: al ser una version preview, encaja en experimentos academicos y evaluaciones internas antes de decidir un despliegue con un modelo estable.
- Evaluacion comparativa de traduccion automatica nordica: sirve como referencia en estudios de calidad (BLEU, chrF) frente a modelos multilingues generalistas.

## Benchmarks y rendimiento

La model card declara el uso de las metricas BLEU y chrF para la evaluacion, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,6 GB solo para los pesos, mas memoria para el procesador y las activaciones; se recomienda una GPU con al menos 16 GB para margen operativo.
- GPU recomendadas: NVIDIA con soporte de bfloat16; la model card cita una GPU CUDA compatible con bfloat16 como hardware de ejemplo, sin especificar modelos concretos.
- Cabe en GPUs de consumo con 16 GB o mas (por ejemplo, RTX 4080 o RTX 4090) en bfloat16; no se ha establecido el rendimiento en CPU ni en Apple Silicon para esta preview.
- Opciones de despliegue: transformers (AutoProcessor y AutoModelForImageTextToText), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas nordicos | Licencia | Estado |
|---|---|---|---|---|---|
| Nordlyd Translate Gemma 4b (nov26 preview) | 4,3 B | no disponible | da, no, nn, sv, en (14 direcciones) | Gemma Terms of Use | Preview, no produccion |
| google/translategemma-4b-it (base) | 4 B | no disponible | cobertura general multilingue | Gemma Terms of Use | Estable |
| Modelos multilingues generalistas tipo NLLB | variable | variable | cobertura amplia pero sin bokmal-nynorsk especifico | variable | Estable |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de la fila del modelo base y de los generalistas son orientativos y no incluyen metricas de calidad verificadas.

## Limitaciones y advertencias

- Version preview: la model card indica explicitamente que el modelo es solo para revision y que nunca debe usarse en produccion.
- Cobertura limitada: no incluye nynorsk a ingles, danes o sueco; solo bokmal a nynorsk y nynorsk a bokmal en la direccion que implica nynorsk.
- No se ha establecido el requisito minimo de memoria GPU ni el rendimiento en CPU o Apple Silicon.
- Riesgo de alucinacion y de traducciones inconsistentes en textos largos; la model card incluye una seccion de textos largos y resolucion de problemas que conviene consultar.
- Sesgos no documentados en la informacion disponible.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial antes de cualquier despliegue.
- Idiomas fuera de las cinco lenguas cubiertas no estan soportados de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-translate-gemma4b-nov26preview
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- Demo interactiva de la Biblioteca Nacional de Noruega: https://ai.nb.no/asr-demo
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Guia de instalacion de PyTorch: https://pytorch.org/get-started/locally/
